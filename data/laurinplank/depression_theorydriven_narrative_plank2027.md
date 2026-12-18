# laurinplank/depression_theorydriven_narrative_plank2027

## Resumen

`laurinplank/depression_theorydriven_narrative_plank2027` es un Language-Based Assessment Model (L-BAM) desarrollado por el autor laurinplank que mide sintomas de depresion a partir de narrativas escritas. No es un modelo generativo de lenguaje, sino un artefacto de evaluacion psicometrica: consiste en una representacion contextualizada de constructo (CCR, *contextualized construct representation*) de los items del inventario BDI-II proyectada sobre el espacio de embeddings de la oracion del modelo `mixedbread-ai/deepset-mxbai-embed-de-large-v1`.

El modelo resuelve el problema de la evaluacion psicologica basada en texto libre: en lugar de administrar un cuestionario, permite puntuar narrativas escritas por el usuario comparando su embedding con el vector CCR mediante similitud coseno. Se distribuye como ficheros `.npy` (un vector CCR por idioma) y se usa junto a un SentenceTransformer externo, no como pesos de red neuronal propios.

Es relevante porque propone un enfoque teorico (guiado por los items del BDI-II) y multilingue (ingles y aleman) para la deteccion de sintomas depresivos, con licencia CC-BY-4.0 que permite uso comercial con atribucion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB, lo que sugiere un artefacto muy ligero y de publicacion reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal propia: vector CCR (contextualized construct representation) sobre embeddings de `deepset-mxbai-embed-de-large-v1` |
| Parametros totales | No disponible (el artefacto son ficheros `.npy` con vectores CCR; el modelo de embeddings subyacente no se cuantifica en la informacion disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo de embeddings subyacente, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | cc-by-4.0 |
| Formato de pesos | Ficheros NumPy `.npy` (`CCR_en.npy`, `CCR_de.npy`) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer desde cero. Se construye una representacion contextualizada de constructo (CCR) de los items del BDI-II (Beck Depression Inventory-II) sobre el espacio de embeddings del modelo `deepset-mxbai-embed-de-large-v1`. En la practica, el CCR es un vector (o matriz) en el espacio de embeddings que codifica la direccion semantica asociada a los sintomas depresivos evaluados por el BDI-II. La puntuacion de un texto se obtiene calculando la similitud coseno entre el embedding del texto y el vector CCR del idioma correspondiente.

La model card indica que el modelo fue validado en textos en ingles y aleman, y que se distribuyen dos ficheros separados por idioma (`CCR_en.npy` y `CCR_de.npy`). No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Puntuacion de sintomas depresivos a partir de narrativas escritas en ingles y aleman.
- Representacion teorica basada en los items del BDI-II (enfoque *theory-driven*).
- Evaluacion multilingue con vectores CCR especificos por idioma.
- Integracion sencilla en pipelines de Python mediante `sentence-transformers`, `huggingface_hub`, `scikit-learn` y `numpy`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling, no tiene modo de razonamiento ni capacidades de vision o audio.
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Investigacion en psicologia clinica: puntuar narrativas escritas por participantes en estudios para estimar gravedad de sintomas depresivos sin administrar el BDI-II completo, usando la similitud coseno con el vector CCR.
- Cribado preliminar en entornos de salud digital: procesar textos libres de diarios o formularios abiertos para generar una senal orientativa de sintomatologia depresiva que despues revisa un profesional.
- Analisis de corpus en ciencias sociales: aplicar el CCR a grandes colecciones de textos en ingles o aleman para estudiar correlaciones entre lenguaje y sintomas depresivos a escala.
- Monitorizacion longitudinal en aplicaciones de bienestar: comparar las puntuaciones de un mismo usuario a lo largo del tiempo para detectar cambios en el lenguaje asociados a sintomas depresivos.
- Validacion de instrumentos: comparar las puntuaciones del CCR con puntuaciones BDI-II administradas de forma tradicional para estudiar la validez convergente del enfoque.
- Investigacion multilingue comparada: usar `CCR_en.npy` y `CCR_de.npy` para analizar diferencias en la expresion linguistica de sintomas depresivos entre ingles y aleman.
- Filtrado o anotacion en datasets: etiquetar textos de un corpus con una puntuacion continua de sintomatologia depresiva para tareas posteriores de analisis o modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto CCR en si (ficheros `.npy`) es muy ligero: el repositorio ocupa 0.0 GB, por lo que cabe en cualquier maquina.
- El coste computacional real proviene del modelo de embeddings subyacente `mixedbread-ai/deepset-mxbai-embed-de-large-v1`, cuyos requisitos no se detallan en la informacion disponible.
- VRAM estimada para inferencia: no disponible (depende del modelo de embeddings subyacente).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (depende del modelo de embeddings subyacente).
- Opciones de despliegue: inferencia via `sentence-transformers` en Python; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (L-BAM / evaluacion psicometrica basada en embeddings) con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un instrumento de diagnostico clinico: la model card lo presenta como un modelo de evaluacion basado en lenguaje, no como sustituto de una evaluacion profesional.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la puntuacion por similitud coseno.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al depender de un modelo de embeddings subyacente, hereda los sesgos de este.
- Limitaciones de idioma: solo validado en ingles y aleman; no se garantiza su comportamiento en otros idiomas.
- Limitaciones de contexto: no se especifica la longitud maxima de texto procesable, que dependera del modelo de embeddings subyacente.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB; conviene verificar la integridad de los ficheros `.npy` antes de desplegarlo.
- El uso en contextos de salud requiere supervision profesional y cumplimiento de la normativa aplicable (por ejemplo, RGPD en la UE) al tratar datos personales sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/laurinplank/depression_theorydriven_narrative_plank2027
- Modelo de embeddings subyacente: https://huggingface.co/mixedbread-ai/deepset-mxbai-embed-de-large-v1
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) adicionales.
