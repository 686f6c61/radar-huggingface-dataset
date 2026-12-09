# CobuildX-AI/cbx-indic-sentiment-classifier-36M

## Resumen

cbx-indic-sentiment-classifier-36M es un clasificador de sentimiento multilingue desarrollado por CobuildX-AI, especializado en 12 lenguas de la India (hindi, bengali, marathi, tamil, telugu, kannada, malayo, gujarati, punyabi, oriya, assames y urdu) ademas del ingles. El modelo acepta texto en escritura nativa, romanizado (transliterado a alfabeto latino) y code-mixed, y devuelve una de tres etiquetas: `positive`, `negative` o `neutral`, correspondiente a la postura del autor del texto.

Se trata de un derivado destilado del modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT orientada a lenguas con recursos limitados. El autor ha aplicado una reduccion estructural (eliminacion de una de cada dos capas, de 22 a 11) y una segunda fase de destilacion a partir de un mmBERT-base afinado, empleando aproximadamente 160.000 textos reales sin etiquetar puntuados por el modelo profesor. El resultado es un clasificador de 36,5 millones de parametros con un peso de repositorio de 0,1 GB, pensado para inferencia de baja latencia incluso en CPU.

Su relevancia actual radica en la cobertura de un nicho poco atendido: el analisis de sentimiento en lenguas indicas con soporte explicito para texto romanizado y mezcla de codigos, algo frecuente en redes sociales y resenas de productos en el subcontinente. Frente a alternativas multilingues genericas como las de cardiffnlp, el modelo obtiene mejores resultados en las pruebas internas del autor sobre texto real, con un coste computacional muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), destilado con 11 de 22 capas |
| Parametros totales | 36.456.195 (36,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (texto superior se trunca) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32 por defecto) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT disenado para lenguas multilingues de bajos recursos. Sobre esa base, el autor aplica una reduccion de profundidad: conserva 11 de las 22 capas originales, lo que reduce el numero de parametros de 58M a 36,5M. Posteriormente realiza una segunda destilacion desde un mmBERT-base ya afinado para la tarea de sentimiento, utilizando aproximadamente 160.000 textos reales sin etiquetar cuyas puntuaciones fueron generadas por el modelo profesor. No se especifica el volumen exacto de tokens de entrenamiento ni la composicion detallada del corpus mas alla de esa cifra de textos.

La tarea se formula como clasificacion de texto (pipeline `text-classification`) con tres etiquetas y una guia escrita que define el criterio de anotacion: el sentimiento refleja la postura del autor, no la polaridad del evento descrito; el sarcasmo se interpreta por su intencion; las opiniones leves cuentan como positivas; y los textos con ambas polaridades se asignan a la dominante o a la conclusion del autor, o a `neutral` en caso de empate. El modelo no dispone de modo de razonamiento ni de etiquetas think; es un clasificador discriminativo puro.

## Capacidades

- Clasificacion de sentimiento en tres clases (`positive`, `negative`, `neutral`) sobre comentarios, resenas, publicaciones y frases sueltas.
- Soporte de escritura nativa en 12 lenguas indicas mas ingles.
- Soporte de texto romanizado (por ejemplo, hindi escrito en alfabeto latino).
- Soporte de texto code-mixed (mezcla de lengua indica e ingles en un mismo enunciado).
- Procesamiento por lotes: la API acepta una lista de textos y devuelve una lista de resultados.
- Salida con etiqueta principal y probabilidades por clase (`scores`).
- Indicacion de truncamiento cuando el texto supera los 256 tokens.
- Inferencia en CPU y GPU; el paquete `cbx_sentiment` inicializa el modelo en `meta` y asigna los pesos en CPU antes de moverlo al dispositivo elegido.

## Casos de uso

- Moderacion y analisis de redes sociales en lenguas indicas: el modelo clasifica comentarios y publicaciones en hindi, tamil, bengali y otras lenguas, incluyendo texto romanizado y code-mixed, lo que permite monitorizar la tonalidad de comunidades que escriben de forma informal.
- Analisis de resenas de productos en marketplaces del subcontinente: al recibir resenas en escritura nativa o mezcladas con ingles, permite agregar la polaridad por producto; el autor recomienda comparar solo las puntuaciones `positive` y `negative` cuando todos los textos llevan opinion.
- Escucha activa de marca: procesamiento por lotes de menciones y tuits para detectar quejas y picos de sentimiento negativo en tiempo casi real, con latencia de milisegundos en CPU.
- Enrutamiento de tickets de soporte: clasificar la entrada del usuario para dirigir automaticamente las quejas hacia colas prioritarias y las consultas neutras hacia autoservicio.
- Investigacion en linguistica computacional: obtencion de etiquetas de sentimiento a gran escala sobre corpus indicos para estudios de opinion publica, con la ventaja de un coste computacional minimo (0,1 GB de pesos).
- Preprocesamiento en pipelines de NLP mas amplios: como etapa de filtrado o caracterizacion previa a tareas de resumen, traduccion o generacion, aprovechando su baja latencia (unos 7 ms para 17 tokens y 27 ms para 256 tokens en CPU de 8 hilos en fp32).
- Analisis de opiniones en encuestas abiertas: clasificacion de respuestas de texto libre en varias lenguas indicas para agregar satisfaccion o descontento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Las pruebas de texto real y texto web usan etiquetas generadas por dos LLM (Gemma 4 31B y Claude Sonnet 5.5) con desempate de gpt-5.4-mini, sin revision humana. IndicSentiment es un conjunto de resenas de productos de AI4Bharat.

| Modelo | Texto real (macro F1) | Texto web (macro F1) | IndicSentiment (accuracy) |
|---|---:|---:|---:|
| 58M (misma familia) | 0,721 | 0,680 | 0,849 |
| **este modelo (36M)** | 0,713 | 0,650 | 0,818 |
| TF-IDF + regresion logistica | 0,685 | 0,623 | 0,726 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 0,601 | no disponible | 0,847 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual | 0,606 | no disponible | 0,758 |
| tabularisai/multilingual-sentiment-analysis | 0,524 | no disponible | 0,779 |

F1 por etiqueta en la prueba de texto real: `positive` 0,73; `negative` 0,58; `neutral` 0,83. El rendimiento por lengua se detalla parcialmente en la model card (por ejemplo, hindi: 0,67 en el modelo de 58M); el resto de la tabla por idioma no esta completo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (36,5M de parametros, ~146 MB de pesos); en fp16 aproximadamente 73 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para CPU. En GPU, tarjetas consumer como RTX 3060, RTX 4090 o superiores no representan ninguna restriccion.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: transformers con el paquete `cbx_sentiment`, text-embeddings-inference (el tag `text-embeddings-inference` y `endpoints_compatible` aparece en el repositorio), y despliegue en Hugging Face Endpoints.
- Latencia estimada por el autor en CPU (8 hilos, fp32): ~7 ms para un texto de 17 tokens y ~27 ms para 256 tokens. El throughput no esta especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Texto real (F1) | IndicSentiment | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| cbx-indic-sentiment-classifier-36M | 36,5M | 256 | 0,713 | 0,818 | Apache 2.0 | Hugging Face |
| cbx-indic-sentiment-classifier-58M (misma familia) | 58M | 256 | 0,721 | 0,849 | Apache 2.0 (presumible) | Hugging Face |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | ~278M | 128 | 0,601 | 0,847 | no disponible en la informacion | Hugging Face |
| tabularisai/multilingual-sentiment-analysis | no disponible | no disponible | 0,524 | 0,779 | solo uso no comercial | Hugging Face |

El modelo de 36M sacrifica una pequena fraccion de rendimiento frente al de 58M de la misma familia a cambio de un tamano y latencia menores. Frente a los modelos publicos de cardiffnlp y tabularisai, obtiene mejor F1 en las pruebas de texto real del autor, aunque parte de la diferencia puede atribuirse a la definicion de la clase `neutral` y a que esos modelos no fueron entrenados con la guia del autor.

## Limitaciones y advertencias

- El modelo solo ve el texto aislado: no tiene acceso a la conversacion, al producto ni a la publicacion a la que responde un comentario, lo que puede afectar a la interpretacion del sarcasmo o de referencias contextuales.
- Ventana de contexto limitada a 256 tokens; los textos mas largos se truncan, lo que puede eliminar informacion relevante para la clasificacion.
- Las etiquetas de las pruebas internas fueron generadas por LLM sin revision humana, por lo que contienen errores y los benchmarks deben interpretarse con cautela.
- El F1 de la clase `negative` (0,58) es notablemente inferior al de `neutral` (0,83) y `positive` (0,73), lo que indica mayor dificultad para detectar sentimiento negativo.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero puede producir etiquetas erroneas en textos ambiguos, ironicos o con polaridades mixtas.
- El rendimiento puede variar entre lenguas; los datos por idioma estan incompletos en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial con atribucion; conviene revisar los terminos de los datasets de entrenamiento subyacentes.
- Para produccion, se recomienda validar el modelo con datos propios de la lengua y dominio objetivo, dado que la guia de anotacion del autor define criterios especificos (por ejemplo, noticias neutrales aunque el evento sea negativo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-sentiment-classifier-36M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper de referencia citado (arXiv:2407.19528): https://arxiv.org/abs/2407.19528
- Dataset IndicSentiment (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicSentiment
- cardiffnlp/twitter-xlm-roberta-base-sentiment: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual
- tabularisai/multilingual-sentiment-analysis: https://huggingface.co/tabularisai/multilingual-sentiment-analysis
