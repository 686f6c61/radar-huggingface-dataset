# feignOP/flan-t5-large-news-headlines-lora

## Resumen

El modelo `feignOP/flan-t5-large-news-headlines-lora` es un adaptador LoRA sobre `google/flan-t5-large` especializado en la generacion de titulares periodisticos a partir de resumenes de noticias de 60 palabras del corpus Inshorts. Lo desarrolla el usuario independiente feignOP y resuelve una tarea concreta de generacion abstracta de titulares en ingles, un subtipo de summarization con restricciones de longitud muy estrictas.

El adaptador anade 18,3 millones de pesos entrenables (un 2,3% del modelo base) mediante LoRA con rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del transformer (q, k, v, o, wi_0, wi_1, wo). Se selecciono como la mejor de 64 configuraciones evaluadas en validacion, que cubrieron prompting, adaptador solo de cabeza, LoRA y ajuste completo sobre Flan-T5 small, base y large.

Su relevancia es practica: demuestra que un adaptador LoRA pequeno sobre un modelo de 780 millones de parametros supera a un ajuste completo de Flan-T5-base (247,6 millones de parametros entrenables) en BERTScore, BLEU y chrF para esta tarea, con un coste de entrenamiento de una sola GPU L40S. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) con adaptador LoRA sobre Flan-T5-large |
| Parametros totales | No disponible (modelo base Flan-T5-large, aproximadamente 780M; el adaptador anade 18,3M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de uso trunca la entrada a 512 tokens |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Flan-T5-large, un transformer encoder-decoder de la familia T5 con instrucciones de ajuste (FLAN). Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 en todas las capas lineales de atencion y feed-forward (q, k, v, o, wi_0, wi_1, wo), lo que resulta en 18,3 millones de pesos entrenables, el 2,3% del total. El adaptador se puede fusionar con el modelo base mediante `merge_and_unload()` para inferencia sin sobrecoste.

El entrenamiento uso 8.000 articulos del dataset `nis12ram/Inshorts-ds`, con AdamW, learning rate 5e-4, weight decay 0,01, decaimiento lineal tras un 5% de warmup, batch efectivo de 32, gradient clipping de 1,0 y precision bf16 en una unica NVIDIA L40S. La validacion se decodificaba de forma greedy tras cada epoch, se conservaba la de mejor BERTScore y se aplicaba early stopping tras 2 epochs sin mejora. El signo de rupia se sustituyo por "Rs " durante el entrenamiento porque es un token desconocido para T5. El prompt empleado es fijo: "Write a headline for this news article: " seguido del texto.

## Capacidades

- Generacion de titulares periodisticos en ingles a partir de resumenes de noticias cortos (aproximadamente 60 palabras).
- Generacion de texto abstracta condicionada por prompt, heredada de Flan-T5-large.
- Comprension de resumenes de noticias de estilo Inshorts (ingles indio, formato breve).
- Decodificacion con beam search (beam 4 en la evaluacion) y control de repeticion mediante `no_repeat_ngram_size`.
- Capacidad multilingue limitada: el adaptador esta entrenado solo en ingles y no se ha evaluado en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatica de titulares en medios digitales: el adaptador recibe el resumen de una noticia y produce un titular en una sola pasada con beam search, adecuado para pipelines de publicacion donde se necesita un titular corto y fiel al contenido.
- Agregadores de noticias tipo Inshorts: al estar entrenado sobre ese formato, encaja directamente en flujos que ya trabajan con resumenes de 60 palabras y necesitan un titular consistente con el estilo editorial.
- Prototipado rapido de sistemas de summarization: al ser un adaptador LoRA fusionable sobre Flan-T5-large, permite montar un servicio de generacion de titulares con una sola GPU y sin entrenamiento adicional.
- Generacion de variantes de titular para test A/B: el modelo puede producir titulares alternativos cambiando la semilla o la estrategia de decodificacion, utiles para experimentacion editorial.
- Investigacion sobre eficiencia de PEFT: sirve como referencia reproducible de que un adaptador de 18,3M de parametros supera a un ajuste completo de un modelo mayor en una tarea concreta, con codigo y estudio publicados en el repositorio del autor.
- Filtrado y enriquecimiento de datasets periodisticos: el modelo puede generar titulares para articulos que carecen de ellos en corpus de noticias, facilitando tareas posteriores de indexacion o busqueda.
- Educacion y demos de NLP: ejemplo didactico de fine-tuning con LoRA sobre T5 para tareas seq2seq, con hiperparametros y resultados documentados.

## Benchmarks y rendimiento

Resultados sobre 1.000 articulos de test, semilla 42, beam 4, comparados con el titular en minusculas (BERTScore con roberta-large, sacreBLEU 13a):

| Modelo | Parametros entrenables | BERTScore F1 | BLEU | chrF |
|---|---:|---:|---:|---:|
| Flan-T5-large + LoRA (este adaptador) | 18,3M | 0,924 | 25,88 | 54,34 |
| Flan-T5-base, ajuste completo | 247,6M | 0,921 | 24,12 | 52,71 |
| Flan-T5-base + LoRA | 6,8M | 0,920 | 24,54 | 52,14 |
| Flan-T5-base, solo cabeza | 0,39M | 0,908 | 17,65 | 47,96 |

Frente a la referencia con mayusculas usada para los modelos RNN del mismo repositorio, este adaptador obtiene BERTScore 0,931, BLEU 23,6 y chrF 53,1, frente a 0,896, 9,7 y 37,6 del mejor BiLSTM pointer-generator.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Flan-T5-large (aproximadamente 780M de parametros) en bf16 requiere del orden de 1,5-2 GB solo para pesos; con el adaptador fusionado el sobrecoste es despreciable.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia basta una GPU consumer moderna con al menos 4-6 GB de VRAM libre, aunque el dato no esta confirmado en la model card.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se documenta una prueba concreta.
- Opciones de despliegue: `transformers` con `peft` (cargando el adaptador y fusionandolo con `merge_and_unload()`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BERTScore F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flan-T5-large + LoRA (este adaptador) | 18,3M entrenables (base ~780M) | No disponible (entrada truncada a 512 en el ejemplo) | 0,924 | MIT | Hugging Face |
| Flan-T5-base, ajuste completo | 247,6M | No disponible | 0,921 | Apache 2.0 (modelo base) | Hugging Face |
| Flan-T5-base + LoRA | 6,8M | No disponible | 0,920 | Apache 2.0 (modelo base) | Hugging Face |
| BiLSTM pointer-generator (mejor del repo) | No disponible | No disponible | 0,896 (referencia con mayusculas) | No disponible | Repositorio del autor |

## Limitaciones y advertencias

- Un solo seed: no hay barras de error ni intervalos de confianza en los resultados.
- Entrenado sobre resumenes de noticias cortos en ingles indio; estilos editoriales distintos y articulos largos no han sido evaluados.
- El prompt de uso es fijo ("Write a headline for this news article: "); desviarse de el puede degradar la calidad.
- El signo de rupia es un token desconocido para T5 y se sustituyo por "Rs " durante el entrenamiento; entradas con ese caracter sin normalizar pueden producir resultados peores.
- Riesgo de alucinacion: al ser un modelo generativo seq2seq, puede introducir detalles no presentes en el articulo original.
- Sesgos: no se documenta analisis de sesgos; al entrenarse sobre un corpus de noticias indias, puede reflejar sesgos editoriales de esa fuente.
- Licencia MIT declarada por el autor del adaptador; el modelo base Flan-T5-large se distribuye bajo Apache 2.0, por lo que conviene verificar la compatibilidad en uso comercial.
- Sin datos publicados sobre cuantizacion, latencia o throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/feignOP/flan-t5-large-news-headlines-lora
- Modelo base: https://huggingface.co/google/flan-t5-large
- Dataset: https://huggingface.co/datasets/nis12ram/Inshorts-ds
- Codigo y estudio completo: https://github.com/feignOP/news-headline-generation
