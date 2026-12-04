# Horizon-Labs/multilingual-emotions-small

## Resumen

Multilingual Emotions (small) es un clasificador de emociones multi-etiqueta desarrollado por Horizon-Labs que reproduce las 28 etiquetas del corpus GoEmotions (admiration, amusement, anger, ... , surprise, neutral) sobre texto en ingles y otros 35 idiomas. Se presenta como alternativa multilingue directa a los modelos GoEmotions solo en ingles como SamLowe/roberta-base-go_emotions: mantiene las mismas etiquetas y la misma salida sigmoidea multi-etiqueta, de modo que puede sustituir a estos sin reentrenar el pipeline de etiquetado.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue con 140.652.316 parametros totales, y se distribuye bajo licencia Apache-2.0. Incluye ficheros ONNX para CPU y navegador (transformers.js) y un fichero `thresholds.json` con umbrales por etiqueta ajustados sobre el conjunto de validacion de GoEmotions, pensado para sustituir el umbral fijo de 0,5, especialmente en etiquetas raras como grief, pride, relief o nervousness.

Su relevancia actual reside en que cubre 36 idiomas con un unico modelo de 141M parametros, con un rendimiento en BRIGHTER (textos humanos en 28 idiomas) claramente superior al de los modelos solo en ingles, y con un coste de inferencia muy bajo que permite despliegue en CPU y en el navegador. Existe una version mayor, multilingual-emotions-base (308M), con mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) para clasificacion de texto multi-etiqueta |
| Parametros totales | 140.652.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 268 MB); pesos fp32 en safetensors; dtype q8 en transformers.js |
| Idiomas soportados | 36: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, no, fi, hu, el, tr, ar, he, fa, hi, mr, bn, ur, zh, ja, ko, vi, th, id, sw, af, tt, ha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de la familia mmBERT, concretamente la variante small de jhu-clsp, adaptada a clasificacion multi-etiqueta mediante una cabeza de clasificacion con activacion sigmoidea: cada una de las 28 etiquetas recibe una probabilidad independiente, de forma que un texto puede activar varias emociones o solo `neutral`. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de un clasificador discriminativo.

El entrenamiento parte de los datos de GoEmotions (google-research-datasets/go_emotions) y del conjunto Horizon-Labs/go-emotions-multilingual. La model card indica que los benchmarks se usaron solo para evaluacion y que se eliminaron los textos de entrenamiento que tambien aparecian en ellos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset multilingue ni si hubo fases de ajuste adicionales mas alla del fine-tuning supervisado. Como innovaciones practicas destacan los umbrales por etiqueta ajustados sobre validacion (`thresholds.json`), el mapeo a las 6 emociones de Ekman (`ekman_mapping.json`) y los artefactos ONNX cuantizados para CPU y navegador, con una concordancia del 98,7% frente a fp32 en 448 textos de prueba con las 28 etiquetas umbralizadas a 0,5.

## Capacidades

- Clasificacion de emociones multi-etiqueta con las 28 etiquetas de GoEmotions (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral).
- Salida de probabilidad independiente por etiqueta mediante sigmoide, con umbrales especificos por etiqueta disponibles en `thresholds.json`.
- Agrupacion a las 6 emociones de Ekman (anger, disgust, fear, joy, sadness, surprise) tomando el maximo por grupo con `ekman_mapping.json`.
- Cobertura multilingue en 36 idiomas, con textos nativos (no traducciones) en el benchmark BRIGHTER.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js.
- Integracion con la pipeline `text-classification` de transformers y con text-embeddings-inference; endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comunidades multilingues: clasificar comentarios en 36 idiomas y activar revision humana cuando predominen etiquetas como anger, disgust o disapproval, usando los umbrales por etiqueta para reducir falsos positivos.
- Analisis de sentimiento y emociones en encuestas de clientes: procesar respuestas abiertas en varios idiomas y agregar las 28 etiquetas o las 6 de Ekman para construir cuadros de mando por mercado.
- Monitorizacion de redes sociales en tiempo real: el modelo de 141M y su version ONNX int8 de 268 MB permiten inferencia en CPU a bajo coste sobre grandes volumenes de comentarios.
- Atencion al cliente: enrutar tickets segun la emocion detectada (por ejemplo, fear o nervousness a soporte prioritario) y medir la evolucion emocional de conversaciones multi-turno.
- Investigacion en ciencias sociales y psicologia: etiquetar corpus multilingues con un esquema estandar y reproducible (GoEmotions + mapeo Ekman), con la ventaja de que los textos BRIGHTER son nativos y no traducciones.
- Analisis de resenas de producto: extraer emociones por resena y por idioma para detectar problemas de satisfaccion en mercados concretos sin desplegar un modelo por lengua.
- Procesamiento en el navegador o en el borde: con transformers.js y `dtype: "q8"` se puede clasificar texto localmente sin enviar datos a un servidor, util para aplicaciones de bienestar o privacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card. Macro-F1 en GoEmotions test (5.427 comentarios de Reddit en ingles, 28 etiquetas) y macro-F1 en BRIGHTER (textos humanos en 28 idiomas, agrupados a 6 y a 4 emociones, media sobre idiomas).

| Modelo | Licencia | GoEmotions @0.5 | GoEmotions umbral ajustado | BRIGHTER 6 emociones | BRIGHTER 4 emociones | Etiquetas |
|---|---|---|---|---|---|---|
| Este modelo (141M) | Apache-2.0 | 0,447 | 0,494 | 0,406 | 0,432 | 28 GoEmotions, multilingue |
| multilingual-emotions-base (308M) | Apache-2.0 | 0,473 | 0,516 | 0,420 | 0,449 | 28 GoEmotions, multilingue |
| SamLowe/roberta-base-go_emotions (125M) | MIT | 0,450 | 0,519 | 0,282 | 0,291 | 28 GoEmotions, ingles |
| AnasAlokla/multilingual_go_emotions | MIT | 0,455 | 0,538 | 0,337 | 0,355 | 28 GoEmotions, multilingue |
| j-hartmann/emotion-english-distilroberta-base (82M) | no indicada | — | — | 0,297 | 0,315 | 7 etiquetas, ingles |
| MilaNLProc/xlm-emo-t (278M) | no indicada | — | — | — | 0,456 | 4 etiquetas, multilingue |

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa aproximadamente 0,56 GB en pesos (141M parametros), por lo que cabe holgadamente en cualquier GPU consumer; la version ONNX int8 reduce el artefacto a 268 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer reciente (RTX 3060, RTX 4090) o profesional (A100, H100) acelera el throughput, pero no es necesaria.
- Cabe en cualquier GPU consumer y en CPU; el despliegue en navegador es viable con transformers.js y `dtype: "q8"`.
- Opciones de despliegue: transformers (pipeline `text-classification`), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 141M | no disponible | 36 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| multilingual-emotions-base | 308M | no disponible | multilingue | Apache-2.0 | Hugging Face |
| SamLowe/roberta-base-go_emotions | 125M | no disponible | ingles | MIT | Hugging Face |
| AnasAlokla/multilingual_go_emotions | no disponible | no disponible | multilingue | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82M | no disponible | ingles | no indicada | Hugging Face |

Frente a los modelos solo en ingles, la ventaja principal es la cobertura de 36 idiomas con un unico artefacto y un rendimiento en BRIGHTER muy superior (0,406 frente a 0,282 de SamLowe y 0,297 de j-hartmann en 6 emociones). Frente a multilingual-emotions-base, la version small es mas ligera pero algo menos precisa (0,494 frente a 0,516 en GoEmotions con umbrales ajustados). Frente a AnasAlokla/multilingual_go_emotions, este modelo obtiene peor macro-F1 en GoEmotions (0,494 frente a 0,538) pero mejor en BRIGHTER (0,406 frente a 0,337).

## Limitaciones y advertencias

- El rendimiento en GoEmotions con umbral fijo de 0,5 es bajo (0,447 macro-F1); es necesario usar los umbrales por etiqueta de `thresholds.json` para obtener resultados razonables, especialmente en etiquetas raras.
- Las etiquetas proceden de anotaciones de Reddit en ingles; su transferencia a otros dominios y registros (texto formal, prensa, legal) puede degradarse.
- El modelo clasifica emociones, no sentimiento positivo/negativo ni intencion; no debe usarse como unico criterio en decisiones sensibles.
- Riesgo de sesgo: las etiquetas originales de GoEmotions reflejan la distribucion y los sesgos de los anotadores de Reddit en ingles; la calibracion en idiomas con menos datos puede ser desigual.
- No es un modelo generativo: no puede explicar sus predicciones ni generar texto; para razonamiento o generacion hay que combinarlo con otro modelo.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda validar el modelo en el dominio concreto antes de produccion.
- No se detalla la longitud maxima de contexto soportada; conviene truncar entradas largas segun la configuracion del tokenizador de mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-emotions-small
- Version base (308M): https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-emotions
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset multilingue: https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual
- Benchmark BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Alternativa en ingles: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Alternativa multilingue: https://huggingface.co/AnasAlokla/multilingual_go_emotions
- Alternativa en ingles (7 etiquetas): https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Alternativa multilingue (4 etiquetas): https://huggingface.co/MilaNLProc/xlm-emo-t
