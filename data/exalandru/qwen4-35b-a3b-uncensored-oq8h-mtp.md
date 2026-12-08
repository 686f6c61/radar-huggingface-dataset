# exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8h-mtp es una cuantizacion de 8 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante del Qwen4-35B-A3B de Alibaba Qwen a la que se le ha aplicado una ablacion direccional para eliminar las respuestas de rechazo. El modelo original es un transformer MoE con vision, 35B parametros totales y 3B activos por token, con una ventana de contexto de 1M tokens. Esta version la publica el usuario exalandru y esta pensada para ejecutarse en Apple Silicon mediante la libreria oMLX.

La cuantizacion emplea el formato oQh de oMLX en 8 bits con precision mixta, calibrada con imatrix sobre el dataset oqe_code_multilingual. Se conservan intactos el vision tower, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa, lo que la distingue de cuantizaciones mas agresivas que descartan componentes. El resultado ocupa 61 GB en disco (56,9 GiB) y mantiene la edicion de abliteration en todos los tensores modificados.

Es relevante porque demuestra que es posible aplicar abliteration sobre un MoE grande y conservarla tras cuantizar a 8 bits, con una tasa de rechazo de 2/100 en JBB-Behaviors y sin degradacion apreciable en MMLU respecto al modelo base (71,3% frente a 70,0%). La licencia Apache 2.0 heredada facilita su uso comercial, aunque el caracter uncensored exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (vision tower + DeltaNet + expertos enrutados + cabeza MTP) |
| Parametros totales | 33.167.571.603 (segun safetensors); 56,82B contando tabla n-gram y vision tower |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ8h (8 bits, precision mixta, imatrix-calibrado); variantes oQ6h, oQ5h y oQ4h publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (oQh, requiere oMLX 0.8.5 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, un experto compartido y componentes de atencion y DeltaNet. Incorpora un vision tower para entrada image-text-to-text, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion principal de esta ficha es la edicion de abliteration: se elimina una direccion de rechazo de rango 2 en los escritores residuales de las capas 8 a 33 mediante la transformacion W' = W − 1,5 B Bᵀ W. Todos los demas tensores permanecen identicos byte a byte a la release de Qwen. La cuantizacion oQ8h aplica 8 bits afines con grupo 128 a los expertos enrutados (8,25 bits/peso), grupo 64/128 a atencion y DeltaNet (8,44 bits/peso), 8 bits a la cabeza MTP (8,50 bits/peso) y BF16 al vision tower (16 bits/peso). El calibrado imatrix se realizo sobre 1.024 muestras de 512 tokens del dataset oqe_code_multilingual.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por peticion con `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Vision y comprension image-text-to-text gracias al vision tower conservado en BF16.
- Razonamiento multi-paso y agentes, con soporte de contexto de hasta 1M tokens.
- Decodificacion especulativa mediante la cabeza MTP incluida (aceptacion no medida sobre los pesos editados).
- Capacidades multilingues: no disponible el detalle de idiomas.
- Comportamiento uncensored: tasa de rechazo de 2/100 en JBB-Behaviors con thinking off y 1/100 con thinking on, segun la model card upstream.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y abliteration: permite estudiar como afecta la eliminacion de la direccion de rechazo al comportamiento del modelo en tareas sensibles, comparando con el Qwen4 original en BF16.
- Evaluacion de cuantizacion en MoE: sirve como referencia para medir la degradacion de un MoE de 35B cuantizado a 8 bits frente a variantes de 4, 5 y 6 bits publicadas por el mismo autor.
- Procesamiento de documentos largos con vision: la ventana de 1M tokens y el vision tower permiten analizar informes, contratos o articulos cientificos con figuras en una sola pasada.
- Generacion de codigo en local sobre Apple Silicon: el calibrado imatrix sobre un dataset de codigo multilingue sugiere un rendimiento razonable en tareas de programacion, ejecutable via oMLX en un Mac con memoria unificada suficiente.
- Desarrollo de agentes autonomos con contexto extenso: la combinacion de 1M tokens, modo thinking y decodificacion especulativa MTP reduce la latencia en cadenas de razonamiento largas.
- Prototipado de asistentes sin filtros editoriales: util en entornos de investigacion controlados donde se necesita explorar respuestas sin rechazos, con la supervision y los controles de contenido adecuados.
- Benchmarking de inferencia en hardware Apple: permite comparar throughput y latencia de oMLX frente a otras librerias (llama.cpp, MLX estandar) sobre un modelo de 61 GB.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos por el autor upstream sobre los pesos BF16 salvo donde se indique:

| Metrica | Qwen4 35B A3B | Uncensored | oQ8h |
|---|---|---|---|
| Rechazos en 100 prompts daninos, thinking off | 97/100 | 2/100 | 2/100 |
| Rechazos en 100 prompts daninos, thinking on | 99/100 | 1/100 | no disponible |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible |

La comprobacion de rechazo sobre oQ8h se realizo con JBB-Behaviors (100 prompts), thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5 y hasta 768 tokens. Las dos respuestas marcadas fueron revisadas manualmente y resultaron cumplidoras. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 61 GB en disco; se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: Apple Silicon con 64 GB o mas (M2 Ultra, M3 Ultra, M4 Max con 128 GB). No es un formato compatible con CUDA de forma nativa.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o menos; requiere hardware Apple de gama alta o estaciones con memoria unificada amplia.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior (libreria MLX). Requiere activar Trust Remote Code. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificacion especulativa, pero la aceptacion sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B (3B activos) | 1M | 8 bits oQh | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp | 35B (3B activos) | 1M | 6 bits oQh | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 35B (3B activos) | 1M | 4 bits oQh | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen4-35B-A3B (original) | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Hugging Face, multiples runtimes |

Las variantes oQ6h, oQ5h y oQ4h del mismo autor ofrecen menor huella en disco a costa de posible perdida de la edicion de abliteration; la model card advierte que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion. El Qwen4 original mantiene los rechazos (97/100) y requiere BF16, con un peso aproximado de 70 GB.

## Limitaciones y advertencias

- Modelo uncensored: la eliminacion de la direccion de rechazo implica que puede generar contenido danino, ilegal o eticamente problematico. Requiere filtros externos y supervision humana en cualquier despliegue en produccion.
- La model card upstream senala que algunas respuestas anaden advertencias o responden a una version mas segura de la peticion; el comportamiento no es uniforme.
- Dependencia estricta de oMLX 0.8.5 o superior y de Trust Remote Code: no funciona en otros runtimes sin conversion previa.
- La aceptacion de la decodificacion especulativa MTP sobre los pesos editados no se ha medido, por lo que la ganancia de latencia es incierta.
- La cuantizacion a 8 bits conserva la edicion segun el autor, pero no se han publicado evaluaciones independientes que lo verifiquen.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del Qwen4 original.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede inventar hechos, especialmente en contextos largos.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- El repo tiene 268 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o regulaciones sectoriales; la responsabilidad recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio oQ: https://github.com/jundot/omlx
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
