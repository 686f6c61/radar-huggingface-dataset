# agbalu/Masinissa-73M

## Resumen

Masinissa-73M es un modelo de lenguaje enmascarado (masked language model) de 73,3 millones de parámetros entrenado desde cero para el kabileño (taqbaylit, código ISO `kab`), una lengua bereber de la familia amazigh escrita en alfabeto latino. Lo desarrolla el usuario agbalu y se publica bajo licencia Apache 2.0. A diferencia de los modelos multilingües de gran tamaño que cubren el bereber de forma marginal, este modelo se entrena exclusivamente con texto kabileño, lo que le permite capturar morfología y ortografía específicas de una lengua de bajos recursos.

El modelo es un encoder bidireccional de tipo transformer con 73.318.016 parámetros y una ventana de contexto que no se detalla en la información disponible. Está pensado como backbone para tareas de representación y etiquetado de secuencias: POS tagging, NER, análisis de dependencias, similitud semántica y clasificación, siempre mediante fine-tuning o sondas lineales. Su relevancia radica en que establece el estado del arte declarado en `KabEncBench`, un benchmark multitarea para representaciones de kabileño, superando a modelos multilingües mucho mayores como XLM-RoBERTa base o los modelos Serengeti.

La arquitectura y el pipeline (`fill-mask`) indican que se trata de un encoder tipo BERT, no de un modelo generativo. Su uso previsto excluye explícitamente la generación de texto, el diálogo abierto, la traducción y cualquier lengua distinta del bereber.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (masked language model, tipo BERT) |
| Parametros totales | 73.318.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/BF16 según repo) |
| Idiomas soportados | kab (kabileño / taqbaylit), alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

Masinissa-73M es un encoder bidireccional entrenado desde cero con el objetivo de modelado de lenguaje enmascarado sobre 3.920 millones de tokens de texto kabileño deduplicado y con trazabilidad de procedencia. La model card no detalla la profundidad, el número de cabezas de atención ni la longitud máxima de secuencia, pero el recuento de parámetros (73,3 M) lo sitúa en la gama de encoders compactos tipo BERT-base reducido. El repositorio incluye código personalizado (`custom_code`), lo que sugiere una implementación propia del modelo o del tokenizador.

El entrenamiento se centra exclusivamente en kabileño, sin mezcla multilingüe, lo que explica su ventaja frente a modelos multilingües de mayor tamaño en tareas específicas de esta lengua. La evaluación publicada se realiza con el backbone completamente congelado y una sonda lineal más una mezcla escalar ponderada por capas (`ScalarMix`), ajustada con 5 semillas aleatorias por tasa de aprendizaje. No se mencionan en la información disponible fases de RLHF, DPO ni ajuste instruccional, algo coherente con un encoder de representaciones.

## Capacidades

- Modelado de lenguaje enmascarado (`fill-mask`) para predicción de tokens ocultos en kabileño.
- Extracción de representaciones contextuales para etiquetado de secuencias (POS, NER).
- Clasificación de texto a nivel de frase (sentimiento, topic classification).
- Similitud semántica y recuperación semántica (parafraseo, minimal pairs).
- Análisis morfológico y de dependencias mediante fine-tuning.
- Resistencia ortográfica a sustituciones de homoglifos (ε/ɛ, γ/ɣ) habituales en corpus públicos de kabileño.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder bidireccional.
- Capacidad multilingüe limitada al kabileño; no cubre otras lenguas bereberes ni árabe.

## Casos de uso

- Etiquetado gramatical (POS tagging) en producción: con una sonda lineal sobre el encoder congelado se alcanza un 94,08 % de exactitud en tokens superficiales sobre UD_Kabyle-ADPT, suficiente para anotadores lingüísticos y pipelines de corpus.
- Reconocimiento de entidades nombradas (NER): el modelo obtiene un Micro-F1 del 88,24 % en la tarea NER de KabEncBench, adecuado para extracción de nombres propios, topónimos y organizaciones en textos kabileños.
- Análisis de sentimiento en redes sociales y prensa: 93,83 % de rendimiento en la tarea de sentimiento del benchmark, útil para monitorización de opinión en comunidades kabileñas.
- Búsqueda semántica y recuperación de documentos: las representaciones del encoder permiten indexar y comparar frases en kabileño para motores de búsqueda o sistemas de preguntas frecuentes.
- Normalización ortográfica: la robustez frente a homoglifos (91,51 % de exactitud bajo corrupción) permite usarlo como componente de limpieza y normalización de corpus antes de otros procesos.
- Clasificación temática de noticias y corpus (SIB-200 topic): 64,87 % de rendimiento, aplicable a etiquetado automático de colecciones documentales en kabileño.
- Fine-tuning para tareas downstream de bajo recurso: al ser un encoder pequeño y con licencia permisiva, se puede ajustar con pocos datos etiquetados en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Evaluación en `KabEncBench`, Track A (sonda congelada), y en UD_Kabyle-ADPT.

Ranking Bradley–Terry Elo (ancla XLM-R base = 1.000):

| Puesto | Modelo | Parámetros | Elo (IC 95 %) | Tier |
|:---:|:---|:---:|:---:|:---:|
| 1 | agbalu/Masinissa-73M | 73M | 1.953,7 [1.534,7; 3.379,1] | Tier 1 |
| 2 | agbalu/Masinissa-31M | 31M | 1.708,4 [1.371,1; 2.886,2] | Tier 2 |
| 3 | UBC-NLP/serengeti-E250 | 278M | 1.200,3 [953,6; 1.480,1] | Tier 3 |
| 4 | Davlan/afro-xlmr-base-76L_script | 278M | 1.151,6 [919,5; 1.451,0] | Tier 3 |
| 5 | UBC-NLP/serengeti-E110 | 110M | 1.148,2 [918,5; 1.421,2] | Tier 3 |
| 6 | jhu-clsp/mmBERT-base | 278M | 1.141,7 [906,4; 1.435,3] | Tier 3 |
| 7 | jhu-clsp/mmBERT-small | 135M | 1.039,1 [804,2; 1.282,5] | Tier 3 |
| 8 | google-bert/bert-base-multilingual-cased | 178M | 1.012,6 [780,9; 1.266,8] | Tier 4 |
| 9 | FacebookAI/xlm-roberta-base (ancla) | 278M | 1.000,0 [1.000,0; 1.000,0] | Tier 4 |

Rendimiento por tarea (%):

| Modelo | UPOS | Aspect | NER (F1) | Sentimiento | SIB-200 | Puntuación | TaPaCo | Minimal Pairs |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Masinissa-73M | 80,59 | 57,91 | 88,24 | 93,83 | 64,87 | 55,42 | 64,38 | 60,90 |
| Masinissa-31M | 78,88 | 54,19 | 87,74 | 92,06 | 59,28 | 52,21 | 58,78 | 18,70 |
| serengeti-E250 | 76,98 | 49,13 | 83,98 | 85,33 | 43,72 | 45,54 | 42,55 | 6,30 |
| mmBERT-base | 75,52 | 48,44 | 84,01 | 85,64 | 37,96 | 39,98 | 48,63 | 53,30 |
| xlm-roberta-base | 75,44 | 44,52 | 79,71 | 84,75 | 38,21 | 39,12 | 42,13 | 57,40 |
| afro-xlmr-base | 75,32 | 47,93 | 83,04 | 85,75 | 38,41 | 38,56 | 48,54 | 62,50 |

POS tagging en UD_Kabyle-ADPT (test, 845 frases, 10.181 palabras):

| Sistema | surface | surface corrompido | macro-F1 |
|:---|:---:|:---:|:---:|
| Masinissa-73M + sonda lineal | 94,08 % | 91,51 % | 0,7743 |
| Masinissa-31M + sonda lineal | 90,51 % | 87,42 % | 0,7301 |
| Baseline etiqueta más frecuente | 83,42 % | 79,52 % | 0,7051 |
| boffire/kabyle-pos-v2 | 63,69 % | 62,35 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 73,3 M de parámetros, por lo que en FP32 ocupa aproximadamente 0,3 GB y en FP16/BF16 unos 0,15 GB; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños; el repo completo pesa 0,3 GB.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (requerido por `custom_code`), así como exportación a ONNX o TorchScript para servir en CPU. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Elo KabEncBench | Licencia | Disponibilidad |
|:---|:---:|:---:|:---:|:---|:---|
| agbalu/Masinissa-73M | 73M | no disponible | 1.953,7 | Apache 2.0 | Hugging Face |
| agbalu/Masinissa-31M | 31M | no disponible | 1.708,4 | no disponible | Hugging Face |
| UBC-NLP/serengeti-E250 | 278M | no disponible | 1.200,3 | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | 278M | no disponible | 1.141,7 | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 512 | 1.000,0 (ancla) | MIT | Hugging Face |

La comparativa se limita a los modelos incluidos en el leaderboard de KabEncBench publicado por el autor. Masinissa-73M es el de menor tamaño de la lista y el de mayor puntuación Elo declarada, con una ventaja de +753,4 puntos sobre el mejor baseline externo (serengeti-E250).

## Limitaciones y advertencias

- Es un encoder bidireccional: no genera texto, no mantiene diálogo abierto y no traduce. La model card lo declara explícitamente no apto para continuación generativa.
- Solo cubre kabileño en alfabeto latino; no soporta otras lenguas bereberes, árabe ni lenguas no bereberes.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Los intervalos de confianza del Elo son amplios (1.534,7 a 3.379,1), lo que refleja incertidumbre estadística considerable en el ranking.
- La evaluación se hace con backbone congelado y sonda lineal; el rendimiento tras fine-tuning completo puede diferir.
- Riesgo de sesgo: al entrenarse solo con corpus kabileños disponibles, puede reflejar desequilibrios de dominio (prensa, redes, textos religiosos) y sesgos de representación de la comunidad.
- Riesgo de alucinación en `fill-mask`: las predicciones de tokens ocultos pueden ser incorrectas en contextos poco representados, especialmente con ortografía no normalizada.
- La longitud de contexto no está documentada; conviene verificar el límite real del tokenizador antes de desplegar en documentos largos.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica revisar el código del repositorio antes de ejecutarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Masinissa-73M
- Modelo hermano: https://huggingface.co/agbalu/Masinissa-31M
- Corpus UD_Kabyle-ADPT (Universal Dependencies): https://universaldependencies.org/
- Modelo de referencia Serengeti: https://huggingface.co/UBC-NLP/serengeti-E250
- Modelo de referencia mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Ancla de comparación XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
