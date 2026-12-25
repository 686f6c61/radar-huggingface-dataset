# hagora-30/jabarti-42m

## Resumen

Jabarti-42M es un modelo de lenguaje bilingüe arabe-ingles de 42,1 millones de parametros entrenado desde cero por Hagar Galal (usuario hagora-30 de Hugging Face). Se distribuye en cuatro checkpoints: una base preentrenada (`base.pt`) y tres variantes ajustadas con LoRA para responder preguntas sobre Egipto: una conversacional generica (`chat.pt`), una de libro cerrado (`closedbook.pt`) y una aumentada con recuperacion (`rag.pt`). El problema que aborda es la experimentacion con modelos pequenos de codigo abierto capaces de operar en contextos de recursos limitados y con tecnicas de RAG sobre un dominio acotado.

Arquitectura transformer decoder al estilo GPT con 8 capas, 8 cabezas de atencion, anchura 512 y una ventana de contexto de 1.024 tokens. Emplea un tokenizador BPE de 32.000 tokens con tokens especiales para roles y cambio de idioma (`[AR]`, `[EN]`, `[SYS]`, `[USER]`, `[ASST]`). Es relevante ahora porque demuestra que un modelo de 42M puede alcanzar perplejidades utiles en tareas de preguntas y respuestas en dominio cuando se combina con recuperacion, y sirve como banco de pruebas reproducible para investigacion en modelos pequenos bilingües.

El modelo es de investigacion: produce texto fluido pero puede equivocarse factualmente. No es cargable con la libreria `transformers`; requiere la implementacion propia `jabarti_llm` disponible en el repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT, 8 capas, 8 cabezas, anchura 512 |
| Parametros totales | 42,1M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en bf16/fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Arabe y ingles |
| Licencia | Other (pendiente de confirmar segun los terminos del dataset `bakrianoo/jabarti-llm-dataset`; el codigo es MIT) |
| Formato de pesos | Checkpoints PyTorch (`.pt` con claves `model`, `model_config`, `step`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 8 bloques con atencion multi-cabeza de 8 cabezas y dimension de modelo 512, con tokenizador BPE bilingüe de 32.000 tokens. El preentrenamiento utilizo 729,6 millones de tokens (7,05 millones de documentos) procedentes de `bakrianoo/jabarti-llm-dataset`, durante 4 epocas con batch efectivo de 224 secuencias de 1.024 tokens, tasa de aprendizaje 6e-4 con decaimiento coseno y 500 pasos de warm-up, en bf16 sobre una unica A100 de 40 GB.

El ajuste de instrucciones se realizo con LoRA (rango 256, alpha 512) sobre las cuatro proyecciones de atencion de cada bloque, con tasa de aprendizaje 2e-4 y perdida calculada unicamente sobre los tokens de respuesta. `chat.pt` se entreno 15 epocas sobre 57.488 pares pregunta-respuesta; `closedbook.pt` y `rag.pt` se entrenaron 8 epocas con configuracion identica (52.648 pares, con 1.500 articulos reservados). En `rag.pt`, el prompt incluye los tres pasajes recuperados con mayor puntuacion. Los pesos LoRA se fusionan en el checkpoint final, de modo que cada archivo es un checkpoint GPT plano.

## Capacidades

- Generacion de texto en arabe e ingles con un unico modelo y tokenizador compartido.
- Respuesta a preguntas factuales, temporales, analiticas y de sintesis sobre Egipto en las variantes ajustadas.
- Generacion aumentada con recuperacion (RAG) en `rag.pt`, con prompts construidos a partir de tres pasajes de hasta 180 tokens y una cabecera alineada con el idioma.
- Modo conversacional con roles `[SYS]`, `[USER]` y `[ASST]` en `chat.pt`.
- Decodificacion greedy funcional; se documenta que la prohibicion de secuencias repetidas de 3 tokens elimina los bucles observados en el 7,0% de 200 respuestas de prueba.
- No incluye tool calling, function calling, agentes, capacidades de vision ni audio.

## Casos de uso

- Experimentacion academica con modelos bilingües pequenos: sirve como referencia reproducible para estudiar el efecto del tamano y del ajuste LoRA en tareas de preguntas y respuestas en arabe e ingles.
- Evaluacion de pipelines RAG en dominio acotado: `rag.pt` permite comparar directamente la respuesta con y sin recuperacion sobre 1.500 articulos reservados, con metricas de bits por byte publicadas.
- Prototipado de asistentes sobre patrimonio o historia de Egipto en entornos con RAM y GPU muy limitados, donde un modelo de 42M puede ejecutarse en CPU o en GPU de gama baja.
- Docencia en procesamiento de lenguaje natural: el repositorio incluye scripts de entrenamiento, evaluacion y una aplicacion web, adecuados para practicas de entrenamiento desde cero y ajuste con LoRA.
- Pruebas de tokenizacion BPE bilingüe con tokens especiales de rol e idioma en entornos de investigacion.
- Despliegue como componente de un sistema de recuperacion documental donde el modelo genera respuestas ancladas a los pasajes mostrados al usuario, con verificacion manual de las fuentes.

## Benchmarks y rendimiento

Los datos publicados corresponden a perdida, perplejidad y bits por byte sobre conjuntos reservados, no a benchmarks estandar como MMLU, HumanEval o GSM8K.

Preentrenamiento: perdida en conjunto reservado 3,5497 (perplejidad 34,8) sobre 11,7 millones de tokens no vistos.

Ajuste de instrucciones (6.379 pares reservados, solo tokens de respuesta):

| Modelo | Loss | Perplejidad | Bits/byte |
|---|---:|---:|---:|
| `base.pt` | 3,5023 | 33,19 | 0,768 |
| `chat.pt` | 2,3672 | 10,67 | 0,519 |
| `chat.pt`, filas sin solapamiento con entrenamiento (6.066) | 2,3930 | 10,95 | 0,526 |

Como referencia in-domain, Qwen2.5-0.5B-Instruct en zero-shot obtiene 0,811 bits/byte en las mismas filas. El autor advierte de que esta comparacion es in-domain y no mide capacidad general.

Aumento con recuperacion (4.840 preguntas de 1.500 articulos reservados, bits/byte, menor es mejor):

| Tipo de pregunta | `closedbook.pt` | `rag.pt` |
|---|---:|---:|
| Todas | 0,520 | **0,434** |
| Factuales | 0,474 | **0,325** |
| Temporales | 0,416 | **0,301** |
| Analiticas | 0,573 | 0,527 |
| De sintesis | 0,668 | 0,594 |

## Requisitos de hardware

- VRAM estimada: con 42,1M de parametros, los pesos en bf16 ocupan aproximadamente 84 MB (unos 170 MB en fp32). La inferencia completa con cache de contexto de 1.024 tokens entra en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). El entrenamiento documentado se realizo en una A100 de 40 GB, pero por el tamano del modelo puede reproducirse en GPU consumer.
- Cabe sobradamente en GPU consumer, incluidas integradas con soporte CUDA o incluso en CPU para inferencia en lotes pequenos.
- Opciones de despliegue: no se soporta `transformers`; el despliegue requiere la libreria `jabarti_llm` del repositorio de GitHub (instalacion con `pip install -e .`) y carga de checkpoints `.pt` con `torch.load`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita en la informacion proporcionada; el unico dato operativo publicado es que la decodificacion greedy produce bucles en el 7,0% de 200 respuestas de prueba sin penalizacion de repeticiones de 3 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jabarti-42M | 42,1M | 1.024 tokens | Ar, En | 0,519 bits/byte (chat.pt, Q&A reservadas); 0,434 bits/byte con RAG | Other (sujeta al dataset) | Hugging Face + GitHub |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la fuente | Multilingüe | 0,811 bits/byte en las mismas filas (zero-shot, in-domain) | no disponible en la fuente | no disponible en la fuente |
| Modelos tipo GPT-2 de ~50M (referencia general) | ~50M | 1.024 tokens | En principalmente | No disponible para tareas arabes comparables | no disponible en la fuente | no disponible en la fuente |

La comparativa con Qwen2.5-0.5B-Instruct debe interpretarse con cautela: los 0,519 bits/byte de `chat.pt` son in-domain porque el modelo se ajusto sobre el mismo estilo de preguntas, mientras que los 0,811 de Qwen2.5 son zero-shot; el autor lo senala explicitamente.

## Limitaciones y advertencias

- No es una fuente fiable de hechos: con 42M de parametros genera respuestas fluidas pero a veces incorrectas; debe verificarse contra los pasajes mostrados en la aplicacion web.
- La recuperacion ayuda sobre todo en hechos explicitos y breves; las preguntas analiticas y de sintesis mejoran mucho menos, y los fallos del retriever pueden empeorar las respuestas.
- El 4,9% de las filas de evaluacion oficial repiten una pregunta o respuesta de entrenamiento, por lo que las metricas de titular incluyen tambien un subconjunto limpio.
- En el experimento de recuperacion, las respuestas de referencia se escribieron a partir del mismo texto que devuelve el retriever, por lo que el contexto es inusualmente informativo.
- El texto de entrenamiento es mayoritariamente enciclopedico y centrado en Egipto, y hereda sus errores y sesgos; parte del texto arabe tiene formas de hamza y diacriticos eliminados.
- No ha recibido ajuste de seguridad; no debe usarse en decisiones medicas, legales u otros usos de alto riesgo.
- Licencia sin confirmar: los pesos derivan de `bakrianoo/jabarti-llm-dataset`, cuya licencia debe revisarse antes de cualquier reutilizacion; el codigo es MIT.
- Requiere `jabarti_llm`; no es compatible con `transformers`, lo que limita su integracion en ecosistemas estandar.
- Los checkpoints `.pt` se cargan con pickle (`weights_only=False` segun la model card); solo deben cargarse archivos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/hagora-30/jabarti-42m
- Repositorio GitHub (codigo, scripts, evaluacion, aplicacion web): https://github.com/hagora30/JabartiLLM
- Dataset de entrenamiento: https://huggingface.co/datasets/bakrianoo/jabarti-llm-dataset
