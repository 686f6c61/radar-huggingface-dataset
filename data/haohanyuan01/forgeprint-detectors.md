# HaohanYuan01/ForgePrint-detectors

## Resumen

ForgePrint-detectors es un conjunto de clasificadores de autoría de texto publicados por HaohanYuan01 como material de auditoría del artículo *Forging LLM Authorship Fingerprints with Targeted Rewriting* (arXiv:2609.38831). El repositorio agrupa cuatro detectores independientes entrenados con arquitecturas distintas (RoBERTa-base, DeBERTa-v3-base, GPT-2 con cabeza de clasificación y un SVM lineal sobre características TF-IDF) que predicen, dado un texto en inglés, cuál de cuatro modelos lo generó: Gemini, Claude, Grok o GPT.

El paquete incluye además `roberta-3detector`, un detector posterior entrenado de forma simultánea sobre tres corpus (CNN/DailyMail, ASQA y UltraChat) que alcanza un 87,4 % de exactitud combinada sobre 2.396 pasajes de test. La suite principal de cuatro clasificadores obtiene un 85,9 % de exactitud media (`mean4`) sobre resúmenes sin modificar. El objetivo declarado no es ofrecer un detector de producción, sino proporcionar una línea base reproducible para investigar señales de procedencia y demostrar que la atribución basada en estilo superficial no sobrevive a reescrituras dirigidas.

El repositorio ocupa 2,2 GB y se distribuye bajo licencia MIT. Todos los componentes son modelos de clasificación de texto en inglés, no generativos, y se cargan mediante la librería `transformers` o el paquete propio `forgeprint`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cuatro clasificadores: RoBERTa-base, DeBERTa-v3-base, GPT-2 con cabeza de clasificación y SVM lineal sobre TF-IDF; más `roberta-3detector` (RoBERTa-base) |
| Parametros totales | No disponible (no se detalla el recuento por componente; tamaños en disco: RoBERTa 476 MB, DeBERTa 704 MB, GPT-2 475 MB, TF-IDF+SVM 14 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de los modelos base: 512 tokens en RoBERTa-base y DeBERTa-v3-base, 1024 en GPT-2) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original; el componente TF-IDF/SVM se sirve como joblib) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (componentes transformer), joblib (componente TF-IDF/SVM) |

## Arquitectura y entrenamiento

La suite principal combina cuatro enfoques heterogéneos para reducir la dependencia de un único sesgo arquitectónico. RoBERTa-base y DeBERTa-v3-base se ajustan como clasificadores de secuencia con cuatro etiquetas en el orden Gemini, Claude, Grok, GPT. GPT-2 se adapta añadiendo una cabeza de clasificación sobre su representación final. El cuarto miembro es un pipeline clásico: vectorización TF-IDF seguida de un SVM lineal, que aporta una señal léxica de muy bajo coste (14 MB frente a los cientos de MB de los transformers).

El entrenamiento se realizó sobre un split de CNN/DailyMail disjunto del conjunto de test reportado en el artículo, y el ataque de reescritura descrito en el paper nunca consulta a estos clasificadores, lo que garantiza que la evaluación de transferencia sea limpia. La puntuación agregada `mean4` promedia los cuatro clasificadores sin ponderación. DeBERTa-v3 se entrenó con el tokenizador lento; el cargador del paquete `forgeprint` lo tiene en cuenta, ya que usar el tokenizador rápido altera los `input_ids`.

`roberta-3detector` es un modelo posterior e independiente, no incluido en las cifras del artículo, entrenado simultáneamente sobre CNN/DailyMail, ASQA y UltraChat para mejorar la generalización entre formatos (resumen, QA y conversación). Sobre 2.396 pasajes de test combinados (599 por modelo fuente) obtiene 0,874 de exactitud global, con recall por modelo de 0,815 para Gemini, 0,985 para Claude, 0,790 para Grok y 0,907 para GPT.

## Capacidades

- Clasificación de autoría: predice cuál de los cuatro modelos (Gemini, Claude, Grok, GPT) generó un texto en inglés.
- Detección de procedencia multiformato con `roberta-3detector`: funciona sobre resúmenes, respuestas de QA y conversaciones.
- Salida por componente: el paquete `forgeprint` devuelve predicciones separadas para `roberta`, `deberta`, `gpt2` y `tfidf`, permitiendo analizar el acuerdo entre clasificadores.
- Evaluación de robustez frente a reescritura: sirve como línea base para medir si una reescritura dirigida transfiere o no la atribución.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; es exclusivamente un clasificador.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Auditoría de investigación en atribución de autoría: usar la suite como referencia reproducible para comparar nuevas señales de procedencia contra una línea base conocida (85,9 % en `mean4` sobre resúmenes sin modificar).
- Evaluación de ataques de reescritura: medir la caída de exactitud de los cuatro clasificadores antes y después de aplicar un rewriter como ForgePrint-4B, para cuantificar la transferencia del ataque.
- Detección de procedencia en corpus mixtos: emplear `roberta-3detector` sobre textos que mezclan resúmenes, QA y diálogo, donde su exactitud combinada (0,874) supera a la de un detector de un solo corpus.
- Análisis de sesgo por modelo fuente: aprovechar el desglose de recall (Claude 0,985 frente a Grok 0,790) para identificar qué modelos son más difíciles de atribuir y orientar mejoras.
- Filtrado de datasets de entrenamiento: aplicar el detector para etiquetar a posteriori qué modelo generó cada pasaje de un corpus sintético y estudiar la composición por fuente.
- Línea base en sistemas de gobernanza de contenido: integrar el clasificador como primera capa de triaje en pipelines internos, aceptando que solo es fiable con aviso de que la reescritura degrada la señal.

## Benchmarks y rendimiento

Resultados publicados para `roberta-3detector` sobre los tres conjuntos de test combinados (2.396 pasajes, 599 por modelo fuente):

| Test set | Pasajes | Exactitud |
|---|---:|---:|
| CNN/DM | 796 | 0,863 |
| ASQA | 800 | 0,816 |
| UltraChat | 800 | 0,943 |
| Combinado | 2.396 | 0,874 |

Recall por modelo en el conjunto combinado: Gemini 0,815, Claude 0,985, Grok 0,790, GPT 0,907.

Suite principal de cuatro clasificadores: 85,9 % de exactitud media (`mean4`) sobre resúmenes sin modificar de CNN/DailyMail. No se publican cifras desglosadas por clasificador ni por modelo fuente para esta suite en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: los cuatro clasificadores transformer suman aproximadamente 1,65 GB en disco (476 MB + 704 MB + 475 MB), por lo que la inferencia completa cabe holgadamente en 2-3 GB de VRAM en fp32 y en torno a 1 GB en fp16. El componente TF-IDF/SVM requiere 14 MB y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es sobrada; también funciona en CPU para lotes pequeños, especialmente el componente TF-IDF.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM; incluso en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: `transformers` (carga directa de los safetensors), el paquete `forgeprint` (`ClassifierSet`), y joblib para el componente TF-IDF/SVM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser modelos generativos.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros detectores de autoría en la información proporcionada. Como referencia interna del propio repositorio, la comparativa entre componentes es la siguiente:

| Componente | Arquitectura | Tamano en disco | Papel en la suite |
|---|---|---:|---|
| `roberta/` | RoBERTa-base ajustado | 476 MB | Miembro de la suite de cuatro |
| `deberta/` | DeBERTa-v3-base ajustado | 704 MB | Miembro de la suite de cuatro |
| `gpt2/` | GPT-2 con cabeza de clasificación | 475 MB | Miembro de la suite de cuatro |
| `tfidf/` | TF-IDF + SVM lineal | 14 MB | Miembro de la suite de cuatro |
| `roberta-3detector/` | RoBERTa-base multi-corpus | No disponible | Detector independiente servido en la demo |

## Limitaciones y advertencias

- Los detectores se basan en estilo superficial: la exactitud cae cuando el texto se produce con prompts distintos a los de entrenamiento, por lo que el rendimiento con prompts propios puede fluctuar.
- El propio artículo demuestra que la exactitud no sobrevive a reescrituras dirigidas; tratar una predicción confiada como prueba de origen es precisamente el error que el trabajo documenta.
- Sesgo por modelo fuente: el recall varía notablemente (Claude 0,985 frente a Grok 0,790), lo que implica una tasa de error desigual según el generador.
- Solo inglés: no hay soporte ni evaluación en otros idiomas.
- Licencia MIT: permite uso comercial, pero los autores liberan los modelos como material de auditoría, no como detector de producción.
- El rewriter asociado, ForgePrint-4B, se distribuye por separado y bajo solicitud; no forma parte de este repositorio.
- DeBERTa-v3 requiere el tokenizador lento para reproducir los resultados; usar el rápido cambia los `input_ids` y degrada la fidelidad de la evaluación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la atribución, con implicaciones si se usa para acusar o filtrar contenido.

## Enlaces

- Hugging Face: https://huggingface.co/HaohanYuan01/ForgePrint-detectors
- Paper: https://arxiv.org/abs/2609.38831
- Página del proyecto: https://haohanyuan01.github.io/ForgePrint/
- Código: https://github.com/HaohanYuan01/ForgePrint
- Demo: https://huggingface.co/spaces/HaohanYuan01/ForgePrint
- Modelo rewriter asociado (bajo solicitud): https://huggingface.co/HaohanYuan01/ForgePrint-4B
