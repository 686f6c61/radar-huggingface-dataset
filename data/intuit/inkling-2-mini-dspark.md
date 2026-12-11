# intuit/Inkling-2-Mini-dspark

## Resumen

Inkling-2-Mini-dspark es un modelo borrador (draft model) para decodificacion especulativa del modelo objetivo thinkingmachines/Inkling-2-Mini, publicado por Intuit. No es un modelo generativo autonomo: su unica funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida (greedy o muestreo segun configuracion). Se distribuye como un unico fichero `mtp.safetensors` de aproximadamente 606 MB en bf16 junto a un `config.json` que replica la configuracion del objetivo con el bloque `mtp_config` del borrador.

El modelo implementa la tecnica DSpark, un esquema de decodificacion especulativa por bloques de tamano 8 (un token ancla mas 7 tokens propuestos) sobre una arquitectura de 3 capas con hidden 2304, 24 cabezas de atencion y 8 cabezas KV, con ventana deslizante de 1024 tokens. El borrador se engancha a las visitas de capa 5, 23, 41 y 48 del objetivo, que es un MoE con bucle (24 capas ejecutadas como 48 visitas) en NVFP4 y MXFP8.

Su relevancia es practica: en la configuracion publicada por el autor (1x H200, tensor-parallel 1, 7 tokens especulativos, decodificacion greedy, 2048 tokens de salida) alcanza una aceleracion media de 2,98x sobre la linea base sin especulacion, con una longitud de aceptacion media de 4,36 tokens por paso del objetivo. Para equipos que sirven Inkling-2-Mini en produccion, este borrador es un componente de optimizacion de latencia/throughput, no un modelo a evaluar por sus capacidades cognitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DSpark para decodificacion especulativa; 3 capas transformer con atencion de ventana deslizante (1024), hidden 2304, 24 cabezas / 8 KV heads; se engancha a las visitas de capa 5, 23, 41 y 48 del objetivo |
| Parametros totales | no disponible (pesos ~606 MB en bf16) |
| Parametros activos | no aplica (el modelo objetivo Inkling-2-Mini es MoE con bucle; el borrador no es MoE) |
| Longitud de contexto | ventana deslizante de 1024 tokens en el borrador; el objetivo se sirve con `max-model-len` 16384 en el ejemplo del autor |
| Tipos de cuantizacion | pesos en bf16; el objetivo Inkling-2-Mini usa NVFP4 + MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`) + `config.json` |
| Tamano del bloque especulativo | 8 (ancla + 7 tokens borrador) |
| Vocabulario | 201.024 entradas (200.058 tokens reales) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El borrador es una red de 3 capas transformer con atencion de ventana deslizante de 1024 tokens, 2304 dimensiones ocultas y 24 cabezas de atencion con 8 cabezas KV (GQA). No opera de forma independiente: en cada paso de decodificacion consulta estados ocultos extraidos de cuatro visitas de capa del objetivo (5, 23, 41 y 48) y emite un bloque de 7 tokens candidatos que el modelo objetivo verifica en un unico forward pass, aceptando el prefijo valido y anadiendo un token bonus. El vocabulario de 201.024 entradas (200.058 tokens reales) esta alineado con el del objetivo para permitir la verificacion directa.

El entrenamiento se realizo desde cero durante 3 epocas con la libreria `speculators` 0.8.0, que efectua extraccion de estados ocultos en linea desde el modelo objetivo en ejecucion. El dataset combina mlabonne/open-perfectblend con mezclas de instrucciones financieras y datos financieros de Nemotron; todas las respuestas fueron regeneradas por Inkling-2-Mini con el modo thinking activado, de modo que el borrador aprende la distribucion de salida real del objetivo. No se documenta uso de RLHF ni DPO en el borrador.

## Capacidades

- Decodificacion especulativa por bloques de 8 tokens (1 ancla + 7 propuestas) sobre Inkling-2-Mini.
- Verificacion compatible con decodificacion greedy y con muestreo, manteniendo la distribucion del modelo objetivo.
- Aceleracion medida de 2,30x a 3,20x segun dominio, con media de 2,98x.
- Longitud de aceptacion media de 4,36 tokens por forward pass del objetivo (incluye token bonus).
- Integracion nativa con vLLM mediante `speculative_config` con `method: dspark`.
- No soporta tool calling, agentes, vision, audio ni generacion autonoma: esas capacidades pertenecen al modelo objetivo.
- El soporte multilingue efectivo depende del vocabulario y del objetivo Inkling-2-Mini; no se documenta por separado.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Inkling-2-Mini con este borrador en vLLM reduce el tiempo por token en torno a 2,3x en cargas conversacionales (MT-Bench), lo que se traduce en respuestas mas rapidas en atencion al cliente multi-turno con contexto de hasta 16k tokens.
- Generacion de codigo en produccion: con 3,05x de aceleracion en HumanEval y 3,11x en MBPP, el borrador es adecuado para pipelines de autocompletado y generacion de tests donde el coste por token es critico.
- Razonamiento matematico y STEM: las aceleraciones de 2,95x en GSM8K y 3,07x en MATH-500 con aceptacion de 4,68 tokens permiten servir cadenas de razonamiento largas con thinking activado sin penalizar el throughput.
- Analisis financiero y QA sobre documentos: los mejores resultados del conjunto (3,10x en TAT-QA y FinanceReasoning, 3,20x en FinQA) encajan con extraccion de datos de informes, conciliacion contable y respuesta sobre tablas financieras, un dominio afin a Intuit.
- Evaluacion por lotes y benchmarking: al mantener la salida identica a la del objetivo bajo greedy, sirve para acelerar suites de evaluacion internas sobre Inkling-2-Mini sin cambiar los resultados.
- Despliegue en una sola GPU: con tensor-parallel 1 y un borrador de 606 MB, cabe en nodos H100/H200 individuales y simplifica el escalado horizontal frente a configuraciones multi-GPU.
- Reduccion de coste de inferencia: el incremento de throughput de casi 3x se traduce en menor coste por token servido en entornos con GPU de alta gama.

## Benchmarks y rendimiento

Configuracion: 1x H200, tensor-parallel 1, 7 tokens especulativos, decodificacion greedy, 2048 tokens de salida, concurrencia 1, plantilla de chat con thinking activado.

| Benchmark | Baseline tok/s | DSpark tok/s | Speedup | Longitud de aceptacion |
|---|---|---|---|---|
| MT-Bench | 157,6 | 361,8 | 2,30x | 3,55 |
| GSM8K | 160,0 | 471,4 | 2,95x | 4,24 |
| HumanEval | 162,4 | 495,3 | 3,05x | 4,42 |
| MATH-500 | 162,2 | 498,8 | 3,07x | 4,68 |
| MBPP | 152,4 | 474,3 | 3,11x | 4,21 |
| TAT-QA | 148,6 | 460,2 | 3,10x | 4,68 |
| FinanceReasoning | 150,7 | 467,8 | 3,10x | 4,57 |
| FinQA | 151,3 | 484,0 | 3,20x | 4,48 |
| **Media** | | | **2,98x** | **4,36** |

Como referencia, el borrador DSpark incluido con Inkling-2-Mini alcanza una aceleracion media de 2,67x con longitud de aceptacion 3,81 en la misma configuracion. No se publican resultados de calidad (MMLU, HumanEval en exactitud, etc.) porque el borrador no altera la salida del objetivo.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,6 GB en bf16, adicional a la memoria del modelo objetivo.
- GPU validadas por el autor: NVIDIA H200 (y H100 con el wheel nightly de vLLM y el workaround de kernel tile-8, PR #69104); la imagen de proveedor incluida solo trae kernels para Blackwell, lo que exige el parche en Hopper.
- Tensor-parallel 1 segun la configuracion publicada; no se documentan requisitos para TP mayor.
- No se documenta funcionamiento en GPU de consumo (RTX 4090, etc.); el objetivo en NVFP4/MXFP8 y el soporte de vLLM apuntan a despliegues en centros de datos.
- Motor de inferencia: vLLM con soporte de Inkling-2 (probado con `vllm-0.34.0rc1.dev1129+gc32251b5d`); no se mencionan llama.cpp, Ollama ni TGI.
- Throughput observado: 361,8 a 498,8 tok/s segun tarea con concurrencia 1 en H200.
- Latencia: no disponible de forma desagregada; puede inferirse de las tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleracion media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| intuit/Inkling-2-Mini-dspark | Draft DSpark para Inkling-2-Mini | ~606 MB bf16, 3 capas | Ventana 1024 en el borrador | 2,98x (aceptacion 4,36) | apache-2.0 | Hugging Face, via vLLM |
| DSpark incluido con Inkling-2-Mini | Draft DSpark para Inkling-2-Mini | no disponible | no disponible | 2,67x (aceptacion 3,81) | la del modelo base | Incluido en el repo del objetivo |
| Borradores EAGLE/Medusa genericos | Draft para decodificacion especulativa | variable | variable | no disponible | variable | Ecosistema vLLM |

La comparacion con alternativas de otros objetivos no es significativa, ya que un borrador solo es valido para el modelo objetivo con el que fue entrenado. Frente al borrador incluido por defecto en Inkling-2-Mini, este checkpoint mejora la aceleracion media en 0,31x y la longitud de aceptacion en 0,55 tokens.

## Limitaciones y advertencias

- Solo funciona con thinkingmachines/Inkling-2-Mini; no es reutilizable con otros modelos.
- Requiere una build de vLLM con soporte de Inkling-2 y, en Hopper, el wheel nightly mas el workaround de kernel tile-8; la imagen de proveedor no es suficiente.
- Los benchmarks se midieron con concurrencia 1; el comportamiento con lotes concurrentes no se documenta y la aceleracion puede degradarse.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad propias; hereda las caracteristicas del objetivo.
- Idiomas soportados no documentados; la cobertura linguistica depende del vocabulario y del entrenamiento de Inkling-2-Mini.
- El borrador no debe evaluarse como modelo generativo: no soporta tool calling, agentes ni vision por si mismo.
- Licencia apache-2.0 permite uso comercial, pero el uso del modelo objetivo se rige por su propia licencia, que debe revisarse por separado.
- El entrenamiento incluye datos financieros de Nemotron y mezclas de instrucciones financieras; conviene auditar el dominio antes de desplegar en produccion regulada.
- La ventana deslizante de 1024 tokens en el borrador limita la longitud de aceptacion en contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Libreria de entrenamiento `speculators` (version 0.8.0): no disponible
- PR de vLLM con el workaround de kernel tile-8 (#69104): no disponible
- Web de Intuit: https://www.intuit.com/
