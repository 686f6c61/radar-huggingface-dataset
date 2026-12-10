# JonusNattapong/thai-nlp-sent-small

## Resumen

thai-nlp-sent-small es un modelo de segmentación de frases en tailandés desarrollado por JonusNattapong. Se trata de un ajuste fino de intfloat/multilingual-e5-small (una arquitectura BERT de tipo encoder) reformulado como tarea de token-classification con una única etiqueta por token: cada logit indica si dentro de ese token termina una frase. El modelo está destilado del modelo mayor thai-nlp-sent-large y forma parte del proyecto thai-nlp, cuyo objetivo es ofrecer detección de límites de frase robusta en tailandés, un idioma sin separadores de palabra ni puntuación fiables.

La relevancia del modelo radica en su velocidad: es aproximadamente 5 veces más rápido que thai-nlp-sent-base y 20 veces más rápido que thai-nlp-sent-large, con un tamaño de solo 46 MB en su formato cuantizado de 8 bits para el runtime en Rust. Aun así, se queda 1,3 puntos de F1 por debajo de OpenThai2.0-NLP-Core-Lite en el benchmark de referencia. Es, por tanto, la variante orientada a latencia y despliegue ligero dentro de la familia, pensada para escenarios donde el rendimiento prima sobre la precisión máxima.

El modelo tiene 117,5 millones de parámetros totales (checkpoint en fp16) y se distribuye bajo licencia CC-BY-SA-4.0. Solo soporta tailandés y su pipeline es token-classification, no generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), BertForTokenClassification con num_labels=1 |
| Parametros totales | 117.506.305 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (checkpoint Hugging Face); 8 bits en el runtime Rust (sentence-q8.model) |
| Idiomas soportados | tailandés (th) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (fp16) y formato propietario del runtime Rust (sentence-q8.model) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT multilingüe, y lo adapta a segmentación de frases mediante una cabeza de token-classification con una sola etiqueta por token. La predicción se hace a nivel de token: cada posición recibe un logit que indica si la frase termina dentro de ese token. Se aplicó destilación desde thai-nlp-sent-large, usando las probabilidades del modelo grande como objetivos de entrenamiento en la segunda fase.

El entrenamiento se realizó en una NVIDIA L4 con batch 32 y precisión bf16, en dos fases: una primera época sobre datos etiquetados más 200.000 documentos tailandeses de FineWeb-2 etiquetados con etiquetas duras por thai-nlp-sent-large (desarrollo 76,0), y dos épocas adicionales con learning rate 5e-5 sobre datos etiquetados más 500.000 documentos FineWeb-2 con las probabilidades del modelo grande como objetivos (desarrollo 78,8 y luego 79,2). Los datos de entrenamiento incluyen UD Thai-TUD train, ALT Parallel Corpus train, pares de una frase de scb-mt-en-th-2020, frases de Tatoeba agrupadas en documentos cortos, 7.686 documentos sintéticos en 24 registros generados por Qwen3-8B, y párrafos de Wikipedia tailandesa y wisesight-sentiment (donde solo se conocen los finales de párrafo). Se excluyeron páginas de spam, apuestas y contenido adulto, así como cualquier documento que compartiera una secuencia de 16 caracteres con una frase de test del benchmark. No se usaron datos de test del benchmark ni corpus no comerciales (BEST, ORCHID, TED).

Cada documento se presenta en una de tres formas: tal cual, frases unidas por un espacio cuando ya contienen espacios, o sin espacios ni puntuación. El umbral de decisión (−1,0) se eligió sobre 9 conjuntos de desarrollo antes de puntuar una sola vez los conjuntos de test.

## Capacidades

- Segmentación de frases en tailandés: detecta límites de frase a nivel de token, con una única etiqueta por token.
- Robustez ante texto sin espacios: entrenado explícitamente para texto tal cual, texto sin espacios y texto tipo ASR (sin espacios ni puntuación).
- Detección de límites en texto conversacional y de subtítulos, gracias a los registros sintéticos y a los datos de Tatoeba y OPUS-100.
- Ejecución en runtime ligero: dispone de un formato cuantizado a 8 bits (sentence-q8.model) para el runtime en Rust del proyecto thai-nlp, con vocabulario podado a las piezas que usa el tailandés.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de etiquetado de tokens.
- No soporta visión, audio ni otros idiomas distintos del tailandés.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Preprocesado de corpus tailandeses: dividir documentos largos en frases antes de alimentar pipelines de NLP (traducción, resumen, búsqueda) cuando el texto carece de puntuación fiable. Su velocidad (unas 3.300 caracteres tailandeses por segundo en CPU de 4 núcleos x86-64 con AVX2) lo hace adecuado para procesar grandes volúmenes.
- Transcripción de ASR: los textos generados por reconocimiento de voz carecen de puntuación y espacios; el modelo está entrenado específicamente para el modo ASR-like y puede insertar límites de frase en la salida antes de mostrarla o indexarla.
- Indexación y búsqueda: segmentar artículos de Wikipedia tailandesa o noticias en frases para construir índices invertidos o embeddings por frase, mejorando la precisión de recuperación.
- Subtitulado y procesamiento de diálogos: los datos de OPUS-100 y Tatoeba aportan ejemplos de estilo subtítulo; el modelo puede dividir líneas de subtítulos o guiones en frases manejables.
- Despliegue en dispositivos con recursos limitados: con 46 MB en formato q8 y un runtime en Rust, puede ejecutarse en servidores modestos o en el borde sin GPU, algo inviable para las variantes base y large.
- Etiquetado de datos para otros modelos: al ser un modelo rápido, puede usarse para preetiquetar grandes corpus que luego se revisen o se usen para entrenar modelos mayores, reduciendo el coste de anotación manual.
- Normalización de texto previa a traducción automática: dividir en frases el texto tailandés sin puntuación antes de pasarlo a un sistema de traducción, que suele esperar unidades de frase.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la parte de frases de OpenThai2.0-NLP-Core-Benchmark, con 12 conjuntos (ALT, PUD, sukity, OPUS-100 en sus formas tal cual, sin espacios y sin espacios ni puntuación). Métrica: Boundary F1.

| Sistema | Tamano | Media de 12 | Tal cual | Sin espacios | Tipo ASR |
|---|---:|---:|---:|---:|---:|
| thai-nlp-sent-large | 397 MB | 81,7 | 84,4 | 81,1 | 79,7 |
| thai-nlp-sent-base | 138 MB | 79,1 | 83,7 | 77,4 | 76,2 |
| OpenThai2.0-NLP-Core-Lite (tabla del autor) | 31 MB | 78,6 | 84,2 | 76,6 | 75,1 |
| thai-nlp-sent-small (este modelo) | 46 MB | 77,3 | 82,7 | 75,3 | 73,9 |

Desglose por conjunto para este modelo:

| Conjunto | Tal cual | Sin espacios | Tipo ASR |
|---|---:|---:|---:|
| ALT | 90,6 | 85,4 | 83,1 |
| PUD | 88,1 | 79,0 | 77,5 |
| sukity | 78,9 | 72,5 | 70,4 |
| OPUS-100 | 73,2 | 64,2 | 64,5 |

En validación de ALT sin espacios, el formato q8 para el runtime en Rust obtiene 85,0 de F1, el mismo resultado que el checkpoint de PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 117,5 millones de parámetros, el checkpoint fp16 ocupa aproximadamente 0,23 GB; en fp32 rondaría los 0,47 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes, cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera el procesamiento, aunque el cuello de botella no es la memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el checkpoint safetensors es compatible con transformers (pipeline de token-classification), TGI y ONNX Runtime. Para el runtime en Rust del proyecto thai-nlp se usa el archivo sentence-q8.model. No se menciona soporte explícito de vLLM, llama.cpp ni Ollama, dado que no es un modelo generativo.
- Latencia y throughput: en el runtime Rust sobre CPU de 4 núcleos x86-64 con AVX2, aproximadamente 3.300 caracteres tailandeses por segundo. El autor indica que es unas 5 veces más rápido que thai-nlp-sent-base y 20 veces más rápido que thai-nlp-sent-large.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Boundary F1 (media 12) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| thai-nlp-sent-small | 117,5 M / 46 MB (q8) | no disponible | 77,3 | cc-by-sa-4.0 | Hugging Face |
| thai-nlp-sent-base | no disponible / 138 MB | no disponible | 79,1 | no disponible | Hugging Face |
| thai-nlp-sent-large | no disponible / 397 MB | no disponible | 81,7 | no disponible | Hugging Face |
| OpenThai2.0-NLP-Core-Lite | no disponible / 31 MB | no disponible | 78,6 | no disponible | Benchmark OpenThai2.0 |

El modelo se posiciona como la opción más rápida de la familia thai-nlp, con una precisión inferior a base y large. Frente a OpenThai2.0-NLP-Core-Lite, pierde 1,3 puntos de F1 pero ofrece un formato cuantizado propio para el runtime en Rust y un tamaño algo mayor.

## Limitaciones y advertencias

- Precisión inferior a OpenThai2.0-NLP-Core-Lite (77,3 frente a 78,6), especialmente en texto sin espacios; para tareas donde la precisión importa más que la velocidad, el autor recomienda thai-nlp-sent-base o thai-nlp-sent-large.
- Peor caso documentado: poesía y letras de canciones de formato largo divididas línea a línea.
- Los resultados de OPUS-100 son bajos para todos los sistemas porque el gold sigue líneas de subtítulos, no frases lingüísticas.
- Solo soporta tailandés; no es multilingüe pese a partir de un modelo multilingüe.
- Es un modelo de etiquetado de tokens, no generativo: no puede usarse para generación, razonamiento, tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir fronteras de frase incorrectas en textos atípicos (poesía, texto muy ruidoso, dominios no vistos).
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- Para reajustar el modelo, el autor advierte que debe cargarse en float32 (dtype=torch.float32), ya que las versiones recientes de transformers mantienen el float16 almacenado y entrenar en float16 produce NaN en la pérdida.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos de Hugging Face; conviene comprobar si hay versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-sent-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo grande del que se destila: https://huggingface.co/JonusNattapong/thai-nlp-sent-large
- Modelo base de la familia: https://huggingface.co/JonusNattapong/thai-nlp-sent-base
- Repositorio del proyecto: https://github.com/dek1billiontoken/thai-nlp
- Dataset de benchmark: https://huggingface.co/datasets/iapp/OpenThai2.0-NLP-Core-Benchmark
- Corpus OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
