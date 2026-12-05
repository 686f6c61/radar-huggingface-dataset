# MHkhan50/newssum-bart-base-bbc

## Resumen

NewsSum V2 es un ajuste fino de `facebook/bart-base` para resumen extractivo de noticias en ingles, entrenado sobre el conjunto BBC News Summary. Lo desarrolla Muzammal Hussain (usuario MHkhan50) como parte de un estudio comparativo sin fuga de datos entre lineas base extractivas, transformadores ajustados y un modelo de lenguaje pequeno. El checkpoint publicado es el de semilla 0 del estudio y esta pensado como referencia reproducible, no como producto.

El modelo resuelve una tarea muy concreta: dado un articulo de la BBC de 2004-2005, seleccionar y copiar las frases que formarian el resumen en el estilo de la casa. Esto es importante porque las referencias del dataset son extractivas en un 94,8 % (frases copiadas literalmente del articulo), de modo que el modelo aprende seleccion y copia, no abstraccion. El paper asociado concluye que una linea base TextRank sin entrenamiento supera a este modelo en ROUGE-Lsum (82,9 frente a 68,4), lo que convierte al checkpoint en un caso de estudio sobre metricas y sesgos de evaluacion.

Arquitectura BART encoder-decoder estandar con 139,47 millones de parametros, contexto de entrada de 1024 tokens y salida de hasta 320 tokens. Se distribuye en safetensors (fp16) y en una copia ONNX cuantizada para ejecucion en navegador con Transformers.js. Licencia Apache 2.0, aunque los datos de entrenamiento son material con copyright de la BBC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART), 6 capas de encoder y 6 de decoder |
| Parametros totales | 139.470.681 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens de entrada; 320 tokens de salida maximos |
| Tipos de cuantizacion | ONNX q8 (int8) para Transformers.js; pesos originales en fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp16) y ONNX |

## Arquitectura y entrenamiento

BART-base: transformer encoder-decoder con atencion bidireccional en el encoder y autorregresiva en el decoder, preentrenado por denoising y ajustado aqui de forma completa (full fine-tuning). El entrenamiento usa AdamW con learning rate 5e-5, batch de 8, schedule lineal con 5 % de warm-up y autocast fp16 sobre una NVIDIA T4. Se aplica early stopping sobre la perdida de validacion: 8 epocas con el mejor punto en la epoca 6. Entrada truncada a 1024 tokens y salida a 320.

Datos: BBC News Summary, articulos de 2004 y 2005 en cinco tematicas con un resumen por articulo. Se eliminaron 154 articulos casi duplicados de los 2225 originales y se fijo un split 70/15/15 estratificado por tematica: 1449 de entrenamiento, 311 de validacion y 311 de test. Los titulares se retiraron de la entrada. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre pares articulo-resumen. La innovacion metodologica no esta en el modelo sino en el diseno del estudio: split sin fuga, evaluacion con ROUGE y BERTScore y comparacion con una linea base extractiva ajustada en longitud.

## Capacidades

- Generacion de resumenes extractivos de noticias en ingles, con seleccion de frases y estilo de la BBC.
- Generacion de texto condicionada (seq2seq) mediante `pipeline("summarization")` de Transformers.
- Ejecucion en navegador mediante Transformers.js con pesos ONNX q8.
- Decodificacion con beam search (`num_beams=4`) y control de repeticiones (`no_repeat_ngram_size=3`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking ni capacidades de vision o audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Resumen de articulos de agencias en ingles dentro de un pipeline de monitorizacion de medios: el modelo reduce un texto de hasta 1024 tokens a unas 136 palabras en estilo periodistico, adecuado para boletines internos.
- Generacion de extractos para indices de busqueda: al copiar frases literales del original, los fragmentos resultantes son utiles como snippets sin riesgo de parafrasis infiel.
- Prototipado rapido en navegador: la copia ONNX q8 permite montar una demo de resumen en una pagina web sin backend, util para validar producto antes de invertir en infraestructura.
- Linea base de evaluacion: sirve como referencia reproducible (semilla 0) para comparar metodos extractivos y abstractivos sobre el mismo split publicado.
- Docencia e investigacion sobre metricas: permite reproducir el hallazgo de que ROUGE favorece la copia de frases y que TextRank supera al transformer ajustado en este dataset.
- Filtrado y triaje de noticias: dado el bajo coste de inferencia (139 M de parametros), se puede ejecutar en CPU para preclasificar y resumir volumenes moderados de articulos.

## Benchmarks y rendimiento

Resultados del checkpoint sobre los 311 articulos de test, segun la model card:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 69,3 |
| ROUGE-2 | 59,7 |
| ROUGE-L | 48,4 |
| ROUGE-Lsum | 68,4 |
| BERTScore | 55,1 |
| Longitud media del resumen | 136 palabras |

Media de ROUGE-Lsum en tres semillas de entrenamiento: 67,8 ± 1,3. Comparacion interna del estudio: la linea base TextRank ajustada en longitud obtiene 82,9 ROUGE-Lsum, por encima de este modelo. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp16 para inferencia (139 M de parametros, unos 280 MB de pesos); en torno a 500 MB en q8 ONNX.
- GPU recomendadas: cualquier GPU con 2 GB o mas; el entrenamiento se hizo en una NVIDIA T4.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090, e incluso en CPU para lotes pequenos.
- Despliegue: Transformers con `pipeline`, ONNX Runtime, Transformers.js en navegador, y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles de forma medida; por tamano se espera decodificacion de decenas de tokens por segundo en CPU y muy superior en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/newssum-bart-base-bbc | 139 M | 1024 | Ajuste fino BART en BBC News Summary | apache-2.0 | Hugging Face, ONNX |
| facebook/bart-base | 139 M | 1024 | Preentrenado general, sin ajuste a resumen de noticias | MIT | Hugging Face |
| TextRank (linea base del estudio) | sin parametros | no aplica | Extractivo no supervisado | no aplica | Codigo en el repositorio del estudio |
| Un LLM pequeno del estudio | no disponible | no disponible | Generativo | no disponible | no disponible |

En ROUGE-Lsum sobre el mismo test, este checkpoint obtiene 68,4 frente a 82,9 de TextRank. No hay datos publicados del LLM pequeno en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: solo noticias de la BBC de 2004 y 2005 en cinco tematicas; el estilo y los temas no se generalizan.
- Aprende a copiar frases, no a abstraer; no produce resumenes sinteticos ni condensa ideas.
- Las metricas ROUGE y BERTScore se calculan contra una unica referencia extractiva y no miden veracidad factual; no se realizo evaluacion humana.
- Riesgo de alucinacion bajo en la practica por el caracter extractivo, pero puede concatenar frases fuera de orden o perder el hilo argumental del articulo.
- Solo ingles; no hay soporte multilingue.
- Los articulos de la BBC estan protegidos por copyright; el autor indica que el modelo es para investigacion y educacion, lo que limita el uso comercial aunque la licencia del checkpoint sea Apache 2.0.
- Contexto de entrada limitado a 1024 tokens: articulos mas largos se truncan y pueden perder informacion relevante.
- El hallazgo del paper (TextRank supera al modelo) sugiere que no es la opcion adecuada si el objetivo es maximizar ROUGE en este dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-bart-base-bbc
- Repositorio del estudio: https://github.com/MHKhan50/NewsSum-Bench
- Splits publicados: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Paper en Zenodo: https://doi.org/10.5281/zenodo.24136873
- Software y resultados en Zenodo: https://doi.org/10.5281/zenodo.24046039
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Modelo base: https://huggingface.co/facebook/bart-base
- Demo Space (referenciada en la model card): https://huggingface.co/spaces/{user}/newssum-demo
