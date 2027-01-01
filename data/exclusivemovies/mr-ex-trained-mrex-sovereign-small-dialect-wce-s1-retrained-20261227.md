# ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-retrained-20261227

## Resumen

MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-retrained-20261227 es un checkpoint de un modelo propio de Exclusive Movies Ltd (Egipto/Reino Unido) reentrenado sobre la porcion dialectal del conjunto de datos arsarcasm-v2. El modelo dispone de una "cabeza dialectal" sobre la que se evalua la clasificacion de dialectos arabigos en cinco clases (msa, egyptian, gulf, levantine, maghrebi), y esta ficha se centra en la variante con perdida ponderada por clase (weighted) que el autor publica en este repositorio.

El modelo se presenta como un experimento aislado: un unico epoch sobre las filas de entrenamiento de arsarcasm-v2, evaluado sobre una porcion fija de 1216 filas del test. La relevancia del resultado es limitada, dado que la porcion esta dominada por arabe estandar moderno (945 de 1216 filas, un 77,7 %), de modo que la metrica de accuracy refleja principalmente el rendimiento en msa. El tamano del repositorio es de 0,0 GB, lo que sugiere que no contiene pesos completos o que el contenido no ha sido subido.

No hay informacion publica disponible sobre arquitectura, numero de parametros, contexto o datos de entrenamiento mas alla de los mencionados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo trabaja sobre arabe y sus variedades dialectales segun los datos de evaluacion) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria, todos los derechos reservados) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base "mrex". Se indica que el checkpoint se construyo cargando el modelo con su propio builder y tokenizer, conservando unicamente los pesos cuyas formas coincidian. Se realizo un unico epoch sobre el total de filas de entrenamiento de arsarcasm-v2, en dos variantes: con perdida ponderada por clase y sin ella. En este repositorio se publica la variante ponderada, con pesos por clase [0.293, 0.938, 3.897, 4.022, 10.0] correspondientes a las cinco clases dialectales ordenadas de la lista.

La evaluacion se hace mediante argmax voraz sobre la cabeza dialectal, sin calibracion ni ensamblado. No se menciona el uso de RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens o la composicion detallada del dataset de entrenamiento.

## Capacidades

- Clasificacion de textos en cinco clases dialectales del arabe: msa, egyptian, gulf, levantine y maghrebi.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documentan capacidades multilingues fuera del arabe y sus variedades.
- La model card no menciona capacidades especiales adicionales.

## Casos de uso

- Clasificacion dialectal en pipelines de procesamiento de arabe: el modelo emite una de cinco etiquetas, lo que permite etiquetar corpus o moderar contenido segun la variedad dialectal detectada. La utilidad es limitada porque los resultados publicados sobre la porcion de evaluacion muestran un recall muy bajo en las clases minoritarias (egyptian 0,169; gulf 0,099; levantine 0,053; maghrebi 0,0), por lo que su uso en produccion requeriria una calibracion y un umbral adicionales.
- Investigacion sobre clasificacion de dialectos: el checkpoint constituye un punto de partida reproducible para reproducir la evaluacion sobre la porcion fija de 1216 filas y comparar variantes de perdida.
- Ajuste fino por variante: como el repositorio almacena un checkpoint por variante de perdida, se puede comparar el efecto de la ponderacion de clases sobre el rendimiento por dialecto en una misma porcion.
- Generacion de datos etiquetados: la salida de la cabeza dialectal puede utilizarse como etiqueta silver para filtrar o reagrupar contenido en corpus arabes, siempre que se tolere el bajo recall en clases minoritarias.
- Deteccion reforzada de dialectos minoritarios: la ponderacion agresiva (hasta 10,0 para maghrebi) indica una intencion de privilegiar la cobertura de clases minoritarias frente a la msa, lo que puede interesar a proyectos con desequilibrio de clases severo.
- Evaluacion comparativa interna: la tabla publicada permiten fijar una linea base interna ("before" 0,134) para verificar mejoras de ajustes posteriores, aunque no frente a modelos de terceros, ya que el autor declara explicitamente que la barra de comparacion no esta medida.

## Benchmarks y rendimiento

La unica tabla disponible corresponde a la evaluacion en la porcion de 1216 filas, con el clasificador de suelo mayoritario como referencia. El suelo de 0,7771 corresponde a predecir siempre msa.

| Variante de perdida | Antes | Despues | Delta vs suelo 0.7771 | Indices emitidos | msa recall | egyptian | gulf | levantine | maghrebi |
|---|---|---|---|---|---|---|---|---|---|
| weighted | 0,134 | 0,5987 | -0,1784 | 4 | 0,733 | 0,169 | 0,099 | 0,053 | 0,0 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor aclara que no se ha medido ningun modelo competidor sobre estas 1216 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y no se publican pesos ni parametros).
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.
- Dada la ausencia de informacion de arquitectura y parametros, no es posible estimar requisitos de memoria ni de computo.

## Comparativa con modelos similares

No disponible. El autor reconoce que no se ha medido ningun modelo competidor en la misma porcion, por lo que no hay base para una comparativa con alternativas de clasificacion dialectal arabe como CAMeL-BERT, AraBERT o MARBERT.

## Limitaciones y advertencias

- Sesgo de la porcion de evaluacion: 945 de 1216 filas (77,7 %) son msa, de modo que la accuracy de 0,5987 esta dominada por la clase mayoritaria.
- Recall muy bajo en clases minoritarias: maghrebi es 0,0, levantine 0,053, gulf 0,099 y egyptian 0,169; el modelo las confunde mayoritariamente con msa.
- El resultado queda por debajo del clasificador de suelo que predice siempre msa (delta de -0,1784 frente a 0,7771): en terminos de accuracy global, el modelo es peor que un predictor constante.
- Riesgo de sobreajuste a un unico epoch y a los pesos heredados del modelo original; no se documenta validacion independiente.
- Licencia propietaria: no se permite copiar, reproducir, modificar, publicar, distribuir, sublicenciar ni vender, en todo o en parte, sin permiso escrito previo de Exclusive Movies Ltd. Uso comercial prohibido sin autorizacion.
- El repositorio no contiene pesos visibles (0,0 GB), por lo que no es directamente desplegable.
- Legislacion aplicable: leyes de la Republica Arabe de Egipto y tribunales de El Cairo.
- Componentes de terceros referenciados (PyTorch, Redis, Neo4j, m2m100_418M, Phi-3-mini-128k-instruct y Habibi-TTS) mantenidos bajo sus licencias originales; habra que verificar el uso de Habibi-TTS (CC BY-NC-SA 4.0, no comercial).
- Los datos de arsarcasm-v2 mantienen sus propios terminos.
- No se han publicado planes de mantenimiento ni garantia de soporte del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-retrained-20261227
- Contacto para permisos de licencia: info@exclusivemoviess.com
- No se han encontrado enlaces adicionales (papers, blogs, repositorios o demos) en la informacion proporcionada.
