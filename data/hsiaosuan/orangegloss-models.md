# hsiaosuan/orangegloss-models

## Resumen

OrangeGloss Models es una colección de ocho modelos de código abierto desarrollados por el equipo Hsiaosuan para su participación en la tarea compartida Field Matters 2027 sobre glosado interlinear automático. Dado un enunciado en una de las diez lenguas de la tarea (junto con una traducción cuando existe), cada modelo genera la línea de glosas y la segmentación morfológica correspondiente. El paquete combina modelos de secuencia a secuencia basados en ByT5 (versiones large de 1.2 B parámetros y XL de 3.7 B) con variantes "Fusion" que acoplan un Qwen3.5-9B mediante LoRA y atención cruzada con los estados de ByT5.

La relevancia del proyecto reside en su enfoque para lenguas de bajos recursos: los modelos se entrenaron con datos gold de la tarea más un corpus silver generado automáticamente por un modelo Claude, sumando 65.746 enunciados (13.635 gold y 52.111 silver). Los siete primeros miembros del conjunto se combinan mediante voto mayoritario a nivel de morfema, alcanzando un MER de 0,106 en el conjunto `existing_set` y 0,244 en `new_set`, según los resultados reportados en la model card.

El repositorio ocupa 21 GB y se distribuye bajo licencia MIT, con pesos en formato safetensors (bf16) y configuraciones incluidas para cada miembro. Es un recurso especializado en glosado interlinear más que un modelo de propósito general, orientado a investigadores en lingüística computacional y documentación de lenguas amenazadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (T5 encoder-decoder sobre bytes) y Fusion (Qwen3.5-9B con LoRA + atención cruzada sobre estados de ByT5) |
| Parametros totales | 1.2 B (ByT5-large), 3.7 B (ByT5-XL), 9 B (Qwen3.5-9B base en variantes Fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrada truncada a 512 bytes (768 bytes en el modelo surprise); salida truncada a 768 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Hokkaido Ainu, Gitxsan, Lezgian, Natügu, Nyangbo, Amis, Even, Japhug, Mukri Kurdish, Tsou; Sakha y Shughni en el modelo surprise |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), con config.json y generation_config.json |

## Arquitectura y entrenamiento

El conjunto incluye cinco modelos ByT5 estándar (`T5ForConditionalGeneration`) afinados en su totalidad desde `google/byt5-large` (1.2 B) o `google/byt5-xl` (3.7 B), usando el tokenizador de bytes de ByT5-large también para la variante XL. Los miembros Fusion (m1 y m5) combinan un Qwen3.5-9B con adaptadores LoRA y atención cruzada con compuerta sobre los estados ocultos de ByT5-large o ByT5-XL respectivamente, lo que permite al LLM condicionar su generación en las representaciones del encoder de bytes. El miembro m6 es un Qwen3.5-9B con LoRA que opera como glosador LLM con ejemplos recuperados.

El entrenamiento sigue una receta en dos fases con Adafactor, learning rate fijo, warm-up lineal del 3 %, decaimiento coseno, clipping de gradiente en 1.0, pesos fp32 con autocast bf16 y una sola GPU. La fase 1a usa el split `train` de PolyGloss (340.251 frases) excluyendo las diez lenguas de la tarea y códigos estrechamente relacionados, resultando en 326.374 frases en 2.063 lenguas, con learning rate 2e-4 y 32 ejemplos por paso. La fase 1b emplea datos gold y silver de las diez lenguas, con dos ejemplos por frase (las dos formas de prompt), learning rate 5e-5 y 16 ejemplos por paso. El archivo final `train_v6all_ts.jsonl` contiene 65.746 frases (13.635 gold y 52.111 silver); la variante `v6allp` añade 3.823 frases silver de Even.

## Capacidades

- Generación de glosas interlineares y segmentación morfológica para diez lenguas de bajos recursos (más Sakha y Shughni en el modelo surprise).
- Producción de unidades `gloss(morph)` separadas por los morfemas de segmentación (`-` y `=`), convertibles a la línea de glosas mediante `deinterleave()`.
- Manejo de enunciados sin traducción mediante la marca `Translation in English: None`.
- Soporte de traducciones en ruso para el caso de Shughni (`Translation in Russian: …`).
- Dos formatos de prompt entrenados: uno que pide glosas y segmentación, y otro que pide solo la línea de glosas.
- Combinación en ensemble mediante voto mayoritario a nivel de morfema (miembros m1 a m7) y paso léxico posterior en `existing_set`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Documentación lingüística de campo: el modelo genera automáticamente la línea de glosas y la segmentación morfológica de transcripciones en lenguas como Hokkaido Ainu o Japhug, acelerando el trabajo de anotación manual que tradicionalmente realizan lingüistas.
- Investigación en morfología computacional: los modelos permiten experimentar con segmentación y glosado en diez lenguas tipológicamente diversas para estudiar patrones morfológicos a escala.
- Evaluación de técnicas de aumento de datos: el corpus silver generado por un modelo Claude y los resultados con y sin él permiten analizar el impacto del etiquetado automático en tareas de bajos recursos.
- Replicación de la tarea compartida Field Matters 2027: los pesos y configuraciones permiten reproducir los envíos reportados (MER 0,106 en `existing_set`, 0,244 en `new_set`, 0,445 en surprise) sobre los conjuntos de prueba.
- Enseñanza de lingüística computacional: el repositorio incluye scripts de entrenamiento (`byt5l_sft.py`), formateo de prompts (`pg_prompt()`) y utilidades de ensemble, útiles como material didáctico sobre fine-tuning de modelos secuencia a secuencia.
- Desarrollo de herramientas para lenguas amenazadas: la licencia MIT y los formatos safetensors permiten integrar los modelos en aplicaciones de preservación lingüística sin restricciones de uso comercial.
- Investigación sobre arquitecturas híbridas: las variantes Fusion permiten estudiar el acoplamiento entre un LLM de 9 B y un encoder de bytes mediante atención cruzada con compuerta.

## Benchmarks y rendimiento

| Envio | Composicion | ID Codabench | MER de test |
|---|---|---|---|
| `existing_set` | Voto de m1 a m7 + paso léxico | 1093832 | 0,106 |
| `new_set` | Voto de m1 a m7 | 1093839 | 0,244 |
| Surprise track (Sakha y Shughni) | `surprise-byt5-large-B2` en solitario | 1093830 | 0,445 |

El MER (morpheme error rate) es la métrica del paquete `glossing` de los organizadores; valores más bajos indican mejor rendimiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos se publican en bf16, por lo que ByT5-large (1.2 B) requiere aproximadamente 2,4 GB solo para pesos y ByT5-XL (3.7 B) unos 7,4 GB, a lo que hay que sumar memoria de activaciones y del encoder en las variantes Fusion.
- Las variantes Fusion requieren cargar Qwen3.5-9B (unos 18 GB en bf16) además de los estados de ByT5, por lo que necesitan GPUs de gama alta.
- GPU recomendadas: los autores entrenaron con una RTX PRO 6000 Black; para inferencia de los modelos ByT5 cabe en GPUs de consumo como RTX 4090 (24 GB) o incluso RTX 3090; las variantes Fusion requieren A100, H100 o GPUs con 40 GB o más.
- Opciones de despliegue: los modelos ByT5 son compatibles con bibliotecas estándar de Hugging Face Transformers; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrangeGloss (ByT5-large) | 1.2 B | 512 bytes entrada | Glosado interlinear especializado | MIT | Hugging Face |
| OrangeGloss (ByT5-XL) | 3.7 B | 512 bytes entrada | Glosado interlinear especializado | MIT | Hugging Face |
| OrangeGloss (Fusion-L) | 9 B + 1.2 B | 512 bytes entrada | LLM + encoder de bytes con atención cruzada | MIT | Hugging Face |
| ByT5 original (`google/byt5-large`) | 1.2 B | 512 bytes entrada | Modelo base multilingüe de propósito general | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros sistemas de glosado interlinear en la información proporcionada.

## Limitaciones y advertencias

- El corpus silver está anotado automáticamente por un modelo Claude y no es gold; los modelos pueden heredar errores sistemáticos de esa anotación.
- Los modelos están especializados en glosado interlinear y no son adecuados como modelos de propósito general para generación de texto, código o razonamiento.
- La entrada se trunca a 512 bytes (768 en el modelo surprise) y la salida a 768 bytes, lo que limita la longitud de los enunciados procesables.
- El soporte lingüístico se restringe a las diez lenguas de la tarea (más Sakha y Shughni en el surprise), sin capacidades multilingües generales documentadas.
- Los nombres de las lenguas en los prompts deben coincidir exactamente con los usados en entrenamiento; variaciones pueden degradar el rendimiento.
- El modelo surprise está pensado para usarse en solitario, no dentro del ensemble.
- No se documentan sesgos específicos, pero al tratarse de lenguas de bajos recursos los datos de entrenamiento son limitados y pueden producirse alucinaciones en morfemas o glosas poco frecuentes.
- La licencia MIT permite uso comercial, pero la precisión en producción no está validada más allá de los conjuntos de la tarea compartida.
- La model card está marcada como borrador (DRAFT) con secciones pendientes de completar por los autores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hsiaosuan/orangegloss-models
- Corpus silver: https://huggingface.co/datasets/hsiaosuan/orangegloss-corpora
- Código: https://github.com/hanBufan/orangegloss-code
- Modelo base ByT5-large: https://huggingface.co/google/byt5-large
- Modelo base ByT5-XL: https://huggingface.co/google/byt5-xl
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
