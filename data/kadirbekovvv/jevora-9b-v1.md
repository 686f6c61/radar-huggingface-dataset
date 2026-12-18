# kadirbekovvv/jevora-9b-v1

## Resumen

Jevora 9B V1 (identificador `kadirbekovvv/jevora-9b-v1`) es un modelo de decisión desarrollado por el usuario kadirbekovvv, derivado mediante fine-tuning LoRA del modelo base Qwen/Qwen3.5-9B. Su propósito no es generar texto libre, sino recibir una petición junto con un conjunto ordenado de entre 2 y 255 opciones y devolver, en un único forward pass, el índice de la opción elegida junto con una probabilidad para cada opción.

La arquitectura combina los pesos congelados del modelo base (9.127 millones de parámetros en total, de los cuales unos 174 millones son entrenables) con adaptadores LoRA de rango 64 sobre las proyecciones de atención, Gated DeltaNet y MLP, más una cabeza de decisión entrenable de 4096 x 255 sin sesgo. El modelo está pensado para tareas de clasificación zero-shot, enrutamiento de tickets, elección de herramientas, ranking o evaluación automática, donde se necesita una respuesta discreta con probabilidades calibradas (aunque el propio autor advierte de que las probabilidades no están calibradas).

Su relevancia radica en que ofrece una alternativa determinista y de bajo coste frente a la generación autoregresiva para tareas de selección: una sola pasada, sin decodificación de texto, con soporte para hasta 255 opciones y un límite de 8192 tokens renderizados. La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-9B con LoRA (rango 64, alpha 128) y cabeza de decisión entrenable (4096 x 255, sin sesgo) |
| Parametros totales | 9.127.961.088 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens renderizados como máximo; entradas mayores se rechazan, nunca se truncan |
| Tipos de cuantizacion | No disponible (el paquete publicado está en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), con cargador personalizado; no compatible con el pipeline estándar de Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión `ef3d031a`) con los pesos base congelados y aplica adaptadores LoRA de rango 64, alpha 128 y dropout 0 sobre las proyecciones de atención, Gated DeltaNet y MLP. Sobre esa base se añade una cabeza de decisión sin sesgo de dimensión 4096 x 255, inicializada a partir de las filas del LM-head preentrenado correspondientes a los tokens de respuesta. El readout toma el estado oculto del último token no de relleno del prompt y aplica `softmax(logits / T)` con temperatura 1 sobre los primeros K logits, donde K es el número de opciones.

El prompt utilizado es `jevora-v0.2-lm-head-codes`: incluye el estado y las opciones ordenadas codificadas con letras, terminando en `Answer:`. Todo el texto de la tarea (incluida la pregunta) debe ir en el campo `context`. Todas las K opciones comparten un único prompt y no existe decodificación autoregresiva de respuesta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Selección entre 2 y 255 opciones no vacías en un único forward pass, devolviendo índice de elección y probabilidades por opción.
- Clasificación zero-shot y enrutamiento de decisiones discretas.
- Ranking de alternativas y evaluación automática (LLM judge) mediante probabilidades.
- Elección de herramienta (tool choice) como caso de uso documentado por el autor.
- Soporte multilingüe limitado al inglés declarado.
- No proporciona respuesta en texto libre, justificación, llamadas a herramientas ni visión.
- No dispone de endpoint alojado ni de pipeline estándar de Transformers; requiere cargador personalizado.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como `context` y una lista de categorías como opciones, devolviendo la categoría más probable y su probabilidad en una sola pasada, lo que reduce la latencia frente a la generación autoregresiva.
- Elección de herramienta en agentes: dado un contexto de conversación y un conjunto de herramientas disponibles como opciones, el modelo selecciona la herramienta adecuada con una probabilidad asociada, integrándose en pipelines de agentes que después ejecutan la acción.
- Clasificación zero-shot de documentos: con hasta 255 etiquetas candidatas, permite clasificar correos, reseñas o informes sin entrenamiento específico, aprovechando el límite de 8192 tokens de contexto.
- Ranking de respuestas generadas: en un pipeline de evaluación automática, se presentan varias respuestas candidatas como opciones y se obtiene la preferida junto con su probabilidad, útil como LLM judge determinista.
- Verificación de hechos y selección de la variante correcta: el caso de ejemplo del autor compara dos frases ("Milo signed invoice 19." frente a "Milo signed invoice 18.") y devuelve el índice de la coincidencia, aplicable a tareas de normalización o comprobación.
- Triage en atención al cliente automatizada: con contexto conversacional multi-turno dentro del límite de 8192 tokens, el modelo decide entre acciones predefinidas (escalar, responder, cerrar) con probabilidades para cada una.
- Filtrado y moderación de contenido: clasificación de mensajes entre categorías de política predefinidas, con la ventaja de que las probabilidades permiten aplicar umbrales de confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Medicion | Resultado | Ambito |
|---|---|---|
| Public balanced skill (Decision Index public 0.3) | 49.83 | Índice corregido por azar y ajustado por cobertura, escala 0-100 |
| Balanced raw | 62.28 | Puntuaciones nativas ponderadas; no es exactitud ordinaria |
| Breadth skill | 48.47 | Puntos de índice, escala 0-100 |
| Request coverage | 99.77% | 140.299 respondidas de 140.620; 321 no soportadas, 0 errores |
| Scoreable outcomes | 140.172 OK, 6 no soportadas | 140.178 peticiones puntuables completadas; 442 excluidas por el contrato de puntuación del suite |

La medición principal se obtuvo con el runner oficial `25c6ec7` del Decision Index public 0.3, checkpoint de investigación guardado (update 71.327) y temperatura 1. El índice combina 37 benchmarks en cinco áreas con pesos fijos, corrección por azar y ajuste por cobertura. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos históricos de V1 ocupan aproximadamente 18 GB, por lo que se necesita VRAM o RAM por encima del tamaño bruto de los pesos; el autor no declara un mínimo universal.
- GPU recomendadas: no disponible de forma explícita; el servidor local del repositorio se ejecuta con `DEVICE=cuda`.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamaño de 18 GB en BF16 supera la VRAM de la mayoría de GPU de consumo actuales, salvo modelos con 24 GB o más.
- Opciones de despliegue: servidor HTTP local incluido en el repositorio GitHub (`make serve`, endpoint `POST /decision`), con cargador personalizado; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de seguridad: el servidor local no tiene autenticación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevora 9B V1 | 9.127 M totales (174 M entrenables) | 8192 tokens renderizados | Selección entre 2-255 opciones con probabilidades | Apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | Generación de texto general | No disponible en la información | Hugging Face |
| Jevora 27B V1 | No disponible | No disponible | Decisión (misma familia) | No disponible en la información | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las probabilidades devueltas no están calibradas (temperatura 1), por lo que no deben interpretarse como confianza fiable sin calibración posterior.
- El modelo no genera texto libre, justificaciones ni llamadas a herramientas; solo devuelve índice y probabilidades.
- Límite estricto de 2 a 255 opciones no vacías y de 8192 tokens renderizados; las entradas mayores se rechazan en lugar de truncarse.
- Idioma limitado al inglés declarado.
- No soporta visión ni audio.
- Requiere un cargador personalizado y no funciona con el pipeline estándar de Transformers.
- El servidor local incluido no tiene autenticación, por lo que no debe exponerse directamente en producción.
- El resultado principal del benchmark (49.83) está marcado como no verificado en el model-index.
- La licencia Apache-2.0 del modelo puede estar sujeta a términos de terceros recogidos en LICENSES.md del repositorio GitHub, que conviene revisar antes de uso comercial.
- Riesgo de sesgos y alucinación no evaluado en la información disponible; al ser un modelo de selección, el riesgo se manifiesta como elección incorrecta entre opciones más que como texto inventado.

## Enlaces

- Hugging Face: https://huggingface.co/kadirbekovvv/jevora-9b-v1
- Repositorio GitHub: https://github.com/doxanocap/jevora-9b-v1
- Model card extendida: https://github.com/doxanocap/jevora-9b-v1/blob/main/docs/MODEL_CARD.md
- Benchmarks: https://github.com/doxanocap/jevora-9b-v1/blob/main/docs/BENCHMARKS.md
- Licencias de terceros: https://github.com/doxanocap/jevora-9b-v1/blob/main/LICENSES.md
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/ef3d031a90d340a92d71f83ec17d054e100ce713
- Jevora 27B: https://huggingface.co/kadirbekovvv/jevora-27b-v1
- Runner oficial Decision Index (revisión 25c6ec7): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Código fuente del cargador: https://github.com/doxanocap/jevora-9b-v1/tree/main/src/jevora
- Ejemplos de uso: https://github.com/doxanocap/jevora-9b-v1/tree/main/examples
