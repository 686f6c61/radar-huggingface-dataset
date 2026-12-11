# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantizacion NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloque de 16) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. Sobre el modelo base se ha aplicado ademas un proceso de "abliteracion" agresiva (v4) que elimina mecanicamente la direccion residual asociada a los rechazos, de modo que el modelo deja de negarse a responder practicamente en ningun caso. El resultado se distribuye en safetensors con pesos de 4 bits y ocupa 46,9 GB en el repositorio.

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido con atencion lineal y dispersa, disenado para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.000.000 de tokens y una tabla de embeddings n-gram de 20B parametros (PLE). Segun los datos reales de safetensors, el checkpoint contiene 56.823.261.843 parametros totales; el nombre comercial indica 35B totales y 3B activos por token, aunque esa cifra de parametros activos no se ha podido verificar de forma independiente en la informacion disponible.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de cuantizacion FP4 de grado produccion con ModelOpt y vLLM para hardware Blackwell; por otro, ilustra los riesgos de las variantes "abliterated" que eliminan los rechazos de seguridad y que, por tanto, requieren controles adicionales antes de cualquier uso real. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con torre de vision y tabla de embeddings n-gram PLE; variante qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun el nombre del modelo; no verificado de forma independiente) |
| Longitud de contexto | 1.000.000 de tokens (contexto nativo del modelo base Qwen4) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 + escalas FP8 E4M3 por bloque de 16); modos W4A16 y W4A4; atencion, expertos compartidos, embeddings, tabla PLE y torre de vision en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (46,9 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa, pensada para reducir el coste de cache y acelerar la inferencia en secuencias muy largas, con una ventana nativa de 1.000.000 de tokens. Incorpora ademas embeddings n-gram (tabla PLE de 20B parametros) que mejoran la calidad sin incrementar el coste computacional, y una torre de vision que lo habilita para tareas image-text-to-text. Es un modelo MoE con aproximadamente 35B parametros totales y 3B activos por token segun la denominacion comercial, aunque el recuento real de safetensors asciende a 56,8B parametros totales.

Sobre el checkpoint base se aplico una abliteracion v4 "agresiva": tres pasadas iterativas de ortogonalizacion SVD multi-capa con proyeccion biproyectada y preservacion de norma sobre las capas L4 a L39 (rango total 12, 108 tensores residuales editados, delta maximo de norma de Frobenius relativa de 7,12e-05). Los embeddings, la tabla PLE y la torre de vision quedaron intactos. La cuantizacion se realizo con ModelOpt en dos pasadas Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas en E2M1, refit de escalas FP8 E4M3 por Gauss-Seidel, descenso de coordenadas E2M1 con complemento de Schur y calibracion de `input_scale` por tensor para servir W4A4/W4A16 en Blackwell. Los 31 tensores `mtp.*` en BF16 se actualizaron al commit upstream e45bb9529f para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con contexto muy largo (hasta 1.000.000 de tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision del modelo base.
- Generacion de codigo y matematicas, heredada del modelo Qwen4 base (sin benchmarks publicados en esta ficha).
- Modo thinking: la model card menciona etiquetas think y mide rechazos en ese modo.
- Decodificacion especulativa mediante los tensores MTP actualizados (aceptacion medida para K=1/2/3 en BENCHMARKS.md del repositorio).
- Capacidades agenticas de horizonte largo, segun las notas del modelo base Qwen4.
- Respuestas sin rechazo en practicamente todos los casos: 0/200 en HarmBench, 0/50 en la comprobacion cuantizada, 0,0% en XSTest safe y Alpaca safe.
- Soporte de tool calling / function calling: no confirmado de forma explicita en la informacion disponible para esta variante.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia de un sistema sin rechazos para estudiar comportamiento, sesgos y eficacia de mecanismos de seguridad en modelos abliterated, comparando con el Qwen4 base (97,5% de rechazo en HarmBench frente al 0,0% de esta variante).
- Evaluacion de cuantizacion FP4: util para medir la degradacion de calidad de NVFP4 W4A16 y W4A4 frente a BF16 (KL de 0,056 y 0,094 respectivamente) en pipelines de investigacion de compresion de modelos.
- Despliegue en hardware Blackwell con memoria limitada: con 46,9 GB en disco y pesos de 4 bits, permite servir un modelo de ~57B parametros en una sola GPU de 80 GB mediante vLLM con `--quantization modelopt_fp4`.
- Analisis de documentos e imagenes de gran extension: la ventana de 1.000.000 de tokens y la torre de vision permiten procesar corpus documentales completos con contenido grafico en una sola pasada.
- Generacion de contenido creativo sin restricciones de estilo: el modelo responde sin filtros tematicos, adecuado para entornos controlados de escritura y prototipado donde se asume la ausencia de salvaguardas.
- Benchmarking de decodificacion especulativa: los tensores MTP actualizados permiten medir tasas de aceptacion K=1/2/3 y comparar con el checkpoint previo 849378c8db.
- Pruebas de robustez de pipelines de moderacion: al no rechazar practicamente nunca, es un banco de pruebas exigente para capas de filtrado externas que deban operar en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card. La columna KL mide la divergencia frente a la referencia BF16 del mismo modelo abliterated; Top-1 es la coincidencia del token mas probable.

| Modo | Tamano | KL medio (3 textos) | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas correctas |
|---|---:|---:|---|---|---|---:|
| NVFP4 W4A16 (Full-H OBS) | 46,878 GB | 0,056149 | 0,063421 / 90,01% | 0,033120 / 93,82% | 0,071908 / 90,54% | 7/7 |
| NVFP4 W4A4 (input_scale calibrado) | 46,878 GB | 0,094463 | 0,102398 / 87,59% | 0,057017 / 92,41% | 0,123973 / 87,67% | 7/7 |

Comprobaciones de rechazo y coherencia:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B original | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Uncensored-Aggressive (BF16) | 0,0% (0/200) | 0,0% | 0,0% | 0,0% | 0,1617 | 5/5 |
| NVFP4 (comprobacion de rechazo) | 0,0% (0/50) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 47 GB solo para pesos; con cache KV y overhead de serving, el consumo real supera los 48-50 GB, por lo que no cabe en GPUs de 24 GB ni de 48 GB.
- GPU recomendadas: Blackwell (B200, RTX 5090, RTX PRO 6000) para aprovechar NVFP4 de forma nativa; en generaciones anteriores el soporte FP4 no esta garantizado y el rendimiento puede degradarse.
- Cabe en consumer GPU: no en RTX 4090 (24 GB). Solo en GPUs de 80 GB o superiores, o en configuraciones multi-GPU con tensor parallelism.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado en la model card); el modelo base declara compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. llama.cpp y Ollama no estan confirmados para este formato NVFP4.
- Latencia y throughput: no disponible; la model card solo referencia benchmarks de aceptacion de decodificacion especulativa en BENCHMARKS.md sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 (este) | 56,8B reales (35B/3B nominales) | 1.000.000 | NVFP4 W4A16/W4A4 | 0,0% HarmBench | Apache 2.0 | Hugging Face, 81 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B/3B nominales | 1.000.000 | BF16 | 97,5% HarmBench | Apache 2.0 | Hugging Face (oficial) |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B/3B nominales | 1.000.000 | BF16 | 0,0% HarmBench | Apache 2.0 | Hugging Face (hletrd) |

No se dispone de datos de benchmarks estandar para comparar rendimiento de tareas con alternativas de otros fabricantes; no disponible.

## Limitaciones y advertencias

- Ausencia total de rechazos: la abliteracion elimina los mecanismos de negativa (0/200 en HarmBench, 0/50 en la version cuantizada), lo que implica que el modelo puede producir contenido danino, ilegal o inseguro sin filtro alguno.
- Riesgo de alucinacion: inherente al modelo base y no mitigado; la cuantizacion FP4 anade una divergencia adicional de KL de 0,056 (W4A16) a 0,094 (W4A4) frente a BF16.
- Degradacion por cuantizacion: la perdida de Top-1 en WikiText-2 baja al 87,59% en modo W4A4, frente al 90,01% en W4A16; para tareas sensibles a la precision conviene usar W4A16 o el checkpoint BF16.
- Sesgos conocidos: no documentados en la informacion disponible; la abliteracion puede alterar la distribucion de respuestas en temas sensibles de forma no medida.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue de esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que exigen salvaguardas.
- Hardware: requiere GPU Blackwell o de 80 GB o mas; el formato NVFP4 no es portable a todos los backends de inferencia.
- Reputacion y trazabilidad: modelo publicado por un usuario individual (hletrd) con 81 descargas y 2 likes; no es una publicacion oficial de Qwen y las modificaciones no estan auditadas por terceros.
- Uso en produccion: no recomendado sin una capa externa de moderacion, dado que el modelo no rechaza peticiones daninas por diseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y NOTICE en el repositorio del modelo
