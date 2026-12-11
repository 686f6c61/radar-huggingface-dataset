# Coldstack/coldvoice-check-large-v1.1

## Resumen

ColdVoice Check Large v1.1 es un clasificador de texto de 395,8 millones de parámetros desarrollado por ColdStack, pensado para detectar escritura generada por IA y texto procesado por herramientas comerciales de paráfrasis (humanizers). Se construye mediante ajuste fino sobre answerdotai/ModernBERT-large, la variante grande de la familia ModernBERT, y se distribuye con licencia Apache-2.0. El modelo resuelve un problema concreto: separar prosa humana real (incluidos transcritos de habla y ensayos de hablantes no nativos de inglés) de texto sintético moderno, con un umbral de calibración orientado a minimizar falsos positivos sobre humanos.

La propuesta diferencial es la calibración agresiva contra falsos positivos: el autor reporta una tasa de falsos positivos del 0,18 % sobre 2.236 documentos humanos no vistos y del 0,00 % sobre transcritos de habla y ensayos no nativos. Frente a detectores comerciales, el modelo declara una recall del 100 % sobre texto de modelos frontera de diciembre de 2026 y tasas superiores al 90 % frente a herramientas de humanización como StealthGPT, UndetectedGPT o Rephrasy.

Es relevante ahora porque la detección de texto sintético se ha vuelto un problema operativo en entornos educativos, editoriales y de moderación de contenido, y porque el modelo puede ejecutarse en infraestructura propia sin depender de APIs de terceros. Su ventana de contexto efectiva es de 768 tokens por llamada, con una única salida logit calibrada mediante temperature scaling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large, bidireccional con attention linear) |
| Parametros totales | 395.832.321 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens por inferencia (truncation, max_length=768) |
| Tipos de cuantizacion | No disponible en la model card del modelo principal; existe una variante companion INT8 ONNX de 32,71 MB (coldvoice-check-browser-v2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); variante companion en ONNX INT8 y adaptador GGUF |
| Tarea | Text classification (clasificación binaria AI/humano con logit único) |
| Modelo base | answerdotai/ModernBERT-large |
| Tamano del repo | 1,6 GB |
| Descargas | 54 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de ModernBERT-large, un encoder transformer bidireccional que incorpora attention linear y rota (RoPE) para extender el contexto de forma eficiente frente a BERT clásico. La cabeza de clasificación produce un único logit que, tras aplicar temperature scaling con temperatura 2,630832, se transforma en una probabilidad calibrada de escritura sintética mediante sigmoid. El tokenizer trunca a 768 tokens, por lo que documentos más largos deben evaluarse por párrafos o fragmentos.

El entrenamiento se apoya en un conjunto de calibración y evaluación verificado por hash normalizado de documento, con cero solapamiento entre splits. El autor reporta evaluación sobre 5.124 documentos no vistos que cubren 10 dominios humanos previos a 2022, texto de modelos frontera de diciembre de 2026, 10 herramientas comerciales de humanización y ensayos ELLIPSE de hablantes no nativos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplicable en un clasificador, pero no se confirma el proceso de ajuste). La innovación destacable es la calibración por umbral (tau_high = 0,935021) y la recomendación de puntuar documento completo y párrafo a párrafo para detectar inserciones puntuales de IA.

## Capacidades

- Clasificación binaria de texto como humano o generado por IA, con probabilidad calibrada.
- Detección de texto de modelos frontera recientes (diciembre de 2026) con recall declarado del 100 % en la muestra evaluada.
- Detección de paráfrasis producidas por herramientas comerciales de humanización (StealthGPT, UndetectedGPT, Rephrasy, entre otras).
- Detección a nivel de párrafo para documentos mixtos (por ejemplo, un párrafo de IA enterrado en un ensayo humano).
- Robustez calibrada frente a transcritos de habla y ensayos de hablantes no nativos de inglés.
- Salida de un único logit compatible con pipelines de text-classification de transformers y con Text Embeddings Inference (endpoints_compatible).
- No soporta tool calling, function calling, agentes ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de contenido en plataformas: integrar el modelo en un pipeline de revisión que puntúe envíos de usuarios y derive a revisión humana los que superen el umbral tau_high, aprovechando su baja tasa de falsos positivos para no penalizar a autores reales.
- Verificación editorial: comprobar la originalidad de manuscritos o artículos antes de publicación, puntuando párrafo a párrafo para localizar secciones sospechosas dentro de textos mayoritariamente humanos.
- Integridad académica asistida: usar el modelo como señal preliminar en flujos de revisión docente, siempre acompañado de revisión humana y nunca como evidencia única, dado el aviso epistémico del propio autor.
- Detección de reescritura por humanizers: identificar texto que ha pasado por herramientas de paráfrasis comerciales, un caso que los detectores genéricos suelen fallar, gracias a su recall declarado superior al 90 % en esos benchmarks.
- Procesamiento por lotes en infraestructura propia: desplegar el modelo con Text Embeddings Inference o transformers en servidores propios para clasificar grandes volúmenes de documentos sin enviar datos a APIs de terceros.
- Filtrado de datos para entrenamiento: descartar muestras sintéticas de un corpus antes de usarlo para entrenar otros modelos, aprovechando la calibración y el umbral configurable.
- Detección en navegador: usar la variante companion INT8 ONNX (coldvoice-check-browser-v2) para clasificación local en el cliente sin coste de servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre holdout no visto (5.124 documentos, verificado por hash):

| Conjunto de evaluacion | Documentos | Resultado |
|---|---|---|
| AUROC en holdout multi-dominio bloqueado (10 dominios humanos pre-2022 + IA) | 4.261 | 0,99905 AUROC (99,34 % balanced accuracy) |
| Tasa de falsos positivos humanos (>= tau_high = 0,935) | 2.236 | 0,18 % (4 / 2.236) |
| FPR en transcritos de habla humana (pre-2022) | 336 | 0,00 % (0 / 336) |
| FPR en ensayos ELLIPSE de no nativos (pre-2022) | 500 | 0,00 % (0 / 500) |
| Recall sobre IA frontera cruda (dic. 2026) | 33 | 100,0 % |
| 10 humanizers comerciales (dic. 2026), umbral >= 0,50 / >= 0,935 | 330 | 96,7 % / 90,3 % estricto |
| StealthGPT (dic. 2026) | 33 | 97,0 % (vs. Pangram 20,4 %, GPTZero 38,6 %) |
| UndetectedGPT (dic. 2026) | 33 | 90,9 % (vs. Pangram 15,6 %, GPTZero 28,2 %) |
| Rephrasy (dic. 2026) | 33 | 90,9 % (vs. Pangram 3,0 %) |
| Ensayos mixtos de 5 párrafos (4 humanos + 1 IA), nivel párrafo | 25 | 92,0 % recall estricto (84,0 % pinpoint exacto; 0,8 % FPR en párrafos humanos) |

Las cifras de detectores comerciales se citan del benchmark público independiente AI Humanizer Benchmark (CC-BY-4.0, ciclo de diciembre de 2026). No se han publicado resultados en benchmarks académicos estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos; en fp16, alrededor de 0,8 GB; en int8, en torno a 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 o incluso iGPU con suficiente memoria compartida.
- Despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (endpoints_compatible), ONNX Runtime para la variante browser, y exportación a GGUF/llama.cpp para la variante companion.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 395M parámetros y 768 tokens, se espera inferencia de milisegundos por documento en GPU moderna, pero no se confirma con cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Check Large v1.1 | 395,8 M | 768 tokens | Detección de IA calibrada contra humanizers | Apache-2.0 | Hugging Face, pesos abiertos |
| Detectores comerciales (Pangram, GPTZero) | No disponible | No disponible | Detección de IA vía API | Propietaria | Solo API, sin pesos |
| ModernBERT-large (base) | 395 M | 8.192 tokens | Encoder genérico | Apache-2.0 | Hugging Face |

La comparación directa con detectores comerciales solo es posible a través de las cifras del benchmark citado por el autor (StealthGPT, UndetectedGPT, Rephrasy, Pangram, GPTZero), donde ColdVoice declara ventajas sustanciales de recall. No se dispone de comparación con otros detectores open source en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que las salidas son señales probabilísticas de escritura, no prueba de autoría, y que no deben usarse como evidencia única en decisiones académicas, legales o laborales.
- Solo soporta inglés; su rendimiento en otros idiomas no está evaluado.
- Contexto efectivo de 768 tokens por inferencia: documentos largos requieren fragmentación y agregación de puntuaciones.
- Riesgo de falsos positivos sobre textos humanos atípicos no representados en el conjunto de calibración (por ejemplo, registros muy formales o traducciones).
- Riesgo de falsos negativos frente a modelos de IA posteriores a diciembre de 2026 o humanizers no cubiertos por el benchmark.
- Las métricas declaradas provienen del propio autor y de un benchmark citado; no se han replicado de forma independiente en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el NOTICE incluye términos de atribución y marca registrada que deben revisarse.
- No es un modelo generativo: no puede explicar por qué clasifica un texto como IA, solo devuelve un logit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coldstack/coldvoice-check-large-v1.1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Companion en navegador (INT8 ONNX): https://huggingface.co/Coldstack/coldvoice-check-browser-v2
- Demo en vivo: https://coldstack.dev/check/
- Adaptador rewriter (GGUF): https://huggingface.co/Coldstack/coldvoice-rewrite-v2-9b
- Sitio de ColdStack: https://coldstack.dev
- ColdVoice: https://coldstack.dev/voice
- Repositorio GitHub: https://github.com/coldstack-dev/coldstack
