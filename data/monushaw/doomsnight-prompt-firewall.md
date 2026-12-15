# monushaw/doomsnight-prompt-firewall

## Resumen

`monushaw/doomsnight-prompt-firewall` es un modelo de clasificación de texto publicado en Hugging Face por el usuario monushaw. Los metadatos del Hub indican que se trata de una variante de DistilBERT con 66.955.010 parámetros en pesos completos, empaquetada en safetensors y con un tamaño de repositorio de 0,3 GB. El pipeline declarado es `text-classification`, lo que sugiere un uso orientado a etiquetar entradas de texto, presumiblemente para filtrar o detectar prompts maliciosos, dado el nombre del repositorio.

El modelo es relevante únicamente como artefacto experimental: no tiene descargas ni likes, la model card es la plantilla automática de Hugging Face sin rellenar y no se declara licencia ni idiomas soportados. No hay información pública sobre el conjunto de datos de entrenamiento, el procedimiento de ajuste ni métricas de evaluación, por lo que cualquier uso en producción requeriría una validación independiente por parte del equipo adoptante.

La ficha se redacta con la información disponible en el Hub y en la model card; todo dato ausente se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, según el tag `distilbert`) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estándar trabaja con 512 tokens, pero no se confirma en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,3 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creación | 2026-12-15 |
| Fecha de actualización | 2026-12-15 |

## Arquitectura y entrenamiento

Los tags del Hub identifican el modelo como `distilbert`, un transformer encoder derivado de BERT mediante destilación de conocimiento. El recuento de parámetros (66.955.010) es coherente con una cabeza de clasificación añadida sobre un backbone DistilBERT, aunque no se especifica el número de etiquetas ni la dimensión de la capa de salida. El repositorio ocupa 0,3 GB, lo que encaja con pesos en precisión completa o mixta para ese número de parámetros.

No hay información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos, el uso de RLHF/DPO ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card es la plantilla automática de Hugging Face y todos los campos de detalles, datos de entrenamiento y evaluación aparecen como "[More Information Needed]". El único enlace técnico presente en los metadatos es la referencia al artículo `arxiv:1910.09700`, que corresponde al calculador de impacto medioambiental de Lacoste et al. y no a un paper del modelo.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que la salida esperada es una o varias etiquetas con puntuaciones de confianza.
- Filtrado de prompts: el nombre del repositorio (`prompt-firewall`) sugiere un uso previsto como cortafuegos de prompts, es decir, clasificar entradas de usuario para detectar intentos de inyección, jailbreak o contenido no permitido.
- Generación de texto: no disponible; el modelo es un encoder de clasificación, no un modelo generativo.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Cortafuegos de prompts en una API de LLM: el modelo se colocaría como paso previo a un modelo generativo para clasificar cada prompt entrante y bloquear aquellos etiquetados como maliciosos. Es adecuado por su tamaño reducido (0,3 GB) y su pipeline de clasificación, aunque requeriría validar la tasa de falsos positivos y negativos antes de producción.
- Moderación de contenido en foros o comentarios: se usaría para etiquetar mensajes de usuario en tiempo real; al ser un encoder pequeño, la latencia por petición sería baja en GPU consumer, pero no hay datos de throughput publicados.
- Enrutado de consultas en un sistema RAG: clasificar la intención o la peligrosidad de una consulta antes de decidir si se recupera documentación o se rechaza; encaja con un clasificador de texto corto.
- Filtrado de entradas en pipelines de datos: descartar muestras tóxicas o sospechosas en un proceso batch de limpieza de corpus; el tamaño del modelo permite procesar grandes volúmenes en una sola GPU.
- Detección de intentos de fuga de system prompt: clasificar prompts que intentan extraer instrucciones del sistema; el nombre del repositorio apunta a este escenario, pero no hay métricas que lo respalden.
- Prototipado de investigación en seguridad de LLM: servir como línea base para comparar clasificadores de prompts maliciosos; su licencia no declarada es un caveat importante para publicar resultados derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación con datos y los metadatos del Hub no aportan métricas (accuracy, F1, precision, recall) ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: con 66.955.010 parámetros, en fp32 los pesos ocupan aproximadamente 0,27 GB; en fp16, unos 0,13 GB. Sumando activaciones y overhead de runtime, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU para cargas moderadas. No se requieren A100 ni H100.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (librería declarada), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`). No se declara soporte de GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; no hay datos publicados.

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas concretas, ya que no se declaran métricas ni detalles de entrenamiento. A modo orientativo, se compara con clasificadores genéricos de la familia DistilBERT/BERT, sin datos de rendimiento del modelo evaluado:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| monushaw/doomsnight-prompt-firewall | 66.955.010 | no disponible | no disponible | Hugging Face (0 descargas) |
| distilbert-base-uncased (referencia de familia) | ~66 M | 512 tokens | Apache 2.0 | Hugging Face |
| bert-base-uncased (referencia de familia) | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |

La comparación de rendimiento no está disponible porque el modelo evaluado no publica métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay información sobre el dataset de entrenamiento ni sobre sesgos evaluados.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas (falsos positivos y falsos negativos) sin métricas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no se declara ningún idioma soportado; el contexto máximo no está confirmado en la información proporcionada.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir permiso de uso comercial. Es un bloqueo importante para producción.
- Model card vacía: todos los campos relevantes (desarrollador, tipo de modelo, datos de entrenamiento, evaluación, uso fuera de alcance) aparecen como "[More Information Needed]".
- Sin validación externa: 0 descargas y 0 likes indican que el modelo no ha sido probado por la comunidad; no hay evidencia de calidad.
- Fecha de creación futura en los metadatos (2026-12-15): conviene verificar la integridad del repositorio antes de adoptarlo.
- Uso en producción: requiere evaluación propia con un conjunto etiquetado del dominio objetivo antes de cualquier despliegue como cortafuegos.

## Enlaces

- Hugging Face: https://huggingface.co/monushaw/doomsnight-prompt-firewall
- Artículo referenciado en los tags (calculador de impacto medioambiental, no paper del modelo): https://arxiv.org/abs/1910.09700
- Calculador de impacto ML: https://mlco2.github.io/impact#compute
