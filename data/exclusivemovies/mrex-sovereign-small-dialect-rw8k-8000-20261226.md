# ExclusiveMovies/mrex-sovereign-small-dialect-rw8k-8000-20261226

## Resumen

mrex-sovereign-small-dialect-rw8k-8000-20261226 es un clasificador de dialectos del arabe desarrollado por ExclusiveMovies. Toma como punto de partida el modelo base `wce-s1` (publicado como `mrex-sovereign-small-dialect-wce-s1-trained-800-20261225`) y se entrena durante 8.000 pasos adicionales con una funcion de perdida de entropia cruzada balanceada por clase sobre las etiquetas msa, egypt, gulf y levant. El modelo se distribuye como checkpoint de PyTorch de 26.583.467 bytes (76 tensores) y forma parte de una pareja experimental junto a un control entrenado con entropia cruzada convencional.

El resultado principal del autor es negativo: el re-ponderado por clase no corrige la clase que pretendia corregir. Sobre el split de test de 3.000 filas, la accuracy global sube a 0,605333 frente a 0,5900 del control, y el macro-F1 sobre cuatro clases llega a 0,296474 frente a 0,290628, pero tres de las cuatro clases ponderadas empeoran respecto al paso 0. Toda la mejora proviene de msa, mientras que gulf cae a un recall de 0,0745. Ademas, el modelo sigue 0,056226 por debajo del suelo de un clasificador de n-gramas de caracteres que se ejecuta en 23 segundos (macro-F1 de 0,3527).

Su relevancia es sobre todo metodologica y de trazabilidad: documenta con detalle soportes por clase, deltas frente a linea base y un incidente de entrenamiento con reinicio del estado del optimizador en el paso 4.775. No es un modelo generativo de proposito general, sino un cabezal de clasificacion de dialectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de PyTorch; tarea de clasificacion de dialectos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia de entrenamiento de hasta 64 tokens) |
| Tipos de cuantizacion | no disponible (no se publican pesos en GGUF ni cuantizaciones) |
| Idiomas soportados | arabe (clases de dialecto: msa, egypt, gulf, levant; magreb presente pero sin medir) |
| Licencia | proprietary-exclusive-movies-ltd (etiqueta `license: other`, con enlace a LICENSE) |
| Formato de pesos | checkpoint PyTorch `rw8k-20261226.pt`, 26.583.467 bytes, 76 tensores, sha256 `9845280b5bbbe65ac86e4c5c844a9f14c80f5f5418b4bcb6fd433fd669d9f5c5` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del backbone: no se indica si es un transformer, con que dimensiones, ni cuantos parametros tiene. Lo que si se detalla es el procedimiento de ajuste. Se parte del modelo ya publicado `mrex-sovereign-small-dialect-wce-s1-trained-800-20261225` y se aplica entropia cruzada balanceada por clase sobre msa, egypt, gulf y levant, manteniendo magreb con peso 1,0 pero excluida de la metrica. El optimizador es AdamW con tasa de aprendizaje 3e-4 y planificador OneCycle durante 8.000 pasos, batch de 32, secuencia de hasta 64 tokens y semilla 13.

Hay un evento relevante de reproducibilidad: el estado del optimizador se reinicializo en el paso 4.775 despues de que un guardado truncado del checkpoint destruyera el fichero de estado anterior. Los pesos hasta ese paso se recuperaron del archivo danado y el planificador se reposiciono, de modo que el modelo final proviene de dos optimizadores distintos y no de uno solo. La carga del checkpoint esta verificada con `missing 0 / unexpected 0`.

## Capacidades

- Clasificacion de dialectos de arabe en cuatro clases efectyas (msa, egypt, gulf, levant) con soporte residual para magreb.
- Tarea unica de discriminacion de clase: el autor no reporta generacion de texto, razonamiento, codigo ni matematicas.
- No hay soporte documentado de tool calling ni de function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- Entrada limitada en la practica a fragmentos cortos: el entrenamiento usa secuencias de hasta 64 tokens.
- No se declaran capacidades multimodales (vision, audio) ni modo de pensamiento.

## Casos de uso

- Enrutado de atencion al cliente por dialecto: el modelo puede preclasificar mensajes cortos de usuarios en un centro de soporte y dirigirlos al agente con el perfil linguistico adecuado. Es adecuado solo en el subconjunto msa, donde el F1 es 0,755022 con soporte de 2.323 ejemplos.
- Analisis exploratorio de corpus arabes: etiquetado automatico de muestras como primer paso para construir conjuntos de entrenamiento o para auditar la composicion dialectal de un dataset existente, aceptando la tasa de error documentada.
- Investigacion en desbalanceo de clases: el par formado por este modelo y su control a 8.000 pasos sirve como caso de estudio reproducible sobre por que una perdida balanceada por clase puede canjear una clase por otra en lugar de arreglarla.
- Validacion de lineas base: el modelo puede usarse para comprobar que cualquier pipeline nuevo supera el suelo de n-gramas de caracteres documentado (macro-F1 0,3527 en 23 segundos), que este checkpoint no alcanza.
- Filtrado preliminar de contenido en dialectos de golfo y levant: no recomendado como filtro automatizado, dado el recall de 0,0745 en gulf y 0,0426 en levant; solo cabria como senal de baja confianza revisada por humanos.
- Monitorizacion de deriva linguistica: clasificar muestras periodicas de un corpus de produccion para detectar cambios en la distribucion dialectal de los usuarios, siempre con soportes suficientes y revision manual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de 3.000 filas de `testing_data.csv`, con soporte por clase y delta frente a la linea base del paso 0:

| Clase | F1 | Precision | Recall | Soporte | Delta vs paso 0 |
|---|---|---|---|---|---|
| msa | 0,755022 | 0,8142 | 0,7038 | 2323 | +0,145030 |
| egypt | 0,290262 | 0,2034 | 0,5065 | 306 | -0,028437 |
| gulf | 0,119107 | 0,2963 | 0,0745 | 322 | -0,072263 |
| levant | 0,021505 | 0,0144 | 0,0426 | 47 | -0,014442 (no medible: menos de 100 positivos) |
| magreb | no medible con n=2 | no disponible | no disponible | 2 | no disponible |

Metricas agregadas:

| Metrica | Este modelo | Control (8000 pasos) | Delta |
|---|---|---|---|
| Accuracy | 0,605333 | 0,5900 | +0,015333 |
| Macro-F1 (4 clases) | 0,296474 | 0,290628 | +0,005846 |
| Suelo n-gramas de caracteres | - | 0,3527 | -0,056226 frente al suelo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 26.583.467 bytes en disco, lo que sugiere una huella muy reducida, pero no se publican requisitos de memoria.
- GPU recomendadas: no disponible. Por el tamano del fichero cabria en cualquier GPU consumer, incluida una RTX 4090, y previsiblemente en CPU, aunque el autor no lo documenta.
- Cabe en GPU consumer: si, segun el tamano del checkpoint, sin datos oficiales de latencia.
- Opciones de despliegue: no disponible. Solo se ofrece un checkpoint de PyTorch (`rw8k-20261226.pt`), sin versiones en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como unica referencia de coste, el autor cita un clasificador de n-gramas de caracteres rival que tarda 23 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Macro-F1 (4 clases) | Accuracy | Licencia |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-rw8k-8000 (este) | Clasificador de dialectos, PyTorch | no disponible (64 tokens en entrenamiento) | 0,296474 | 0,605333 | proprietary-exclusive-movies-ltd |
| mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226 | Control con entropia cruzada estandar | no disponible | 0,290628 | 0,5900 | no disponible |
| mrex-sovereign-small-dialect-wce-s1-trained-800-20261225 | Modelo base del que parten ambos | no disponible | 0,3527 (referencia del suelo n-gramas, no del base) | no disponible | no disponible |
| Clasificador de n-gramas de caracteres | Linea base clasica | no aplica | 0,3527 | no disponible | no disponible |

No se han identificado en la informacion disponible modelos publicos comparables de terceros para clasificacion de dialectos arabes.

## Limitaciones y advertencias

- El re-ponderado por clase no logra su objetivo: gulf retrocede 0,072263 de F1 respecto al paso 0 y su recall cae a 0,0745; solo msa mejora.
- El macro-F1 (0,296474) queda 0,056226 por debajo del suelo de n-gramas de caracteres (0,3527), un metodo mucho mas simple y rapido. En la practica, el modelo no supera a esa linea base.
- Clases con soporte insuficiente: levant tiene 47 positivos (no medible segun el propio autor) y magreb solo 2, por lo que sus metricas no son fiables.
- Alto desbalance de clases en el conjunto de evaluacion (2.323 ejemplos de msa frente a 306 de egypt y 322 de gulf), lo que infla la accuracy global: 0,605333 es poco representativa del rendimiento por dialecto.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el de falsos positivos en clases minoritarias: la precision es 0,2034 en egypt, 0,2963 en gulf y 0,0144 en levant.
- Incidente de entrenamiento documentado: reinicio del estado del optimizador en el paso 4.775 tras un guardado truncado, de modo que el resultado proviene de dos optimizadores y la reproducibilidad exacta no esta garantizada.
- Licencia propietaria `proprietary-exclusive-movies-ltd` con enlace a LICENSE no incluido en la informacion disponible: es imprescindible revisar los terminos antes de cualquier uso comercial.
- Longitud de entrada limitada en entrenamiento a 64 tokens; el comportamiento con textos mas largos no se documenta.
- Cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados en los metadatos de Hugging Face.
- No se publican datos sobre sesgos, composicion del corpus de entrenamiento ni origen de los datos de `testing_data.csv`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-rw8k-8000-20261226
- Modelo de control (referenciado en la model card): `mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226`
- Modelo base (referenciado en la model card): `mrex-sovereign-small-dialect-wce-s1-trained-800-20261225`
- Licencia: fichero `LICENSE` en el repositorio del modelo (no disponible su URL directa)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
