# MiaMarmeladenbrot/paraphrase-multilingual-MiniLM-L12-v2-de

## Resumen

`paraphrase-multilingual-MiniLM-L12-v2-de` es un export ONNX int8 de MiniLM-L12 podado por vocabulario, derivado de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` a traves del export de `Xenova/paraphrase-multilingual-MiniLM-L12-v2`. Lo publica el usuario MiaMarmeladenbrot y resuelve un problema concreto de despliegue: el modelo original dedica aproximadamente el 82 % de sus parametros a la matriz de embeddings, con 250.002 tokens para mas de 50 idiomas, lo que lo hace pesado de cargar en navegador.

Esta copia conserva 28.823 tokens: los usados por un corpus propio de libros y episodios de 2seiten, los 50.000 terminos alemanes y 20.000 ingleses mas frecuentes, y todo el alfabeto latino, digitos y signos de puntuacion. El resultado reduce `onnx/model_quantized.onnx` de 112,8 MB a 33,4 MB y `tokenizer.json` de 16,3 MB a 1,3 MB, con un repo total de 0,1 GB.

Es relevante porque permite ejecutar similitud semantica de frases en cliente (transformers.js) sobre texto aleman e ingles sin descargar un modelo multilingue completo. Las 12 capas del transformer no se modifican y, para cualquier texto cuyos tokens se preserven, los vectores de salida son identicos bit a bit a los del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT MiniLM (transformer encoder de 12 capas), export ONNX int8 |
| Parametros totales | No disponible de forma explicita; el repo contiene un unico ONNX cuantizado de 33,4 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (MiniLM de sentence-transformers suele usar 128 tokens de entrada, dato no confirmado aqui) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`); la API de transformers.js usa `dtype: 'q8'` |
| Idiomas soportados | Aleman y algunos textos en ingles (vocabulario podado a esos idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), tokenizador `tokenizer.json` reindexado |
| Dimension de embedding | No disponible (heredada del modelo base, no se indica en la informacion) |
| Tamano del vocabulario | 28.823 tokens (frente a los 250.002 del original) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer tipo BERT de 12 capas orientado a extraccion de caracteristicas y similitud de frases, entrenado originalmente por sentence-transformers y exportado a ONNX int8 por Xenova. El cambio de esta version es exclusivamente de vocabulario: se eliminaron filas de la matriz de embeddings y se renumeraron los indices del tokenizador para que coincidan, sin tocar ningun peso conservado ni las 12 capas del transformer.

Los tokens conservados son los del corpus de libros y episodios de 2seiten, los 50.000 terminos alemanes y 20.000 ingleses mas frecuentes, y todo el alfabeto latino, digitos y signos de puntuacion. Para textos cuyos tokens estan en el vocabulario, la salida es identica bit a bit al modelo original. Si aparece una palabra fuera del vocabulario, se divide en subunidades conservadas: no falla, pero el vector puede diferir ligeramente del original. No se documenta entrenamiento adicional, RLHF, DPO ni datos de ajuste especificos de la version podada.

## Capacidades

- Generacion de embeddings de frases y textos cortos (`feature-extraction`).
- Similitud semantica entre frases (`sentence-similarity`), con pooling medio y normalizacion en el ejemplo de uso.
- Busqueda semantica y recuperacion densa sobre corpus en aleman y, en menor medida, en ingles.
- Funcionamiento en navegador y en entornos sin GPU mediante transformers.js y ONNX int8.
- Compatibilidad con el pipeline `feature-extraction` de `@huggingface/transformers` con `dtype: 'q8'`.
- No soporta tool calling, generacion de texto libre, vision, audio ni razonamiento multi-paso.
- No es multilingue: las capacidades se limitan a aleman y algunos textos en ingles.

## Casos de uso

- Busqueda semantica en aplicaciones web alemanas: los embeddings pueden calcularse en el cliente con transformers.js y un unico ONNX de 33,4 MB, lo que permite rankear contenido sin servidor de inferencia.
- Deduplicacion y agrupacion de noticias o documentos en aleman: se obtienen vectores normalizados y se aplica coseno para detectar parafrasis o duplicados.
- Sistemas de recomendacion de articulos en aleman: comparar la frase consulta con titulares o extractos precalculados en local.
- Moderacion o filtrado de contenido por similitud: detectar mensajes cercanos a plantillas o temas ya etiquetados, ejecutando el modelo en el navegador.
- Extensiones de navegador para similitud de frases: el repo de 0,1 GB y el tokenizador de 1,3 MB hacen viable la carga inicial en extensiones.
- Clasificacion por prototipos (few-shot) en aleman: etiquetar soportes o tickets comparando embeddings con vectores de referencia, sin entrenamiento adicional.
- Aplicaciones offline o edge en dispositivos sin GPU: inferencia int8 en CPU con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo garantiza que los vectores son identicos bit a bit al modelo original para textos con tokens preservados y que pueden diferir ligeramente si hay palabras fuera del vocabulario.

## Requisitos de hardware

- Inferencia en CPU: el ONNX int8 de 33,4 MB requiere del orden de decenas a cientos de MB de memoria de trabajo, aunque no se publican cifras medidas.
- Cabe en cualquier PC, portatil, movil o navegador; el uso previsto es transformers.js en cliente.
- No entra ningun requisito de GPU dedicada en la documentacion; no hay GPU recomendada documentada.
- Despliegue: ONNX Runtime y transformers.js (`pipeline('feature-extraction', ..., { dtype: 'q8' })`). No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros o tamano | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `MiaMarmeladenbrot/paraphrase-multilingual-MiniLM-L12-v2-de` | ONNX int8 de 33,4 MB, vocabulario 28.823 | No disponible | de, en | Apache 2.0 | Version podada de este modelo |
| `Xenova/paraphrase-multilingual-MiniLM-L12-v2` | ONNX int8 de 112,8 MB, tokenizador 16,3 MB | No disponible | Mas de 50 idiomas | Apache 2.0 | Export ONNX del que deriva esta copia |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | 250.002 tokens de vocabulario | No disponible | Mas de 50 idiomas | Apache 2.0 | Modelo base original |

El modelo podado reduce el peso aproximadamente en un 70 % respecto al export de Xenova y esta restringido a aleman e ingles.

## Limitaciones y advertencias

- Vocabulario limitado a aleman e ingles: no debe usarse para otros idiomas de los que cubria el modelo multilingue original.
- Las palabras fuera del vocabulario se dividen en subunidades conservadas, por lo que los vectores pueden diferir del original.
- No es un modelo generativo: solo produce embeddings y no genera texto.
- No se documenta la longitud maxima de contexto ni la dimension de embedding en la informacion proporcionada.
- Riesgo de alucinacion no aplica a embeddings, pero la similitud semantica puede devolver empates o resultados engañosos en tareas sin margen de calibracion.
- No hay datos de sesgo documentados ni evaluacion de calidad publicada por el autor.
- El numero de descargas (139) y de likes (0) indica una adopcion baja; conviene validar en el caso de uso concreto.
- La licencia Apache 2.0 permite uso comercial, siempre que se mantenga la atribucion y el aviso de licencia del modelo base y del export original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MiaMarmeladenbrot/paraphrase-multilingual-MiniLM-L12-v2-de
- Export ONNX de referencia: https://huggingface.co/Xenova/paraphrase-multilingual-MiniLM-L12-v2
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Licencia: https://huggingface.co/MiaMarmeladenbrot/paraphrase-multilingual-MiniLM-L12-v2-de/blob/main/LICENSE
