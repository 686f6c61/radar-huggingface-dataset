# kevinssheva/memora-filing-search

## Resumen

Memora filing search es un modelo de embeddings de frases derivado de google/embeddinggemma-300m mediante ajuste fino (finetune), publicado por el usuario kevinssheva. Esta especializado en notas personales cortas en indonesio e ingles: su proposito es clasificar una nota dentro de una pila ("stack") y recuperar notas por similitud semantica. Es el motor que ejecuta la aplicacion Memora para iPhone directamente en el dispositivo.

El modelo no es un modelo generativo, sino un encoder de embeddings de 300 millones de parametros (arquitectura Gemma 3 text, segun el tag gemma3_text) transformado a ONNX en cuantizacion de 4 bits, lo que reduce el repositorio a 0,2 GB y permite inferencia local en movil. La longitud de contexto y el detalle de entrenamiento no estan documentados en la informacion disponible.

Su relevancia radica en ser un ejemplo de adaptacion ligera y privada de un modelo de embeddings generalista a un dominio muy concreto, con un procedimiento de media de pesos con el modelo original para preservar parte de la calidad de busqueda, y con la licencia Gemma aplicada a todo el derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 3 text (tag `gemma3_text`), encoder de embeddings de frases; pesos en ONNX |
| Parametros totales | 300 millones (herencia de google/embeddinggemma-300m; no se detalla desglose) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (`onnx/model_q4.onnx` y `onnx/model_q4.onnx_data`) |
| Idiomas soportados | Indonesio (id) e ingles (en); otros idiomas no probados segun el autor |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX (cuantizacion Q4) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder de embeddings de 300M de parametros de la familia Gemma 3. El autor lo ha ajustado finamente sobre notas sinteticas cortas para alinear cada nota con un nombre y descripcion de pila. Posteriormente, los pesos ajustados se han promediado de manera uniforme con los pesos del modelo original, una tecnica que el autor describe como forma de mantener la calidad de busqueda general del modelo base.

La conversion a ONNX se realizo reutilizando el grafo de onnx-community/embeddinggemma-300m-ONNX y exportando a 4 bits. No se usaron notas reales de usuarios en el entrenamiento. No se documentan el numero de tokens de entrenamiento, la composicion del dataset sintetico, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (pipeline `sentence-similarity` y `feature-extraction`).
- Clasificacion de notas cortas en pilas predefinidas comparando el embedding de la nota con el embedding de la pila.
- Recuperacion de notas por significado (busqueda semantica) mediante producto escalar de vectores normalizados.
- Soporte de prompts asimetricos: la tarea se indica en el texto de entrada (`task: search result | query: ...`, `title: ... | text: ...`, `title: none | text: ...`).
- Ejecucion local en dispositivo mediante ONNX en 4 bits.
- Multilingue limitado a indonesio e ingles.
- No es un modelo generativo: no produce texto, codigo, razonamiento explicito ni llamadas a herramientas.

## Casos de uso

- Clasificacion automatica de notas personales en una aplicacion movil: dada una nota escrita por el usuario, el modelo calcula su embedding con el prompt `task: search result | query: {texto}` y lo compara por producto escalar con los embeddings de cada pila; la de mayor similitud es la pila destino.
- Busqueda semantica dentro de las notas del usuario en un iPhone: se embebe la consulta y se compara con los embeddings de notas almacenados (`title: none | text: ...`), devolviendo las notas mas cercanas sin depender de coincidencias exactas de palabras.
- Indexacion incremental en el dispositivo: al crear o editar una nota se embebe solo esa nota para actualizar el indice, lo que permite busqueda offline y sin envio de datos a la nube.
- Sugerencia de nombres o descripciones de pilas a partir de un conjunto de notas: invirtiendo el uso, se puede agrupar notas por similitud y proponer una etiqueta con la que el usuario renombre la pila.
- Prototipos de asistentes de gestion documental personal en indonesio e ingles: el modelo sirve como capa de recuperacion en aplicaciones de notas o diarios digitales.
- Evaluacion comparativa de tecnicas de ajuste ligero sobre encoders de 300M en entornos con presupuesto de disco muy reducido (0,2 GB), útil para experimentos de embeddings en movil.
- Filtrado previo de candidatos en un pipeline RAG ligero: recuperar las notas mas relevantes antes de pasar a un modelo generativo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor solo reporta metricas propias sobre conjuntos sinteticos pequenos:

| Metrica (evaluacion sintetica del autor) | Resultado |
|---|---|
| Notas clasificadas correctamente en su pila | 57 de 64 |
| Notas clasificadas incorrectamente | 0 |
| Busquedas con la nota esperada en el top 5 | 37 de 41 |

## Requisitos de hardware

- El repositorio pesa 0,2 GB y los pesos estan en ONNX de 4 bits, por lo que la inferencia esta pensada para ejecutarse en dispositivo; no se publican cifras de VRAM.
- No se documentan GPU recomendadas ni si el modelo cabe en GPU de consumo concreta; dado el tamano de 300M en 4 bits, es razonable ejecutarlo en CPU, pero esto no se confirma en la informacion disponible.
- Opciones de despliegue: runtime de ONNX (incluido en movil), y en general cualquier runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| kevinssheva/memora-filing-search | 300M | No disponible | id, en | Gemma | ONNX Q4 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| google/embeddinggemma-300m | 300M | No disponible | no disponible | Gemma | safetensors (base) | Hugging Face |
| onnx-community/embeddinggemma-300m-ONNX | 300M | No disponible | no disponible | Gemma | ONNX | Hugging Face |

La diferencia principal frente al modelo base es el ajuste al dominio de notas cortas y la salida ONNX de 4 bits; frente a la conversion comunitaria de ONNX, el autor anade el ajuste fino y el promediado de pesos. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con notas sinteticas sin datos reales, la distribucion cubierta puede ser estrecha.
- Razonamiento y alucinacion: al ser un encoder de embeddings, no genera texto; el riesgo de alucinacion se traslada a la interpretacion de similitudes. El autor advierte que las puntuaciones no indican de forma fiable cuando no existe nada relevante, por lo que no se debe usar un umbral de similitud como mecanismo de "hay resultado".
- Contexto e idioma: no se especifica longitud maxima de entrada; solo se ha probado en indonesio e ingles y el autor indica que otros idiomas no se han testado.
- Licencia: sujeta a los Gemma Terms of Use, incluida la Seccion 3.2 y la Gemma Prohibited Use Policy; estas restricciones deben transmitirse a terceros y pueden limitar usos comerciales concretos.
- Caveat de produccion: proyecto independiente, no revisado ni respaldado por Google; con 0 descargas y 0 likes en el momento de la ficha, la robustez y el mantenimiento no estan contrastados por la comunidad.
- El promediado de pesos con el original mezcla dos objetivos, por lo que la precision en el dominio concreto puede ser inferior a la de un ajuste fino sin promediar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinssheva/memora-filing-search
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
