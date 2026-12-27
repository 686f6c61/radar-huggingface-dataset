# algerian-nlp/DZAIR-2

## Resumen

DZAIR-2 es un codificador bidireccional (encoder) de 171,9 millones de parámetros entrenado desde cero por Abderahmane Ainouche y el Algerian NLP Collective para dariya argelina (`arq`), cubriendo escritura árabe, arabizi latino y alternancia de código con francés. No es un modelo generativo: su tarea principal es la extracción de características (*feature-extraction*), es decir, producir representaciones contextuales de calidad para clasificación, similitud y recuperación.

El modelo se apoya en tres innovaciones declaradas por el autor: preentrenamiento bipartito de atención cruzada complementaria (entradas visibles sin token `[MASK]` y supervisión del 100 % de los tokens), enrutamiento de profundidad Block-AttnRes y atención multi-cabeza completa con compuertas (Gated Full Multi-Head Attention). Usa RoPE en dos etapas (512 a 2.048 tokens) sobre un vocabulario Unigram de 64.000 piezas y un corpus argelino deduplicado y descontaminado de 501,6 millones de tokens.

Su relevancia actual radica en que cubre un hueco poco atendido: el tratamiento de la dariya argelina con código mezclado, un registro que los modelos árabes estándar y los multilingües genéricos representan mal. El autor reporta una media macro de 76,75 % de precisión y 72,38 % de F1 macro en cinco tareas de clasificación, por encima de DziriBERT y de la versión anterior DZAIR v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo encoder, 16 capas (8 bloques de profundidad Block-AttnRes) x 768, 12 cabezas MHA con compuertas, QK-Norm, SwiGLU, RoPE en dos etapas |
| Parametros totales | 171.889.664 liberados (49.152.768 de embeddings atados + 122.736.896 de backbone); 202,57 millones totales durante el preentrenamiento |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens maximos (curriculo 512 -> 2.048) |
| Tipos de cuantizacion | no disponible (se distribuyen FP32 y FP16; no se publican pesos GGUF ni cuantizaciones de 8 o 4 bits) |
| Idiomas soportados | `arq` (dariya argelina), `ar` (arabe), `fr` (frances), incluyendo arabizi latino y code-switching |
| Licencia | algerian-nlp-community-model-1.0 (licencia propia de la comunidad; se aplican los terminos upstream) |
| Formato de pesos | safetensors (PyTorch FP32 y `fp16/`), ONNX FP32 (`onnx/model.onnx`) |
| Tokenizador | Unigram de 64.000 piezas (`dzair-tok-64k`) |
| Pooling por defecto | mean pooling con mascara de atencion (`pooling_mode="mean"` en `Dzair2Config`) |
| Codigo requerido | `trust_remote_code=True` (la arquitectura viaja con los pesos en `modeling_dzair2.py`) |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

DZAIR-2 es un encoder bidireccional de 16 capas con dimension oculta de 768 y 12 cabezas de atencion, con QK-Norm, activacion SwiGLU y RoPE. La innovacion principal es el *Bipartite Complementary Cross-Attention pretraining*: en lugar de enmascarar tokens de entrada, el encoder ve la secuencia completa y la presion de reconstruccion se ejerce sobre tokens contextuales, lo que da una supervisacion del 100 % por token y evita el sesgo hacia el token `[CLS]`. El autor reporta un rango efectivo de 233,55 para los tokens frente a 15,85 para `[CLS]`, motivo por el que la model card insiste en usar mean pooling en lugar del vector `[CLS]` para embeddings y recuperacion. Sobre esa base se anaden el enrutamiento de profundidad Block-AttnRes (8 bloques) y una atencion multi-cabeza completa con compuertas.

El preentrenamiento uso un corpus argelino deduplicado y descontaminado de 501,6 millones de tokens, agregado en 971.415 documentos empalmados, con 496,65 millones de tokens de entrenamiento por epoca. Se ejecutaron 12 epocas y 75.408 pasos, equivalentes a 5,96 mil millones de tokens supervisados. La longitud de contexto se extendio en dos etapas, de 512 a 2.048 tokens. No se informa de fases de RLHF, DPO ni ajuste por preferencias, algo coherente con un modelo de extraccion de caracteristicas; tampoco se detalla la composicion exacta del corpus por fuente o idioma.

## Capacidades

- Extraccion de representaciones contextuales (pipeline `feature-extraction`) con pooling de media sobre tokens no de relleno.
- Clasificacion de texto por ajuste fino: el autor valida sentimiento de 3 y 4 clases y clasificacion de temas de 5 clases.
- Tratamiento nativo de escritura arabe, arabizi latino y alternancia de codigo dariya-frances en una misma frase (por ejemplo, "راني en retard على الـ rendez-vous تاع الطبيب").
- Preprocesamiento implicito de arabizi: la model card recomienda pasar el texto latino a minusculas conservando los digitos (3, 5, 7, 9).
- Similitud semantica y recuperacion de informacion mediante embeddings (sin datos publicados de evaluacion en tareas de retrieval).
- No dispone de generacion de texto, tool calling, modo de razonamiento, vision ni audio.
- Multilingue limitado a `arq`, `ar` y `fr`; no se declara cobertura de otros idiomas.

## Casos de uso

- Moderacion y analisis de sentimiento en redes sociales argelinas: el modelo obtiene 81,00 % de precision y 80,35 % de F1 macro en Twifil (dariya de Twitter, 3 clases), por lo que es adecuado para filtrar y etiquetar comentarios en produccion tras un ajuste fino ligero.
- Analisis de opinion en foros y prensa en arabe argelino: 96,37 % de precision y 95,99 % de F1 macro en Ranim (300 filas de test), util para paneles de reputacion donde el volumen es moderado y la precision importa mas que la cobertura.
- Clasificacion tematica de mensajes en arabizi: 60,77 % de precision y 56,41 % de F1 macro en Narabizi topic (5 clases), empleable como senal auxiliar de enrutado o etiquetado asistido, no como clasificador automatico definitivo.
- Sistema de recuperacion y busqueda semantica sobre documentacion en dariya: usando mean pooling sobre los 2.048 tokens de contexto se pueden indexar documentos largos con mezcla de frances y arabe y consultar por similitud coseno.
- Motor de embeddings para agrupacion de reclamaciones de atencion al cliente: permite agrupar quejas escritas en arabe, arabizi o frances en categorias tematicas sin depender de palabras clave, reduciendo el trabajo manual de triaje.
- Normalizacion y enriquecimiento de datos para entrenar otros modelos: al ser un encoder de 171,9 M con salida ONNX FP32, sirve para generar caracteristicas congeladas y entrenar clasificadores ligeros en entornos con GPU limitada.
- Investigacion en alternancia de codigo y dialectologia norteafricana: el modelo sirve de linea base reproducible con cinco tareas de evaluacion publicadas y 10 semillas por tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente; media de 10 semillas):

| Tarea | Conjunto de evaluacion | Precision | F1 macro |
|---|---|---|---|
| Sentimiento dariya (4 clases) | DarijaDz, test 4.746 filas, bs=64 | 0,7906 | 0,6835 |
| Sentimiento dariya en Twitter (3 clases) | Twifil, test 2.360 filas, bs=64 | 0,8100 | 0,8035 |
| Sentimiento en foro arabe (3 clases) | Ranim, test 300 filas, bs=8 | 0,9637 | 0,9599 |
| Sentimiento en arabizi latino (3 clases) | Narabizi, test 143 filas, bs=8 | 0,6657 | 0,6083 |
| Clasificacion tematica en arabizi (5 clases) | Narabizi, test 143 filas, bs=8 | 0,6077 | 0,5641 |

Resumen comparativo ofrecido por el autor sobre el mismo protocolo de 10 semillas y 5 tareas (42.848 ejemplos de entrenamiento y 7.849 de test en total):

| Modelo | Media macro de precision | Media macro de F1 |
|---|---|---|
| DZAIR-2 | 76,75 % | 72,38 % |
| DziriBERT | 75,40 % | 70,36 % |
| DZAIR v1 | 73,68 % | 67,63 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en FP32: unos 687 MB solo de pesos (171,9 M de parametros), aproximadamente 0,7 a 1,5 GB de VRAM contando activaciones con lotes pequenos y contexto de 2.048 tokens.
- Inferencia en FP16: unos 344 MB de pesos, por debajo de 1 GB de VRAM en total.
- Cabe con holgura en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090, incluidas tarjetas con 4 u 8 GB.
- Tambien es viable en CPU: el repositorio incluye `onnx/model.onnx` en FP32, adecuado para servir en entornos sin GPU o con inferencia por lotes.
- Despliegue: `transformers` con `trust_remote_code=True` es la via documentada; al ser un modelo no generativo, no se listan soportes de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (5 tareas, segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DZAIR-2 | 171,9 M | 2.048 tokens | 76,75 % precision / 72,38 % F1 | algerian-nlp-community-model-1.0 | Hugging Face (safetensors FP32/FP16, ONNX) |
| DziriBERT | no disponible | no disponible | 75,40 % precision / 70,36 % F1 | no disponible | Hugging Face |
| DZAIR v1 | no disponible | no disponible | 73,68 % precision / 67,63 % F1 | licencia de la comunidad algerian-nlp | Hugging Face |
| Encoders arabes multilingues (referencia) | no disponible | no disponible | no disponible en este protocolo | no disponible | no disponible |

Los dos unicos puntos de comparacion con datos son DziriBERT y DZAIR v1, y ambos datos provienen del propio autor de DZAIR-2, con un protocolo de evaluacion compartido y no verificado por terceros. No hay datos publicados en la informacion disponible sobre modelos multilingues genericos evaluados en estos mismos conjuntos.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no hay evaluacion independiente.
- El rendimiento en arabizi latino es debil: 66,57 % de precision en sentimiento y 60,77 % en clasificacion tematica sobre apenas 143 filas de test, por lo que las estimaciones tienen alta varianza y pueden no generalizar.
- El conjunto Ranim tiene solo 300 filas de test; el 96,37 % de precision no debe interpretarse como rendimiento esperado en produccion.
- La longitud de contexto maxima es de 2.048 tokens: documentos largos o conversaciones extensas se truncan.
- Uso obligatorio de mean pooling con mascara de atencion: usar el vector `[CLS]` degrada la calidad de los embeddings, segun la propia model card.
- El texto en alfabeto latino debe pasarse a minusculas conservando los digitos del arabizi; no aplicar este preprocesamiento puede reducir la calidad.
- Es un encoder puro: no genera texto, no ejecuta herramientas ni razona de forma autonoma.
- Cobertura linguistica restringida a dariya argelina, arabe y frances; el comportamiento con otros dialectos norteafricanos no esta documentado.
- Sesgos y riesgos de alucinacion: no hay evaluacion de sesgos en la informacion disponible; al ser un modelo discriminativo, el riesgo se traslada a etiquetas sesgadas en los clasificadores que se construyan sobre el.
- Licencia propia algerian-nlp-community-model-1.0 con terminos upstream aplicables: antes de un uso comercial hay que revisar el archivo `LICENSE-MODEL`, ya que no se detallan en la informacion disponible las condiciones de explotacion comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor (`modeling_dzair2.py`); conviene auditar ese archivo antes de desplegarlo en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/DZAIR-2
- Licencia del modelo: https://huggingface.co/algerian-nlp/DZAIR-2/resolve/main/LICENSE-MODEL
- Licencia en el repositorio: https://huggingface.co/algerian-nlp/DZAIR-2/blob/main/LICENSE-MODEL
- Autor y colectivo: algerian-nlp (Algerian NLP Collective)
