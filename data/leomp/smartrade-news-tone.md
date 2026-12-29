# leomp/smartrade-news-tone

## Resumen

`leomp/smartrade-news-tone` es un clasificador de texto basado en `distilbert/distilroberta-base` (82.120.707 parámetros) afinado por el usuario `leomp` para asignar a titulares de noticias sobre empresas una de tres etiquetas: positivo, neutral o negativo desde el punto de vista del accionista. Se trata de un modelo de destilación (*distillation*): las etiquetas de entrenamiento las generó un modelo profesor vía API (`gpt-6-luna`), no anotadores humanos, lo que permite entrenar un clasificador compacto ejecutable en CPU en aproximadamente 26 ms por titular.

La relevancia práctica del modelo reside en su eficiencia y en su evaluación honesta: el autor publica un conjunto de test de 235 titulares etiquetados a mano (nunca usados en entrenamiento ni enviados al profesor) y compara el resultado con FinBERT y LLMs locales. Con una regla de umbral de confianza (probabilidad máxima inferior a 0,8 se reclasifica como neutral), alcanza un 71 % de accuracy y un 0,71 de macro F1, cuatro puntos por encima de FinBERT en el mismo test y sin diferencia estadísticamente significativa respecto al profesor (McNemar p = 0,58).

El modelo forma parte del proyecto de investigación abierto Smartrade (`agentic-quant-research` en GitHub), donde alimenta un panel descriptivo de "tono de noticias". El autor advierte explícitamente de que no constituye una señal de trading ni asesoramiento de inversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, derivado de RoBERTa-base destilada) |
| Parámetros totales | 82.120.707 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens (límite usado en entrenamiento) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino (*fine-tuning*) completo sobre `distilbert/distilroberta-base` (revisión `fb53ab8802853c8e4fbdbcd0529f21fc6f459b2b`), un encoder transformer de 6 capas con 82,1 millones de parámetros, adaptado a clasificación de secuencias con tres clases. El modelo está especializado en una única tarea: clasificar titulares cortos (hasta 64 tokens), no artículos completos ni documentos extensos.

El entrenamiento empleó 5.004 titulares para entrenar y 556 para validación, todos etiquetados una única vez por `gpt-6-luna` a partir de noticias corporativas de Finnhub y Yahoo Finance entre diciembre de 2025 y diciembre de 2026, deduplicados y restringidos a titulares que nombran explícitamente a una empresa. La configuración fue AdamW con learning rate 3e-05, weight decay 0,01, warm-up lineal del 10 % de los pasos seguido de decaimiento, batch de 16, 3 épocas, semilla 0 y entrenamiento en PyTorch sobre CPU. La época se seleccionó por acuerdo con el profesor en validación (75,9 %), no por los datos etiquetados a mano. La versión de pesos publicada corresponde a los primeros 12 caracteres del SHA-256 de `model.safetensors` (`11ddffefe284`).

## Capacidades

- Clasificación de titulares financieros en tres clases (positivo, neutral, negativo) desde la perspectiva del accionista.
- Devuelve distribución de probabilidades por clase, permitiendo aplicar umbrales de confianza (el autor recomienda tratar como neutral cualquier predicción con probabilidad máxima inferior a 0,8).
- Inferencia muy rápida en CPU: unos 26 ms por titular, una orden de magnitud más rápido que FinBERT (35 ms) y que un LLM local de 1,7 B como Qwen3-1.7B (2,2 s).
- Integrable como *pipeline* estándar de `transformers` (`text-classification`) y compatible con Text Embeddings Inference (`text-embeddings-inference`) y *endpoints*.
- No dispone de soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador puro.

## Casos de uso

- Etiquetado masivo de titulares históricos para construir series de "tono de noticias" por empresa: el modelo procesa millones de titulares en CPU a 26 ms cada uno, lo que permite alimentar backtests descriptivos sin GPU.
- Panel de sentimiento en plataformas de investigación cuantitativa como el propio Smartrade: el autor lo emplea para una vista resumida del tono de las noticias recientes de un valor, dejando claro que no es una señal operativa.
- Filtrado previo de alertas en *feeds* de noticias financieras: con solo 82 M de parámetros y 64 tokens de entrada, puede desplegarse en el borde (*edge*) para prefiltrar titulares antes de pasarlos a un LLM o a un analista.
- Monitorización de reputación corporativa: clasificar grandes volúmenes de titulares sobre una compañía y agregar la proporción de positivos/negativos como métrica diaria de percepción mediática.
- Investigación académica sobre sentimiento financiero: el autor publica comparativas reproducibles contra FinBERT y contra LLMs locales, lo que facilita usarlo como línea base ligera en experimentos de NLP financiero.
- Clasificación en tiempo real dentro de *pipelines* de noticias con requisitos de latencia muy bajos: al ejecutarse en CPU, no requiere GPU ni contenedores pesados, lo que simplifica despliegues con Text Embeddings Inference.

## Benchmarks y rendimiento

Evaluación sobre 235 titulares etiquetados a mano (empresas nombradas explícitamente, nunca usados en entrenamiento ni enviados al profesor):

| Modelo | Accuracy | Macro F1 | Errores de signo opuesto* | Tiempo por titular (CPU) |
|---|---|---|---|---|
| Línea base (siempre neutral) | 39 % | 0,19 | 0 | No disponible |
| ProsusAI/finbert, sin ajuste | 63 % | 0,62 | 13 | 35 ms |
| Qwen3-1.7B (LLM local, probabilidades por etiqueta) | 60 % | 0,54 | 0 | 2,2 s |
| gpt-6-luna (profesor, vía API) | 69 % | 0,69 | 6 | ~75 ms |
| `leomp/smartrade-news-tone` | 67 % | 0,67 | 12 | 26 ms |
| `leomp/smartrade-news-tone` con umbral 0,8 → neutral | 71 % | 0,71 | 6 | 26 ms |

\* Error de signo opuesto: titular positivo etiquetado como negativo, o viceversa.

Notas del autor: la diferencia respecto al profesor no es estadísticamente significativa (McNemar p = 0,58); los cuatro puntos sobre FinBERT tampoco alcanzan significación (p = 0,33). El umbral de 0,8 se eligió sobre las mismas etiquetas manuales; validado con 2.000 particiones aleatorias mitad-elección/mitad-test, el beneficio medio es de +2,1 puntos (percentil 5–95: −1,7 a +5,1). Las mismas etiquetas sobre DistilBERT, BERT base y FinBERT dieron 66–67 %, sin que el preentrenamiento financiero de FinBERT aportara una mejora medible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (82 M de parámetros ≈ 330 MB en float32; ~165 MB en float16). No se requiere GPU.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU multinúcleo sirve. En tarjetas de datacenter como A100 o H100 el cuello de botella sería el *batching*, no el modelo.
- Cabe en cualquier GPU consumer, así como en CPU y en dispositivos de borde.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (`text-embeddings-inference`), endpoints compatibles del Hub. No se menciona soporte en la información disponible para vLLM, llama.cpp, Ollama o TGI, aunque al ser un encoder de 82 M sería trivial convertirlo a GGUF/ONNX si se necesitara.
- Latencia y rendimiento: 26 ms por titular en CPU según el autor (aproximadamente 38 titulares por segundo por hilo); no se publican cifras de *throughput* con batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy / Macro F1 (mismo test de 235 titulares) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `leomp/smartrade-news-tone` | 82,1 M | 64 tokens | 67 % / 0,67 (71 % / 0,71 con umbral 0,8) | Apache 2.0 | Hugging Face, safetensors |
| ProsusAI/finbert | ~110 M (BERT base) | 512 tokens | 63 % / 0,62 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-1.7B (uso como clasificador) | 1.700 M | No disponible en la ficha | 60 % / 0,54 | No disponible en la ficha | Hugging Face |
| `gpt-6-luna` (profesor, API) | No disponible | No disponible | 69 % / 0,69 | Propietaria | API |

La comparativa proviene del propio autor y se limita a este test de 235 titulares; no constan evaluaciones externas independientes.

## Limitaciones y advertencias

- Acuerdo aproximado del 70 % con las etiquetas de una única persona; dos LLM fuertes coinciden entre sí en un 85 % y con las etiquetas manuales en torno al 70 %, lo que indica que muchos titulares son genuinamente ambiguos.
- Sesgo geográfico y de dominio: solo titulares en inglés, mayoritariamente de grandes empresas tecnológicas estadounidenses.
- La etiqueta refleja una sola visión de lo que es una buena noticia para el accionista; el modelo está pensado para agregar el tono de muchos titulares, no para juzgar uno aislado.
- El umbral de confianza 0,8 se ajustó sobre las mismas etiquetas manuales usadas para evaluar; la validación cruzada del autor sugiere un beneficio medio de +2,1 puntos, pero con intervalos que incluyen valores negativos (−1,7).
- Modelo entrenado con etiquetas generadas por un LLM (destilación): hereda los sesgos y errores del profesor, y no se publican los datos de entrenamiento ni las etiquetas.
- Los errores de signo opuesto (positivo etiquetado como negativo o viceversa) son 12 sobre 235 sin umbral y 6 con umbral 0,8, por lo que en aplicaciones sensibles conviene combinar con revisión humana o con un modelo mayor.
- No es una señal de trading ni asesoramiento de inversión; el autor lo indica explícitamente.
- Al ser un encoder limitado a 64 tokens, no capta el contenido del artículo, solo el titular, y trunca titulares particularmente largos si se excede el límite.
- La licencia Apache 2.0 permite uso comercial sin restricciones declaradas, aunque el modelo base mantiene su propia licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leomp/smartrade-news-tone
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Proyecto Smartrade (`agentic-quant-research`, GitHub): repositorio citado en la model card, sin URL exacta proporcionada en la información disponible
- Modelo comparado ProsusAI/finbert: https://huggingface.co/ProsusAI/finbert
