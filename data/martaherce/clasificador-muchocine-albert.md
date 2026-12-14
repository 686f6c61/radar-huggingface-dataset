# martaherce/clasificador-muchocine-albert

## Resumen

El modelo `martaherce/clasificador-muchocine-albert` es un clasificador de texto en espanol obtenido mediante fine-tuning del checkpoint preentrenado ALBERT Tiny Spanish (dccuchile/albert-tiny-spanish). Su tarea es predecir la valoracion (de 1 a 5 estrellas) de una pelicula a partir del resumen de una resena cinematografica en espanol. Fue desarrollado por la autora martaherce en el marco de la asignatura de Aprendizaje Automatico del Master en Procesamiento del Lenguaje y Aplicaciones de la Inteligencia Artificial a la Linguistica de la Universidad de La Rioja.

Se trata de un modelo de proposito academico y experimental, con 5.345.701 parametros, disenado para ejecutarse en CPU y con un coste computacional muy bajo. La eleccion de ALBERT Tiny responde a la limitacion de acceso a GPU durante el desarrollo, ya que el archivo de pesos preentrenado ocupa aproximadamente 21,7 MB frente a los 439 MB de alternativas como Electricidad.

El modelo resuelve una tarea de clasificacion multiclase (5 etiquetas) sobre resumenes de resenas, no sobre resenas completas, y su rendimiento es modesto: accuracy del 39,92 % y F1 macro del 27,96 % en validacion, frente a una linea base por clase mayoritaria del 32,30 %. Es relevante como ejemplo de adaptacion eficiente de modelos ligeros en espanol para entornos sin GPU, no como solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (transformer encoder, configuracion tiny) |
| Parametros totales | 5.345.701 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | espanol (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.0 GB (segun metadatos del Hub) |
| Modelo base | dccuchile/albert-tiny-spanish |
| Vocabulario | 31.000 tokens |
| Etiquetas | 1_ESTRELLA (0), 2_ESTRELLAS (1), 3_ESTRELLAS (2), 4_ESTRELLAS (3), 5_ESTRELLAS (4) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es ALBERT en su variante tiny, un transformer encoder con factorizacion de embeddings y comparticion de parametros entre capas, del que se parte desde el checkpoint preentrenado en espanol de dccuchile. Sobre esa base se anade una cabeza de clasificacion de 5 clases y se realiza fine-tuning completo. El tokenizador se cargo manualmente mediante `PreTrainedTokenizerFast` a partir del `tokenizer.json` original, tras detectar problemas de compatibilidad con `AutoTokenizer`; se verifico la coincidencia del vocabulario (31.000 tokens) y del token de relleno con el modelo.

El entrenamiento se realizo en Google Colab sobre CPU con la libreria Transformers. Se uso el dataset `rubrix/frases_muchocine`, tomando la columna `review_summary` como entrada y `star_rating` como objetivo. De los 69.732 registros originales se eliminaron duplicados hasta quedarse en 3.869 resumenes unicos, que se dividieron de forma estratificada en 3.095 ejemplos de entrenamiento y 774 de validacion. Los hiperparametros fueron: tasa de aprendizaje 5e-05, batch de 16, optimizador AdamW (betas 0.9/0.999, epsilon 1e-08), planificador lineal, semilla 42 y 3 epocas, con un tiempo total de aproximadamente 7 minutos y 47 segundos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto multiclase en espanol: asigna una de cinco valoraciones (1 a 5 estrellas) a un resumen de resena cinematografica.
- Analisis de sentimiento orientado a dominio cinematografico, con granularidad de cinco niveles en lugar de positivo/negativo.
- Inferencia en CPU con latencia muy baja gracias a sus 5,3 millones de parametros.
- Entrada limitada al resumen de la resena, no al texto completo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al espanol.

## Casos de uso

- Clasificacion por estrellas de resumenes de resenas en un pipeline de ingesta: el modelo recibe el resumen y devuelve la etiqueta de valoracion, util para agregar opiniones de usuarios en un catalogo de peliculas sin intervencion manual.
- Etiquetado automatico de resenas para analitica: permite agrupar resumenes por valoracion y calcular distribuciones de satisfaccion por titulo, genero o plataforma.
- Filtrado previo en moderacion o curaduria de contenido: descartar o priorizar resumenes con valoraciones extremas (1 o 5 estrellas) para revision humana.
- Prototipado rapido en entornos sin GPU: al ejecutarse en CPU en segundos, sirve para validar ideas de clasificacion de sentimiento antes de invertir en modelos mayores.
- Docencia y experimentacion academica: ejemplo reproducible de fine-tuning de un transformer ligero en espanol, con hiperparametros y resultados documentados.
- Baseline en comparativas de arquitecturas: punto de referencia para medir la mejora al pasar de ALBERT Tiny a modelos como RoBERTa o BETO en la misma tarea.
- Clasificacion en dispositivos con recursos limitados: su tamano reducido permite integrarlo en entornos de borde o contenedores ligeros donde no cabe un modelo de cientos de millones de parametros.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (conjunto de 774 ejemplos):

| Epoca | Paso | Training loss | Validation loss | Accuracy | F1 macro |
|---:|---:|---:|---:|---:|---:|
| 1 | 194 | 1.5225 | 1.4680 | 0.3269 | 0.1222 |
| 2 | 388 | 1.3905 | 1.3783 | 0.3618 | 0.2432 |
| 3 | 582 | 1.2329 | 1.3571 | 0.3992 | 0.2796 |

Referencia: un clasificador que asignara siempre la clase mayoritaria (3 estrellas) obtendria una accuracy del 32,30 % en validacion. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (T4, RTX 3060, RTX 4090, A100) lo ejecuta sin problema.
- Cabe en GPU consumer: si, en todas las gamas, incluida CPU integrada.
- Opciones de despliegue: Transformers con PyTorch, pipeline `text-classification` de Hugging Face, y potencialmente ONNX Runtime o TorchScript (no documentado en la model card).
- Latencia y throughput: no se publican mediciones; el entrenamiento de 3 epocas sobre 3.095 ejemplos en CPU se completo en unos 7 minutos y 47 segundos, lo que indica inferencia del orden de milisegundos por ejemplo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martaherce/clasificador-muchocine-albert | 5.345.701 | no disponible | Clasificacion 5 estrellas de resumenes | no disponible | Hugging Face |
| dccuchile/albert-tiny-spanish (base) | ~5,3 M | no disponible | Modelo preentrenado en espanol | no disponible | Hugging Face |
| Modelo Electricidad (mencionado en la model card) | no disponible | no disponible | Clasificacion (ejercicio obligatorio) | no disponible | no disponible |

La model card menciona un modelo previo denominado Electricidad (439 MB de pesos) usado en el ejercicio obligatorio, con mejor accuracy, pero no se aportan sus especificaciones completas ni sus resultados numericos, por lo que la comparacion directa no es posible. No se dispone de datos de benchmarks comparativos con otros clasificadores en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: accuracy del 39,92 % y F1 macro del 27,96 %, solo 7,6 puntos por encima de la linea base de clase mayoritaria en accuracy.
- Desequilibrio de clases marcado: 3 estrellas concentra 998 ejemplos de entrenamiento frente a 281 de 1 estrella, lo que penaliza el F1 macro.
- Entrada restringida al resumen de la resena, no al texto completo; resumenes muy cortos o atipicos pueden degradar la prediccion.
- Solo espanol; no se ha validado en otros idiomas ni en dominios distintos del cinematografico.
- Dataset pequeno tras deduplicacion (3.095 ejemplos de entrenamiento), lo que limita la generalizacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Finalidad academica y experimental; no recomendado para produccion sin una evaluacion adicional por clase y un reentrenamiento con mas datos.
- No se documentan sesgos especificos, pero al entrenarse sobre resenas de Muchocine puede heredar sesgos del dominio y de la distribucion de valoraciones de esa plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martaherce/clasificador-muchocine-albert
- Modelo base: https://huggingface.co/dccuchile/albert-tiny-spanish
- Dataset: https://huggingface.co/datasets/rubrix/frases_muchocine
