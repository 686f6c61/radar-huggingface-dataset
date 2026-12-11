# analystai-hq/chunk-furniture-mdeberta-v1

## Resumen

`chunk-furniture-mdeberta-v1` es un encoder de clasificación de texto de 278 millones de parámetros desarrollado por AnalystAI, afinado a partir de `microsoft/mdeberta-v3-base`. Su función es separar el "mobiliario" de documentos y páginas web (banners de cookies, menús de navegación, avisos legales, cabeceras, pies de página, bloques de copyright, índices) del contenido sustantivo, antes de indexar en un pipeline RAG o de pasarlo a un LLM para extracción. El problema que resuelve es concreto: el ruido estructural contamina los índices vectoriales y consume contexto y dinero en llamadas a modelos grandes.

El modelo se entrenó mediante destilación Soft-KL sobre particiones disjuntas a nivel de documento, con un escalado de temperatura ajustado en un conjunto retenido (`T = 0.5537`). Está pensado para funcionar dentro de una cascada de tres bandas (`furniture` / `content` / `escalate`) que resuelve localmente entre el 78% y el 92% de los fragmentos en CPU, con coste marginal nulo y latencia en torno a 51 ms por fragmento.

Su relevancia actual radica en que ofrece una alternativa calibrada y barata a las APIs de decisión en la nube (que el autor cifra en 50-136 USD por millón de llamadas y 250-450 ms de latencia de red), manteniendo una tasa de falsos borrados muy baja (0,05-0,22% de contenido real eliminado por error en el conjunto de test bloqueado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, atención desacoplada y embedding de posición mejorado), clasificación de secuencias |
| Parametros totales | 278.810.882 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se recomienda INT8; el autor indica cargar siempre en FP32 (`dtype=torch.float32`). Otras cuantizaciones: no disponible |
| Idiomas soportados | en, vi, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder multilingüe de la familia DeBERTa-v3, y se afina como clasificador binario de secuencias (furniture frente a content). La innovación principal no está en la arquitectura, sino en el procedimiento de destilación: se usó un modelo profesor (API de decisión en la nube o LLM de frontera) para registrar probabilidades suaves, y se destiló un encoder de 278M mediante Soft-KL sobre particiones disjuntas a nivel de documento, lo que evita fugas de información entre entrenamiento y evaluación.

Sobre el modelo destilado se aplicó un escalado de temperatura ajustado en un conjunto retenido (`T = 0.5537`), almacenado en `calibration.json`, que es imprescindible para que las probabilidades sean interpretables y las bandas de la cascada funcionen según lo documentado. El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; sí indica que el entrenamiento se realizó con su kit `analystai-hq/small-gate-kit` y que el modelo está diseñado para operar sobre texto plano procedente de PDF, OCR, Word o fragmentos web ya extraídos.

## Capacidades

- Clasificación binaria de fragmentos de texto en "furniture" (boilerplate) o "content" (contenido sustantivo), con probabilidad calibrada.
- Detección de banners de cookies, menús de navegación, avisos legales, cabeceras y pies de página, bloques de copyright e índices.
- Funcionamiento sobre texto plano de cualquier origen: PDF, OCR, documentos Word y fragmentos web tras extracción.
- Soporte multilingüe (inglés, vietnamita y otros idiomas cubiertos por el modelo base multilingüe).
- Inferencia en CPU con coste marginal nulo y latencia en torno a 51 ms por fragmento.
- Diseño para cascada de tres bandas (`furniture_min` / `content_max` / `escalate`), con umbrales configurables (0.85/0.15, 0.90/0.10, 0.95/0.10).
- No soporta tool calling, agentes, visión ni audio: es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Limpieza previa a indexación RAG: el modelo puntúa cada fragmento antes de generar embeddings, de modo que banners y menús no contaminen el índice vectorial ni recuperen resultados irrelevantes.
- Reducción de coste en pipelines con LLM: al eliminar el boilerplate antes de la extracción, se reduce el número de tokens enviados al modelo grande y, por tanto, el coste por documento.
- Procesamiento de documentación web multilingüe: al operar sobre texto plano y cubrir inglés y vietnamita, sirve para sitios con secciones en varios idiomas sin depender de selectores CSS ni del DOM.
- Extracción de contenido de PDF y OCR: al no depender de HTML, clasifica fragmentos de documentos escaneados o exportados donde las heurísticas de HTML no funcionan.
- Cascada con API de decisión en la nube: el modelo resuelve localmente la mayoría de fragmentos y solo escala la banda intermedia a un LLM o API de decisión, con un ahorro documentado del 77,6% en coste en el benchmark híbrido.
- Auditoría en sombra de calidad de datos: el kit incluye un shadow auditor que permite medir en producción cuántos borrados erróneos y cuántos boilerplates omitidos se producen antes de activar el filtro de forma definitiva.
- Enriquecimiento de datasets de entrenamiento: las probabilidades calibradas permiten etiquetar grandes volúmenes de fragmentos para construir datasets de limpieza o para alimentar la siguiente versión del modelo.

## Benchmarks y rendimiento

Conjunto de test bloqueado (5.000 fragmentos no vistos de 509 documentos no vistos, `T = 0.5537`): ROC-AUC 0.9921, exactitud global 96,18%, Brier 0,0285.

| Banda de cascada (`furniture_min / content_max`) | Resuelto localmente | Exactitud en resueltos | Contenido real borrado por error | Furniture omitido |
|---|---:|---:|---:|---:|
| 0.85 / 0.15 | 92,08% (4.604/5.000) | 98,59% | 9 (0,22%) | 56 |
| 0.90 / 0.10 | 90,34% (4.517/5.000) | 99,09% | 4 (0,10%) | 37 |
| 0.95 / 0.10 | 89,02% (4.451/5.000) | 99,12% | 2 (0,05%) | 37 |

Auditoría en sombra sobre producción (1.500 fragmentos no vistos de 47 documentos en vivo):

| Banda de cascada | Resuelto localmente | Exactitud en resueltos | Contenido real borrado por error | Furniture omitido |
|---|---:|---:|---:|---:|
| 0.85 / 0.15 | 83,8% (1.257/1.500) | 98,41% | 3 | 17 |
| 0.90 / 0.10 | 80,2% (1.203/1.500) | 98,75% | 0 | 15 |
| 0.95 / 0.10 | 78,5% (1.178/1.500) | 98,73% | 0 | 15 |

Benchmark público fuera de dominio (353 fragmentos web de 16 sitios, sin datos propietarios, evaluados contra un juez de frontera `anthropic/claude-sonnet-5.5`; 48,7% de furniture). ROC-AUC fuera de dominio zero-shot: 0,9664.

| Sistema | Cobertura | Exactitud | Borrados erróneos | Latencia media | Coste / 1M fragmentos |
|---|---:|---:|---:|---:|---:|
| Heurística de regex / longitud | 100,0% | 78,19% | 7 | 0,03 ms | 0,00 USD |
| `chunk-furniture-v1` (278M CPU, 50/50) | 100,0% | 79,89% | 2 | 51,0 ms | 0,00 USD |
| `chunk-furniture-v1` (banda 90/10) | 77,6% | 85,04% | 0 | 51,0 ms | 0,00 USD |
| `chunk-furniture-v1` (banda 95/05) | 68,6% | 87,60% | 0 | 51,0 ms | 0,00 USD |
| `openai/gpt-6-luna` (API, reasoning=none) | 100,0% | 86,69% | 2 | 1.993,9 ms | 22,75 USD |
| `anthropic/claude-haiku-5.5` (API) | 92,6% | 96,33% | 8 | 1.061,1 ms | 36,23 USD |
| `google/gemini-3.5-flash-lite` (API) | 100,0% | 93,77% | 11 | 1.179,7 ms | 63,59 USD |
| Híbrido (v1 a 90/10 + `claude-haiku-5.5` en el 22,4%) | 100,0% | 85,27% | 4 | 288,5 ms | 8,11 USD (-77,6%) |

Nota del autor: `claude-haiku-5.5` comparte familia con el juez `claude-sonnet-5.5` y devolvió 26 respuestas vacías (327/353 resueltos) en OpenRouter.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU en FP32, con latencia media de 51 ms por fragmento según el benchmark publicado.
- VRAM estimada: en FP32, los 278,8M de parámetros ocupan aproximadamente 1,1 GB de pesos; con activaciones y overhead de runtime, el consumo real es mayor pero no se especifica en la información disponible.
- GPU recomendadas: no disponible. El modelo está optimizado para CPU y el autor no documenta requisitos de GPU.
- GPU de consumo: no disponible; al ser un encoder de 278M, es previsible que quepa en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `AutoTokenizer`; el autor proporciona un sidecar FastAPI en `analystai-hq/small-gate-kit`.
- Cuantización: el autor advierte explícitamente de no aplicar INT8 a DeBERTa-v3; se debe cargar en FP32.
- Throughput: no disponible más allá de la latencia media por fragmento (51 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chunk-furniture-mdeberta-v1` | 278,8M | No disponible | Clasificador de boilerplate calibrado, CPU | MIT | Hugging Face |
| `trafilatura` | No disponible (herramienta, no modelo) | No aplica | Extracción de contenido desde HTML | No disponible | Open source |
| `openai/gpt-6-luna` | No disponible | No disponible | LLM de propósito general vía API | Propietaria | API |
| `anthropic/claude-haiku-5.5` | No disponible | No disponible | LLM de propósito general vía API | Propietaria | API |
| `google/gemini-3.5-flash-lite` | No disponible | No disponible | LLM de propósito general vía API | Propietaria | API |

El autor indica que para eliminar HTML crudo en inglés conviene usar `trafilatura`; este modelo aporta valor sobre texto plano de cualquier origen y con una red de seguridad calibrada (0 borrados erróneos en la banda 90/10 de producción).

## Limitaciones y advertencias

- Es un clasificador binario de fragmentos, no un modelo generativo: no responde preguntas, no genera código ni razona de forma multi-paso.
- Requiere cargarse en FP32 y aplicar la temperatura `T = 0.5537` de `calibration.json`; sin ella, las probabilidades no son calibradas y las bandas de la cascada pierden su significado.
- No se debe cuantizar a INT8 según la advertencia del autor.
- La cobertura de idiomas es limitada en la práctica: el autor declara en, vi y multilingual, pero no hay evaluación publicada por idioma.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de falsos positivos (borrar contenido real) y falsos negativos (dejar pasar boilerplate): en la banda 90/10 del test bloqueado se borraron 4 fragmentos reales y se omitieron 37 de furniture.
- El rendimiento fuera de dominio cae respecto al dominio: ROC-AUC 0,9664 frente a 0,9921.
- La evaluación pública se hizo con un juez de frontera de la misma familia que uno de los sistemas comparados, lo que puede introducir sesgo en la comparación.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `microsoft/mdeberta-v3-base`.
- El modelo tiene 18 descargas y 0 likes en el momento de la consulta: validación externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/analystai-hq/chunk-furniture-mdeberta-v1
- Repositorio del kit (trainer, sidecar FastAPI, shadow auditor): https://github.com/analystai-hq/small-gate-kit
- Benchmarks reproducibles: https://github.com/analystai-hq/small-gate-kit/tree/main/benchmarks
- AnalystAI: https://analystai.ai
- ANA Studio: https://anastudio.co
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
