# a-kemeklis/minru-tinystories-top300

## Resumen

MinRU TinyStories Top300 es un modelo de lenguaje recurrente de pequeño tamaño (28,0 M de parámetros) entrenado por a-kemeklis sobre una versión restringida de TinyStories limitada a 300 lemas y 50 nombres propios. Su singularidad no es el rendimiento, sino que se ha diseñado como un lenguaje de modelado de juguete completamente interpretable: todas sus operaciones son lineales o bilineales (sin funciones de activación en el MLP, portillas ni mecanismos de atención), de modo que la red es una combinación de sumas ponderadas y productos cuadráticos que un equipo de interpretabilidad puede descomponer analíticamente.

El repositorio no solo contiene los pesos del modelo, sino un ecosistema para el estudio mecanístico de redes neuronales: el corpus filtrado con palabras fuera de léxico sustituidas por marcadores numerados, un tokenizador a nivel de palabra de 1.320 tokens y 8 diccionarios dispersos (uno por cada subcapa de la corriente residual, con 8.192 características y unas 32 activas por token) entrenados para que el modelo siga prediciendo cuando cada sitio se reconstruye a partir de su diccionario.

El modelo predice el siguiente token con una entropía cruzada de 1,026 nats (perplejidad 2,79) en validación, frente a 7,185 nats de una distribución uniforme y 5,06 nats de un modelo unigram. La reconstrucción encadenada de los 8 diccionarios alcanza 1,221 nats (+0,19 nats, KL 0,24), lo que supone el 95,3 % del margen entre el unigram y el modelo y establece el techo de referencia para sustituir la red por reglas a nivel de característica. Es relevante ahora para la comunidad de interpretabilidad mecanística porque ofrece un caso donde el objetivo último —reemplazar subcapa a subcapa la red por reglas explicables y medir hasta dónde llegan esas reglas— es alcanzable en un modelo que cabe en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN lineal con mezclador MinRU (sin portillas, recurrencia con decaimiento escalar aprendido) + MLP bilineal sin activación, 4 capas, anchura 768 |
| Parametros totales | 28,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No fijada de forma explícita; la recurrencia decae con tasas lam = 0,779 / 0,960 / 0,918 / 0,977, lo que da memoria efectiva de unos 4,5 tokens en la capa 0 y 25-45 tokens en las capas 1 y 3 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | Checkpoint PyTorch (`model/best.pt`, dict con `state_dict`, `config` y `arch: "mingru"`) |

## Arquitectura y entrenamiento

MinRU es una red recurrente sin puertas de tipo MinGRU. Cada capa aplica primero un RMSNorm y una proyección de entrada `W_in` (de 768 a 1152 de anchura de estado) sobre la que actúa una recurrencia lineal con decaimiento escalar `lam_i`: `h_t = lam_i * h_{t-1} + (1 - lam_i) * W_in u_t`. La salida `W_out h_t` se suma a la corriente residual (sitio `L{i}.mid`). A continuación, otro RMSNorm y un MLP bilineal sin función de activación, `x = x + P((W v) * (V v))` con capa oculta de 2048, se suma como sitio `L{i}.post`. La única no linealidad es el RMSNorm (división por la raíz de la media cuadrática). Como consecuencia, la memoria es exactamente `W_out W_in sum_{s<=t} (1-lam) lam^(t-s) u_s` y el MLP es una forma cuadrática por dirección de salida, lo que permite analizar la red en términos de combinaciones lineales y productos de pares.

El entrenamiento usa AdamW con tasa de aprendizaje de 8e-4 a 8e-5 con decaimiento coseno, warmup de 500 pasos, weight decay 0,1, dropout 0,1, lotes de 64 × 512 tokens durante 15.000 pasos (unos 490 M tokens, aproximadamente 11 pasadas) en bf16. La anchura d_model = 768 con dropout 0,1 se eligió de una búsqueda de anchura × dropout: 512 dimensiones (12,9 M parámetros) da 1,050 nats, 768 da 1,026 y 1024 (48,9 M) da 1,031; sin dropout, las configuraciones de 768 y 1024 sobreajustan (1,083 y 1,101). El corpus es TinyStories filtrado a 300 lemas y 50 nombres, con 294.125 historias de entrenamiento y 1.470 de validación, y tokenizador a nivel de palabra de 1.320 entradas con tasa de `<unk>` de 4e-6. El autor corrigió un error en el filtro de la fuente (`"can't"[:-3] == "ca"` descartaba las historias con "can't"), recuperando 11.522 historias de entrenamiento y 58 de validación.

## Capacidades

- Predicción del siguiente token sobre historias infantiles restringidas en inglés, con perplejidad 2,79 en validación.
- Modelado de historias cortas con vocabulario cerrado de 300 lemas y 50 nombres, con marcadores `<UNK_n>` y `<NAME_n>` para palabras fuera de léxico.
- Trazabilidad analítica del cómputo: cada predicción puede descomponerse en contribuciones lineales de la memoria y términos cuadráticos del MLP.
- Inspección por características mediante 8 diccionarios dispersos (formato JumpReLU con umbral global, 8.192 características, ~32 activas por token) situados tras cada subcapa de la corriente residual.
- Reconstrucción encadenada de la red a partir de los diccionarios con degradación controlada (de 1,026 a 1,221 nats de entropía cruzada).
- Evaluación con etiquetas heurísticas de validación: etiqueta de "dentro de una cita" y etiqueta de "el siguiente pronombre tipo he/she en la historia es femenino".
- No soporta tool calling, function calling, agentes, visión, audio ni múltiples idiomas; no dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en interpretabilidad mecanística con modelos de juguete: MinRU sirve para validar técnicas de diccionarios dispersos sobre una red cuya función completa es lineal-bilineal; la reconstrucción encadenada de 1,221 nats permite cuantificar cuántas reglas por característica hacen falta antes de degradar la predicción.
- Etiquetado manual de características: cada uno de los 8 diccionarios tiene 8.192 características con resúmenes por característica y tablas de conexiones entre características; un equipo puede anotar qué concepto representa cada una y comprobar si las anotaciones reproducen la reconstrucción.
- Sustitución progresiva de subcapas por reglas: el arnés `interp.py` permite reemplazar las capas una a una por reglas de nivel de característica y medir la entropía cruzada resultante frente al techo de 1,221 nats, sin infraestructura de entrenamiento pesada.
- Estudio de memoria recurrente y decaimiento: con `lam` de 0,779 en la capa 0 y 0,977 en la capa 3, el modelo permite medir empíricamente cuántos tokens de contexto necesita una predicción y cómo se distribuye la información entre capas.
- Docencia y formación en análisis de modelos: el tamaño (28 M, 4 capas) y la ausencia de atención hacen viable ejecutar el modelo, desactivar subcapas y analizar el efecto de cada operación de forma interactiva en una sola GPU.
- Reproducción de experimentos de filtrado de datos: el repositorio documenta la corrección del filtro de `can't` sobre TinyStories y la reproducción exacta del corpus original, útil para validar pipelines de filtrado basados en lemas.

## Benchmarks y rendimiento

Datos de validación publicados en la model card (entropía cruzada en nats por token):

| Sistema | Entropia cruzada (nats) | Perplejidad |
|---|---|---|
| Uniforme sobre 1.320 tokens | 7,185 | 1.320 |
| Unigram | 5,06 | ~157,6 |
| MinRU (este modelo) | 1,026 | 2,79 |
| Reconstrucción encadenada de los 8 diccionarios (sin términos de error) | 1,221 | no disponible |
| Reconstrucción con diccionarios por sitio sin encadenar (`saes_local/`) | 1,937 | no disponible |

La reconstrucción encadenada supone +0,19 nats respecto al modelo, con KL 0,24, y cubre el 95,3 % del margen entre el unigram y el modelo; la versión con diccionarios locales cubre el 77,4 %. Búsqueda de anchura y dropout (entropía cruzada de validación):

| d_model | Parametros | Dropout 0 | Dropout 0,1 |
|---|---|---|---|
| 512 | 12,9 M | 1,071 | 1,050 |
| 768 | 28,0 M | 1,083 (sobreajuste) | 1,026 |
| 1024 | 48,9 M | 1,101 (sobreajuste) | 1,031 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. A título orientativo por tamaño de pesos, un modelo de 28 M parámetros ocupa unos 112 MB en fp32 y unos 56 MB en bf16, cifras compatibles con cualquier GPU; los 5,5 GB del repositorio corresponden al conjunto completo (8 diccionarios, datos, tablas de características), no al modelo.
- GPU recomendadas: no hay recomendaciones publicadas en la model card; por tamaño, cualquier GPU con más de 1 GB de VRAM es suficiente, incluidas integradas.
- GPU de consumo: cabe en tarjetas de consumo como RTX 3060, RTX 4090 o superiores, y también en GPU de portátil e integradas, sin cuantización.
- Opciones de despliegue: la model card solo documenta la carga con `build.load_checkpoint` y la generación con `sample.py` en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay formato GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinRU TinyStories Top300 (este modelo) | 28,0 M | Memoria efectiva de ~4,5 a 25-45 tokens según capa | CE de validación 1,026 nats (ppl 2,79) en el corpus restringido | CDLA-Sharing-1.0 | Hugging Face, checkpoint PyTorch |
| MinRU d_model 512 (variante de la búsqueda) | 12,9 M | Igual, con menos anchura | CE de validación 1,050 (dropout 0,1) | CDLA-Sharing-1.0 | Reportado en la model card, no publicado como checkpoint independiente |
| MinRU d_model 1024 (variante de la búsqueda) | 48,9 M | Igual | CE de validación 1,031 (dropout 0,1) | CDLA-Sharing-1.0 | Reportado en la model card, no publicado como checkpoint independiente |
| Modelos TinyStories no recurrentes de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparación con otros modelos interpretables de tamaño parecido en la información proporcionada.

## Limitaciones y advertencias

- Vocabulario extremadamente reducido: 300 lemas y 50 nombres, y las palabras fuera de léxico se sustituyen por `<UNK_n>`; el modelo no es utilizable para texto abierto y su salida incluye marcadores de posición.
- Idioma único: la model card declara solo inglés; no hay capacidades multilingües.
- Contexto efectivo corto: la memoria decae con `lam` de 0,779 en la capa 0, es decir, unos 4,5 tokens de recuerdo efectivo, y 25-45 tokens en las capas 1 y 3; las historias largas pierden información.
- Riesgo de alucinación: no evaluado en la model card; los datos de validación no incluyen análisis de factualidad. La siguiente muestra en la model card presenta una secuencia incoherente de `<UNK_1>` repetida, lo que sugiere que el modelo no siempre elige marcadores coherentes.
- Sesgos: no se reporta ningún análisis de sesgo; el corpus TinyStories puede introducir sesgos narrativos propios de historias infantiles generadas por GPT-4.
- Licencia CDLA-Sharing-1.0: es una licencia de intercambio de datos; conviene revisar sus términos antes de cualquier uso en producción o redistribución derivada, ya que no es una licencia permisiva tipo Apache 2.0 o MIT.
- Repositorio sin señales de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado en la misma fecha, lo que indica que es un artefacto de investigación reciente y no un modelo con soporte estable.
- Sin formato estándar de despliegue: no hay GGUF ni integración con inferencia optimizada; el uso requiere el código Python del repositorio (`build.py`, `sample.py`, `interp.py`).
- Los diccionarios están entrenados con un umbral único por diccionario (JumpReLU); no se reporta cuantización de los mismos ni su comportamiento en baja precisión.

## Enlaces

- Hugging Face: https://huggingface.co/a-kemeklis/minru-tinystories-top300
- Corpus de TinyStories top-300 en Zenodo: https://zenodo.org/records/23306194
- Dataset citado en la model card: karpathy/tinystories-gpt4-clean
- Archivos referenciados en el repositorio (no enlazables desde aquí): `WRITEUP.md`, `model/best.pt`, `source/README.md`, `source/stories/*.jsonl.gz`, `tokenizer.py`, `data/tokenizer.json`, `data/train.bin`, `data/val.bin`, `data/val_labels.npy`, `prepare_data.py`, `runs/sweep_results.json`, `sweep.sh`, `sample.py`, `interp.py`, `saes/`, `saes_local/`
