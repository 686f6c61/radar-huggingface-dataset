# 0xrsydn/nuansa-large

## Resumen

`nuansa-large` es un clasificador de sentimiento en tres clases (`negative`, `neutral`, `positive`) para indonesio, desarrollado por el usuario 0xrsydn y publicado en Hugging Face. Se construye mediante fine-tuning del backbone `indobenchmark/indobert-large-p1` (BERT large, 24 capas, 335 millones de parámetros) y esta disenado especificamente para texto social y de comercio electronico: resenas de producto, quejas corteses, lenguaje coloquial y, de forma destacada, sarcasmo con palabras positivas y significado negativo.

El modelo forma parte de la familia Nuansa v1.0, que incluye tambien `nuansa-base` (110M) y una configuracion de ensemble 50/50 entre ambos. La innovacion principal es el entrenamiento con pares minimos contrafactuales de sarcasmo y una separacion coseno de `[CLS]` con margen entre pares, sin coste adicional en inferencia. Declara resultados de 0.944 de accuracy en IndoNLU SmSA, 0.933 en NusaX-senti y 0.921 de accuracy por pares en un conjunto de sarcasmo de dominio no visto.

Es relevante porque el indonesio es un idioma con pocos modelos especializados de calidad en clasificacion de sentimiento, y el sarcasmo es un fallo sistematico de los clasificadores basados en palabras clave. El modelo se publica con licencia CC BY-SA 4.0 y con un compromiso declarado de entrenamiento exclusivamente sobre datos publicos academicos y comentarios publicos depurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT large (24 capas), fine-tuning de `indobenchmark/indobert-large-p1` |
| Parametros totales | 335.144.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por el backbone IndoBERT, no declarada en la informacion) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | indonesio (id), javanes (jv), sondanes (su), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | text-classification (sentiment-analysis, sarcasm-detection) |
| Etiquetas | `negative` (0), `neutral` (1), `positive` (2) |
| Tamano del repositorio | 3.4 GB |
| Descargas / likes | 68 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo es un encoder BERT large de 24 capas y 335 millones de parametros, inicializado desde `indobenchmark/indobert-large-p1` (licencia MIT) y ajustado para clasificacion de secuencias en tres clases. La cabeza de clasificacion produce las etiquetas `negative`, `neutral` y `positive`.

El entrenamiento combina conjuntos academicos publicos (IndoNLU SmSA, NusaX-senti, IndoLEM sentiment) con comentarios sociales y de producto depurados en un entorno clean-room. El autor declara que no se emplearon datos propietarios ni texto social redistribuido en bruto. La tecnica diferenciadora es el uso de pares minimos contrafactuales de sarcasmo junto con una separacion coseno con margen sobre el vector `[CLS]` entre los dos miembros de cada par, lo que fuerza al modelo a distinguir una frase literalmente positiva de su version sarcastica sin anadir coste computacional en inferencia. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (poco habitual en un encoder de clasificacion).

## Capacidades

- Clasificacion de sentimiento en tres clases (`negative`, `neutral`, `positive`) sobre texto en indonesio.
- Deteccion de sarcasmo, incluido sarcasmo deadpan formulado con palabras positivas y sentido negativo.
- Manejo de resenas de producto con multiples clausulas, quejas corteses y sentimiento contrastivo.
- Procesamiento de lenguaje coloquial de redes sociales (TikTok, Instagram) y jerga de comercio electronico.
- Cobertura multilingue declarada para indonesio, javanes, sondanes e ingles.
- No dispone de generacion de texto, razonamiento generativo, tool calling, function calling, capacidades de agente ni vision: es un clasificador puro.
- No dispone de modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Moderacion y triaje de resenas en marketplaces: clasificar automaticamente resenas de producto en positivas, neutras y negativas para priorizar las quejas y detectar resenas sarcasticas que un analisis por palabras clave marcaria como positivas.
- Analisis de satisfaccion de cliente en redes sociales: procesar comentarios de TikTok e Instagram en indonesio coloquial y jerga para medir el sentimiento de marca con un modelo afinado especificamente en ese registro.
- Enrutado de tickets de atencion al cliente: usar la etiqueta `negative` y la deteccion de sarcasmo para escalar automaticamente quejas corteses o ironicas que de otro modo pasarian desapercibidas.
- Monitorizacion de reputacion de producto en comercio electronico: agregar el sentimiento de miles de resenas por SKU y detectar patrones de queja recurrente en textos con multiples clausulas.
- Filtrado previo en pipelines de analitica: como primera etapa de bajo coste que descarta o etiqueta comentarios antes de pasar a un modelo generativo mas caro.
- Investigacion en PLN para lenguas de Indonesia: como baseline publico y reproducible para experimentos de sentimiento y sarcasmo en indonesio, javanes y sondanes, con pesos en safetensors y ONNX.
- Procesamiento en CPU o entornos con recursos limitados: al ser un encoder de 335M, puede desplegarse con ONNX Runtime o text-embeddings-inference sin GPU dedicada para volumenes moderados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sentiment Analysis | IndoNLU SmSA (test) | Accuracy | 0.944 |
| Sentiment Analysis | IndoNLU SmSA (test) | Macro F1 | 0.924 |
| Sentiment Analysis | NusaX-senti indonesio (test) | Accuracy | 0.933 |
| Sentiment Analysis | NusaX-senti indonesio (test) | Macro F1 | 0.927 |
| Sentiment Analysis | IndoLEM Sentiment 2-class enmascarado (test) | Accuracy | 0.922 |
| Sentiment Analysis | IndoLEM Sentiment 2-class enmascarado (test) | Macro F1 | 0.906 |
| Sarcasm Sentiment Detection | E-commerce Sarcasm zero-shot (n=64) | Negative Recall | 0.5625 |
| Sarcasm Sentiment Detection | E-commerce Sarcasm zero-shot (n=64) | F1 | 0.720 |
| Counterfactual Sarcasm Minimal Pairs | Unseen-Domain Sarcasm Minimal Pairs (n=101 pares) | Pair Accuracy | 0.921 |
| Counterfactual Sarcasm Minimal Pairs | Unseen-Domain Sarcasm Minimal Pairs (n=101 pares) | Literal Positive Recall | 1.000 |

La model card menciona ademas, en texto, resultados sobre comentarios reales raspados (0.786 de accuracy y 0.737 de F1 en sarcasmo real; 0.848 / 0.847 en dominio social) y un ensemble con `nuansa-base` que alcanza 83.6% de accuracy combinada sobre 2.305 comentarios, con ECE de 0.0558. Estos datos no aparecen en el model-index estructurado y proceden solo de la descripcion textual del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1.3 GB solo de pesos (335M parametros), mas activaciones; en fp16/bf16 alrededor de 0.7 GB de pesos. Con cuantizacion a int8 el peso baja a unos 335 MB, aunque los formatos de cuantizacion disponibles no estan declarados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 en lotes pequenos; RTX 3060, RTX 4090, A10, L4, A100 o H100 son suficientes y sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers, ONNX Runtime (hay pesos ONNX en el repositorio), text-embeddings-inference (el modelo esta marcado como endpoints_compatible) y servidores de inferencia compatibles con el pipeline de text-classification de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor indica que `nuansa-base` (110M) es aproximadamente 3 veces mas pequeno y rapido que `nuansa-large`.

## Comparativa con modelos similares

La model card incluye una comparativa parcial frente a `w11wo/indonesian-roberta-base-sentiment-classifier`. Los datos disponibles son:

| Modelo | Accuracy en mundo real (2.305 comentarios) | Falsas quejas (neutral/pos marcadas como neg) | Sarcasmo deadpan (101 pares no vistos) | Zero-shot `ecomm_sarcasm` (64) |
|---|---|---|---|---|
| `0xrsydn/nuansa-large` | no disponible en el fragmento | no disponible en el fragmento | 92.1% (pair accuracy) | 56.2% recall / 0.720 F1 |
| `w11wo/indonesian-roberta-base-sentiment-classifier` | 56.1% | 49.6% | 36.6% | 31.2% |

No se dispone en la informacion proporcionada de comparativas completas con otros modelos de la misma categoria (por ejemplo, otros clasificadores de sentimiento en indonesio basados en IndoBERT o mBERT). El propio autor menciona en la model card mejoras de +25 a +31 puntos sobre baselines abiertos de Hugging Face en `ecomm_sarcasm` zero-shot, pero sin detallar que baselines concretos.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`) en el model-index.
- El recall de clase negativa en sarcasmo de comercio electronico en zero-shot es bajo (0.5625), lo que implica que una parte importante del sarcasmo negativo no se detecta fuera del dominio de entrenamiento.
- El conjunto de evaluacion de sarcasmo zero-shot tiene solo 64 ejemplos, por lo que la estimacion tiene alta varianza.
- Es un clasificador de tres clases: no genera explicaciones, no razona y no puede seguir instrucciones. No debe usarse como asistente conversacional.
- La longitud de contexto no esta declarada; esta limitada por el backbone IndoBERT y no es adecuada para documentos largos.
- Aunque declara soporte para javanes, sondanes e ingles, el entrenamiento se centra en indonesio; el rendimiento en las otras lenguas no esta cuantificado en la informacion disponible.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir obras derivadas bajo la misma licencia y a dar atribucion, lo que puede ser restrictivo para uso comercial propietario. Ademas, hereda la licencia de los datasets SmSA, NusaX-senti e IndoLEM.
- El modelo puede presentar sesgos propios de los datos sociales y de comercio electronico con los que se entreno; no hay analisis de sesgos publicado en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, ironia sutil o dominios muy alejados del entrenamiento.
- El repositorio ocupa 3.4 GB por incluir safetensors y ONNX; conviene seleccionar solo el formato necesario en despliegues con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/0xrsydn/nuansa-large
- Modelo hermano: https://huggingface.co/0xrsydn/nuansa-base
- Backbone base: https://huggingface.co/indobenchmark/indobert-large-p1
- Codigo y benchmarks completos: https://git.rasyidanaf.com/0xrsydn/nuansa
- Dataset IndoNLU: https://huggingface.co/datasets/indonlp/indonlu
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
- Dataset IndoLEM Sentiment: https://huggingface.co/datasets/SEACrowd/indolem_sentiment
- Dataset E-commerce Sarcasm: https://huggingface.co/datasets/jakisjis/e-commerce-sentiment-bahasa-indonesia
- Modelo comparable citado: https://huggingface.co/w11wo/indonesian-roberta-base-sentiment-classifier
