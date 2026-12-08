# feignOP/news-headline-bilstm-pointer

## Resumen

El modelo `feignOP/news-headline-bilstm-pointer` es un sistema seq2seq entrenado desde cero para generar titulares de noticias a partir de resumenes cortos de Inshorts (aproximadamente 60 palabras). Lo desarrolla el usuario independiente feignOP como parte de un estudio comparativo sobre generacion de titulares, y se publica como checkpoint de PyTorch (0,2 GB) bajo licencia MIT. No es un modelo de lenguaje de proposito general: es un generador de titulares especializado, de dominio muy acotado y tamano minimo (7,56 millones de pesos entrenables).

La arquitectura combina un encoder BiLSTM de 256 unidades por direccion con un decoder LSTM residual de 2 capas y atencion de Bahdanau, sobre embeddings FastText congelados de 300 dimensiones. La innovacion principal es el mecanismo pointer-generator con loss de cobertura (See et al., 2017), que permite copiar nombres propios y palabras raras directamente del articulo de entrada y penaliza la atencion repetida.

Es relevante ahora como referencia reproducible de que un modelo RNN pequeno con pointer y coverage puede alcanzar BERTScore F1 de 0,8960 en su dominio, aunque con BLEU de solo 9,69 y chrF de 37,62, y con titulares a menudo agramaticales. El propio autor recomienda un adaptador LoRA sobre Flan-T5-large del mismo proyecto cuando la calidad es prioritaria. No hay datos de contexto maximo, cuantizacion ni soporte multilingue mas alla del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq encoder-decoder: BiLSTM (256 unidades por direccion) + decoder LSTM residual de 2 capas (256) con atencion de Bahdanau y pointer-generator con coverage |
| Parametros totales | 7,56 millones de pesos entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de aproximadamente 60 palabras segun la model card) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en punto flotante) |
| Idiomas soportados | Ingles (ingles indio de noticias Inshorts) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`) + matrices de embeddings NumPy (`.npy`) + `config.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de seq2seq con atencion. El encoder es una BiLSTM de 256 unidades por direccion; el decoder es una LSTM residual de 2 capas de 256 unidades con atencion de Bahdanau. Los embeddings de entrada y salida son vectores FastText `crawl-300d-2M-subword` congelados, escalados por 13, con tokenizacion Moses sensible a mayusculas. La salida incorpora un mecanismo pointer-generator (See et al., 2017) que permite copiar tokens directamente del articulo fuente, y una loss de cobertura con lambda = 1 para evitar la atencion repetida sobre las mismas posiciones.

El entrenamiento se realizo desde cero sobre 8.000 articulos del dataset `nis12ram/Inshorts-ds` (resumenes cortos de noticias en ingles indio). No se menciona uso de RLHF, DPO ni preentrenamiento previo del cuerpo del modelo: solo los embeddings FastText estan preentrenados y congelados. La decodificacion usa beam search de anchura 10, penalizacion de longitud 0,6, prohibicion de pares de palabras repetidos y prohibicion de repetir una palabra inmediatamente despues de si misma. El checkpoint subido corresponde a la semilla 42 y a la epoca con mejor BERTScore de validacion.

## Capacidades

- Generacion de titulares de noticias en ingles a partir de resumenes de aproximadamente 60 palabras.
- Copia de nombres propios y entidades raras del texto fuente mediante el mecanismo pointer-generator.
- Control de repeticiones mediante loss de cobertura y restricciones de decodificacion (sin pares repetidos, sin repeticion inmediata).
- Decodificacion por beam search (anchura 10) con penalizacion de longitud configurable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no; solo ingles (orientado a ingles indio de noticias).
- No es un modelo conversacional ni de instrucciones.

## Casos de uso

- Generacion automatica de titulares en un CMS de noticias cortas: el modelo recibe el resumen de 60 palabras y devuelve un titular; encaja en pipelines editoriales donde se necesita un borrador rapido y el editor humano pule el resultado.
- Prototipado y docencia en NLP: al ser un seq2seq RNN de 7,56 M de parametros con codigo y receta de entrenamiento publicos, sirve para ensenar pointer-generator, coverage y beam search sin necesidad de GPUs grandes.
- Estudio comparativo de arquitecturas: el repositorio del autor compara este modelo con un adaptador LoRA de Flan-T5-large, por lo que es util como baseline RNN en experimentos de generacion de titulares.
- Etiquetado y aumentacion de datos: generar titulares sinteticos para aumentar un corpus de resumenes de noticias cortas, siempre con revision humana dado el riesgo de agramaticalidad.
- Experimentos de investigacion sobre copia de entidades: el mecanismo pointer permite estudiar como se copian nombres propios y terminos raros, y comparar con modelos basados en transformers.
- Despliegue en entornos con recursos minimos: al ser un checkpoint de 0,2 GB y 7,56 M de parametros, puede ejecutarse en CPU para inferencia por lotes de resumenes cortos, sin GPU dedicada.
- Generacion de titulares en ingles indio para medios regionales: el modelo esta entrenado especificamente en ese dominio y estilo, por lo que es adecuado para publicaciones de ese nicho.

## Benchmarks y rendimiento

Resultados sobre 1.000 articulos de test, referencia con mayusculas, media ± desviacion estandar sobre 3 semillas (la subida corresponde a la semilla 42):

| Modelo | BERTScore F1 | BLEU | chrF |
|---|---:|---:|---:|
| BiLSTM, sin pointer | 0,8736 ± 0,0008 | 3,16 | 22,44 |
| + pointer | 0,8959 ± 0,0005 | 9,67 | 37,05 |
| + pointer + coverage (este modelo) | 0,8960 ± 0,0005 | 9,69 | 37,62 |

Ejemplo cualitativo del conjunto de test:

| | |
|---|---|
| Referencia | 'Tamma Tamma Again' song from Badrinath Ki Dulhania released |
| Sin pointer | 'Single Rehne' song from 'Rustom' released |
| Este modelo | 'last Tamma Again' song from 'Badrinath Ki Dulhania' out |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 0,2 GB y el modelo tiene 7,56 M de parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: el checkpoint es PyTorch puro y se ejecuta con el codigo del repositorio del autor (`generate.py`). No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de transformers estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BERTScore F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feignOP/news-headline-bilstm-pointer | 7,56 M | no disponible (entrada ~60 palabras) | 0,8960 | MIT | Hugging Face + GitHub |
| feignOP/flan-t5-large-news-headlines-lora | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| BiLSTM sin pointer (mismo estudio) | no disponible | no disponible | 0,8736 | MIT | dentro del repositorio del autor |
| BiLSTM + pointer (mismo estudio) | no disponible | no disponible | 0,8959 | MIT | dentro del repositorio del autor |

El propio autor indica que el adaptador LoRA sobre Flan-T5-large del mismo proyecto es mejor opcion cuando la calidad importa, aunque no se publican metricas comparativas en la informacion disponible. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 8.000 resumenes cortos de noticias en ingles indio; el rendimiento cae en otros estilos y en articulos mas largos.
- Los titulares generados son a menudo agramaticales aunque contengan los nombres correctos, segun reconoce el propio autor.
- BLEU de 9,69 y chrF de 37,62 indican una calidad lexica limitada; no es adecuado para produccion sin revision humana.
- Riesgo de alucinacion y de copia incorrecta de entidades, aunque el mecanismo pointer reduce la invencion de nombres.
- Solo soporta ingles; no hay capacidades multilingues.
- No es un modelo de instrucciones ni conversacional; no admite tool calling ni agentes.
- Licencia MIT: permite uso comercial, pero sin garantias del autor.
- Requiere ejecutar codigo del repositorio del autor; no es compatible con pipelines estandar de transformers.
- El checkpoint subido corresponde a una unica semilla (42); la variabilidad entre semillas es baja en BERTScore pero no se detalla en otras metricas.

## Enlaces

- Hugging Face: https://huggingface.co/feignOP/news-headline-bilstm-pointer
- Repositorio de codigo, receta de entrenamiento y estudio completo: https://github.com/feignOP/news-headline-generation
- Adaptador LoRA de Flan-T5-large del mismo proyecto: https://huggingface.co/feignOP/flan-t5-large-news-headlines-lora
- Dataset utilizado: https://huggingface.co/datasets/nis12ram/Inshorts-ds
- Paper de referencia del pointer-generator (See et al., 2017): no disponible en la informacion proporcionada como enlace directo.
