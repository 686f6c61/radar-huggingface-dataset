# ahmchaws/norwegian-decisions-12b

## Resumen

Norwegian Decisions 12B es un modelo de clasificación zero-shot orientado a la toma de decisiones estructuradas sobre texto e imágenes en noruego, desarrollado por el usuario ahmchaws y construido sobre Borealis Open 12B del National Library of Norway. A diferencia de un LLM conversacional, el modelo recibe una pregunta y un conjunto de opciones definidas por el usuario, y devuelve la opción elegida, una puntuación de confianza calibrada y una ruta de decisión (`auto` o `review`).

El modelo no modifica los pesos del base: opera sobre una cuantización Q4_K_M de Borealis Open 12B (11.766 millones de parámetros, aproximadamente 8 GB) y añade una capa de inferencia y calibración implementada en la librería `norwegian_decisions`. Es relevante porque convierte un LLM multimodal de 12B en un clasificador con umbral de abstención, útil para enrutamiento de tickets, triaje documental y automatización con supervisión humana.

La propuesta se apoya en tres tipos de pregunta (choice con 2 a 26 opciones, bool y score), soporte de imágenes (hasta unas 25 por consulta) y ejecución local tanto en GPU como en CPU, con licencia Gemma que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Borealis Open 12B, familia Gemma 3), con cabecera de decisión sobre probabilidades de letras |
| Parametros totales | 11.766.034.176 (aproximadamente 12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 20.000 caracteres de texto de entrada; longitud en tokens no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, aproximadamente 8 GB) |
| Idiomas soportados | Bokmål (nb), Nynorsk (nn), noruego (no), inglés (en) |
| Licencia | Gemma Terms of Use (uso comercial permitido) |
| Formato de pesos | GGUF (Q4_K_M), distribuido junto con la librería `norwegian_decisions` 2.4.1 |

## Arquitectura y entrenamiento

El modelo reutiliza los pesos de Borealis Open 12B sin cambios, únicamente cuantizados a Q4_K_M. Borealis Open 12B es un modelo de la familia Gemma 3 con capacidades multimodales (texto e imagen), desarrollado por el National Library of Norway. Sobre esa base, Norwegian Decisions 12B implementa un procedimiento de decisión en tres pasos: primero el modelo lee el texto y la imagen; después cada opción se asigna a una letra y se lee la probabilidad del modelo para cada letra, repitiendo el proceso en dos órdenes de opciones para eliminar la dependencia del orden; finalmente las probabilidades se calibran para que una confianza de 0,9 corresponda aproximadamente a un 90 % de acierto.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO, ya que el modelo no se reentrena: la mejora se obtiene mediante calibración e inferencia estructurada. La innovación técnica principal es precisamente esa capa de calibración con umbral de abstención (`threshold` por defecto 0,91) y la doble evaluación en dos órdenes de opciones para reducir sesgo posicional.

## Capacidades

- Clasificación zero-shot de texto en noruego (bokmål y nynorsk) e inglés.
- Clasificación zero-shot de imágenes, incluyendo combinaciones de texto e imagen y múltiples imágenes por consulta (hasta unas 25).
- Tres tipos de pregunta: elección entre 2 y 26 opciones, sí/no (`bool`) y puntuación ordinal (`score`).
- Salida estructurada con `answer`, `confidence` calibrada (0-1), `route` (`auto` o `review`), `route_reason`, `prediction_set`, `probabilities` y `expected_score`.
- Enrutamiento automático con umbral configurable: por encima del umbral la decisión se marca como `auto`, por debajo pasa a `review` para revisión humana.
- Modo batch (`decide_batch`) para procesar múltiples entradas.
- Endpoint compatible con la API de Decisions de OpenAI (`/v1/decisions`) con preguntas `predicate`, `choice` y `score`.
- Ejecución local en GPU o CPU, con opción de servidor externo llama.cpp o vLLM.
- Modo ligero en Ollama con respuesta por nombre de opción (sin confianza ni enrutamiento).

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el mensaje del cliente y un conjunto de categorías (por ejemplo, Svindel, Kort, Lån) y devuelve la categoría con confianza calibrada; los casos con confianza superior a 0,91 se asignan automáticamente y el resto pasa a revisión humana.
- Triaje documental con imágenes: clasificación de capturas de pantalla, formularios escaneados o documentos con texto e imagen combinados, usando el soporte multimodal para decidir la categoría o el departamento responsable.
- Automatización de bandejas de entrada con abstención: integración en un flujo donde el modelo decide si un caso puede resolverse solo (`auto`) o requiere intervención (`review`), reduciendo el riesgo de errores silenciosos gracias a la calibración.
- Puntuación de gravedad o prioridad: con preguntas de tipo `score` (por ejemplo, lite, noe, svært) el modelo devuelve `expected_score` y probabilidades por nivel, útil para priorizar incidencias o solicitudes.
- Verificación de condiciones booleanas en pipelines: preguntas `bool` como "¿Haster det?" permiten construir reglas de negocio asistidas por modelo sobre texto libre en noruego.
- Procesamiento por lotes de encuestas o formularios: `decide_batch` permite clasificar cientos de respuestas abiertas en categorías predefinidas sin salir del entorno local, manteniendo la privacidad de los datos.
- Despliegue en entornos sin GPU: la versión de 12B funciona en CPU con 16 GB de RAM (aproximadamente 1 s por pregunta en textos cortos), adecuada para oficinas o entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son de latencia: aproximadamente 0,06 s por pregunta en una RTX 5070 Ti y aproximadamente 1 s en una CPU de 8 núcleos para textos cortos. No se proporcionan métricas de precisión, F1, MMLU ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: alrededor de 8 GB para los pesos Q4_K_M; el autor recomienda GPU con 12 GB o más para margen operativo.
- GPU recomendadas: RTX 5070 Ti (referencia del autor, aproximadamente 0,06 s por pregunta); cualquier GPU con 12 GB o más de VRAM.
- CPU: soportada con 16 GB de RAM, aproximadamente 1 s por pregunta en textos cortos con 8 núcleos.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 5070 Ti).
- Opciones de despliegue: librería `norwegian_decisions` (descarga llama.cpp y lo arranca localmente), servidor propio con `norwegian-decisions serve`, servidor llama.cpp o vLLM externo mediante la opción `server`, y Ollama (`ollama run hf.co/ahmchaws/norwegian-decisions-12b`, en modo ligero sin confianza ni enrutamiento).
- Latencia y throughput: aproximadamente 0,06 s por pregunta en RTX 5070 Ti y aproximadamente 1 s en CPU de 8 núcleos; throughput en batch no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Entrada | Ejecucion local | Uso comercial |
|---|---|---|---|---|
| norwegian-decisions-12b | 12B | Texto e imágenes | Sí, GPU recomendada | Sí (licencia Gemma) |
| norwegian-decisions-4b | 4B | Texto e imágenes | Sí, CPU suficiente | Sí |
| laya-multilingual | 0,3B | Texto | Sí, CPU suficiente | Sí |
| Zuse 9B / 27B | 9B, 27B | Texto | No, API de pago | Sí, de pago |

La comparativa procede de la propia model card del autor. Norwegian Decisions 12B se posiciona como la variante de mayor capacidad de la familia, frente a la versión 4B orientada a CPU y a alternativas más pequeñas o basadas en API.

## Limitaciones y advertencias

- El modelo está especializado en noruego (bokmål y nynorsk) e inglés; su rendimiento en otros idiomas no está documentado y previsiblemente será pobre.
- La entrada de texto está limitada a 20.000 caracteres; si se supera, la salida incluye `route_reason: truncated` y la decisión puede degradarse.
- La calibración de confianza se ha ajustado para el umbral por defecto de 0,91; bajar el umbral automatiza más casos a costa de más errores.
- El modo Ollama es una versión ligera sin confianza ni enrutamiento y menos precisa que la librería; no debe usarse cuando la respuesta es crítica.
- Cargar el GGUF directamente en aplicaciones de chat convencionales ofrece el comportamiento de chat de Borealis, no la funcionalidad de decisión.
- Riesgo de alucinación inherente al modelo base: la calibración mitiga pero no elimina errores en casos ambiguos o fuera de dominio.
- La licencia Gemma Terms of Use impone obligaciones adicionales (por ejemplo, su política de uso prohibido) que deben revisarse antes de un despliegue comercial.
- No se han publicado evaluaciones independientes de precisión ni sesgos; la fiabilidad en producción debe validarse con datos propios.
- El número máximo de imágenes por consulta es de aproximadamente 25; no se especifica el impacto en latencia con muchas imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base Borealis Open 12B: https://huggingface.co/NbAiLab/borealis-open-12b
- Versión ligera 4B: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo comparable laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo comparable Zuse 9B: https://huggingface.co/bineric/Zuse-9B
- Licencia Gemma (referenciada en el repo): LICENSE-GEMMA.md dentro del repositorio del modelo
