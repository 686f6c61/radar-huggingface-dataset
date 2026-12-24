# dargongrolaq/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es la version cuantizada en NVFP4 y MXFP8 del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.000 millones de parametros con arquitectura hibrida de "Gated Delta Product" (GDP) y atencion, disenada para escalar el computo de inferencia mediante recurrencia latente elastica. En lugar de anadir parametros, el modelo aplica repetidamente un bloque compartido de 24 capas (de 1 a 4 veces, configurable por peticion), de modo que un unico checkpoint puede servir para distintos presupuestos de computo.

El modelo esta orientado a razonamiento general con huella reducida, soporta hasta 256.000 tokens de contexto y esta entrenado exclusivamente en ingles. Su relevancia actual radica en que combina una ventana de contexto muy amplia con un tamano de 4B, y en que el bucle adicional mejora la precision en tareas de razonamiento mientras reduce el numero de tokens generados, lo que puede abaratar el coste por tarea resuelta. La version NVFP4 aqui descrita reduce el peso en disco a unos 3,5 GB, facilitando su despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de Gated Delta Product (GDP) y atencion, con bloque recurrente compartido (looped) |
| Parametros totales | 4B (3.055.869.248 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (pesos mixtos por matriz), activaciones en BF16; disponible tambien en BF16 y GGUF |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial) |
| Formato de pesos | safetensors (libreria transformers); tambien GGUF en otras variantes |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina capas de Gated Delta Product (una familia de modelos de estado recurrente) con atencion clasica. El modelo se organiza en un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k de 1 a 4, elegido por peticion) y un bloque de salida de 14 capas, seguido de la cabeza de lenguaje. Cada bucle reinyecta la salida del bloque de entrada y recibe un condicionamiento de bucle que codifica su posicion y el presupuesto de bucles. Esta recurrencia latente elastica permite aumentar el computo por token sin incrementar el numero de parametros.

El entrenamiento se realizo con los datasets de NVIDIA `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, si bien no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Entre las innovaciones tecnicas destacan la cache KV de ultimo bucle (que mantiene una sola cache por capa de atencion recurrente, de modo que la memoria KV no crece con el numero de bucles) y la decodificacion autoespeculativa: el mismo checkpoint genera borradores con un bucle y los verifica con un numero mayor de bucles, sin necesidad de un modelo borrador separado.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento matematico avanzado (AIME25, AIME26, IMO-AnswerBench) y resolucion de tareas de ingenieria de software (SWE-bench Verified).
- Razonamiento agente y de multiples pasos, con resultados destacados en tau3-Banking.
- Computo de inferencia ajustable por peticion (1 a 4 bucles) para equilibrar precision y coste.
- Razonamiento eficiente en tokens: el computo extra se invierte en pensamiento en espacio latente en lugar de alargar la salida.
- Cache KV de ultimo bucle para mantener la memoria de atencion constante.
- Decodificacion autoespeculativa integrada en el propio checkpoint.
- No se documenta soporte de tool calling, vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico de alta precision: con 4 bucles el modelo alcanza 94,6 en AIME25, por lo que resulta adecuado para tutoria o resolucion automatica de problemas donde la exactitud prima sobre la latencia.
- Agentes de atencion al cliente en banca: su rendimiento en tau3-Banking y su ventana de 256K tokens permiten gestionar conversaciones multi-turno con historial extenso y contexto documental.
- Ingenieria de software asistida: con 65,5 en SWE-bench Verified a 4 bucles, puede integrarse en pipelines de resolucion de incidencias o generacion de parches en repositorios.
- Analisis de documentos largos: la ventana de 256K tokens y la cache KV de ultimo bucle facilitan tareas de resumen, extraccion y preguntas sobre contratos o informes extensos.
- Despliegue en GPU de consumo: al ocupar unos 3,5 GB en NVFP4, cabe en tarjetas como la RTX 4090 y permite prototipado local de razonamiento de gama alta.
- Servicios con presupuesto de computo variable: el ajuste de bucles por peticion permite ofrecer un modo rapido (1 bucle) y un modo preciso (4 bucles) desde un mismo checkpoint, sin cambiar de modelo.
- Evaluacion comparativa y benchmarking interno: el modelo sirve como referencia de 4B con contexto largo para medir coste por tarea resuelta frente a modelos mayores.

## Benchmarks y rendimiento

La model card incluye resultados de benchmarks, aunque la tabla completa no aparece en el extracto proporcionado. Los datos disponibles son:

| Benchmark | Dory2.0-4B K=1 | Dory2.0-4B K=4 | Notas |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Mejora con bucles |
| SWE-bench Verified | 47,1 | 65,5 | Mejora con bucles |
| tau3-Banking | no disponible | mejor de la comparativa | Segun highlights |
| AIME26 | no disponible | mejor de la comparativa | Segun highlights |
| IMO-AnswerBench | no disponible | mejor de la comparativa | Segun highlights |
| AA-LCR | no disponible | mejor de la comparativa | Segun highlights |

La comparativa de la model card incluye Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B, pero los valores numericos de esos modelos no estan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,5 GB de pesos en NVFP4/MXFP8, mas activaciones en BF16 y cache KV; el consumo total depende del contexto y del numero de bucles, pero la cache KV de ultimo bucle mantiene la memoria de atencion en el nivel de un bucle.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabria en GPU de consumo como la RTX 4090 y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), GGUF para llama.cpp/Ollama en la variante correspondiente; no se confirma soporte de vLLM o TGI.
- Latencia y throughput: no disponibles. El modelo ofrece decodificacion autoespeculativa y ajuste de bucles para modular coste y velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory2.0-4B (NVFP4) | 4B | 256K | OpenMDW-1.1 | Hugging Face (BF16, NVFP4, GGUF) |
| Qwen3.5 4B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5 9B | no disponible | no disponible | no disponible | no disponible |
| Gemma4 12B | no disponible | no disponible | no disponible | no disponible |
| Gemma4 26B-A4B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.6 35B-A3B | no disponible | no disponible | no disponible | no disponible |

Los modelos de la comparativa aparecen en la model card como referencias de evaluacion, pero no se proporcionan sus especificaciones ni resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El rendimiento depende del numero de bucles elegido: con K=1 los resultados son notablemente inferiores (AIME25 74,8 frente a 94,6 con K=4), por lo que el ajuste de computo debe planificarse por caso de uso.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia OpenMDW-1.1 permite uso comercial y no comercial, pero conviene revisar sus terminos completos antes de produccion.
- No se documenta soporte de tool calling ni de vision, lo que limita su uso en pipelines de agentes con herramientas.
- La model card contiene campos TODO sin completar (fechas de corte de los datos de preentrenamiento y postentrenamiento), lo que impide conocer la antiguedad de los datos.
- El repositorio pertenece a un autor de terceros (`dargongrolaq`) y tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad frente al checkpoint oficial de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/dargongrolaq/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Version BF16 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
