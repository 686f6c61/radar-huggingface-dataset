# ExclusiveMovies/mrex-sovereign-backbone-6m-cpu-20261225

## Resumen

mrex-sovereign-backbone-6m-cpu-20261225 es un modelo de lenguaje pequeno (6.641.964 parametros) publicado por ExclusiveMovies bajo la marca MR EX, entrenado desde cero con el entrenador propio de la compañia sobre texto arabe. Se trata de un backbone de tipo transformer con vocabulario de 8.738 tokens, 4 capas y 8 cabezas de atencion, cuyo unico objetivo entrenado es la prediccion del siguiente token (self-supervised next-token prediction). Las cabezas de clasificacion que incluye el codigo no han sido entrenadas y permanecen en sus valores iniciales.

El modelo no es un asistente conversacional ni un clasificador funcional: es una demostracion de que el pipeline de entrenamiento del autor funciona de extremo a extremo en una maquina CPU de 2 GB de RAM, con 200 pasos de entrenamiento en 101 segundos sobre 1,5 millones de caracteres de arabe. La metrica reportada es bits por caracter (bpc) sobre una particion reservada del 2% del corpus, que baja de 2,3114 a 1,1844 (-48,8%) tras 200 pasos; una tercera ejecucion de 1.000 pasos alcanza 0,0244 bpc, aunque el propio autor advierte que ese valor indica memorizacion del corpus, no generalizacion.

Su relevancia es limitada fuera de su contexto: sirve como referencia reproducible de entrenamiento en CPU y como punto de partida para ejecuciones posteriores del autor, pero no como modelo de produccion. La licencia es propietaria (proprietary-exclusive-movies-ltd) y el repositorio ocupa 0,3 GB con el checkpoint `backbone.pt` de 26.597.649 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone de lenguaje; numero de capas y cabezas indicados abajo) |
| Parametros totales | 6.641.964 (preset "small" de SovereignArabicLLM) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible como valor publicado; el entrenamiento uso secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint PyTorch en precision de entrenamiento; no se publican ficheros GGUF ni cuantizaciones) |
| Idiomas soportados | arabe (corpus de entrenamiento); lista formal de idiomas no disponible |
| Licencia | proprietary-exclusive-movies-ltd (propietaria de EXCLUSIVE MOVIES LTD) |
| Formato de pesos | PyTorch (`backbone.pt`, 26.597.649 bytes; tambien `backbone-210steps.pt` y `backbone-1000steps.pt` con tamanos similares) |
| Vocabulario | 8.738 tokens |
| Capas / cabezas | 4 capas, 8 cabezas de atencion |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un backbone transformer de 4 capas y 8 cabezas con 6.641.964 parametros y un vocabulario de 8.738 tokens, entrenado con prediccion del siguiente token sobre texto arabe real. El entrenador es `train_sslm.py`, incluido en el repositorio `exclusivemoviess-ai-core/benchmarks/mrex-bench/train/` y recuperado de un notebook privado de Kaggle (`mrexai/mrex-gpu-probe` v6). La receta de la ejecucion principal es: 200 pasos, batch de 8, secuencia de 128, AdamW con lr 3e-4 y calentamiento de 100 pasos, recorte de gradiente de 1,0, semilla 13 y ejecucion en CPU. El corpus `train.txt` tiene 1.529.190 caracteres (1.498.606 para entrenamiento y 30.584 reservados), con sha256 `155e5191c50938980cb8d0bc900fae9d60543552e3f03084a30ceeb459ec7f5f`. La curva de perdida va de 9,1323 en el paso 1 a 4,1625 en el paso 200, y el entrenamiento completo lleva 101,0 segundos en una maquina CPU de 2 GB.

Se documentan dos ejecuciones adicionales. La segunda repite la misma receta con 210 pasos, corregir: 210 pasos en 108,1 segundos, con bpc reservado de 1,1126 y perdida final de 4,1406; el autor aclara que no es una continuacion de la primera, sino una ejecucion independiente con la misma semilla, porque el entrenador original no tiene bandera de reanudacion. La tercera escribe `train_sslm_resume.py`, que guarda y restaura pesos, estado de AdamW, estado del generador aleatorio y contador de pasos, con una autoprueba que demuestra que 20 pasos sin interrupcion producen pesos identicos bit a bit a 10 + 10 con parada intermedia. Con esa herramienta se ejecutan 1.000 pasos en cinco llamadas, con bpc reservado de 1,1844 (200), 0,3452 (400), 0,0698 (600), 0,0322 (800) y 0,0244 (1.000). El autor advierte explicitamente que este ultimo valor refleja memorizacion del corpus y no generalizacion, porque la particion del 2% procede del mismo fichero. No se documenta RLHF, DPO ni ajuste por instrucciones de ningun tipo.

## Capacidades

- Prediccion del siguiente token sobre texto arabe: es la unica capacidad efectivamente entrenada, medida como reduccion de bits por caracter en una particion reservada del 2% del corpus.
- Modelado de lenguaje de nivel byte/caracter sobre el dominio del corpus de entrenamiento (1.529.190 caracteres).
- Cabezas de clasificacion presentes en el codigo pero sin entrenar: el propio autor indica que estan en sus valores iniciales y que el modelo no hace afirmaciones sobre dialectos, sentimiento o cumplimiento normativo.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes, razonamiento multi-paso ni modo de pensamiento (thinking mode).
- Sin capacidades multimodales (vision, audio) documentadas.
- Multilingue: no disponible; el unico idioma con evidencia de entrenamiento es el arabe.
- No es un modelo de chat: no hay plantilla de conversacion ni ajuste instructivo publicado.

## Casos de uso

- Referencia reproducible de entrenamiento en CPU: el modelo y sus recibos (`repro/receipt_20261225.json`, `repro/receipt_1000steps_20261225.json`) permiten verificar que un pipeline de entrenamiento de lenguaje completo corre en una maquina de 2 GB de RAM en menos de dos minutos, util para validar infraestructura antes de escalar a GPU.
- Prueba de instrumentos de reanudacion: el checkpoint de 1.000 pasos y la autoprueba de `train_sslm_resume.py` sirven para verificar que un entrenamiento interrumpido y reanudado es bit a bit equivalente a uno continuo, escenario habitual en entornos con limites de tiempo de ejecucion.
- Punto de partida para continuar el preentrenamiento: el autor indica explicitamente que la siguiente ejecucion partira de este checkpoint con mas pasos y un corpus mayor, por lo que el modelo actua como semilla de entrenamientos posteriores con el mismo instrumento de medida (bpc reservado).
- Experimentos de cuantificacion y conversion de formatos: al ser un checkpoint PyTorch de 26,6 MB, es un sujeto manejable para probar tuberias de conversion a otros formatos y de medicion de degradacion, aunque el autor no publique ninguna conversion.
- Analisis de memorizacion y sobreajuste en corpus pequenos: la curva de bpc de 1,1844 a 0,0244 entre 200 y 1.000 pasos, con particion no independiente, es un caso de estudio concreto de como una metrica reservada extraida del mismo fichero deja de medir generalizacion.
- Evaluacion de sesgo de evaluacion en tareas de dialecto arabe: la model card documenta una medicion sobre 1.216 filas de `arsarcasm-v2/testing_data.csv` con exactitud de 0,0312 frente a una linea base de clase mayoritaria de 0,7771, util como ejemplo de por que hay que publicar la linea base junto a la metrica.
- Inferencia de baja huella en entornos restringidos: con 6,6 millones de parametros y un checkpoint de 26,6 MB, es viable cargarlo en entornos de memoria muy limitada para tareas de investigacion sobre modelado de lenguaje, aunque no hay documentacion de latencia ni de calidad fuera del dominio del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta la metrica de bits por caracter sobre la particion reservada del 2% del corpus de entrenamiento, junto a una evaluacion de clasificacion en una tarea externa.

| Metrica | Antes del entrenamiento | Despues de 200 pasos | Despues de 210 pasos | Despues de 1.000 pasos |
|---|---|---|---|---|
| Bits por caracter (reservado, 2% del corpus) | 2,3114269731595636 | 1,1844323820657143 | 1,112579602176847 | 0,02440323140431287 |
| Variacion frente al valor inicial | - | -1,1269945910938493 (-48,8%) | no disponible | no disponible |
| Perdida de entrenamiento (ultimo paso reportado) | 9,1323 (paso 1) | 4,1625 (paso 200) | 4,1406 (paso 210) | no disponible |
| Tiempo de reloj de pared | - | 101,0 s | 108,1 s | no disponible |

| Evaluacion de clasificacion (slice: 1.216 filas de `arsarcasm-v2/testing_data.csv`) | Valor |
|---|---|
| Exactitud del modelo | 0,0312 |
| Exactitud de la linea base de clase mayoritaria (`msa`, 945/1216) | 0,7771 |
| Delta frente a la linea base | -0,7459 |
| Macro-F1 sobre clases soportadas | 0,0543 |
| Indices de etiqueta distintos emitidos | 31 |
| Recall / F1 por clase: `msa` (945 filas) | 0,022 / 0,043 |
| Recall / F1 por clase: `egyptian` (130 filas) | 0,023 / 0,039 |
| Recall / F1 por clase: `gulf` (121 filas) | 0,116 / 0,08 |
| Recall / F1 por clase: `levantine` (19 filas) | 0,0 / 0,0 |
| Recall / F1 por clase: `maghrebi` (1 fila) | 0,0 / 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 6.641.964 parametros en precision de entrenamiento (float32), los pesos ocupan aproximadamente 26,6 MB, lo que implica una huella de memoria de decenas de megabytes incluyendo activaciones para secuencias cortas.
- GPU recomendadas: no disponible; el autor entrena y describe la ejecucion en CPU. Cualquier GPU con al menos 1 GB de memoria es suficiente por tamano, aunque no hay pruebas publicadas.
- Cabe en GPU de consumo: si, por tamano cabe en practicamente cualquier GPU de consumo; no hay medidas publicadas para modelos concretos como RTX 4090.
- Opciones de despliegue: el repositorio usa PyTorch (`library_name: pytorch`, checkpoint `backbone.pt`). No se publican ficheros GGUF, ni configuracion para vLLM, Ollama o TGI; llama.cpp tendria que requerir conversion previa no documentada.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento: 200 pasos con batch 8 y secuencia 128 en 101,0 s, y 210 pasos en 108,1 s, ambos en CPU de 2 GB.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Los modelos de lenguaje de ~6,6 millones de parametros son poco frecuentes como publicaciones independientes, y el autor no ofrece ninguna comparacion con alternativas. Como referencia estructural, el modelo comparte categoria (backbone transformer de menos de 10 millones de parametros) con modelos de investigacion de preentrenamiento de lenguaje de tamano similar, pero no se han encontrado datos de estos en la informacion disponible, por lo que la comparativa se limita a los datos del propio modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrex-sovereign-backbone-6m-cpu-20261225 | 6.641.964 | no disponible (entrenado con secuencia 128) | proprietary-exclusive-movies-ltd | Hugging Face, 0 descargas, 0 likes |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo terminado: el propio autor lo describe como una demostracion de que el entrenador funciona de extremo a extremo, no como un modelo utilizable en produccion.
- Las cabezas de clasificacion no estan entrenadas y estan en sus valores iniciales; cualquier uso como clasificador es invalido. En la evaluacion documentada alcanza 0,0312 de exactitud frente a 0,7771 de la clase mayoritaria, y emite 31 indices de etiqueta distintos sobre un espacio de etiquetas pequeno.
- Riesgo de memorizacion: la particion reservada del 2% se extrae del mismo fichero que el conjunto de entrenamiento, y el bpc de 0,0244 tras 1.000 pasos indica memorizacion, no generalizacion. El propio autor lo advierte.
- Riesgo de alucinacion no evaluado: no se publica ninguna evaluacion de generacion ni de fidelidad, y el corpus de 1,5 millones de caracteres es demasiado pequeno para sostener calidad de generacion fuera de ese dominio.
- Cobertura linguistica desconocida: el corpus es arabe, pero no se documentan dialectos, cobertura de variedades ni calidad por variante; el autor renuncia explicitamente a afirmar nada sobre dialectos.
- Restricciones de licencia: la licencia es propietaria (`proprietary-exclusive-movies-ltd`, EXCLUSIVE MOVIES LTD) y los pesos y la model card son propiedad de la compañia. No hay concesion de uso comercial explicita en la informacion disponible; hay que asumir que los derechos de redistribucion y uso comercial quedan reservados salvo autorizacion.
- Faltan artefactos de produccion: no hay plantilla de chat, ni configuracion de inferencia, ni cuantizaciones, ni documentacion de contexto maximo.
- El entrenador original no soporta reanudacion; las ejecuciones de 200 y 210 pasos son independientes y comparables, no acumulativas, por lo que no deben sumarse sus resultados.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: sin evidencia de uso externo, validacion independiente ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-backbone-6m-cpu-20261225
- Entrenador citado por el autor: `exclusivemoviess-ai-core/benchmarks/mrex-bench/train/train_sslm.py` (ruta dentro del repositorio del autor; no se proporciona URL)
- Entrenador con reanudacion: `train_sslm_resume.py` (ruta mencionada en la model card; no se proporciona URL)
- Notebook de origen: `mrexai/mrex-gpu-probe` v6 (Kaggle, privado; no se proporciona URL)
- Recibos de reproducibilidad: `repro/receipt_20261225.json` y `repro/receipt_1000steps_20261225.json` (rutas dentro del repositorio; no se proporciona URL)
- Registro de ejecucion: `RUN-RECORD.md` del repositorio del autor (no se proporciona URL)
- Conjunto de evaluacion citado: `arsarcasm-v2/testing_data.csv` (no se proporciona URL)
