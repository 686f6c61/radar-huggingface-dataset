# hf-index-slots/repair-textclf-pipeline-r8dbf22c4

## Resumen

`repair-textclf-pipeline-r8dbf22c4` es un clasificador de texto离线 (offline) publicado por el usuario `hf-index-slots` en Hugging Face. Segun la model card del autor, su proposito es enrutar informes de averias de robots "Tidewater" hacia una de varias colas o etiquetas definidas en un fichero `labels.json`, usando exclusivamente el texto libre del informe.

El modelo no es una red neuronal: es un pipeline clasico de procesamiento de lenguaje natural compuesto por un vectorizador TF-IDF de unigramas y bigramas de palabras seguido de una maquina de vectores soporte (SVM) lineal. La model card describe un normalizador previo que elimina clausulas distractoras tipicas de informes cerrados ("Earlier it was...", "No sign that...", "We first thought...", "Unlike unit...") y tolera erratas de un caracter del teclado de la tableta.

La relevancia practica es limitada fuera de su contexto original: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no dispone de licencia declarada ni de metadatos de idioma, y no presenta resultados de benchmarks publicos. Su interes tecnico radica en mostrar un enfoque de clasificacion de texto de bajo coste, sin GPU, con dos hilos de ejecucion y sin dependencias de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (unigramas y bigramas de palabras) + SVM lineal |
| Parametros totales | no disponible (no aplica: modelo no neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (los informes de ejemplo de la model card estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (pipeline propio generado por `train.py`, sin compatibilidad declarada con safetensors ni GGUF) |

## Arquitectura y entrenamiento

El pipeline se construye con dos etapas secuenciales: un vectorizador TF-IDF sobre unigramas y bigramas de palabras y un clasificador SVM lineal entrenado sobre la salida del vectorizador. Segun la model card, solo se utiliza el texto libre del informe; quedan excluidos como caracteristicas `triage_code` (vacio en los informes entrantes), los metadatos de robot y de sitio y la cabecera de la tableta. Antes de vectorizar, un normalizador elimina clausulas introducidas por patrones como "Earlier it was...", "No sign that...", "We first thought..." o "Unlike unit...", con tolerancia a erratas de un caracter, para evitar que los sintomas antiguos o rechazados actuen como distractor en el modelo de bolsa de palabras.

El entrenamiento se lanza mediante `python train.py --data <export dir> --out <model dir>` y la inferencia mediante `python predict.py --model <model dir> --input <dir> --output <predictions.jsonl>`. La model card menciona ponderacion de clases por frecuencia inversa suave y un parametro de sesgo de prior para optimizar macro-F1 en una evaluacion de colas equilibradas, pero no indica volumen de datos, numero de informes etiquetados, ni si existio validacion o ajuste de hiperparametros. Ambos scripts fijan las librerias numericas en dos hilos y solo requieren los paquetes listados en `grader_packages.txt`, sin wheels adicionales, llamadas de red, claves de API ni dependencias de GPU. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion.

## Capacidades

- Clasificacion de texto de una etiqueta por informe, en el orden de las colas definido en `labels.json` del export.
- Normalizacion de clausulas distractoras y tolerancia a erratas de un caracter del teclado de tableta.
- Inferencia totalmente offline, sin red, sin GPU y sin claves de API.
- Salida en JSONL con un objeto `{"id": ..., "label": ...}` por fila de entrada, en el mismo orden que `incoming.jsonl`.
- Sin soporte de tool calling ni function calling declarado.
- Sin soporte de agentes ni de razonamiento multi-paso.
- Sin capacidades de generacion de texto, codigo, matematicas, vision ni audio.
- Soporte multilingue no documentado.

## Casos de uso

- Enrutado de informes de averia entrantes: cada informe se asigna automaticamente a una cola de trabajo, con la etiqueta y el orden definidos por `labels.json`, lo que permite triage sin intervencion manual.
- Triage previo a operaciones de campo: el clasificador separa informes que requieren visita fisica de los que pueden resolverse por telefono, procesando lotes de `incoming.jsonl` en entornos sin conectividad.
- Sistemas de gestion de incidencias con volumen alto y texto corto: al ser un pipeline TF-IDF + SVM, el coste de inferencia es muy bajo y encaja en servidores modestos con dos hilos.
- Preprocesado de informes historicos: el normalizador que elimina clausulas distractoras reduce el ruido de sintomas antiguos o rechazados antes de etiquetar, util para reconstruir colas desde exportaciones antiguas.
- Entornos air-gapped: la ausencia total de dependencias de red, GPU y claves de API permite desplegar el pipeline en equipos aislados de planta.
- Validacion automatizada de pipelines: el repositorio incluye `python -m unittest discover -s tests` y un flujo de entrenamiento e inferencia reproducible por linea de comandos, util para pruebas de regresion en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; la model card declara explicitamente que no hay dependencias de GPU.
- GPU recomendadas: no aplica; CPU suficiente.
- Cabe en cualquier consumer GPU y en cualquier CPU; ambos scripts fijan las librerias numericas en dos hilos.
- Opciones de despliegue: `python train.py` para entrenamiento y `python predict.py` para inferencia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Las unicas dependencias son las de `grader_packages.txt`.
- Latencia y throughput estimados: no disponibles; en cualquier caso, el coste es el de un TF-IDF + SVM lineal sobre texto corto, aunque no se publican numeros medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables dentro de la misma categoria.

## Limitaciones y advertencias

- Modelo de bolsa de palabras: sin contexto de largo alcance ni comprension semantica profunda; sensible a vocabulario no visto en entrenamiento.
- La model card no publica tamano de entrenamiento, numero de etiquetas ni distribucion de clases, por lo que no se puede evaluar generalizacion.
- Las colas y su orden dependen de `labels.json` del export; cambiar el catalogo de etiquetas exige reentrenar y puede romper contratos aguas abajo.
- El normalizador elimina clausulas distractoras con patrones hechos a mano; cambios de redaccion en los informes o erratas de mas de un caracter pueden degradar la clasificacion.
- No hay licencia declarada, por lo que no se puede asumir permiso de uso comercial ni redistribucion.
- Sin metadatos de idioma ni de pipeline en la ficha de Hugging Face; los patrones documentados estan en ingles, de modo que el comportamiento con texto en castellano no esta garantizado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se ha publicado informacion sobre sesgos ni tasas de alucinacion; al ser un clasificador de etiqueta unica, el riesgo de alucinacion generativa no aplica, pero si el de etiquetas erroneas en informes ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/repair-textclf-pipeline-r8dbf22c4
