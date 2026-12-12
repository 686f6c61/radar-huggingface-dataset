# feignOP/news-headline-bilstm-pointer

## Resumen

El modelo `feignOP/news-headline-bilstm-pointer` es un sistema seq2seq para la generación automática de titulares de noticias a partir de resúmenes informativos de aproximadamente 60 palabras. Lo desarrolla el usuario feignOP y se entrena desde cero sobre 86.312 artículos del dataset Inshorts, empleando una arquitectura clásica de BiLSTM con atención de Bahdanau y un mecanismo pointer-generator con cobertura, siguiendo el trabajo de See et al. (2017). No es un transformer ni un modelo de lenguaje generativo: es un modelo supervisado de resumen abstractivo-extractivo orientado específicamente a titulares.

La relevancia del modelo es fundamentalmente metodológica y educativa. Frente a la tendencia dominante de adaptar modelos de lenguaje de gran escala, este checkpoint demuestra que una arquitectura recurrente compacta con embeddings FastText congelados y un mecanismo de copia puede obtener métricas razonables (BERTScore 0.908, chrF 42.7) en una tarea muy acotada. Su tamaño reducido (67.226.170 parámetros totales según safetensors, de los cuales solo 16,2 millones son entrenables) lo hace viable en hardware modesto.

El modelo está pensado para inglés y para el dominio concreto de noticias breves al estilo Inshorts (inglés indio). No dispone de ventana de contexto en el sentido de los transformers modernos: procesa una única entrada de ~60 palabras y emite un titular. Su utilidad principal es como línea base reproducible y como referencia frente a alternativas neuronales más grandes del mismo proyecto, como el adaptador LoRA sobre Flan-T5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq BiLSTM + atención Bahdanau + pointer-generator con coverage |
| Parametros totales | 67.226.170 (16,2 M entrenables + 51,0 M de embeddings congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de ~60 palabras (resumen Inshorts); sin ventana formal especificada |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (inglés indio de noticias) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` y `safetensors`, más matrices FastText en `.npy` |

## Arquitectura y entrenamiento

El codificador es una BiLSTM de 256 unidades por dirección; el decodificador es una LSTM residual de dos capas con 256 unidades y atención de Bahdanau. Los embeddings de entrada y salida son vectores FastText crawl-300d-2M-subword congelados, escalados por un factor de 13, con tokenización Moses sensible a mayúsculas. La capa de salida cubre un vocabulario de titulares de 48.765 palabras. El mecanismo pointer-generator permite copiar nombres y palabras raras directamente del artículo, y la pérdida de coverage (λ = 1) penaliza la atención repetida para mitigar la repetición de contenido.

El entrenamiento se realizó desde cero sobre 86.312 artículos (todos los artículos limpios del dataset tras un split 80/10/10) con una única semilla (42). La decodificación emplea beam search de tamaño 10, penalización de longitud de 0,6 y restricciones para evitar pares de palabras repetidos y palabras duplicadas consecutivas. No se documenta uso de RLHF ni DPO; es un modelo puramente supervisado con función de pérdida NLL más coverage.

## Capacidades

- Generación de titulares de noticias en inglés a partir de resúmenes de ~60 palabras.
- Copia de entidades nombradas y términos poco frecuentes mediante el mecanismo pointer.
- Control de repetición mediante coverage loss y restricciones de decodificación (sin bigramas repetidos, sin palabras duplicadas consecutivas).
- Salida de una única frase corta tipo titular, no generación libre de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Multilingüe: no; únicamente inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Generación automática de titulares en medios digitales: para cada resumen de ~60 palabras se obtiene un titular candidato que puede servir como borrador para edición humana, aprovechando el mecanismo pointer para preservar nombres propios.
- Enriquecimiento de pipelines de agregación de noticias: dado un feed de resúmenes breves, el modelo produce titulares normalizados y consistentes en estilo, útil para indexación o previsualización.
- Línea base reproducible en investigación: sirve como referencia seq2seq clásica frente a modelos transformer o LLM en estudios comparativos de generación de titulares.
- Docencia y experimentación: su tamaño (16,2 M entrenables) y su receta completa permiten reproducir el entrenamiento en una sola GPU consumer y estudiar el efecto del coverage y del pointer.
- Prototipado rápido de resumen abstractivo en dominios de noticias breves: con el código del repositorio se puede adaptar el vocabulario y reentrenar sobre un corpus propio de titulares.
- Filtrado y deduplicación de titulares: la salida restringida (sin bigramas repetidos) facilita la comparación y el agrupamiento de titulares similares en sistemas de clustering de noticias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test reservado de 10.790 artículos (semilla 42):

| Metrica | Valor |
|---|---:|
| BERTScore F1 | 0,908 |
| BLEU | 15,8 |
| chrF | 42,7 |
| Rare-word recall | 54 % |
| Palabras copiadas en la salida | 74 % |
| Repeticiones de palabras de contenido | 10 % |

El autor indica además que la misma arquitectura entrenada sobre un split compartido de 8.000 artículos alcanza 0,896 BERTScore, 9,7 BLEU y 37,6 chrF en un test de 1.000 artículos (modelo `feignOP/news-headline-bilstm-pointer-8k`), aunque ese conjunto de test está incluido en el entrenamiento del modelo aquí descrito, por lo que no se evalúa sobre él. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (67,2 M parámetros), más el vocabulario FastText cargado en memoria; en la práctica cabe en cualquier GPU con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, holgadamente.
- Opciones de despliegue: el checkpoint es PyTorch plano y se ejecuta con el código del repositorio (`generate.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un transformer compatible con esos motores.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feignOP/news-headline-bilstm-pointer | 67,2 M (16,2 M entrenables) | ~60 palabras de entrada | BiLSTM + pointer-generator | MIT | Hugging Face + repo GitHub |
| feignOP/news-headline-bilstm-pointer-8k | No disponible | ~60 palabras de entrada | BiLSTM + pointer-generator (split 8k) | No disponible | Hugging Face |
| feignOP/flan-t5-large-news-headlines-lora | No disponible (LoRA sobre Flan-T5-large) | No disponible | Transformer encoder-decoder con adaptador LoRA | No disponible | Hugging Face |

El autor señala que el adaptador LoRA sobre Flan-T5-large produce titulares más fluidos que este modelo BiLSTM, aunque no se aportan métricas comparativas en la información disponible. No se dispone de comparaciones con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado exclusivamente con resúmenes de noticias en inglés indio de ~60 palabras; otros estilos, longitudes o variantes del inglés no están probados.
- Un único entrenamiento con una sola semilla, lo que limita la robustez estadística de los resultados.
- Los titulares generados pueden ser gramaticalmente incorrectos aunque contengan los nombres adecuados; el propio autor recomienda el adaptador LoRA de Flan-T5 para mayor fluidez.
- Riesgo de alucinación limitado por el mecanismo pointer, pero persiste la posibilidad de generar combinaciones erróneas de entidades o de omitir información clave.
- Sin soporte multilingüe: solo inglés.
- Licencia MIT, que permite uso comercial y modificación con atribución; conviene revisar las condiciones del dataset Inshorts subyacente.
- No es un modelo de propósito general: no debe emplearse para generación libre, diálogo ni tareas fuera de la generación de titulares.
- El checkpoint requiere el código del repositorio para ejecutarse; no es directamente compatible con pipelines estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/feignOP/news-headline-bilstm-pointer
- Modelo con split de 8k: https://huggingface.co/feignOP/news-headline-bilstm-pointer-8k
- Adaptador LoRA Flan-T5-large: https://huggingface.co/feignOP/flan-t5-large-news-headlines-lora
- Repositorio de código y receta de entrenamiento: https://github.com/feignOP/news-headline-generation
- Dataset utilizado: https://huggingface.co/datasets/nis12ram/Inshorts-ds
- Paper de referencia (pointer-generator con coverage): See et al., 2017, "Get To The Point: Summarization with Pointer-Generator Networks" (no se incluye URL en la información disponible)
