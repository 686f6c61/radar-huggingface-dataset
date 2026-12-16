# mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged`, un modelo de la familia Qwen4 con arquitectura MoE (35B parametros totales, 3B activos, segun la nomenclatura del identificador) que ha sido ajustado mediante LoRA y fusionado por el autor huihui-ai para aplicar un estilo de respuesta orientado al chino ("ZhStyle") y una correccion adicional de capas ("MLFix").

El modelo base pertenece a la familia Qwen4 de Alibaba, publicada bajo licencia Apache 2.0. El trabajo de mradermacher consiste exclusivamente en generar versiones cuantizadas en formato GGUF (desde Q2_K hasta Q8_0, mas variantes IQ) para su uso en motores de inferencia local como llama.cpp, Ollama o LM Studio, e incluye ficheros `mmproj` que indican soporte multimodal (vision) en el modelo base.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva (Q4_K_M ocupa 36,7 GB), manteniendo solo 3B parametros activos por token, lo que reduce drasticamente el coste computacional por inferencia frente a un modelo denso equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura del identificador; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del identificador; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; variantes i1 (imatrix) en repo separado |
| Idiomas soportados | ingles (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (Mixture of Experts) dentro de la familia Qwen4, con 35B parametros totales y 3B activos por token segun la nomenclatura del identificador. El modelo base `Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged` fue producido por huihui-ai mediante ajuste LoRA y posterior fusion de pesos ("Merged") sobre el Qwen4 original, con el objetivo de reforzar el estilo de respuesta en chino ("ZhStyle") y aplicar una correccion especifica de capas ("MLFix"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La contribucion de mradermacher es unicamente la cuantizacion: convierte los pesos en formato Hugging Face a GGUF con distintos niveles de precision (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB), incluyendo ficheros `mmproj` que sugieren que el modelo base conserva capacidades multimodales (vision). Las cuantizaciones con imatrix estan disponibles en un repositorio separado (`Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF`).

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma declarado en la model card).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, aunque no se documentan explicitamente en la informacion disponible.
- Soporte multimodal (vision): inferido por la presencia de ficheros `mmproj-Q8_0` y `mmproj-f16` en el repositorio.
- Estilo de respuesta ajustado hacia el chino ("ZhStyle") mediante LoRA, aunque el idioma declarado es ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU consumer de gama alta: usando Q4_K_M (36,7 GB) o Q4_K_S (35,3 GB), el modelo cabe en una RTX 4090 de 24 GB solo con descarga parcial a CPU, o en configuraciones multi-GPU o GPUs con 48 GB o mas (A6000, RTX 6000 Ada) con carga completa.
- Despliegue en servidores con VRAM limitada mediante cuantizacion agresiva: Q2_K (25,7 GB) o Q3_K_S (27,9 GB) permiten ejecutar el modelo en GPUs de 24-32 GB con perdida de calidad controlada, util para prototipado y pruebas internas.
- Servicio de chat conversacional en ingles: el modelo esta etiquetado como conversacional y su unico idioma declarado es el ingles, por lo que es adecuado para asistentes de chat en ese idioma desplegados con llama.cpp u Ollama.
- Procesamiento de imagenes combinado con texto: los ficheros `mmproj` indican soporte de entrada multimodal, util para tareas de descripcion de imagenes o VQA en local si el motor de inferencia (por ejemplo, llama.cpp con soporte multimodal) lo permite.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 11 niveles de cuantizacion distintos del mismo modelo, lo que permite medir el impacto de la precision en perplejidad y calidad de respuesta para seleccionar el punto optimo calidad/tamano.
- Fine-tuning y experimentacion con variantes estilisticas: al estar bajo Apache 2.0 y derivar de un merge LoRA, sirve como punto de partida para estudiar el efecto de merges de LoRA en el estilo de respuesta de modelos MoE.
- Integracion en pipelines de CI/CD o entornos sin acceso a la nube: el formato GGUF y la licencia permisiva permiten distribuir el modelo en infraestructura propia sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF, sin contar overhead de contexto KV cache):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB
  - Q3_K_M: 29,6 GB
  - Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - mmproj (vision): 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, las cuantizaciones Q2-Q3 podrian caber en GPUs de 24-32 GB (RTX 4090, A6000) con overhead limitado; Q4-Q5 requieren 48 GB o mas (A6000, RTX 6000 Ada, A100 80 GB); Q6-Q8 requieren 64-80 GB (A100 80 GB, H100).
- Cabe en consumer GPU: solo las cuantizaciones mas agresivas (Q2_K, Q3_K_S) en GPUs de 24 GB, y con margen muy ajustado para el contexto KV cache; el resto requiere descarga parcial a CPU o GPUs de mayor capacidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; los ficheros `mmproj` permiten uso multimodal en motores con soporte (por ejemplo, llama.cpp).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con 3B parametros activos, el coste por token deberia ser sustancialmente menor que el de un modelo denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas por la nomenclatura:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZhStyle-MLFix-Merged (GGUF) | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF | Cuantizaciones de mradermacher sobre merge LoRA de huihui-ai |
| Modelo base huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | safetensors (Hugging Face) | Version sin cuantizar del mismo modelo |
| Qwen4-35B-A3B original | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | safetensors | Modelo base de la familia Qwen4 sin ajuste de estilo |

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) proviene del identificador del modelo y no ha sido verificado; no debe usarse para inferir tamano exacto de pesos ni VRAM.
- Solo se declara soporte de ingles en la model card, pese al ajuste "ZhStyle" orientado al chino; el comportamiento real en otros idiomas no esta documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de este tamano, existe riesgo en tareas factuales.
- Sesgos conocidos: no documentados; el ajuste de estilo ("ZhStyle") y la fusion LoRA pueden introducir sesgos de estilo o de dominio no evaluados.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_M (marcado como "lower quality" por el autor); para produccion se recomienda Q4_K_M o superior segun el presupuesto de VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del ajuste de huihui-ai, ya que la model card no detalla obligaciones adicionales.
- El repositorio ocupa 413 GB por incluir todos los niveles de cuantizacion; descargar solo el fichero GGUF deseado.
- No se documentan capacidades de tool calling, agentes ni contexto maximo, lo que limita su evaluacion para casos de uso avanzados sin pruebas propias.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF
- Solicitudes de cuantizacion (FAQ): https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
