# bottleneckmaxxer/NemoChonk-Nano-95B-A7B-Derisked-Q8-trunk-GSQ-RCO-IQ3_S-GGUF

## Resumen

NemoChonk Nano 95B-A7B Derisked Q8-trunk GSQ RCO IQ3_S es una cuantización GGUF en formato mixto de un modelo de lenguaje basado en Mistral 5 Nano Preview (NemoChonk Nano 95B-A7B), en la variante "Derisked" publicada por Blackfrost Research, que reduce la tasa de rechazos del modelo original. La cuantización la firma el usuario bottleneckmaxxer y combina expertos enrutados en IQ3_S provenientes de ISTA-DASLab con una "trunk" (matrices no expertas) en Q8_0 tomada de la build de Zapdev Labs.

El interés practico de esta ficha está en que reúne el modelo Derisked en un solo archivo de 41,46 GB (38,62 GiB), pensado para ejecutarse con 24 GB de VRAM y 64 GB de RAM, reduciendo en unos 12 GB el espacio respecto a la build Derisked de Zapdev Labs (53,38 GB) sin pérdida apreciable de perplejidad. El archivo se probó en llama.cpp y en el motor Strata, con un rendimiento de 92-102 tok/s con modelo borrador en una RTX 3090.

Se trata de un modelo de arquitectura Mixture-of-Experts con 95.192.439.439 parámetros totales, orientado a generación de texto conversacional y tareas de agente de código. La licencia es la Mistral 5 Ecosystem Open Weight License, no estándar y con restricciones, por lo que conviene revisarla antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), deriva de Mistral 5 Nano Preview; detalles de capas y dimensiones no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B segun la nomenclatura A7B (no se detalla el numero exacto en la informacion disponible) |
| Longitud de contexto | no disponible (en las pruebas se usaron prompts de hasta 7.606 tokens) |
| Tipos de cuantizacion | Mixta: expertos enrutados IQ3_S (con rangos IQ2_XXS a IQ3_S segun la tabla del autor), trunk en Q8_0, output head en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (un unico archivo, 41.464.442.496 bytes / 38,62 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es NemoChonk Nano 95B-A7B Preview, de Mistral, con arquitectura Mixture-of-Experts y 95.192.439.439 parámetros totales. Sobre él, Blackfrost Research publicó una edición "Derisked" que modifica 68 matrices del trunk para reducir los rechazos a peticiones del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización de bottleneckmaxxer es un ensamblaje de partes: mantiene sin cambios los 56 tensores de expertos enrutados de la build IQ3_S de ISTA-DASLab (con imatrix, GSQ y RCO), sustituye 68 matrices de trunk editadas por Blackfrost y otras 175 matrices que ISTA-DASLab almacena por debajo de 8 bits por sus versiones Q8_0 provenientes de la build `MXFP4_MOE` de Zapdev Labs, y conserva 749 tensores del resto sin tocar. El output head permanece en Q4_K. El autor verificó los 243 tensores sustituidos contra el archivo de Zapdev Labs y comprobó que el archivo original de ISTA-DASLab reconstruido a partir de este reproduce su SHA-256 publicado. El archivo incorpora también etiquetas de metadatos relacionadas con `strata` e `imatrix`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento de código y resolución de tareas de agente: el autor evaluó el archivo con un agente de código sobre dos tareas (una característica y un arreglo de bug) con 67 comprobaciones ocultas.
- Ejecución de tareas de múltiples pasos en un entorno de agente real, con prompts largos de hasta 7.606 tokens documentados en las pruebas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas en el repositorio.
- Visión o audio: no disponible.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Agente de código en local sobre una GPU de 24 GB: con 56 tok/s en llama.cpp y 102 tok/s con borrador en Strata bajo prompt largo de 7.606 tokens, el modelo encaja en una RTX 3090 o similar para tareas de edición y corrección de código, tal como lo usó el autor como asistente de programación diario.
- Automatización de carrier en un equipo de desarrollo: el archivo fue validado ejecutando un agente sobre un código base real; 58-64 de 67 comprobaciones en tres pasos, con tiempos de 35-44 minutos por ejecución en RTX 3090 y motor Strata, lo que lo hace útil para pipelines nocturnos sobre tareas cerradas y verificables.
- Despliegue en estaciones de trabajo con 64 GB de RAM y 24 GB de VRAM: al combinar expertos en IQ3_S y trunk en Q8_0, cubre un caso de moe enrutado de gran tamaño total donde el modelo en 4 bits o en un solo cuantizado de alta calidad no cabría.
- Experimentación con motores de inferencia alternativos: al usarse en llama.cpp (1.2.0-dev) y Strata 0.2.44, sirve como banco de pruebas para comparar motores con modelo borrador o descarga de expertos a CPU (`--cpu-experts 8`), con una diferencia medida de 56 a 92 tok/s.
- Análisis y documentación técnica larga: la ventana admite prompts de varios miles de tokens y las pruebas de perplejidad con documentación de llama.cpp arrojan 3,6684, adecuado para resumir o razonar sobre manuales y fuentes de código.
- Revisión de código y generación de parches en local sin enviar datos a servicios externos: el modelo Derisked está pensado para reducir rechazos, lo que resulta útil en un flujo de desarrollo interno con código propietario, siempre que se respete la licencia.
- Investigación en cuantización de MoE: el archivo documenta una estrategia reproducible de cuantización mixta por bloques de tensores y un protocolo de verificación por SHA-256, útil como referencia metodológica.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (menor es mejor), tomada de la tabla del autor:

| Build | Tamano | Perplejidad |
|---|---:|---:|
| Zapdev Labs MXFP4_MOE | 53,38 GB | 6,7334 |
| Zapdev Labs UD-Q3_K_XL | 50,21 GB | 6,9844 |
| Zapdev Labs UD-Q3_K_S | 44,22 GB | 7,0173 |
| Este archivo | 41,46 GB | 6,9420 |
| Zapdev Labs UD-IQ3_XXS | 39,99 GB | 7,2111 |

Los datos de Zapdev Labs son los de su propia model card (WikiText-2, 571 chunks, sin detalle del split ni del tamaño de chunk); la fila de este archivo corresponde a un test de 572 chunks de 512 tokens. El autor estima un margen de ±0,045 en todos los valores, lo que sitúa este archivo aproximadamente un 3 % por detrás de la build de 53 GB y a la par de la de 50 GB.

Perplejidad comparada con ISTA-DASLab IQ3_S (32 chunks de 2.048 tokens, documentación y código de llama.cpp, no comparable con la tabla anterior):

| Perplejidad | ISTA-DASLab IQ3_S | Este archivo | Diferencia emparejada por token |
|---|---:|---:|---:|
| Documentación | 3,6693 | 3,6684 | -0,0003 ± 0,0010 nat |
| Código C++ | 1,8157 | 1,8158 | +0,0001 ± 0,0009 nat |

Agente de código (dos tareas, 67 comprobaciones ocultas; el código inicial ya supera 23):

| Build | Tamano | Puntuación sobre 67 | Minutos |
|---|---:|---|---|
| Este build (Strata) | 41,5 GB | 58, 64, 59 | 37, 35, 44 |
| ISTA-DASLab IQ3_S (Strata) | 40,0 GB | 53 | 42 |
| Derisked MXFP4_MOE (llama.cpp) | 53,4 GB | 62 | 95 |
| Modelo sin modificar, MXFP4 (llama.cpp) | 53,4 GB | 62, 54 | 95, 94 |

Cada número es una única ejecución; el autor remarca variaciones de hasta 8 puntos entre repeticiones y no interpreta la tabla como una clasificación.

Velocidad (RTX 3090, PCIe 4.0 x4, i5-14500HX, 64 GB DDR5-5600, Windows, una petición a la vez):

| Motor | Cuatro prompts cortos | Los mismos más uno de código de 7.606 tokens | Tiempo de carga | VRAM máxima |
|---|---:|---:|---:|---:|
| Strata 0.2.44 con borrador, `--cpu-experts 8` | 92 tok/s | 102 tok/s | 40 s | 22.478 MiB |
| llama.cpp sin borrador | 56 tok/s | 54 tok/s | 29 s | 23.262 MiB |

El propio autor advierte de que la mejora de velocidad proviene en buena parte de Strata y de su modelo borrador, no del archivo más pequeño.

## Requisitos de hardware

- VRAM: pensado para 24 GB. Mediciones del autor: 22.478 MiB en Strata con `--cpu-experts 8` y 23.262 MiB en llama.cpp.
- RAM: 64 GB, con expertos descargados parcialmente a CPU (`--cpu-experts 8`) en la configuración de Strata.
- GPU: validado en RTX 3090. Para el tamaño del archivo, cualquier GPU de 24 GB o más (RTX 3090, 4090, A6000, L40S) es candidata; A100 y H100 también, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; no está documentado en tarjetas de 12 GB.
- Motores de despliegue: llama.cpp (probado con 1.2.0-dev, master de 23 de diciembre) y Strata 0.2.44. No hay datos de vLLM, TGI ni Ollama.
- Rendimiento: 56 tok/s en llama.cpp y 92-102 tok/s en Strata con borrador en RTX 3090; carga de 29-40 s.
- Almacenamiento: un archivo de 41.464.442.496 bytes; el repositorio completo ocupa 41,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Perplejidad WikiText-2 | Licencia |
|---|---:|---:|---|---:|---|
| Este archivo (Derisked, IQ3_S + Q8 trunk) | 95,19B totales, A7B activos | 41,46 GB | no disponible | 6,9420 | mistral-5-ecosystem-open-weight-license |
| Zapdev Labs Derisked MXFP4_MOE | 95,19B totales | 53,38 GB | no disponible | 6,7334 | no disponible (deriva de Mistral 5 Nano Preview) |
| Zapdev Labs Derisked UD-Q3_K_S | 95,19B totales | 44,22 GB | no disponible | 7,0173 | no disponible |
| ISTA-DASLab NemoChonk Nano 95B-A7B Preview GSQ RCO GGUF | 95,19B totales | 40,0 GB | no disponible | no publicada (99,9 % de la media del original en cinco benchmarks propios, según el autor) | no disponible |

Criterio de elección indicado por el autor: ISTA-DASLab si se busca el modelo sin modificar (más pequeño, más rápido y mismo rendimiento predictivo); Zapdev Labs de 53 GB si se quiere el Derisked con la máxima calidad en llama.cpp; este archivo si se necesita Derisked en Strata o con 12 GB menos de disco.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre el efecto de la edición "Derisked" en la tasa de alucinación.
- La licencia Mistral 5 Ecosystem Open Weight License es no estándar y requiere revisar `LICENSE.md`; no se documentan aquí las condiciones de uso comercial.
- El idioma soportado no está declarado en el repositorio, por lo que no hay garantía de rendimiento en castellano.
- La longitud de contexto real no está especificada por el autor; las pruebas llegan a 7.606 tokens.
- El autor recomienda no usar este archivo si lo único que se busca es una cuantización Derisked de mayor calidad, ya que la trunk en Q8_0 no mejora de forma medible la perplejidad frente a IQ3_S y el resultado es más grande.
- Las pruebas de agente son de una sola ejecución, con variación de hasta 8 puntos; no deben leerse como una comparación estadísticamente sólida.
- La perplejidad de este archivo se midió en 572 chunks de 512 tokens frente a los 571 chunks de Zapdev Labs sin split ni tamaño de chunk declarados, así que la comparación entre filas de esa tabla tiene un margen aproximado de ±0,045.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 28 de diciembre de 2026, por lo que no hay todavía validación externa de la comunidad.
- Requiere motores muy recientes (llama.cpp 1.2.0-dev de finales de diciembre) para aprovechar `--cpu-experts` y el formato mixto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bottleneckmaxxer/NemoChonk-Nano-95B-A7B-Derisked-Q8-trunk-GSQ-RCO-IQ3_S-GGUF
- Modelo base (Derisked, Blackfrost Research): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- ISTA-DASLab IQ3_S GSQ RCO GGUF: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Zapdev Labs Derisked GGUF: https://huggingface.co/Zapdev-Labs/NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Informe de campo sobre MoE local en RTX 3090: https://github.com/90karatinsa/local-moe-field-report/blob/main/notes/008-mistral5-nano-3090.md
- Papers citados en las etiquetas: arXiv 2604.18556 y arXiv 2605.00649 (no se dispone de sus títulos en la información proporcionada)
