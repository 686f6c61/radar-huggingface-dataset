# dileepmali06/tonelens-muril-hinglish-sentiment

## Resumen

ToneLens es un modelo de clasificación de sentimiento especializado en hinglish, es decir, texto code-mixed hindi-inglés escrito en alfabeto latino. Se construye mediante fine-tuning de `google/muril-base-cased`, un transformer BERT multilingüe preentrenado específicamente para lenguas indias, sobre la partición hinglish del corpus SentiMix (SemEval-2020 Task 9). Clasifica cada texto en tres clases: negativo, neutro o positivo.

El modelo lo publica el autor dileepmali06 en el marco de un proyecto de fin de máster (MCA) de la Universidad Amity Online, titulado *Hinglish Code-Mixed Sentiment Analysis Using Machine Learning and Transformer Models*. Con 237,5 millones de parámetros y una licencia Apache 2.0, está pensado como pieza de análisis de opinión sobre redes sociales en un contexto lingüístico poco cubierto por los modelos genéricos.

Su relevancia es acotada pero concreta: el hinglish es un registro muy frecuente en Twitter y foros indios, y los modelos entrenados solo en inglés o solo en hindi rinden peor en ese tipo de texto. ToneLens ofrece una alternativa ligera (1 GB de repositorio) para tareas de moderación, monitorización de marca o análisis de opinión en ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, familia MuRIL), base |
| Parametros totales | 237.558.531 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de entrada en entrenamiento; máximo arquitectónico de MuRIL-base: 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar de BERT vía herramientas externas) |
| Idiomas soportados | hi, en (texto code-mixed hinglish en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT en configuración base, heredada de `google/muril-base-cased`. MuRIL se preentrenó con un objetivo de enmascarado sobre corpus de lenguas indias, incluyendo texto transliterado y code-mixed, lo que lo hace adecuado como punto de partida para hinglish. Sobre esa base se añade una cabeza de clasificación de tres clases.

El ajuste fino se realizó durante 5 épocas con tasa de aprendizaje 3e-5, tamaño de lote 32, longitud máxima de 64 tokens, optimizador AdamW con weight decay 0.01 y un 10 % de warm-up. El preprocesado incluye minúsculas, sustitución de enlaces y menciones por los literales `url` y `user`, y conversión de emojis a palabras. El corpus de entrenamiento es la partición hinglish de SentiMix (SemEval-2020 Task 9), compuesta por tuits. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto hinglish en alfabeto latino.
- Manejo de texto code-mixed hindi-inglés, con normalización de URLs, menciones y emojis.
- Clasificación de documentos cortos, típicamente tuits o mensajes de redes sociales.
- No dispone de generación de texto, razonamiento multi-paso ni tool calling: es un modelo discriminativo.
- No soporta visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada a hindi, inglés y su mezcla; no se ha evaluado en otras lenguas.

## Casos de uso

- Análisis de opinión en redes sociales indias: clasificar tuits o comentarios en hinglish para medir la percepción de una marca o de un evento, aprovechando que el modelo está entrenado sobre el mismo dominio y registro.
- Moderación de comunidades: detectar mensajes negativos en foros o canales donde los usuarios escriben en hinglish, como paso previo a una revisión humana.
- Monitorización de reputación de marca: procesar menciones en redes para agregar sentimiento por producto o campaña en mercados de habla hindi.
- Investigación en PLN code-mixed: servir como línea base reproducible para comparar con modelos multilingües genéricos en tareas de sentimiento hinglish.
- Enrutamiento de tickets de soporte: clasificar la queja de un usuario en hinglish como negativa o neutra para priorizar la atención al cliente.
- Análisis de encuestas abiertas: procesar respuestas cortas en hinglish recogidas en formularios y agregar el sentimiento por segmento.
- Filtrado de reseñas: descartar o marcar reseñas negativas en plataformas con audiencia india, siempre con validación en el dominio concreto porque el modelo se entrenó con tuits.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test hinglish de SentiMix (3.000 tuits):

| Metrica | Valor |
|---|---|
| Accuracy | 70,37 % |
| Macro-F1 | 70,81 % |
| Macro precision | 71,04 % |
| Macro recall | 70,63 % |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los pesos (237,5 M de parámetros), más memoria para activaciones; cómodo en cualquier GPU con 2 GB o más.
- En fp16 o int8 la huella se reduce aproximadamente a la mitad o a un cuarto, respectivamente.
- Cabe en GPU de consumo: GTX 1650, RTX 3060, RTX 4090 y similares; también funciona en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, TorchServe, FastAPI con ONNX Runtime, o `text-classification` en la Inference API de Hugging Face.
- Latencia y throughput: no disponible en la información proporcionada; con lotes pequeños y secuencias de 64 tokens se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToneLens (este modelo) | 237,5 M | 64 tokens en entrenamiento | Sentimiento hinglish (3 clases) | Apache 2.0 | Hugging Face |
| `google/muril-base-cased` | 237,5 M | 512 tokens | Modelo base, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| `bert-base-multilingual-cased` | 178 M | 512 tokens | Modelo base multilingüe | Apache 2.0 | Hugging Face |
| Modelos ganadores de SentiMix (SemEval-2020 Task 9) | no disponible | no disponible | Sentimiento code-mixed | variable | publicaciones del task |

La comparación directa con los sistemas de SentiMix no está disponible en la información proporcionada; el baseline de referencia más cercano es el propio MuRIL-base, del que este modelo es un ajuste fino.

## Limitaciones y advertencias

- El entrenamiento se hizo con tuits sobre política, entretenimiento y vida cotidiana; el rendimiento en otros dominios, como reseñas de productos, puede ser inferior.
- El sarcasmo y los enunciados neutros son las fuentes de error más frecuentes según el autor.
- La longitud de entrada en entrenamiento es de 64 tokens; textos más largos se truncan y pueden perder información relevante.
- No se han documentado evaluaciones de sesgo; al entrenarse con tuits, puede heredar sesgos de ese tipo de contenido.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas con alta confianza.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías de rendimiento en producción sin una validación previa en el dominio objetivo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dileepmali06/tonelens-muril-hinglish-sentiment
- Modelo base: https://huggingface.co/google/muril-base-cased
- Paper de MuRIL: https://arxiv.org/abs/2103.10730
- SemEval-2020 Task 9 (SentiMix): https://arxiv.org/abs/2007.00238
- Repositorio del task: https://github.com/sentimix2020/sentimix2020
