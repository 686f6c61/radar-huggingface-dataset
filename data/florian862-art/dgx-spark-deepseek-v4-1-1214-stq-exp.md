# florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp

## Resumen

`DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp` es un empaquetado experimental y cuantizado del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `florian862-art` en Hugging Face. Se trata de una cuantización STQ (de tipo trellis) a 1,550 bits por peso (bpw) de media, diseñada específicamente para caber en una única NVIDIA DGX Spark con memoria unificada de 128 GB (aproximadamente 121,7 GiB de RAM visible en Linux). El paquete ocupa 286,5 GB en disco y requiere unos 109,44 GiB de memoria activa (107,04 GiB si se desactiva el drafter especulativo).

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) multimodal con capacidad image-text-to-text, con backbone denso en MXFP8/BF16 y 40 capas de 384 expertos enrutados. La propuesta del autor no es una cuantización uniforme: aplica una asignación mixta de bits por experto (de 1,125 a 2,625 bpw) que preserva a alta precisión los dominios de código, razonamiento, matemáticas, tool calling y salida estructurada, mientras comprime más agresivamente los expertos especializados en CJK, español, francés y ruso. Es relevante ahora porque demuestra una estrategia de compresión selectiva para llevar un MoE multimodal grande a hardware de escritorio con memoria unificada, aunque se trata de un paquete beta experimental y no de una versión de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), backbone denso MXFP8/BF16, 40 capas x 384 expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; se mencionan 40 x 384 expertos enrutados, sin cifra de parametros activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 1,550 bpw de media; asignacion mixta por experto entre 1,125 y 2,625 bpw; backbone denso nativo MXFP8/BF16; drafter especulativo Q8_0; tabla Engram Q6_K; proyector de vision BF16 |
| Idiomas soportados | en, zh (la model card menciona ademas aleman, espanol, frances, ruso y CJK como idiomas presentes pero comprimidos) |
| Licencia | MIT |
| Formato de pesos | Contenedor `.basalt` v2 (libreria `basalt`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal con backbone denso en MXFP8/BF16 que conserva atencion, expertos compartidos, embeddings y `lm_head` sin cuantizar; sobre ese backbone se aplica la cuantizacion STQ a los expertos enrutados (40 x 384). El paquete incorpora ademas un drafter especulativo Q8_0 (DSpark, 32/128 expertos, 2,40 GiB activos) para decodificacion especulativa opcional, un proyector de vision BF16 (`mmproj`, 0,91 GiB en disco) que se carga de forma dinamica solo al codificar imagenes, y una tabla Engram Q6_K de 768M filas (150,21 GiB en disco) que se transmite desde NVMe mediante `--ple-io direct` sin ocupar RAM.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable de este paquete es la asignacion de bitrate mixto por experto con foco en dominios concretos, junto con la carga bajo demanda del proyector de vision y el streaming de la tabla Engram desde disco para reducir la huella activa.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con pipeline `image-text-to-text`.
- Codigo, razonamiento, matematicas y logica preservados a alta precision por el diseno de la cuantizacion.
- Tool calling y multi-turn agentic tool-calling, segun la model card.
- Salida estructurada y JSON.
- Capacidades multilingues en ingles y chino (y, segun el autor, aleman, espanol, frances, ruso y CJK con mayor KLD).
- Decodificacion especulativa opcional mediante el drafter DSpark (desactivable con `--spec 0`).
- Etiquetas think: la model card no las menciona de forma explicita.

## Casos de uso

- Pruebas de despliegue en DGX Spark: validar el paquete en una unica GB10 con 128 GB de memoria unificada para medir KLD, latencia y estabilidad antes de decidir una version de produccion.
- Agentes de codigo con tool calling: el paquete preserva alta precision en codigo y llamadas a herramientas, por lo que sirve para pipelines de agentes multi-turno en un nodo local.
- Generacion de salida estructurada y JSON: util para integrar el modelo en servicios que requieren respuestas parseables con esquemas fijos.
- Razonamiento y matematicas en local: adecuado para tareas de logica y calculo en entornos sin acceso a GPU de datacenter, gracias al foco de precision en estos dominios.
- Analisis de imagenes con carga dinamica: el proyector de vision se activa solo al codificar imagenes, lo que permite procesar imagenes sin mantener el proyector residente.
- Evaluacion comparativa de cuantizaciones: sirve como referencia experimental frente a `STQ-1.750bpw-v2` para estudiar el impacto de reducir bpw en distintos dominios.

## Benchmarks y rendimiento

El autor publica metricas de KLD y Top-1 frente a su paquete de produccion `STQ-1.750bpw-v2` (122,1 GiB activos), medidas con el mismo scorer y conjuntos de tokens:

| Sector de evaluacion | STQ-1.750bpw-v2 (122,1 GiB) | STQ-1.550bpw-Core (109,4 GiB) | Delta |
|---|---|---|---|
| Núcleo priorizado (84 conversaciones multi-dominio) | 0,0647 KLD (93,41% Top-1) | 0,0742 KLD (92,95% Top-1) | 1,15x KLD (-0,47 pp) |
| Panel multi-dominio completo (96 conversaciones, 6 dominios) | 0,0735 KLD (93,11% Top-1) | 0,0923 KLD (92,35% Top-1) | 1,25x KLD |
| WikiText-2 KLD-100 (89 chunks no CJK) | 0,1861 KLD (85,99% Top-1) | 0,2901 KLD (81,67% Top-1) | no disponible el delta completo |

El autor indica ademas que el paquete logra 1,94x menor KLD que un paquete Basalt EXL3 de 1,55 bpw y mismo tamano (109,4 GiB), que registra 0,1789 KLD / 89,79% Top-1, ganando en 6 de 6 dominios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria activa: 109,44 GiB con drafter especulativo DSpark; 107,04 GiB con `--spec 0`.
- Disco: 286,5 GB de repositorio; 266,828 GiB en el contenedor `.basalt` v2, incluyendo 150,21 GiB de tabla Engram en NVMe.
- GPU objetivo: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada, ~121,7 GiB de RAM visible en Linux).
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) por el tamano del paquete.
- El autor recomienda usar `STQ-1.750bpw-v2` (122,1 GiB activos) si se dispone de 128 GiB de RAM mas 16-32 GB de GPU discreta.
- Motor de despliegue: Basalt, requiriendo una build de `main` actual o la siguiente release oficial (soporte PAIR1 sub-24 ya integrado en `main` via PR #4270). Binarios de releases anteriores no pueden cargar el paquete.
- Opciones de streaming: `--ple-io direct` para la tabla Engram desde NVMe; `--vision dynamic` para el proyector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD panel multi-dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp (1,550 bpw) | no disponible (MoE 40x384) | no disponible | 0,0923 KLD / 92,35% Top-1 | MIT | Beta experimental |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (1,750 bpw) | no disponible (MoE 40x384) | no disponible | 0,0735 KLD / 93,11% Top-1 | MIT | Produccion oficial del autor |
| Paquete Basalt EXL3 1,55 bpw (mismo tamano) | no disponible | no disponible | 0,1789 KLD / 89,79% Top-1 | no disponible | Referencia comparativa del autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete experimental y beta: el autor advierte que puede iterar hacia una version `v2` antes de decidir una release de produccion.
- Requiere una build concreta de Basalt `main`; binarios antiguos no cargan el paquete.
- Compresion deliberada de expertos en CJK, espanol, frances y ruso, con mayor KLD en esos idiomas que la version de produccion.
- Mayor KLD global que `STQ-1.750bpw-v2` (1,25x en el panel multi-dominio, 1,56x en WikiText-2 no CJK), con riesgo de mayor perdida de calidad en tareas fuera del nucleo priorizado.
- El nombre de fichero se mantiene fijo y la URL anterior redirige; pueden producirse cambios de contenido entre iteraciones.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Licencia MIT, sin restricciones comerciales indicadas, pero el modelo base es de terceros (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) y su licencia no se detalla en la informacion proporcionada.
- Contexto maximo y parametros activos no disponibles, lo que dificulta dimensionar cargas de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp
- Discusiones: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/discussions
- Licencia: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #4270 (soporte PAIR1 sub-24): https://github.com/jesdga95/basalt/pull/4270
- Paquete de produccion STQ-1.750bpw-v2: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Ko-fi del autor: https://ko-fi.com/florian862art
