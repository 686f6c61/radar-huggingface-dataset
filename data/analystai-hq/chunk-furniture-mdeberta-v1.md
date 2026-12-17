# analystai-hq/chunk-furniture-mdeberta-v1

## Resumen

`chunk-furniture-mdeberta-v1` es un clasificador de texto de 278 millones de parámetros desarrollado por AnalystAI a partir de `microsoft/mdeberta-v3-base`. Su tarea es separar el "mobiliario" de documento o web (banners de cookies, menús de navegación, avisos legales, cabeceras y pies, bloques de copyright, índices) del contenido sustantivo, antes de indexar en un pipeline RAG o de alimentar a un LLM de extracción.

El modelo está calibrado con Temperature Scaling (T = 0,5537) y se ha destilado mediante Soft-KL sobre particiones disjuntas de documentos. Su diseño apunta a una cascada de tres vías (`furniture` / `content` / `escalate`) ejecutable íntegramente en CPU con coste marginal cero, de modo que solo la banda incierta se derive a una API de decisión en la nube. Es relevante ahora porque el coste de filtrar ruido en pipelines RAG a escala es un cuello de botella real: las APIs de decisión dedicadas cobran entre 50 y 136 dólares por millón de llamadas y añaden 250-450 ms de latencia de red.

El modelo se distribuye en formato safetensors con licencia MIT, soporta inglés, vietnamita y multilingüe, y está pensado para ejecutarse en CPU (unos 51 ms por chunk según el autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 / mDeBERTa-v3 (encoder transformer, base) |
| Parámetros totales | 278.810.882 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos safetensors en precisión completa; el autor menciona ejecución en CPU) |
| Idiomas soportados | inglés, vietnamita, multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,1 GB |
| Modelo base | `microsoft/mdeberta-v3-base` |
| Pipeline | text-classification |
| Métricas declaradas | ROC-AUC, accuracy |
| Calibración | Temperature Scaling con T = 0,5537 (held-out) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v2 de tamaño base (278M parámetros) inicializado desde `microsoft/mdeberta-v3-base` y ajustado como clasificador binario de dos clases (furniture frente a content). El autor indica que el entrenamiento se realizó mediante destilación Soft-KL desde un profesor (API de decisión en la nube o LLM de frontera) sobre particiones de documentos disjuntas, con una etapa posterior de Temperature Scaling ajustada sobre un conjunto de validación separado para obtener probabilidades calibradas.

La innovación técnica principal no está en la arquitectura, sino en el patrón de despliegue: el modelo no decide de forma binaria, sino que emite una probabilidad que se interpreta con dos umbrales (`furniture_min` y `content_max`) para formar una banda de escalado. Los chunks fuera de la banda se resuelven localmente; los de la banda intermedia se envían a un sistema superior. El autor lo describe como una cascada Teacher-to-Student en la que los casos escalados retroalimentan el conjunto de entrenamiento de la siguiente versión. El código de entrenamiento, el sidecar FastAPI y el auditor en sombra están publicados en el repositorio `analystai-hq/small-gate-kit`.

## Capacidades

- Clasificación binaria de chunks de texto plano en dos categorías: mobiliario (boilerplate) y contenido sustantivo.
- Detección de banners de cookies, menús de navegación, avisos legales, cabeceras, pies de página, bloques de copyright, índices y shells de documentación.
- Salida de probabilidad calibrada, apta para umbralización en cascada con bandas de escalado.
- Funciona sobre texto plano extraído de cualquier fuente (PDF, OCR, Word, HTML post-extracción), sin depender de etiquetas del DOM.
- Ejecución en CPU con latencia del orden de 51 ms por chunk (según el autor) y coste marginal cero.
- Soporte multilingüe declarado (inglés, vietnamita, multilingüe).
- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni soporta agentes.

## Casos de uso

- Filtrado previo al indexado RAG: antes de trocear e indexar documentos en un almacén vectorial, el modelo elimina chunks de mobiliario para que las recuperaciones no devuelvan banners de cookies o menús de navegación. Su calibración permite fijar un umbral conservador con cero borrados erróneos en la banda resuelta localmente.
- Limpieza de corpus web post-extracción: cuando el extractor HTML ya se ha ejecutado pero quedan restos de navegación o avisos legales en el texto, el modelo actúa sobre texto plano sin necesitar el DOM, lo que cubre huecos que `trafilatura` no resuelve en PDF u OCR.
- Tubería de extracción con LLM: reducir el número de tokens enviados a un LLM de extracción descartando chunks de mobiliario antes de la llamada, con impacto directo en coste y en ventana de contexto consumida.
- Auditoría en sombra de pipelines existentes: el autor publica un auditor que compara las decisiones del modelo con las de un sistema superior sobre tráfico real, permitiendo medir falsos borrados antes de activar el filtrado en producción.
- Procesamiento de documentación técnica multilingüe: sitios con shells de navegación repetidos (docs, API reference, pricing, sign in) en inglés y vietnamita, donde el modelo separa la estructura del contenido real.
- Cascada híbrida con API en la nube: resolver localmente el 77-90% de los chunks y escalar solo la banda incierta a un modelo de frontera, reduciendo el coste por millón de chunks en torno a un 77,6% según la comparativa del autor.
- Clasificación de chunks en entornos sin GPU: despliegue en contenedores CPU o sidecars FastAPI donde no hay acelerador disponible y la latencia de red a una API externa es inaceptable.

## Benchmarks y rendimiento

Conjunto de test bloqueado (5.000 chunks no vistos de 509 documentos no vistos, T = 0,5537):

- ROC-AUC: 0,9921
- Accuracy global: 96,18% (Brier = 0,0285)

| Banda de cascada (`furniture_min` / `content_max`) | Resuelto localmente | Accuracy en resuelto | Contenido real borrado por error | Mobiliario no detectado |
|---|---:|---:|---:|---:|
| 0,85 / 0,15 | 92,08% (4.604 / 5.000) | 98,59% | 9 (0,22%) | 56 |
| 0,90 / 0,10 | 90,34% (4.517 / 5.000) | 99,09% | 4 (0,10%) | 37 |
| 0,95 / 0,10 | 89,02% (4.451 / 5.000) | 99,12% | 2 (0,05%) | 37 |

Auditoría en sombra sobre producción (1.500 chunks no vistos de 47 documentos en vivo):

| Banda de cascada | Resuelto localmente | Accuracy en resuelto | Contenido real borrado por error | Mobiliario no detectado |
|---|---:|---:|---:|---:|
| 0,85 / 0,15 | 83,8% (1.257 / 1.500) | 98,41% | 3 | 17 |
| 0,90 / 0,10 | 80,2% (1.203 / 1.500) | 98,75% | 0 | 15 |
| 0,95 / 0,10 | 78,5% (1.178 / 1.500) | 98,73% | 0 | 15 |

Benchmark público fuera de dominio (353 chunks web públicos de 16 sitios, juez independiente `anthropic/claude-sonnet-5.5`, 48,7% mobiliario):

- ROC-AUC zero-shot fuera de dominio: 0,9664 (frente a 0,9921 en dominio)

| Sistema | Cobertura | Accuracy | Borrados erróneos | Latencia media | Coste / 1M chunks |
|---|---:|---:|---:|---:|---:|
| Heurística de regex / longitud | 100,0% | 78,19% | 7 | 0,03 ms | 0,00 $ |
| `chunk-furniture-v1` (278M CPU, 50/50) | 100,0% | 79,89% | 2 | 51,0 ms | 0,00 $ |
| `chunk-furniture-v1` (banda 90/10) | 77,6% | 85,04% | 0 | 51,0 ms | 0,00 $ |
| `chunk-furniture-v1` (banda 95/05) | 68,6% | 87,60% | 0 | 51,0 ms | 0,00 $ |
| `openai/gpt-6-luna` (API en vivo, reasoning=none) | 100,0% | 86,69% | 2 | 1.993,9 ms | 22,75 $ |
| `anthropic/claude-haiku-5.5` (API en vivo) | 92,6% | 96,33% | 8 | 1.061,1 ms | 36,23 $ |
| `google/gemini-3.5-flash-lite` (API en vivo) | 100,0% | 93,77% | 11 | 1.179,7 ms | 63,59 $ |
| Híbrido (`v1` a 90/10 + `claude-haiku-5.5` en 22,4%) | 100,0% | 85,27% | 4 | 288,5 ms | 8,11 $ (-77,6%) |

Nota del autor: `claude-haiku-5.5` comparte familia con el juez `claude-sonnet-5.5` y devolvió 26 respuestas vacías (327/353 resueltos) en OpenRouter.

Benchmark independiente de ScrapingHub (Zyte) Article Extraction (181 páginas, 2.697 chunks de texto plano, evaluador oficial de 4-gram shingles, 22,8 ms/chunk en M2 Pro): la tabla aparece truncada en la información disponible y no se pueden leer los valores de F1, precisión y recall.

## Requisitos de hardware

- VRAM estimada: al ser un encoder de 278M parámetros en safetensors (aproximadamente 1,1 GB de pesos en fp32), la inferencia en fp32 requiere del orden de 1,5-2 GB de memoria; en fp16 o bf16 baja a menos de 1 GB.
- GPU recomendadas: no requiere GPU. El autor lo posiciona explícitamente como modelo de inferencia en CPU. En caso de usar GPU, cualquier tarjeta con 2 GB o más es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, aunque el diseño apunta a CPU.
- Opciones de despliegue: el autor publica un sidecar FastAPI en `analystai-hq/small-gate-kit`. Al ser un modelo safetensors de la familia DeBERTa, es compatible con los runners estándar de Hugging Face (transformers, Text Embeddings Inference). No se menciona soporte de llama.cpp ni Ollama, que no aplican a este tipo de encoder.
- Latencia y throughput: 51,0 ms por chunk en CPU según la comparativa del autor; 22,8 ms/chunk en un Apple M2 Pro en el benchmark de ScrapingHub. El throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chunk-furniture-mdeberta-v1` | Encoder clasificador | 278M | no disponible | ROC-AUC 0,9921 en dominio; 0,9664 fuera de dominio | MIT | Hugging Face |
| `microsoft/mdeberta-v3-base` | Encoder base | 278M | no disponible | Modelo base sin ajuste para esta tarea | MIT | Hugging Face |
| `trafilatura` | Extractor HTML por reglas | no aplica | no aplica | No comparable directamente: opera sobre HTML con DOM, no sobre texto plano | Apache 2.0 (según el proyecto) | PyPI / GitHub |
| APIs de decisión en la nube (`gemini-decision-1`, `pplx-decider`) | Servicio gestionado | no disponible | no disponible | 50-136 $ por 1M llamadas, 250-450 ms de red | Propietaria | API comercial |

El autor señala que `trafilatura` es la alternativa adecuada para eliminar HTML en inglés, mientras que este modelo cubre texto plano de cualquier fuente (PDF, OCR, Word) y sitios multilingües, con una red de seguridad calibrada.

## Limitaciones y advertencias

- Es un clasificador binario: no genera texto ni extrae contenido, solo etiqueta chunks.
- El rendimiento fuera de dominio cae de forma apreciable: ROC-AUC 0,9664 frente a 0,9921 en dominio, y la accuracy en la banda resuelta localmente baja al 85,04% (banda 90/10) en el benchmark público.
- En la auditoría de producción, la banda 90/10 dejó 15 chunks de mobiliario sin detectar de 1.500; el filtrado no es exhaustivo.
- El modelo está entrenado sobre chunks de texto plano; su comportamiento con HTML crudo o con etiquetas DOM no está evaluado y el autor recomienda no usarlo para eso.
- Los idiomas declarados son inglés, vietnamita y multilingüe, pero no se publican métricas desglosadas por idioma; el rendimiento en idiomas distintos del inglés no está cuantificado.
- La evaluación fuera de dominio usa un juez LLM (`claude-sonnet-5.5`) como referencia, lo que introduce dependencia del criterio del juez; el propio autor advierte de que `claude-haiku-5.5` comparte familia con el juez.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `microsoft/mdeberta-v3-base` tiene su propia licencia que conviene verificar antes de redistribuir.
- El repositorio tiene 54 descargas y 0 likes en el momento de la consulta: es un modelo reciente con validación externa limitada.
- La longitud de contexto no está documentada; para chunks muy largos habrá que trocear antes de clasificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/analystai-hq/chunk-furniture-mdeberta-v1
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio de código, trainer, sidecar FastAPI y auditor: https://github.com/analystai-hq/small-gate-kit
- Benchmarks del repositorio: https://github.com/analystai-hq/small-gate-kit/tree/main/benchmarks
- Script de evaluación ScrapingHub: https://github.com/analystai-hq/small-gate-kit/blob/main/benchmarks/eval_scrapinghub.py
- Benchmark de ScrapingHub Article Extraction: https://github.com/scrapinghub/article-extraction-benchmark
- AnalystAI: https://analystai.ai
- ANA Studio: https://anastudio.co
