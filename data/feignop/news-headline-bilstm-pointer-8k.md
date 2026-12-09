# feignOP/news-headline-bilstm-pointer-8k

## Resumen

El modelo `feignOP/news-headline-bilstm-pointer-8k` es un generador de titulares de noticias entrenado desde cero por el autor `feignOP` sobre un subconjunto de 8.000 articulos del dataset Inshorts. La tarea es concreta: a partir de un resumen periodistico de aproximadamente 60 palabras en ingles, el modelo produce un titular. No es un modelo de lenguaje generalista, sino un sistema seq2seq especializado en una unica tarea de generacion abstractiva con capacidad de copia.

Arquitectonicamente es un encoder-decoder clasico: un BiLSTM de 256 unidades por direccion en el encoder y un decoder LSTM residual de dos capas con atencion de Bahdanau. La innovacion principal es el mecanismo pointer-generator de See et al. (2017), que permite copiar nombres propios y palabras poco frecuentes directamente del articulo de entrada, junto con una perdida de cobertura (coverage loss) para evitar repeticiones en la atencion.

El modelo forma parte de un estudio comparativo mas amplio en el que se evaluaron arquitecturas RNN, GRU, LSTM y Flan-T5 sobre el mismo split de 8.000 articulos. Existe una version hermana entrenada sobre 86.312 articulos que obtiene mejores resultados. Este checkpoint concreto (semilla 42) esta pensado como referencia reproducible del estudio, no como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder seq2seq: BiLSTM + decoder LSTM residual de 2 capas con atencion de Bahdanau y pointer-generator |
| Parametros totales | 23.136.294 (7,56 M entrenables; el resto corresponde a embeddings FastText congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de aproximadamente 60 palabras) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | Ingles (ingles indio periodistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), safetensors, matrices FastText en .npy |

## Arquitectura y entrenamiento

El encoder es un BiLSTM con 256 unidades por direccion que procesa la tokenizacion Moses con distincion de mayusculas. Los embeddings de entrada son vectores FastText crawl-300d-2M-subword congelados y escalados por un factor de 13. El decoder es un LSTM residual de dos capas con 256 unidades que emplea atencion de Bahdanau sobre los estados del encoder. La capa de salida combina una distribucion de vocabulario generativa con una distribucion de copia sobre los tokens de entrada (pointer-generator), de modo que el modelo puede emitir palabras fuera del vocabulario copiandolas del articulo fuente.

El entrenamiento se realizo desde cero sobre 8.000 articulos del dataset `nis12ram/Inshorts-ds`, con una perdida de cobertura con lambda igual a 1 para penalizar la atencion repetida. La decodificacion usa beam search de anchura 10, penalizacion de longitud de 0,6 y restricciones que prohiben repetir pares de palabras o una palabra inmediatamente despues de si misma. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado con seleccion del checkpoint por BERTScore de validacion.

## Capacidades

- Generacion de titulares periodisticos a partir de resumenes de noticias de aproximadamente 60 palabras en ingles.
- Copia de nombres propios, entidades y palabras poco frecuentes mediante el mecanismo pointer.
- Reduccion de repeticiones en la salida gracias a la perdida de cobertura y a las restricciones de decodificacion.
- Generacion abstractiva con beam search (anchura 10) y penalizacion de longitud.
- Procesamiento de texto en ingles con tokenizacion Moses sensible a mayusculas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion automatica de titulares en un CMS periodistico: el modelo recibe el resumen o lead de una noticia y devuelve un titular candidato que un editor puede revisar, aprovechando la copia de entidades para conservar nombres propios.
- Prototipado academico de arquitecturas seq2seq: sirve como linea base reproducible para comparar pointer-generator frente a transformers en tareas de resumen corto, dado que el checkpoint y la receta estan publicados.
- Etiquetado rapido de resumenes en un pipeline de agregacion de noticias: para cada item de un feed Inshorts se genera un titular de trabajo que alimenta busquedas o indices internos.
- Estudio de tecnicas de copia y cobertura: el modelo permite experimentar con variantes de attention y coverage loss sin reentrenar desde cero, ya que el codigo y los pesos estan disponibles.
- Generacion de titulares en entornos con recursos muy limitados: con 7,56 M parametros entrenables y embeddings congelados, la inferencia cabe en CPU y en GPUs de gama baja, lo que facilita despliegues docentes o de demostracion.
- Benchmark de metricas de generacion: util para validar implementaciones de BLEU, chrF y BERTScore contra los valores publicados (BLEU 9,69, chrF 37,62, BERTScore F1 0,8960) en un conjunto de test fijo.

## Benchmarks y rendimiento

Resultados sobre 1.000 articulos de test, referencia con mayusculas, media de 3 semillas (esta subida es la semilla 42; desviacion tipica entre semillas inferior a 0,001):

| Modelo | BERTScore F1 | BLEU | chrF |
|---|---:|---:|---:|
| BiLSTM sin pointer | 0,874 | 3,16 | 22,44 |
| BiLSTM + pointer | 0,8959 | 9,67 | 37,05 |
| BiLSTM + pointer + coverage (este modelo) | 0,8960 | 9,69 | 37,62 |

No se han publicado comparaciones directas con modelos transformer en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado que el checkpoint completo ocupa aproximadamente 0,2 GB y los embeddings FastText se cargan como matrices .npy.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090) y en hardware integrado.
- Opciones de despliegue: el modelo es un checkpoint PyTorch plano que requiere el codigo del repositorio `github.com/feignOP/news-headline-generation`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por muestra en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feignOP/news-headline-bilstm-pointer-8k | 23,1 M (7,56 M entrenables) | No disponible | 9,69 | MIT | Hugging Face + GitHub |
| feignOP/news-headline-bilstm-pointer (86k articulos) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| feignOP/flan-t5-large-news-headlines-lora | No disponible (adaptador LoRA sobre Flan-T5-large) | No disponible | No disponible | No disponible | Hugging Face |

La model card indica que el adaptador LoRA sobre Flan-T5-large del mismo proyecto es una mejor opcion cuando la calidad es prioritaria. No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 8.000 resumenes cortos de noticias en ingles indio; el rendimiento cae con otros estilos periodisticos y con articulos mas largos.
- Los titulares generados son a menudo agramaticales aunque conserven los nombres correctos, segun reconoce el propio autor.
- Riesgo de alucinacion limitado por el mecanismo pointer, pero la generacion abstractiva puede introducir terminos no presentes en la fuente.
- No apto para produccion sin revision editorial; el autor recomienda el adaptador Flan-T5 LoRA para casos donde la calidad sea critica.
- Requiere el codigo del repositorio para la inferencia; no existe integracion con librerias estandar de despliegue.
- Licencia MIT, que permite uso comercial, pero sin garantias de calidad ni soporte.
- Cobertura multilingue nula fuera del ingles.
- El checkpoint corresponde a una unica semilla (42) de un estudio de tres semillas; la variabilidad entre semillas es inferior a 0,001 segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/feignOP/news-headline-bilstm-pointer-8k
- Version con 86.312 articulos: https://huggingface.co/feignOP/news-headline-bilstm-pointer
- Adaptador LoRA sobre Flan-T5-large: https://huggingface.co/feignOP/flan-t5-large-news-headlines-lora
- Repositorio de codigo y receta de entrenamiento: https://github.com/feignOP/news-headline-generation
- Dataset de entrenamiento: https://huggingface.co/datasets/nis12ram/Inshorts-ds
