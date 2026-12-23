# broiisapro/filing-nlp-8k-topics

## Resumen

El modelo `broiisapro/filing-nlp-8k-topics` es un clasificador multi-etiqueta de texto financiero especializado en formularies 8-K de la SEC (EDGAR). Está desarrollado por el usuario broiisapro como parte del proyecto open source `filing-nlp`, y se obtiene mediante fine-tuning del encoder `answerdotai/ModernBERT-base` (149,6 millones de parámetros) con una cabeza de clasificación de 12 etiquetas independientes.

Resuelve un problema concreto: determinar de qué trata un formulario 8-K a partir únicamente de su texto, permitiendo que un mismo documento active varias etiquetas (acuerdos materiales, resultados trimestrales, cambios de directivos, votaciones de accionistas, entre otras). Es relevante porque los 8-K son el canal principal de divulgación de eventos materiales de las empresas cotizadas estadounidenses y su volumen hace inviable el etiquetado manual a escala.

El modelo se entrenó sobre 20.827 formularios de 300 grandes empresas estadounidenses (2019-2022 para entrenamiento, 2023 para validación, 2024-2025 para test), con un 20 % de compañías reservadas por hash de su número SEC para evaluar generalización a empresas nunca vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base), clasificación multi-etiqueta con una salida por etiqueta |
| Parametros totales | 149.614.092 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens efectivos: primeros 382 + últimos 128 tokens del texto limpio |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (pesos); código del proyecto MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (revisión `8949b909`), un encoder transformer moderno con atención de contexto largo y RoPE, y le añade una cabeza de clasificación con 12 salidas independientes. La entrada se construye tomando los primeros 382 tokens y los últimos 128 tokens del texto limpio de cada formulario, lo que da una ventana efectiva de 512 tokens que captura tanto la apertura como el cierre del documento.

El fine-tuning se realizó con learning rate 0,0001, batch de 8, hasta 3 épocas, precisión bfloat16 y semilla 13, sobre una GPU de Apple Silicon. Los umbrales de decisión se eligen por etiqueta sobre el conjunto de validación. Una innovación metodológica destacable es la eliminación explícita de pistas triviales: los encabezados de ítem, títulos, números de ítem, portada y listas de anexos se eliminan antes de la inferencia, y un escáner rechaza escribir corpus que aún contengan esas marcas. Además, las particiones train/validation/test son períodos temporales separados, se eliminan textos duplicados entre particiones y el 20 % de empresas se reserva por hash de su número SEC. La versión publicada es `ft-1f059078fd2e` con corpus `9a89eb9dbfd0`.

## Capacidades

- Clasificación multi-etiqueta de formularios 8-K en 12 categorías: acuerdo material (1.01), acuerdo terminado (1.02), adquisición o desinversión (2.01), resultados de beneficios (2.02), nueva deuda u obligación (2.03), venta no registrada de acciones (3.02), cambio de directivo (5.02), cambio de estatutos (5.03), votación de accionistas (5.07), divulgación Regulación FD (7.01), otros eventos (8.01) y cualquier otro ítem.
- Una misma entrada puede activar varias etiquetas simultáneamente (sigmoid independiente por etiqueta).
- Inferencia en inglés únicamente.
- Compatible con `text-embeddings-inference` y endpoints compatibles del Hub.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un clasificador puro.

## Casos de uso

- Indexación y búsqueda de formularios 8-K: etiquetar automáticamente el corpus de EDGAR para permitir filtros por tipo de evento (por ejemplo, "solo resultados de beneficios" o "solo cambios de directivo") en un buscador interno.
- Investigación en finanzas empíricas: construir series temporales de frecuencia de eventos materiales por empresa y sector a partir de la clasificación automática de miles de formularios.
- Monitorización de cartera: filtrar en tiempo real los 8-K de empresas seguidas y enrutar los relevantes (acuerdos materiales, cambios de directivo) a analistas humanos.
- Enrutamiento de alertas de cumplimiento: detectar formularios con etiquetas de cambio de directivo o cambio de estatutos para revisión prioritaria por parte de equipos legales.
- Generación de datasets etiquetados: usar el modelo como etiquetador débil para pre-anotar corpus y luego revisar manualmente una muestra, acelerando la creación de datasets propios.
- Evaluación de metodologías de clasificación: el propio autor lo publica como referencia reproducible para estudiar cómo se comportan clasificadores sobre datos financieros (incluye informe de errores y comparación con baseline TF-IDF).
- Detección de duplicados y agrupación de eventos: combinar las 12 probabilidades como vector de rasgos para agrupar formularios que describen el mismo tipo de evento.

## Benchmarks y rendimiento

Resultados publicados en el split de test (5.782 formularios de 2024 y 2025; intervalos de confianza del 95 % entre paréntesis):

| Conjunto | Macro F1 | Micro F1 |
|---|---|---|
| Todas las empresas | 0.837 (0.820-0.852) | 0.888 (0.882-0.894) |
| 1.226 formularios de empresas nunca vistas en entrenamiento | 0.803 (0.762-0.838) | 0.861 (0.849-0.876) |
| Baseline TF-IDF, todas las empresas | 0.799 (0.782-0.813) | 0.842 (0.836-0.848) |

F1 por etiqueta en test:

| Etiqueta | Formularios | F1 |
|---|---|---|
| Acuerdo material | 695 | 0.872 |
| Acuerdo terminado | 84 | 0.769 |
| Adquisición o desinversión | 47 | 0.591 |
| Resultados de beneficios | 1223 | 0.970 |
| Nueva deuda u obligación | 476 | 0.854 |
| Venta no registrada de acciones | 80 | 0.740 |
| Cambio de directivo | 1393 | 0.971 |
| Cambio de estatutos | 227 | 0.941 |
| Votación de accionistas | 594 | 0.995 |
| Divulgación Regulación FD | 1412 | 0.807 |
| Otros eventos | 1684 | 0.836 |
| Otro ítem | 125 | 0.692 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (tamaño del repo) y menos de 0,3 GB en fp16/bf16; al ser un encoder de 149,6 M de parámetros, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100). El entrenamiento original se hizo en Apple Silicon.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: `transformers` (con la cabeza de clasificación), `text-embeddings-inference`, endpoints compatibles del Hub, y el propio servidor del proyecto (`uv run filing-nlp serve --model artifacts/model`).
- Latencia y throughput estimados: no disponible en la información proporcionada (el autor remite a las notas de ejecución del repositorio).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| filing-nlp-8k-topics (este) | 149,6 M | 512 tokens efectivos | Clasificación multi-etiqueta de 8-K | Apache-2.0 | Hugging Face |
| Baseline TF-IDF del proyecto | no aplica (modelo estadístico) | no aplica | Clasificación multi-etiqueta de 8-K | MIT (código) | Repositorio del proyecto |
| ModernBERT-base (modelo base) | 149,6 M | 8.192 tokens | Encoder generalista, sin cabeza de clasificación | Apache-2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros clasificadores financieros especializados en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas reflejan los ítems que cada empresa decidió usar al presentar el formulario; una misma noticia puede encajar razonablemente en más de un ítem y algunas entradas de EDGAR son erróneas.
- El texto del cuerpo sigue conteniendo pistas sobre la etiqueta: eliminar encabezados y números de ítem no suprime todas las señales.
- El corpus cubre grandes empresas cotizadas en el momento de la recogida; faltan empresas que se redujeron, fusionaron o cerraron.
- Solo se lee el documento principal del formulario, no los anexos.
- Los umbrales y ajustes se compararon con una sola ejecución cada uno, por lo que diferencias pequeñas entre configuraciones tienen poco significado.
- El reentrenamiento no reproduce exactamente el modelo publicado: una repetición del mismo entrenamiento en el mismo Mac dio 0,849 de macro-F1 en validación frente a 0,856 del modelo publicado.
- No debe usarse para decisiones de trading o inversión, revisión legal o de cumplimiento, formularios distintos de 8-K ni otros idiomas.
- Las probabilidades de salida no son probabilidades exactas; el modelo indica de qué trata el formulario, no si la noticia es buena ni cuánto vale.
- Solo soporta inglés.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta: es un artefacto de investigación sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/broiisapro/filing-nlp-8k-topics
- Repositorio del proyecto: https://github.com/broiisapro/filing-nlp
- Notas de ejecución del entrenamiento: https://github.com/broiisapro/filing-nlp/blob/main/benchmarks/real-run.md
- Registro de evaluaciones en test: https://github.com/broiisapro/filing-nlp/blob/main/reports/test-evaluations.jsonl
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
