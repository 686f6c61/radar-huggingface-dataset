# kaitchup/Inkling-2-Mini-chimachima-kaiPTQ

## Resumen

Inkling-2-Mini-chimachima-kaiPTQ es una coleccion de cuantizaciones de baja precision del modelo Thinking Machines Inkling 2 Mini, publicada por el usuario kaitchup (autor de la herramienta kaiLLM y de la tecnica kaiPTQ). El modelo base es un transformer de 5.649.652.224 parametros (aproximadamente 5,65 mil millones) con arquitectura de mezcla de expertos (MoE) y pesos en safetensors, segun los metadatos del repositorio. Esta ficha se centra en los checkpoints cuantizados en formato GGUF que el autor distribuye para su motor kaiLLM.

La relevancia de esta publicacion radica en que comprime un modelo de ~5,65 B de parametros en archivos de entre 5,00 GB y 12,00 GB mediante una combinacion de codigos trellis de kaiPTQ para la mayoria de los pesos de expertos y tecnicas de cuantizacion GGUF convencionales para el resto. El autor reporta que, en cada clase de tamano, estos checkpoints mantienen una divergencia menor respecto a BF16 (KL@10 mas bajo) que sus alternativas dondon compatibles con llama.cpp.

El modelo base incorpora vision (encoder mmproj) y un drafter DSpark derivado de los pesos MTP para decodificacion especulativa, ambos distribuidos como archivos GGUF separados. La licencia es Apache 2.0. La fecha de creacion del repositorio es el 23 de noviembre de 2026 y la ultima actualizacion el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun modelo base Inkling 2 Mini |
| Parametros totales | 5.649.652.224 (5,65 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0_XS, Q1_0_S, Q2_K_XXS, Q2_K_XS, Q2_K_S, Q3_K_S, Q3_K_M (kaiPTQ trellis + GGUF) |
| Idiomas soportados | no disponible (la evaluacion incluye texto web ingles y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoints); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos de aproximadamente 5,65 B de parametros totales. La model card menciona "looping" y una cache KV de mayor tamano como caracteristicas del modelo base, asi como pesos MTP (multi-token prediction) que el autor reutiliza para construir un drafter DSpark de decodificacion especulativa. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es el metodo kaiPTQ: la mayoria de los pesos de expertos se recodifican con codigos trellis, mientras que el resto de capas proviene de archivos GGUF existentes (propios y los UD GGUFs de Unsloth). El autor publica mapas de calor de "precision por capa" para cada checkpoint, lo que permite inspeccionar que capas conservan mayor precision. La evaluacion held-out mide acuerdo con BF16 mediante KL@10 y EAR@10 sobre dominios de razonamiento, codigo, matematicas, conversacion, libros y texto web ingles y multilingue.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con evaluacion especifica en GPQA Diamond.
- Capacidades de codigo y matematicas, incluidas en el conjunto de evaluacion del autor.
- Vision: el repositorio incluye un encoder visual separado (mmproj-BF16.gguf, 0,64 GB), aunque el autor indica que aun no es compatible con kaiLLM.
- Decodificacion especulativa mediante el drafter DSpark (dspark-Inkling-2-Mini-Q8_0.gguf, 0,40 GB), tambien pendiente de soporte en kaiLLM.
- Soporte multilingue parcial: la evaluacion incluye texto web multilingue, aunque no se detallan los idiomas cubiertos.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: el checkpoint Q1_0_XS de 5,00 GB permite ejecutar un modelo de ~5,65 B de parametros en GPUs de consumo de 8 GB, manteniendo un 81,6 % en GPQA Diamond, 4,8 puntos por debajo de BF16.
- Evaluacion de tecnicas de cuantizacion: los mapas de precision por capa y las metricas KL@10/EAR@10 publicadas permiten a investigadores comparar el impacto de distintos esquemas de cuantizacion sobre el mismo modelo base.
- Razonamiento cientifico y tecnico asistido: con 83,1-86,6 % en GPQA Diamond en los checkpoints de 5,93-8,00 GB, es adecuado para tareas de pregunta-respuesta de nivel experto en dominios como fisica, quimica y biologia.
- Generacion de codigo y asistencia en programacion: el autor evalua el modelo en dominios de codigo y matematicas, por lo que sirve para autocompletado, explicacion y refactorizacion en entornos de desarrollo con recursos modestos.
- Procesamiento de documentos con imagenes (futuro): una vez que kaiLLM soporte el encoder mmproj, el modelo podra abordar tareas de comprension de documentos escaneados y capturas de pantalla.
- Servicio conversacional de bajo coste: los checkpoints Q2 y Q3 de 6,50-12,00 GB permiten desplegar un asistente multi-turno en una sola GPU de consumo, con un acuerdo con BF16 (EAR@10) del 92,3-96 % segun el tamano.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DSpark de 0,40 GB esta pensado para reducir la latencia en generacion autoregresiva cuando se integre en kaiLLM.
- Investigacion sobre mezclas de expertos de baja precision: los checkpoints permiten estudiar como se degrada un MoE al cuantizar selectivamente sus pesos de expertos con codigos trellis.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion held-out frente a BF16):

| Checkpoint | GB | KL@10 (menor es mejor) | EAR@10 (%) | GPQA Diamond (%) |
|---|---:|---:|---:|---:|
| chimachima Q1_0_XS | 5,00 | 0,1065 | 89,79 | 81,6 |
| chimachima Q1_0_S | 5,93 | 0,0986 | 90,21 | 83,1 |
| chimachima Q2_K_XXS | 6,50 | 0,0614 | 92,34 | 84,3 |
| chimachima Q2_K_XS | 8,00 | 0,0456 | 93,62 | 86,4 |
| chimachima Q2_K_S | 8,00 | 0,0451 | 93,61 | 86,6 |
| chimachima Q3_K_S | 10,00 | 0,0298 | 95,19 | 85,9 |
| chimachima Q3_K_M | 12,00 | 0,0223 | 96 (truncado en la fuente) | no disponible |

El autor indica que, en cada clase de tamano, el checkpoint chimachima tiene un KL@10 inferior al archivo dondon equivalente: un 40,0 % menor para Q2_K_XS, un 35,2 % para Q3_K_S y un 30,1 % para Q3_K_M. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas la cache KV y el overhead del runtime. Q1_0_XS (5,00 GB) apunta a GPUs de 8 GB; Q2_K_XXS (6,50 GB) a 10-12 GB; Q2_K_XS y Q2_K_S (8,00 GB) a 12 GB; Q3_K_S (10,00 GB) a 12-16 GB; Q3_K_M (12,00 GB) a 16 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 y, para produccion, A100 o H100.
- Cabe en GPU de consumo: si, desde 8 GB con Q1_0_XS hasta 16 GB con Q3_K_M.
- Opciones de despliegue: el autor indica que estos checkpoints requieren el motor kaiLLM (rama principal desde el 3 de diciembre de 2026 o posterior). Para llama.cpp existen los checkpoints alternativos dondon del mismo autor, con menor precision.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-chimachima Q2_K_XS (este) | 5,65 B | no disponible | 86,4 % | Apache 2.0 | GGUF (kaiLLM) |
| Inkling-2-Mini-dondon (mismo autor) | 5,65 B | no disponible | no disponible | Apache 2.0 | GGUF (llama.cpp) |
| Inkling-2-Mini BF16 (base) | 5,65 B | no disponible | ~86,4 % + 4,8-3,3 pts segun checkpoint | Apache 2.0 | safetensors |
| Qwen3.6-35B-A3B y Gemma-4-26B-A4B | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor compara Inkling 2 Mini con Qwen3.6-35B-A3B y Gemma-4-26B-A4B en su articulo de Substack, pero la informacion proporcionada no incluye los resultados numericos de esa comparacion.

## Limitaciones y advertencias

- Perdida de precision respecto a BF16: incluso el mejor checkpoint publicado (Q3_K_M) tiene un KL@10 de 0,0223 y el Q1_0_XS cae 4,8 puntos en GPQA Diamond; no deben usarse como sustituto exacto del modelo en BF16.
- Compatibilidad restringida: los checkpoints requieren kaiLLM (rama principal desde el 3 de diciembre de 2026). No funcionan en llama.cpp; para ese runtime hay que usar los checkpoints dondon, menos precisos.
- Vision y decodificacion especulativa aun no soportadas: los archivos mmproj-BF16.gguf y dspark-Inkling-2-Mini-Q8_0.gguf estan incluidos pero el autor confirma que no son compatibles con kaiLLM todavia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos y puede amplificarse con cuantizaciones de 1-2 bits.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: la lista de idiomas soportados no esta disponible; la evaluacion solo confirma texto web ingles y multilingue sin detallar cobertura.
- Datos de benchmark incompletos: la tabla del autor aparece truncada en EAR@10 para Q3_K_M y no incluye MMLU, HumanEval ni GSM8K.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling 2 Mini por si anade restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Inkling-2-Mini-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoints dondon para llama.cpp: https://huggingface.co/kaitchup/Inkling-2-Mini-dondon-GGUF
- GGUFs de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Articulo del autor: https://kaitchup.substack.com/p/inkling-2-mini-vs-qwen36-35b-a3b-vs-gemma-4-26b-a4b
- Newsletter: https://kaitchup.substack.com/subscribe
- Paper kaiPTQ (referencia arXiv): https://arxiv.org/abs/2505.22988
- Paper de cuantizacion (referencia arXiv): https://arxiv.org/abs/2406.11235
