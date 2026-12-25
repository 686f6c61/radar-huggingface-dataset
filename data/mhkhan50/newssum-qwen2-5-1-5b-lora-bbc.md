# MHkhan50/newssum-qwen2.5-1.5b-lora-bbc

## Resumen

NewsSum V2 es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, afinado por Muzammal Hussain (MHKhan50) para resumir articulos de noticias en ingles. Resuelve una tarea concreta: convertir una noticia en un resumen de frases completas que conserva hechos, nombres y cifras, con una longitud objetivo proporcional al articulo (aproximadamente el 45,5 % del numero de palabras). El checkpoint corresponde al modelo de semilla 0 de un estudio comparativo sin fuga de datos entre baseline extractivo (TextRank), transformers afinados y un LLM pequeno sobre el corpus BBC News Summary.

La relevancia practica esta en su tamano: el adaptador ocupa unos 0,1 GB sobre pesos de 1.500 millones de parametros, se entrena en una T4 en unos 70 minutos y reduce drásticamente la fabricacion de cifras (del 7,8 % en modo zero-shot al 0,8 % tras el ajuste). El coste es la especializacion: aprende a seleccionar y copiar frases del propio articulo en estilo BBC, no a producir resumenes abstractivos breves.

La model card advierte de que, en este conjunto de datos, un baseline TextRank ajustado en longitud obtiene 82,9 de ROUGE-Lsum frente a los 64,9 ± 0,5 de media del modelo afinado, lo que condiciona su eleccion frente a metodos extractivos clasicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT (rango 16, alpha 32, todas las capas lineales) |
| Parametros totales | 1,5 mil millones en el modelo base; tamano del repo del adaptador: 0,1 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se sirve en safetensors y el entrenamiento uso fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05 en todas las capas lineales. El entrenamiento se realizo durante 3 epocas con AdamW, tasa de aprendizaje 2e-4, tamano de lote efectivo 16, pesos base en fp16 sobre una NVIDIA T4 y una duracion aproximada de 70 minutos. La perdida se calculo unicamente sobre los tokens del resumen.

Los datos proceden de BBC News Summary (articulos de 2004 y 2005, cinco tematicas, un resumen por articulo). Se eliminaron 154 articulos casi duplicados de 2.225 y se fijo una particion 70/15/15 estratificada por tematica: 1.449 de entrenamiento, 311 de validacion y 311 de prueba; la particion esta publicada en el repositorio. Los titulares se eliminaron de la entrada. El prompt pide un resumen de aproximadamente 0,455 veces la longitud del articulo en palabras. Conviene resaltar que el 94,8 % de las frases de referencia son copias literales del articulo y que los resumenes tienen alrededor del 45 % de su extension, por lo que el modelo aprende una tarea de seleccion y copia en estilo BBC mas que de reescritura abstractiva.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat de Qwen2.5.
- Resumen extractivo de articulos de noticias: selecciona y copia frases conservando cifras, nombres y hechos.
- Control de longitud aproximado a traves de la indicacion del presupuesto de palabras en el prompt (0,455 × longitud del articulo).
- Generacion determinista recomendada (do_sample=False) para reducir variabilidad en produccion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio; son capacidades del modelo base no explotadas ni evaluadas en este ajuste.
- Multilingue: solo se declara y se entrena en ingles.

## Casos de uso

- Resumen automatico de teletipo en una redaccion: el modelo recibe la noticia sin titular y devuelve un resumen de frases completas en estilo informativo cronologico, util como primer borrador que el editor recorta.
- Agregadores de noticias en ingles: generar sinopsis consistentes en longitud para listados y boletines, controlando el presupuesto de palabras con la formula 0,455 × longitud.
- Archivado y recuperacion documental: crear resumenes indexables de articulos de 2004-2005 del corpus BBC para busquedas internas, siempre con atribucion de fuente por derechos de autor.
- Investigacion en NLP: reproducir el experimento de NewsSum V2 con las particiones publicadas y comparar frente a TextRank y transformers afinados en un entorno controlado.
- Evaluacion de pipelines de despliegue con PEFT: banco de pruebas de bajo coste (0,1 GB de adaptador) para medir latencia y throughput en GPU consumer antes de escalar a un modelo mayor.
- Filtrado y priorizacion de boletines: resumir cada pieza para que un sistema posterior clasifique por tematica o detecte menciones a entidades concretas.
- Prototipado educativo: ejemplo completo de ajuste LoRA reproducible en una T4 en unos 70 minutos, con codigo y cuaderno de Kaggle publicados.

## Benchmarks y rendimiento

Resultados publicados por el autor en los 311 articulos de prueba para este checkpoint (semilla 0):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 66,7 |
| ROUGE-2 | 54,6 |
| ROUGE-L | 41,8 |
| ROUGE-Lsum | 65,5 |
| BERTScore | 48,6 |
| Longitud media del resumen | 161 palabras |

| Comparativa interna | Valor |
|---|---|
| Media de ROUGE-Lsum en tres semillas | 64,9 ± 0,5 |
| ROUGE-Lsum del mismo modelo zero-shot | 38,3 |
| TextRank ajustado en longitud (sin entrenamiento) | 82,9 ROUGE-Lsum |
| Cifras no presentes en el articulo, zero-shot | 7,8 % |
| Cifras no presentes en el articulo, tras el ajuste | 0,8 % |

No hay evaluacion humana ni metricas de exactitud factual reportadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en fp16 para los pesos de 1,5B mas la cache KV; el adaptador apenas anade 0,1 GB. En cuantizacion de 8 bits o 4 bits del modelo base (no proporcionada en el repo) el consumo baja de forma sustancial, pero esas variantes hay que generarlas.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento, unos 70 minutos), RTX 3060/4060, RTX 4090, A100 y H100 para lotes mayores.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 4-6 GB de VRAM libre usando el modelo base en fp16 o cuantizado.
- Opciones de despliegue: transformers + PEFT (metodo indicado por el autor), conversion del adaptador a GGUF para llama.cpp u Ollama, vLLM o TGI si se fusiona el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada; la generacion con do_sample=False y max_new_tokens=400 es la configuracion documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ROUGE-Lsum) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSum V2 (este) | 1,5B + LoRA | No disponible | 64,9 ± 0,5 (media 3 semillas) | Apache 2.0 | Adaptador en Hugging Face |
| TextRank ajustado en longitud | Sin entrenamiento | Depende del articulo | 82,9 | No aplica | Implementacion clasica |
| Qwen2.5-1.5B-Instruct zero-shot | 1,5B | No disponible | 38,3 | Apache 2.0 | Base publico en Hugging Face |
| Qwen2.5-3B-Instruct / 7B-Instruct | 3B / 7B | No disponible | No disponible | Apache 2.0 | Base publico en Hugging Face |

La comparacion relevante es la del propio estudio: el baseline extractivo supera al modelo afinado en este corpus porque las referencias son frases extraidas. Qwen2.5-3B y 7B figuraban en el estudio comparativo pero no hay cifras en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con unos 1.450 articulos BBC de 2004 y 2005: el estilo y las tematicas son estrechos y puede degradarse con otros dominios, fechas o variedades de ingles.
- Aprende a copiar frases del articulo (las referencias son 94,8 % literales); no produce resumenes abstractivos breves ni parafraseo.
- ROUGE y BERTScore se miden contra una unica referencia extractiva por articulo; no miden exactitud factual y no hubo evaluacion humana.
- Riesgo de alucinacion reducido pero no nulo: 0,8 % de cifras no presentes en el articulo tras el ajuste, frente al 7,8 % en zero-shot.
- Los articulos BBC estan protegidos por derechos de autor; el autor indica que el modelo es para investigacion y educacion aunque la licencia declarada sea Apache 2.0.
- El baseline TextRank sin entrenamiento obtiene 82,9 de ROUGE-Lsum en este corpus, por encima del modelo; considerar extractivo clasico si la metrica objetivo es esa.
- Solo ingles; no hay soporte multilingue ni evaluacion fuera del dominio de noticias.
- Longitud de contexto del modelo base no confirmada en la informacion proporcionada; articulos muy largos pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-qwen2.5-1.5b-lora-bbc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Repositorio de codigo y resultados: https://github.com/MHKhan50/NewsSum-Bench
- Particiones del experimento: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software y cuadernos (Zenodo): https://doi.org/10.5281/zenodo.24046039
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Pagina del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
