# exea-labs/ExeaLM

## Resumen

ExeaLM es un modelo de lenguaje open source desarrollado por Exea Labs, un proyecto liderado por estudiantes de secundaria, con el objetivo de construir un modelo desde cero de forma reproducible. El repositorio aloja el tokenizador y una serie de experimentos a pequena escala (17M de parametros) que sirven como validacion de una arquitectura hibrida denominada TONN (Networks That Build Their Own Architecture from Data). El modelo de mayor tamano planificado es de 0,1B de parametros (105M con el vocabulario previsto, unos 94M con el tokenizador de 32k), aunque su entrenamiento completo aun no esta disponible en este repositorio.

La propuesta tecnica central es una hibridacion entre capas de atencion multi-cabeza (con gated attention y QK-norm tomadas de Qwen3.5) y capas TONN, que son circuitos aprendidos de pequeno tamano (convoluciones, sumas acumuladas, espacios de estados y memorias) cuya disposicion ajusta un mecanismo de busqueda durante el entrenamiento. Cada tercera capa es una capa TONN. Ademas, cada capa TONN incorpora circuitos de memoria: recuperacion desde una biblioteca de solo lectura y un tablon de mensajes de lectura-escritura compartido entre varias copias del modelo para que los agentes puedan comunicarse.

El estado actual es de "research preview": los checkpoints incluidos son artefactos de investigacion de 18M de parametros entrenados durante 393M de tokens en un solo Mac Studio, sin evaluacion en benchmarks estandar. Los modelos del estudio de escalado NAIRR (0,1B y 0,25B, con entrenamiento de 0,5B y 3B) se alojan en un repositorio separado. La relevancia actual reside en su enfoque de memoria integrada y multiagente, y en su compromiso de reproducibilidad total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida TONN + atencion multi-cabeza (gated attention y QK-norm de Qwen3.5), con MLP con compuerta tras cada capa |
| Parametros totales | 18,08M (checkpoints de investigacion); 0,1B planificado (105M con vocabulario previsto, ~94M con tokenizador de 32k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y japones (segun la model card) |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | `.pt` (PyTorch) en `checkpoints/17m/`; no disponible para safetensors o GGUF |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion multi-cabeza con capas TONN intercaladas (una de cada tres). Las capas TONN contienen circuitos aprendidos de pequeno tamano —convoluciones, sumas acumuladas, espacios de estados y memorias— cuya disposicion es ajustada por el mecanismo de busqueda de TONN durante el entrenamiento. Las capas de atencion incorporan gated attention y QK-norm procedentes de Qwen3.5. Cada capa va seguida de un MLP con compuerta. Los checkpoints de investigacion tienen 6 capas, anchura 320, con capas TONN en las posiciones 0 y 3, cada una con un circuito de recuperacion y un circuito de tablon de agentes.

El entrenamiento previsto es de aproximadamente 100B de tokens, aunque los resultados publicados corresponden a ejecuciones cortas de unos 50M de tokens. Los checkpoints de 17M se entrenaron durante 24.000 pasos de 32 x 512 tokens (393M de tokens) en un Mac Studio. No se menciona RLHF ni DPO. La innovacion destacable son los circuitos de memoria integrados: recuperacion desde una biblioteca de solo lectura con los propios embeddings del modelo y un tablon de mensajes compartido entre copias del modelo para comunicacion entre agentes.

## Capacidades

- Generacion de texto en ingles y japones.
- Razonamiento basico a escala de investigacion (sin evaluacion en benchmarks estandar).
- Capacidades de memoria integrada: recuperacion desde una biblioteca de solo lectura (94% de acierto en tarea sintetica de lookup en biblioteca no vista).
- Comunicacion entre agentes mediante tablon de mensajes compartido (100% de acierto en tarea sintetica de relay, 1% sin el tablon).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a la coordinacion entre copias del modelo mediante el tablon.
- Capacidades multilingues: limitadas a ingles y japones.
- Capacidades especiales: busqueda de circuitos TONN durante el entrenamiento; modo thinking, vision y audio no disponibles.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo sirve como banco de pruebas reproducible para estudiar la interaccion entre capas TONN y atencion, con codigo y pesos abiertos bajo Apache 2.0.
- Estudio de memoria integrada en modelos pequenos: los circuitos de recuperacion y tablon permiten experimentar con mecanismos de memoria sin depender de contexto externo, util para lineas de investigacion sobre agentes con memoria persistente.
- Coordinacion multiagente a pequena escala: el tablon de mensajes compartido entre copias del modelo facilita prototipos de comunicacion entre agentes en tareas sinteticas de relay de hechos.
- Reproduccion de experimentos de escalado: el repositorio permite replicar las comparaciones entre el hibrido y un transformer estilo Llama del mismo tamano en terminos de bits por byte.
- Docencia y formacion: al estar construido por estudiantes de secundaria y ser totalmente reproducible, sirve como material didactico para aprender entrenamiento de modelos desde cero.
- Evaluacion de gated attention y QK-norm: los checkpoints con y sin estas tecnicas de Qwen3.5 permiten medir su impacto en tareas de memoria y en bits por byte.
- Prototipado de recuperacion en bibliotecas no vistas: la tarea de lookup (94% de acierto) es un caso de uso experimental para sistemas de recuperacion de conocimiento con embeddings propios.

## Benchmarks y rendimiento

Resultados en bits por byte sobre texto retenido en ingles, japones y codigo (menor es mejor), comparando el hibrido ExeaLM con un transformer estilo Llama del mismo tamano:

| Tamano | Comparacion | ExeaLM hibrido | Transformer Llama mismo tamano |
|---|---|---|---|
| 13M | mismos pasos, 2 semillas | 1,531 | 1,554 |
| 27M | mismos pasos, mejores learning rates, 2 semillas | 1,492 | 1,523 |
| 48M | mismo tiempo de entrenamiento, 2 semillas | 1,445 | 1,452 |
| ~0,1B (90M) | mismo tiempo de entrenamiento, 2 semillas | 1,455 | 1,479 |
| 13M con gated attention y QK-norm | mismo tiempo, 1 semilla | 1,509 | 1,542 (1,515 con las mismas adiciones) |

Resultados de los checkpoints de 17M (bits por byte en ingles; relay y lookup sobre tareas sinteticas, azar 1,6%):

| Checkpoint | Ingles | Relay | Lookup |
|---|---|---|---|
| `exealm_together_seed0.pt` | 1,320 | 100,0% | 94,0% |
| `exealm_together_seed1.pt` | 1,328 | 100,0% | 94,3% |
| `exealm_relayfirst_seed1.pt` | 1,326 | 100,0% | 1,4% |
| `exealm_together_gated_seed0.pt` | 1,303 | 100,0% | 93,1% |
| `exealm_together_search_seed0.pt` | 1,333 | 100,0% | 94,4% |
| `exealm_recipe1_seed0.pt` | 1,294 | 1,0% | no disponible |
| `llama_samebatches_seed0.pt` | 1,339 | no disponible | no disponible |
| `llama_samebatches_seed1.pt` | 1,332 | no disponible | no disponible |
| `llama_samebatches_sametime_seed0.pt` | 1,314 | no disponible | no disponible |
| `llama_textonly_seed0.pt` | 1,288 | no disponible | no disponible |
| `llama_recipe1_seed0.pt` | 1,294 | no disponible | no disponible |

En texto real, los circuitos de memoria aun no aportan ventaja: en Wikipedia retenida, introducir el articulo correcto en el contexto gana aproximadamente 1 bit por palabra rara re-mencionada, mientras que la biblioteca y el tablon del modelo ganan entre -0,1 y +0,06. El autor corrige ademas una afirmacion previa: la ventaja del entrenamiento en enjambre sobre un control emparejado (0,014 bits por byte) no esta probada, con reruns entre 0,015 mejor y 0,035 peor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (18M de parametros) cabria en cualquier GPU consumer, pero no se publican cifras.
- GPU recomendadas: los experimentos se entrenaron en un solo Mac Studio; no se especifican GPU para inferencia.
- Cabe en GPU consumer: si, por el reducido numero de parametros, aunque no se documentan requisitos.
- Opciones de despliegue: los pesos estan en formato `.pt` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExeaLM (checkpoints 17M) | 18,08M | no disponible | 1,320 bits/byte en ingles; relay 100%, lookup 94% | Apache 2.0 | Hugging Face y GitHub |
| Transformer estilo Llama mismo tamano | 17,83M | no disponible | 1,339 bits/byte en ingles (mismas batches) | no disponible | Incluido en el mismo repo |
| ExeaLM NAIRR (0,1B y 0,25B) | 0,1B y 0,25B | no disponible | Resultados en repo separado | Apache 2.0 | Hugging Face (exea-labs/exealm-nairr) |

No se dispone de comparacion con modelos de proposito general de tamano similar (por ejemplo, Qwen, Llama o Gemma en la franja de 0,1B) en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints incluidos son artefactos de investigacion, no un lanzamiento: pequenos, entrenados brevemente (393M de tokens) y sin evaluacion en benchmarks estandar.
- El modelo de 0,1B planificado aun no esta entrenado en este repositorio; los resultados publicados corresponden a ejecuciones cortas de unos 50M de tokens, muy por debajo de los 100B previstos.
- En texto real los circuitos de memoria no aportan ventaja: la biblioteca y el tablon ganan entre -0,1 y +0,06 bits por byte en Wikipedia retenida.
- El camino del tablon es fragil: tras 8.000 pasos de practica con articulos individuales, las notas de los 256 articulos de test a la vez empeoran las re-menciones en 7,9 bits.
- La ventaja del entrenamiento en enjambre sobre el control emparejado no esta probada (reruns entre 0,015 mejor y 0,035 peor).
- Las tareas de relay y lookup son sinteticas, no representativas de uso real.
- Idiomas limitados a ingles y japones; no se documenta soporte de castellano.
- No se documentan riesgos de sesgo ni de alucinacion, pero al ser un modelo de 18M entrenado con pocos tokens, la generacion de texto coherente es muy limitada.
- Licencia Apache 2.0 permite uso comercial, pero el estado de research preview desaconseja su uso en produccion.
- No se especifican requisitos de hardware, formatos de cuantizacion ni opciones de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/exea-labs/ExeaLM
- Repositorio NAIRR: https://huggingface.co/exea-labs/exealm-nairr
- Codigo: https://github.com/exea-labs/ExeaLM
- Resultados NAIRR: https://github.com/exea-labs/ExeaLM/blob/nairr/results/expanse/README.md
- Datos de entrenamiento: https://github.com/exea-labs/ExeaLM/blob/main/DATA.md
- Resultados de experimentos: https://github.com/exea-labs/ExeaLM/blob/main/results/README.md
- Issue de fine-tunes de memoria: https://github.com/exea-labs/ExeaLM/issues/27
- Paper de arquitectura TONN: https://www.preprints.org/manuscript/202611.0994
- Formulario de contribuidores: https://docs.google.com/forms/d/e/1FAIpQLSdPHVZhuXxBDUf-cJM2zDbj1JZPsduu95Y_kTJ_g4gKAXdDVw/viewform
- Web de Exea Labs: https://exealabs.org
