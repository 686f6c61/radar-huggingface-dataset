# Hani-al/arabicguard-arabic-fake-news

## Resumen

ArabicGuard Arabic Fake News es un modelo de clasificación de texto en árabe que etiqueta noticias como `REAL` o `FAKE`. Lo publica el usuario Hani-al en Hugging Face como una demostración inicial y documentada del proyecto ArabicGuard, y se apoya en el modelo base `AmrMohamed21/arabert-fake-news`, un ajuste fino de AraBERT v2 publicado por terceros.

El modelo resuelve una tarea concreta de verificación de credibilidad informativa en árabe: dado un titular o cuerpo de noticia, devuelve una etiqueta binaria de veracidad. Es relevante porque AraBERT v2 es un encoder preentrenado específicamente para árabe moderno estándar, y este ajuste ofrece una alternativa ligera (encoder, no generativa) para pipelines de moderación o triaje de contenidos en redacciones y plataformas.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos exactos de entrenamiento en la documentación proporcionada. La model card advierte explícitamente de que el resultado es una señal automática preliminar y no una verificación periodística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (AraBERT v2, ajuste fino para clasificación de secuencias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos compatibles con `transformers`, segun el ejemplo de uso de la model card) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de clasificación de secuencias sobre `AmrMohamed21/arabert-fake-news`, que a su vez se basa en AraBERT v2. AraBERT es una familia de encoders BERT preentrenados sobre corpus árabes; el ajuste añade una cabeza de clasificación para producir las etiquetas `REAL` y `FAKE`.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en clasificadores encoder). Tampoco se describen innovaciones técnicas específicas más allá del propio ajuste fino. La información disponible es insuficiente para caracterizar el proceso de entrenamiento con rigor.

## Capacidades

- Clasificación binaria de texto árabe en las etiquetas `REAL` y `FAKE`.
- Detección de credibilidad de noticias en árabe moderno estándar.
- Integración sencilla mediante `transformers.pipeline("text-classification")`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el modelo está etiquetado únicamente para árabe.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de contenidos en redacciones: el modelo puede preclasificar grandes volúmenes de noticias en árabe antes de la revisión humana, señalando los textos con mayor probabilidad de ser falsos para priorizar la verificación.
- Moderación en plataformas de noticias o foros árabes: se puede integrar en un pipeline que marque publicaciones sospechosas para revisión manual, usando la etiqueta `FAKE` como señal de alerta.
- Sistemas de alerta temprana de desinformación: combinado con fuentes de noticias en tiempo real, permite generar avisos preliminares sobre posibles bulos en árabe.
- Investigación en detección de desinformación: sirve como línea base reproducible para comparar con otros clasificadores entrenados sobre corpus árabes.
- Clasificación por lotes de archivos históricos: permite etiquetar corpus de noticias árabes almacenados para estudios de credibilidad o análisis de medios.
- Filtrado previo en agregadores de noticias: el modelo puede descartar o marcar elementos antes de mostrarlos en un feed, reduciendo la exposición a contenido dudoso.
- Prototipos educativos y demos: su uso mediante `pipeline` de `transformers` lo hace adecuado para talleres y demostraciones sobre clasificación de texto en árabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un encoder BERT de tamaño no especificado, la inferencia suele caber en GPU de consumo, pero no se confirma el tamaño exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable para un encoder BERT, aunque no se documenta.
- Opciones de despliegue: `transformers` (pipeline de clasificación de texto); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArabicGuard Arabic Fake News | no disponible | no disponible | Clasificacion binaria de noticias en arabe | Apache 2.0 | Hugging Face |
| AmrMohamed21/arabert-fake-news (modelo base) | no disponible | no disponible | Clasificacion de noticias falsas en arabe | no disponible | Hugging Face |
| AraBERT v2 | no disponible | no disponible | Encoder preentrenado en arabe (multitarea) | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la documentación proporcionada; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card advierte de que el resultado es una señal automática preliminar y no una verificación periodística: debe revisarse la fuente original antes de compartir o decidir.
- La calidad puede variar según el dialecto, el tema, la fecha de la noticia y su fuente.
- Riesgo de alucinación y de clasificación errónea no cuantificado: no se publican métricas de precisión, recall ni F1.
- Solo soporta árabe; no se documenta comportamiento en otros idiomas.
- No se documenta el dataset de entrenamiento ni posibles sesgos del mismo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `AmrMohamed21/arabert-fake-news`, cuya licencia no está documentada en la información disponible.
- El repositorio tiene 0 descargas y 1 like, lo que indica que es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hani-al/arabicguard-arabic-fake-news
- Modelo base: https://huggingface.co/AmrMohamed21/arabert-fake-news
