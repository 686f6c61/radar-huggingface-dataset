# ahmchaws/norwegian-decisions-12b

## Resumen

Norwegian Decisions 12B es un modelo de decisión zero-shot para texto e imágenes en noruego (bokmål y nynorsk) e inglés, desarrollado por el usuario ahmchaws sobre el modelo base Borealis Open 12B de la National Library of Norway. No es un modelo de chat: recibe una pregunta cerrada con opciones predefinidas (elección entre 2 y 26 opciones, sí/no o puntuación) y devuelve la respuesta, una confianza calibrada entre 0 y 1 y una ruta de decisión (`auto` o `review`) que indica si el caso puede automatizarse o debe revisarlo una persona.

El modelo mantiene los pesos de Borealis Open 12B sin modificar, solo cuantizados a Q4_K_M (8 GB), y añade una capa de inferencia que lee la probabilidad asignada a cada letra de opción en dos órdenes distintos para eliminar la dependencia del orden de las opciones, y calibra las probabilidades para que una confianza de 0,9 corresponda aproximadamente a un acierto de 9 sobre 10. Con 11.766.034.176 parámetros y una ventana de entrada de hasta 20.000 caracteres, está pensado para clasificación y enrutamiento de casos en producción, con ejecución local y soporte multimodal.

Su relevancia actual radica en que combina clasificación zero-shot multilingüe nórdica, abstención calibrada y despliegue local mediante llama.cpp en un único paquete Python, lo que permite automatizar triaje de solicitudes con control explícito del riesgo de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Borealis Open 12B, familia Gemma 3), con codificador de imágenes |
| Parametros totales | 11.766.034.176 (aproximadamente 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como tokens; límite de entrada documentado de 20.000 caracteres |
| Tipos de cuantizacion | Q4_K_M (GGUF, 8 GB) |
| Idiomas soportados | Bokmål (nb), Nynorsk (nn), noruego (no), inglés (en) |
| Licencia | Gemma Terms of Use (uso comercial permitido) |
| Formato de pesos | GGUF (cuantización Q4_K_M); el paquete Python descarga el modelo y llama.cpp automáticamente |
| Pipeline | zero-shot-classification |
| Librería | norwegian-decisions (v2.3.0) |
| Modelo base | NbAiLab/borealis-open-12b |
| Tamaño del repositorio | 8,2 GB |
| Descargas | 2.604 |
| Fecha de creación | 2026-12-12 |
| Última actualización | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo se construye sobre Borealis Open 12B de la National Library of Norway, un transformer multimodal de la familia Gemma 3 con codificador de imágenes. Los pesos del modelo base no se modifican: la relación documentada con el modelo base es de cuantización, no de ajuste fino. La cuantización aplicada es Q4_K_M en formato GGUF, lo que reduce el peso a 8 GB y permite ejecución local con llama.cpp.

La capa específica de decisión no consiste en entrenamiento adicional, sino en un procedimiento de inferencia: cada opción de respuesta se asigna a una letra y se lee la probabilidad del modelo para cada letra, repitiendo el proceso en dos órdenes de opciones para que el resultado no dependa del orden. Después se aplican probabilidades calibradas de modo que una confianza de 0,9 se corresponda con una tasa de acierto aproximada del 90 %. El modelo devuelve además un conjunto de predicción (`prediction_set`) con las opciones que no pueden descartarse, una ruta (`auto` o `review`) según un umbral configurable (0,91 por defecto) y un motivo de ruta (`low_confidence`, `truncated` o ninguno). No se han publicado detalles sobre el dataset de entrenamiento del modelo base ni sobre el conjunto de calibración en la información disponible.

## Capacidades

- Clasificación zero-shot de texto e imágenes en noruego (bokmål y nynorsk) e inglés.
- Preguntas de elección entre 2 y 26 opciones, preguntas de sí/no y preguntas de puntuación con opciones ordenadas.
- Salida con respuesta, confianza calibrada (0–1), probabilidades por opción, conjunto de predicción y puntuación esperada en preguntas de tipo score.
- Enrutamiento automático con abstención: devuelve `auto` o `review` según el umbral de confianza, con motivo explícito (`low_confidence`, `truncated`).
- Entrada multimodal: texto solo, imagen solo o texto más imagen (ruta o bytes), con soporte de procesamiento por lotes (`decide_batch`).
- Independencia del orden de las opciones mediante evaluación en dos órdenes.
- Ejecución local en GPU o CPU, con opción de servidor llama.cpp o vLLM propio.
- Endpoint compatible con OpenAI (`POST /v1/decide` y servidor `norwegian-decisions serve`) para integración en aplicaciones de LLM locales como Open WebUI, Jan o AnythingLLM.
- Modo ligero en Ollama (`ollama run hf.co/ahmchaws/norwegian-decisions-12b`) que responde solo con el nombre de la opción, sin confianza ni enrutamiento.
- No es un modelo conversacional: no está diseñado para generación de texto libre ni diálogo multi-turno.

## Casos de uso

- Triaje de atención al cliente: el modelo clasifica solicitudes entrantes (por ejemplo, "¿quién debe gestionar el caso: fraude, tarjeta o préstamo?") con confianza calibrada y deriva automáticamente los casos claros mientras envía a revisión humana los de baja confianza.
- Enrutamiento de correo y formularios: con preguntas de elección de hasta 26 opciones, se puede asignar cada mensaje a un departamento o cola de trabajo, usando el campo `route` para decidir qué casos se procesan sin intervención.
- Clasificación de documentos con imágenes: al aceptar texto e imagen, sirve para revisar capturas de pantalla, formularios escaneados o adjuntos y responder preguntas cerradas sobre su contenido.
- Control de calidad y auditoría: las preguntas de tipo score con `expected_score` permiten puntuar la gravedad o prioridad de un caso de forma consistente y auditable, con probabilidades por nivel.
- Filtrado de seguridad y moderación: preguntas de sí/no ("¿es urgente?", "¿contiene datos personales?") con abstención automática cuando la confianza no alcanza el umbral.
- Procesamiento por lotes en pipelines internos: `decide_batch` con listas de textos e imágenes permite clasificar grandes volúmenes sin salir de la máquina, útil en entornos con requisitos de privacidad.
- Integración en asistentes locales: mediante el endpoint compatible con OpenAI, se puede añadir como herramienta de decisión en Open WebUI, Jan o AnythingLLM para que un asistente consulte clasificaciones estructuradas.
- Despliegue en CPU para entornos sin GPU: con 16 GB de RAM y 3–6 s por pregunta en CPU de 8 núcleos, es viable para volúmenes moderados o procesos nocturnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de latencia: aproximadamente 0,14 s por pregunta en una RTX 5070 Ti y 3–6 s por pregunta en una CPU de 8 núcleos. La model card no incluye métricas de precisión, calibración medida ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cuantizado Q4_K_M ocupa 8 GB; se recomienda GPU con 12 GB o más.
- GPU recomendadas: RTX 5070 Ti (0,14 s por pregunta según el autor); cualquier GPU con 12 GB o más de VRAM.
- Ejecución en CPU: soportada con 16 GB de RAM, con 3–6 s por pregunta en CPU de 8 núcleos.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM; para equipos sin GPU existe la variante norwegian-decisions-4b.
- Opciones de despliegue: paquete Python `norwegian-decisions` (descarga el modelo y llama.cpp automáticamente), servidor local `norwegian-decisions serve` con endpoint compatible con OpenAI, Ollama (`ollama run hf.co/ahmchaws/norwegian-decisions-12b`, modo ligero sin confianza ni enrutamiento), y servidor llama.cpp o vLLM propio mediante la opción `server="http://..."`.
- Latencia y throughput: aproximadamente 0,14 s por pregunta en RTX 5070 Ti; 3–6 s por pregunta en CPU de 8 núcleos. No se ha publicado throughput por lotes.
- Opciones de configuración: `device="cpu"` para forzar CPU, `images=False` para omitir el codificador de imágenes y `model.threshold` para ajustar el umbral de automatización.

## Comparativa con modelos similares

| Modelo | Tamaño | Entrada | Ejecución local | Uso comercial |
|---|---|---|---|---|
| norwegian-decisions-12b | 12B | Texto, imágenes | Sí, GPU recomendada | Sí (Gemma Terms of Use) |
| norwegian-decisions-4b | 4B | Texto, imágenes | Sí, CPU suficiente | Sí |
| laya-multilingual | 0,3B | Texto | Sí, CPU suficiente | Sí |
| Zuse 9B / 27B | 9B, 27B | Texto | No, API de pago | Sí, de pago |
| Aplomb 1 | 5,3B | Texto, imágenes, vídeo, audio | Sí | Solo con ingresos inferiores a 1 M USD |
| nirnay-multilingual | No disponible | No disponible | No disponible | No disponible |

La comparativa procede de la propia model card del autor. Frente a norwegian-decisions-4b, la versión de 12B ofrece mayor precisión a cambio de requerir GPU; frente a laya-multilingual (0,3B) y Zuse (API de pago), la diferencia principal es el despliegue local con multimodalidad y licencia comercial sin coste por uso. Aplomb 1 comparte multimodalidad y ejecución local, pero restringe el uso comercial a empresas con ingresos inferiores a un millón de dólares. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: usarlo como modelo conversacional en aplicaciones de chat (cargando el GGUF directamente) devuelve respuestas de chat de Borealis sin la capa de decisión.
- La calibración de la confianza depende del umbral configurado (0,91 por defecto); bajarlo automatiza más casos a costa de más errores, y no se han publicado curvas de calibración medidas.
- Riesgo de alucinación inherente al modelo base: aunque la salida se restringe a opciones predefinidas, la elección puede ser incorrecta en casos ambiguos; el campo `route` y `prediction_set` están diseñados para mitigarlo, pero no lo eliminan.
- Límite de entrada de 20.000 caracteres; si se supera, la ruta se marca como `truncated` y el caso debería revisarse.
- Cobertura lingüística limitada a bokmål, nynorsk, noruego e inglés; no hay datos sobre rendimiento en otras lenguas.
- La licencia Gemma Terms of Use permite uso comercial, pero impone obligaciones de la familia Gemma que deben revisarse antes de producción.
- El modo Ollama es menos preciso que el paquete Python y no proporciona confianza ni enrutamiento; la propia model card recomienda el endpoint cuando la respuesta importa.
- No se han publicado benchmarks ni evaluación independiente; las cifras de latencia son del autor.
- El modelo base es de la National Library of Norway y el ajuste de decisión lo publica un autor individual (ahmchaws), sin proceso de revisión documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base Borealis Open 12B: https://huggingface.co/NbAiLab/borealis-open-12b
- Variante ligera norwegian-decisions-4b: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Zuse 9B: https://huggingface.co/bineric/Zuse-9B
- Aplomb 1: https://huggingface.co/empiriolabsai/aplomb-1
- nirnay-multilingual: https://huggingface.co/nandukmelath/nirnay-multilingual
- Licencia Gemma: https://huggingface.co/ahmchaws/norwegian-decisions-12b/blob/main/LICENSE-GEMMA.md
