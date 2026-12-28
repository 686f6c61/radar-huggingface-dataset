# minagayid/atlas-tariff-headings

## Resumen

atlas-tariff-headings es un clasificador de texto multilingue basado en distilbert-base-multilingual-cased, desarrollado por el usuario de Hugging Face minagayid. Su tarea es mapear una descripcion de producto a una partida arancelaria de cuatro digitos (HS4), entrenado con pares descripcion-partida extraidos de dos aranceles nacionales: Estados Unidos (10.137 filas, 678 partidas) y Egipto (7.402 filas, 631 partidas), con un total de 17.539 filas sobre 771 partidas distintas.

El modelo se publica explicitamente como artefacto de investigacion para comparar frente al clasificador basado en listas de palabras y naive-Bayes que el sitio del autor sirve en produccion. Segun la propia model card, no es el modelo en produccion y rinde peor que este en la tarea objetivo. Con 135.917.571 parametros en el checkpoint y un tamano de repositorio de 0,5 GB, el modelo tiene una relevancia limitada como referencia metodologica mas que como herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, base distilbert-base-multilingual-cased) |
| Parametros totales | 135.917.571 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max sequence length de 64 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe e ingles (segun tags del autor); la model card no detalla cobertura |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-multilingual-cased, un transformer encoder destilado de BERT multilingue, al que se anade una cabeza de clasificacion sobre 771 clases correspondientes a las partidas arancelarias del corpus. El entrenamiento se realizo durante 3 epocas con una tasa de aprendizaje de 3e-5 y una longitud maxima de secuencia de 64 tokens, en una GPU gratuita de Kaggle con 3,5 minutos de entrenamiento y 4,5 minutos para toda la ejecucion, incluyendo la construccion de los pares desde los aranceles del repositorio.

Los datos provienen de las descripciones y partidas publicadas en dos aranceles nacionales: Estados Unidos (10.137 filas, 678 partidas) y Egipto (7.402 filas, 631 partidas), sumando 17.539 filas sobre 771 partidas. El split de evaluacion es un 20 % retenido (3.508 filas) tomado con semilla 7 y dividido por jurisdiccion despues. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; se trata de un ajuste supervisado de clasificacion.

## Capacidades

- Clasificacion de texto en una de 771 partidas arancelarias HS4 (indice de salida = posicion en labels.json).
- Procesamiento de descripciones en ingles y arabe, aunque el rendimiento en arabe es muy bajo.
- Salida top-1 y top-5 sobre la lista de partidas.
- No tiene capacidades generativas: no genera texto, codigo ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion preliminar de descripciones de producto en aranceles estadounidenses: el modelo puede asignar una partida HS4 a descripciones con la redaccion propia de los aranceles, aunque con un top-1 del 48,79 % queda por debajo del clasificador basado en listas de palabras (84,70 %).
- Investigacion comparativa de clasificadores arancelarios: sirve como referencia reproducible para medir frente a enfoques basados en listas de palabras o naive-Bayes sobre el mismo corpus.
- Procesamiento de descripciones en arabe donde no existe alternativa: el clasificador desplegado del autor no puede leer arabe, por lo que este modelo, pese a su top-1 del 14,37 %, cubre un hueco que el otro no cubre.
- Generacion de etiquetas candidatas top-5 para revision humana: con un top-5 del 67,41 % en descripciones estadounidenses, puede proponer cinco partidas para que un especialista aduanero elija.
- Prototipado rapido en entornos con recursos limitados: el modelo cabe en una GPU de consumo y se entrena en minutos en una GPU gratuita de Kaggle, lo que permite iterar sobre nuevos aranceles.
- Analisis de cobertura de partidas arancelarias: al mapear descripciones a las 771 partidas del corpus, puede ayudar a detectar partidas poco representadas o descripciones mal etiquetadas en los aranceles fuente.
- Filtrado previo en pipelines documentales: como primera etapa para descartar partidas improbables antes de un sistema de clasificacion mas costoso, siempre que se acepte su tasa de error.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron en una unica ejecucion de evaluacion en fp32 sobre el mismo split del entrenamiento (3.508 filas retenidas, semilla 7). El clasificador desplegado basado en listas de palabras se volvio a ejecutar sobre exactamente las mismas filas estadounidenses para que la comparacion fuera fila a fila.

| Conjunto | Metrica | atlas-tariff-headings | Clasificador desplegado (listas de palabras) |
|---|---|---|---|
| 2.019 filas retenidas de EE. UU. | top-1 | 0,4879 | 0,8470 |
| 2.019 filas retenidas de EE. UU. | top-5 | 0,6741 | 0,9594 |
| 1.489 filas retenidas de Egipto | top-1 | 0,1437 | no puede leer arabe |
| 1.489 filas retenidas de Egipto | top-5 | 0,3177 | no puede leer arabe |
| 3.508 filas retenidas totales | top-1 | 0,3418 | no disponible |
| 3.508 filas retenidas totales | top-5 | 0,5228 | no disponible |

La model card indica que la ejecucion de entrenamiento imprimio top-1 0,3150 y top-5 0,4843 para todo el conjunto retenido, cifras superadas por las anteriores (0,3418 y 0,5228) porque el bucle de entrenamiento evaluo en fp16 y esta evaluacion en fp32. La cifra publicada del clasificador desplegado por su autor es 0,855 top-1 y 0,969 top-5 sobre su propio quinto retenido del mismo corpus estadounidense, coherente con los 0,8470 y 0,9594 medidos aqui. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 135,9 millones de parametros en fp32 el checkpoint ocupa aproximadamente 0,54 GB, y el repositorio completo 0,5 GB.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en una GPU gratuita de Kaggle, lo que indica que cabe en GPU de consumo.
- Cabe en GPU de consumo: si, al tratarse de un DistilBERT de 136 millones de parametros.
- Opciones de despliegue: no se indican en la model card; por arquitectura (DistilBERT con pipeline text-classification) es compatible con librerias de transformers y servidores de inferencia estandar, aunque no hay confirmacion del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (top-1 EE. UU.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-tariff-headings | 135.917.571 | no disponible (entrenado a 64 tokens) | 0,4879 | apache-2.0 | Hugging Face |
| Clasificador desplegado del autor (listas de palabras + naive-Bayes) | no disponible | no disponible | 0,8470 | no disponible | no disponible en Hugging Face |
| distilbert-base-multilingual-cased (modelo base, sin ajuste arancelario) | no disponible en la informacion | no disponible | no aplica (no clasifica partidas) | apache-2.0 | Hugging Face |

No se conocen otros modelos comparables de clasificacion arancelaria HS4 en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte de que no es el modelo en produccion y de que rinde peor que el clasificador basado en listas de palabras en la tarea para la que fue entrenado: 0,4879 frente a 0,8470 de top-1 en descripciones estadounidenses.
- En descripciones egipcias en arabe el top-1 es de 0,1437, es decir, falla aproximadamente seis de cada siete veces.
- Entrenado con la redaccion de los aranceles; sobre titulos de producto de proveedores rendira peor que sobre las descripciones aprendidas.
- El split de prueba es aleatorio sobre el mismo corpus, por lo que mide aprendizaje del corpus y no transferencia a las palabras de un usuario nuevo.
- El modelo nombra una partida arancelaria, nunca un tipo impositivo ni una clasificacion legal.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si en el sentido de asignar partidas incorrectas con confianza; el top-1 global es de 0,3418.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor lo publica como artefacto de investigacion, no como modelo de producto.
- Caveat de medicion: las cifras de entrenamiento (0,3150/0,4843) estan en fp16 y las definitivas (0,3418/0,5228) en fp32; deben citarse estas ultimas.
- Cobertura de idiomas: los tags declaran arabe e ingles, pero la model card no detalla el alcance multilingue real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/atlas-tariff-headings
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Scripts de entrenamiento y construccion de datos (referenciados en la model card): tools/tariff-train/build_dataset.py y tools/tariff-train/train_kaggle.py dentro del repositorio del modelo.
