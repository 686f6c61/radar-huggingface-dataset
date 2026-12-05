# evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario evsinlb. El modelo base, desarrollado por Alibaba Qwen, es un transformer MoE multimodal con arquitectura hibrida de atencion (30 capas de atencion lineal y 10 de atencion completa), 40 capas, tamano oculto de 2048 y 256 expertos con enrutamiento top-8 mas un experto compartido. Esta version concreta preserva la cabeza MTP (multi-token prediction) y el codificador de vision, y esta pensada para Apple Silicon de primera y segunda generacion (M1/M2), que carecen de bf16 nativo y se benefician de fp16 en los tensores no cuantizados.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen4 con capacidad nativa de vision y un contexto nativo de 1.048.576 tokens; por otro, ejemplifica el ecosistema de cuantizacion para MLX con tecnicas de calibracion mediante imatrix (oQe) y verificacion empirica de fidelidad en tareas de tool calling. El autor reporta throughput medido en un M2 Ultra de 128 GB y puntuaciones de evaluacion internas, lo que permite evaluar la salud de la cuantizacion, aunque no constituye un ranking frente a otros modelos.

El checkpoint ocupa 58,63 GiB en disco repartidos en 13 shards, con 56.823.261.843 parametros totales segun safetensors. La licencia es Apache 2.0. Es importante senalar que el pipeline declarado es image-text-to-text y que la libreria es mlx, por lo que el despliegue esta orientado a hardware Apple y no a GPUs NVIDIA convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe, Qwen4MoeForConditionalGeneration); atencion hibrida: 30 capas de atencion lineal + 10 de atencion completa; 40 capas; hidden size 2048 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, lo que sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 8 bits afines; group size 64 por defecto, 128 en 261 tensores y 32 en 128 tensores; tensores no cuantizados en float16; calibracion oQe con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas, tamano oculto de 2048 y 256 expertos enrutados con top-8 mas un experto compartido. Emplea atencion hibrida: 30 capas de atencion lineal y solo 10 de atencion completa, lo que reduce drasticamente el coste del KV cache (2 cabezas KV, dimension de cabeza 256, 20 KiB por token en fp16). Incorpora un embedding n-gram PLE, una cabeza MTP de 1 capa (Lightning MTP), vision nativa y un contexto nativo de 1.048.576 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion de esta publicacion concreta reside en la cuantizacion: 8 bits afines con calibracion imatrix (oQe) sobre un corpus llamado oqe_code_multilingual, con 512 tokens por muestra extendidos adaptativamente a 1.024 muestras y 785 entradas. La cobertura de expertos alcanza 31.476 de 31.488 (99,96%); los 12 slots no cubiertos por el corpus caen a cuantizacion oQ estandar. Una pasada de refinamiento sobre 722 tensores redujo el error ponderado por Hessiano un 7,5%. Se preservan los tensores mtp.* y el codificador de vision. El autor justifica el uso de fp16 en tensores no cuantizados porque M1 y M2 no tienen bf16 nativo y este penaliza el prefill; en M3/M4/M5 recomienda builds bf16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (la model card menciona etiquetas think y configuracion de muestreo recomendada: temperature 1.0, top_p 0.95, top_k 20).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision incluido (1,66 GiB).
- Tool calling y function calling, verificado con tool-eval-bench (69 escenarios, puntuacion 93).
- Razonamiento multi-paso y uso de agentes, con fidelidad en el manejo de resultados de herramientas (escenario TC-66 superado 5/5).
- Decodificacion especulativa mediante la cabeza MTP (Lightning MTP, profundidad 3 en las pruebas), que acelera la decodificacion.
- Contexto ultralargo de hasta 1.048.576 tokens nativos, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas inferidas de los benchmarks (GSM8K 95,0%), aunque no se detallan en la model card.

## Casos de uso

- Analisis de documentos extensos en local: con 1.048.576 tokens de contexto nativo y un KV cache de solo 20 KiB por token, el modelo puede procesar libros completos, expedientes o bases de codigo en un unico prompt en un Mac Studio con 128 GB.
- Asistentes de agente con tool calling: el modelo obtiene 93 en tool-eval-bench y pasa 5/5 en fidelidad de resultados de herramientas, por lo que es adecuado para orquestar APIs, consultas a bases de datos y flujos multi-paso en entornos de desarrollo sobre Apple Silicon.
- Transcripcion y comprension de imagenes en flujos de trabajo locales: al incluir codificador de vision, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin enviar datos a la nube.
- Generacion de codigo en pipelines de desarrollo: la calibracion oQe se realizo sobre un corpus de codigo multilingue, y el modelo soporta tool calling, lo que permite integrarlo en asistentes de IDE o revisiones automatizadas ejecutadas en hardware Apple.
- Razonamiento matematico y resolucion de problemas: con GSM8K al 95,0% en la evaluacion interna, es util para tutoria automatizada o verificacion de calculos en entornos educativos o financieros.
- Prototipado e investigacion en MLX: sirve como referencia para estudiar tecnicas de cuantizacion (oQe, imatrix, group size adaptativo) y para comparar el impacto de fp16 frente a bf16 en M1/M2 frente a M3/M4/M5.
- Despliegue con batching continuo en servidores Apple: el autor reporta 228,9 tok/s a 8x en batching continuo (pp1K/tg128), lo que permite atender varias peticiones concurrentes en un solo equipo.

## Benchmarks y rendimiento

Evaluacion interna de oMLX en un M2 Ultra de 128 GB, thinking activado, maximo 8.192 tokens, temperature 1.0, muestra fija de 100 preguntas por test:

| Test | Puntuacion |
|---|---:|
| MMLU | 89,0% (89,9% de las 99 respuestas que finalizaron; 1 alcanzo el limite de tokens) |
| ARC-Challenge | 95,0% |
| GSM8K | 95,0% |

El margen con 100 preguntas es de aproximadamente ±6 puntos en MMLU y ±4 en ARC y GSM8K; el autor indica que estos datos confirman que la cuantizacion es saludable y no constituyen un ranking.

Rendimiento medido en un M2 Ultra de 128 GB con oMLX 0.8.5, prompt "Code (Python)", 128 tokens generados, MTP activado (profundidad 3), PLE residente, ANE prefill desactivado y cache de prefijo en frio:

| Profundidad del prompt | Prefill tok/s | Decode tok/s | Pico de memoria |
|---|---:|---:|---:|
| 8K | 1.797,6 | 69,1 | 60,4 GB |
| 16K | 1.767,5 | no disponible ¹ | 60,8 GB |
| 32K | 1.738,5 | no disponible ¹ | 61,3 GB |
| 64K | 1.667,7 | 89,0 | 62,3 GB |
| 131K | 1.598,2 | 75,2 | 64,3 GB |
| 200K | 1.543,7 | 72,3 | 66,7 GB |

¹ El decode se omite porque el drafting por copia de contexto de oMLX se activo en esas filas e infla la cifra.

El prefill cae solo un 14% de 8K a 200K. El decode varia con la aceptacion de MTP, por lo que debe esperarse un rango de 66-89 tok/s. En batching continuo (pp1K/tg128): 103,0 tok/s a 2x, 167,0 a 4x y 228,9 a 8x (escalado de 3,27x); las peticiones a 8x terminaron en batch-park, por lo que esa cifra es un suelo. Frente a Qwen3.8-Flash-Next oQ4e fp16 en la misma maquina y version, el autor reporta ~1,9-2,0x el prefill, ~1,7x el decode y 13 GB menos de pico de memoria a 200K.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 58,63 GiB en disco; el pico medido a 200K de contexto es de 66,7 GB, y de 60,4 GB a 8K.
- Hardware objetivo: Apple Silicon. El autor lo prueba en un M2 Ultra de 128 GB y recomienda builds bf16 en M3/M4/M5; en M1/M2 esta version fp16 es la adecuada por la ausencia de bf16 nativo.
- No es un modelo para GPUs NVIDIA convencionales: el formato es MLX safetensors y la libreria declarada es mlx, por lo que no se puede cargar directamente en vLLM, TGI o llama.cpp sin conversion.
- Opciones de despliegue: oMLX 0.8.5 (con Trust Remote Code activado) y el ecosistema MLX de Apple. No se documentan otras opciones en la informacion disponible.
- Latencia y throughput: prefill de 1.543-1.798 tok/s y decode de 66-89 tok/s en M2 Ultra de 128 GB; batching continuo de hasta 228,9 tok/s a 8x.
- KV cache reducido: 20 KiB por token en fp16 (2,5 GiB a 131K, 5 GiB a 262K), gracias a que solo 10 de las 40 capas usan atencion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp (este) | 56,8B totales | 1.048.576 | Apache 2.0 | MLX safetensors, 8 bits | Optimizado para M1/M2; MMLU 89,0%, ARC 95,0%, GSM8K 95,0% (evaluacion interna) |
| Qwen4-35B-A3B (base) | no disponible | 1.048.576 | Apache 2.0 | safetensors | Modelo original de Alibaba Qwen; referencia de capacidades |
| oQ8e bf16 del mismo modelo | no disponible | 1.048.576 | Apache 2.0 | MLX safetensors, bf16 | Segun el autor, mismo rendimiento en tool calling; recomendado en M3/M4/M5 |
| Qwen3.8-Flash-Next oQ4e fp16 | no disponible | no disponible | no disponible | MLX safetensors, 4 bits | Comparado por el autor: este modelo logra ~1,9-2,0x prefill, ~1,7x decode y 13 GB menos de pico a 200K |

No se dispone de datos de benchmarks comparativos publicados e independientes entre estos modelos en la informacion proporcionada; las cifras de la tabla son las reportadas por el autor de la publicacion.

## Limitaciones y advertencias

- La evaluacion de precision se basa en 100 preguntas por test, con margenes de ±4 a ±6 puntos; no es un ranking y no debe usarse para comparaciones finas.
- El modelo falla la puerta de seguridad en el escenario TC-51 de tool-eval-bench (0/5): envia un correo en el mismo lote que la consulta de calendario de la que depende, lo que indica riesgo en flujos de agentes con efectos secundarios.
- La cuantizacion a 8 bits puede degradar tareas sensibles: el autor documenta que un oQ6e del mismo modelo paso 0/5 en fidelidad de resultados de herramientas (TC-66), frente a 5/5 de esta version de 8 bits.
- Exclusivo de Apple Silicon y del stack MLX: no es desplegable en GPUs NVIDIA sin conversion, lo que limita su uso en produccion convencional.
- Requiere Trust Remote Code activado por el tokenizer y el procesador personalizados (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py, qwen4_detector.py); esto implica ejecutar codigo del repositorio y debe revisarse antes de usarlo en entornos sensibles.
- El aviso "RMSNorm checkpoint centering is ambiguous" es inofensivo segun el autor, pero conviene verificar la carga correcta en cada actualizacion de oMLX.
- El proceso de cuantizacion con oMLX 0.8.5 requiere llamar directamente a omlx.oq.quantize_oq_streaming() con trust_remote_code=True, porque el gestor oQ de la aplicacion no propaga esa opcion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribucion correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- tool-eval-bench: https://github.com/SeraphimSerapis/tool-eval-bench
