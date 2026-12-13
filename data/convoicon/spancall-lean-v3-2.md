# convoicon/spancall-lean-v3-2

## Resumen

SpanCall Lean v3.2 es un modelo especializado en la extracción de llamadas a herramientas (tool calling) desarrollado por el usuario convoicon. A diferencia de los modelos generativos convencionales, no produce JSON de forma autorregresiva: se trata de un encoder bidireccional basado en ModernBERT-large con dos cabezas específicas (una cabeza de herramientas H1 y una cabeza de punteros H3) que emite la llamada completa en un único paso hacia delante. El repositorio se publicó en noviembre de 2026 y ocupa 6,4 GB.

El modelo resuelve un problema concreto: la latencia y la fragilidad sintáctica de generar JSON de llamadas a funciones token a token. Al sustituir la decodificación autorregresiva por una extracción estructurada en una sola pasada, reduce el coste de inferencia y elimina los errores de formato típicos de los modelos generativos en esta tarea. Según la model card, emplea decodificación especulativa y un modo de extracción denominado `two_step`, y solo admite una llamada por petición.

La información publicada es escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni datos de entrenamiento detallados. La ficha se completa con lo disponible en la model card y en los metadatos del repositorio, indicando explícitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-large) con cabeza de herramientas H1 y cabeza de punteros H3 |
| Parametros totales | no disponible (el backbone ModernBERT-large ronda los 395 M, pero el total con cabezas no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) y configuración JSON (`resolve_config.json`) |

## Arquitectura y entrenamiento

El modelo combina un backbone `answerdotai/ModernBERT-large`, un encoder bidireccional con atención de contexto completo, con dos cabezas acopladas: H1, que clasifica la herramienta a invocar, y H3, que actúa como cabeza de punteros para delimitar los argumentos dentro de la secuencia de entrada. La extracción se realiza en modo `two_step`, el único soportado en la versión 3, y el sistema emite la llamada completa en un solo paso hacia delante. El proceso de resolución aplica un umbral `min_joint_margin` de 0,02 y está restringido a una única llamada por petición (`single-call only`).

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles. La innovación técnica principal es la sustitución de la generación autorregresiva de JSON por una extracción estructurada con cabezas de clasificación y punteros, lo que encaja con la etiqueta de decodificación especulativa del repositorio. La carga requiere reconstruir manualmente las clases `SpanCallTransformerEncoder` y `LeanSpanCallModel` a partir del notebook de entrenamiento y aplicar `load_state_dict` sobre los pesos descargados.

## Capacidades

- Extracción de llamadas a herramientas en un solo paso hacia delante, sin generación autorregresiva de JSON.
- Clasificación de la herramienta a invocar mediante la cabeza H1.
- Delimitación de argumentos dentro de la secuencia de entrada mediante la cabeza de punteros H3.
- Resolución de llamadas con umbral de margen conjunto (`min_joint_margin` de 0,02).
- Procesamiento de entradas de hasta 4096 tokens.
- Restricción a una única llamada por petición.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, audio, agentes multi-paso ni multilingüismo.

## Casos de uso

- Enrutamiento de funciones en asistentes conversacionales: el modelo identifica qué herramienta invocar y extrae sus argumentos en una sola pasada, lo que reduce la latencia frente a un generador autorregresivo en cada turno de diálogo.
- Pasarela de tool calling de baja latencia: al evitar la generación token a token, resulta adecuado para APIs que reciben miles de peticiones por segundo y necesitan respuestas de enrutamiento rápidas.
- Validación y reparación de llamadas en pipelines existentes: puede usarse como extractor determinista que normaliza la intención del usuario a una llamada estructurada antes de ejecutarla contra un backend.
- Automatización de flujos internos con herramientas acotadas: en entornos donde el catálogo de funciones es fijo y pequeño, la cabeza H1 clasifica la herramienta y H3 localiza los argumentos en el texto de entrada.
- Preprocesado en sistemas de agentes: como primera etapa que convierte lenguaje natural en una llamada concreta, delegando el razonamiento multi-paso a un modelo generativo posterior.
- Extracción de parámetros en asistentes de dominio específico: por ejemplo, reservas o consultas de estado, donde la entrada contiene los valores necesarios y el modelo los delimita sin reformatear el JSON.
- Evaluación comparativa de extractores: sirve como referencia de tool calling no generativo frente a modelos generativos en conjuntos como `hermes_eval`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hermes_eval` (limit=2000):

| Sistema | n_F | exact_F | hit_F | param_F1_F | exact_all |
|---|---:|---:|---:|---:|---:|
| B1a (regex) | 1200 | 0.019 | 0.028 | 0.025 | 0.015 |
| SpanCall Lean (two_step) | 1200 | 0.733 | 0.891 | 0.855 | 0.57 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 6,4 GB sugiere pesos en precisión de 32 bits o mixta, por lo que se requiere al menos esa cantidad de memoria para cargar el checkpoint completo.
- GPU recomendadas: no disponible; por el tamaño del backbone (ModernBERT-large) cabría esperar GPUs de gama media-alta, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; un checkpoint de 6,4 GB podría no caber en GPUs con 8 GB de VRAM en su formato actual.
- Opciones de despliegue: carga manual con `transformers` (tokenizador), `huggingface_hub` y `torch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la arquitectura de un solo paso sugiere menor latencia que la generación autorregresiva, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Enfoque de tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpanCall Lean v3.2 | Encoder bidireccional + cabezas | 4096 | Extracción en un paso | no disponible | Hugging Face |
| B1a (regex) | Reglas | no aplica | Coincidencia por patrones | no disponible | Referencia interna del benchmark |
| Modelos generativos con tool calling | Decoder autorregresivo | variable | Generación de JSON token a token | variable | Amplia |

No se dispone de datos comparativos con alternativas generativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Solo admite una llamada por petición (`single-call only`), lo que impide resolver peticiones que requieran varias herramientas encadenadas.
- El modo de extracción está fijado a `two_step`; no se documentan otros modos en la versión 3.
- La carga no es directa: exige reconstruir las clases del modelo desde el notebook y aplicar `load_state_dict`, lo que añade fragilidad en producción.
- No se publica licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados; el rendimiento fuera del inglés es desconocido.
- No hay información sobre sesgos, tasas de alucinación ni robustez ante entradas adversas.
- El umbral `min_joint_margin` de 0,02 puede producir rechazos o extracciones incompletas en entradas ambiguas.
- Los benchmarks se limitan a `hermes_eval` con un límite de 2000 ejemplos; no hay validación independiente.
- El repositorio tiene cero descargas y cero likes, por lo que no existe evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/convoicon/spancall-lean-v3-2
- Backbone: https://huggingface.co/answerdotai/ModernBERT-large
- Notebook de entrenamiento y evaluación citado en la model card: `notebooks/spancall_lean_v3_2_train_eval.ipynb` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
