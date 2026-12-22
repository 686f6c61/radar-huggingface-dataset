# HFprasha/nepali-prompt-translator

## Resumen

Nepali Prompt Translator es un modelo derivado de `google/gemma-4-E4B-it` creado por el usuario HFprasha para una tarea muy concreta: convertir peticiones de imagen escritas en nepalí (en escritura devanagari, en nepalí romanizado con letras latinas o mezclando ambos) en un prompt en inglés que alimente una aplicación de generación de imágenes de vestimenta tradicional nepalí. No es un traductor general: su uso previsto es describir personas de Nepal con su ropa, acciones y entorno para el proyecto Nepali Traditional Dress Generator.

Sobre el modelo base se eliminaron las partes de imagen y audio, se redujo el vocabulario de 262.144 a 109.073 piezas (conservando todo el devanagari, palabras inglesas y piezas de nepalí romanizado) y se cuantizaron las capas lineales a 4 bits con NF4 mediante bitsandbytes. No hubo fine-tuning: el cambio de comportamiento se obtiene mediante un prompt de sistema con reglas, dos ejemplos y una lista de palabras de 2.463 entradas que la aplicación inyecta en cada petición.

Su relevancia es acotada pero clara: demuestra que una reducción de vocabulario más cuantización a 4 bits y un prompt estructurado pueden superar a un pipeline clásico de traducción (NLLB-200 1.3B más glosario) en un dominio restringido, con una mejora media de +1,54 sobre 5 en fidelidad del texto inglés en 96 peticiones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto derivado de `google/gemma-4-E4B-it` (sin torre de visión ni de audio) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits NF4 con bitsandbytes en las capas lineales |
| Idiomas soportados | nepalí (devanagari y romanizado con letras latinas) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 5,0 GB) más `token_ids.json`, `prompt.json` y ficheros del tokenizer |

## Arquitectura y entrenamiento

El modelo conserva únicamente la parte de texto de Gemma 4 E4B instruct. El vocabulario se recortó de 262.144 a 109.073 piezas, manteniendo todas las piezas de devanagari, las palabras inglesas, las piezas cortas y las piezas de nepalí romanizado; el fichero `token_ids.json` guarda el número de token original de Gemma correspondiente a cada fila del vocabulario reducido. Las matrices de las capas lineales se almacenan en 4 bits con cuantización NF4 de bitsandbytes. No se realizó ningún ajuste fino sobre los pesos.

El comportamiento de traducción no proviene del entrenamiento sino del contexto: la aplicación envía en cada petición las reglas de traducción, dos ejemplos y las entradas de la lista de palabras que coinciden con los términos de la consulta. El modelo primero reescribe la petición en devanagari y después la traduce al inglés; ese paso intermedio mejora los resultados cuando la entrada está escrita en letras latinas. La lista de palabras cubre 2.463 entradas de temas cotidianos (familia, trabajo, festivales, herramientas, lugares, luz), reconoce unos 7.300 inicios de palabra en devanagari y unas 6.300 grafías en latín, y un glosario aparte protege los nombres de prendas y adornos, que la aplicación reinserta si desaparecen en la traducción.

## Capacidades

- Traducción de peticiones de imagen del nepalí al inglés en el dominio de vestimenta y escenas tradicionales nepalís.
- Acepta entrada en devanagari, en nepalí romanizado con letras latinas y en mezcla de nepalí e inglés.
- Reescritura intermedia en devanagari antes de traducir, para normalizar entradas en alfabeto latino.
- Uso de prompt de sistema con reglas, ejemplos y lista de palabras inyectada dinámicamente.
- Protección de nombres de prendas y adornos mediante glosario externo.
- No soporta visión, audio, tool calling, razonamiento multi-paso ni agentes: esas capacidades del modelo base no forman parte de este derivado.
- La traducción general fuera del dominio de vestimenta y escenas nepalís está explícitamente fuera del uso previsto.

## Casos de uso

- Generación de prompts para la aplicación Nepali Traditional Dress Generator: el modelo convierte una petición como "gunyu cholo layera badal herdai meri hajurama" en un prompt inglés que alimenta el pipeline de difusión con LoRA de vestimenta tradicional. Es su caso de uso diseñado y el único validado.
- Normalización de entradas en nepalí romanizado: usuarios que escriben nepalí con letras latinas obtienen una traducción más fiable gracias al paso intermedio de reescritura en devanagari, con una mejora de +1,47 sobre 5 en la puntuación de la imagen resultante frente al sistema anterior.
- Preservación de terminología de vestimenta: el glosario de prendas y adornos evita que nombres como haku patasi o gunyu cholo se pierdan o se traduzcan de forma incorrecta, algo crítico cuando el prompt alimenta un modelo de imagen especializado.
- Evaluación comparativa de pipelines de traducción en dominio restringido: el repositorio incluye los ficheros de test y el informe con las dos rondas de 48 peticiones, lo que permite reproducir la comparación frente a NLLB-200 1.3B más glosario y búsqueda palabra por palabra.
- Despliegue en entornos con GPU limitada: con unos 3 GB de VRAM libres durante la traducción y hasta 3,6 GB en RAM del sistema entre peticiones, el modelo cabe en una T4 de Colab y libera la GPU antes de que el modelo de imagen ocupe memoria, reduciendo el pico de la aplicación de 13,4 a 12,8 GiB.
- Integración en aplicaciones multilingües de moda o turismo en Nepal: cualquier interfaz que reciba descripciones de personas y vestimenta en nepalí y necesite un prompt inglés estructurado puede reutilizar el esquema de prompt más lista de palabras, aunque requeriría revisar el glosario para su dominio concreto.

## Benchmarks y rendimiento

Dos rondas de evaluación con 48 peticiones nuevas cada una (96 en total). Para cada petición, la aplicación klein generó una imagen a partir de cada traducción con la misma semilla y la misma descripción de vestimenta. Un modelo de IA puntuó textos e imágenes por separado, en orden aleatorio y con los nombres ocultos.

| Puntuación media sobre 5 | App anterior | Nuevo traductor | Ganancia (intervalo del 95 %) |
|---|---:|---:|---|
| El texto inglés conserva el significado, 96 peticiones | 2,02 | 3,56 | +1,54 [1,27; 1,81] |
| La imagen sigue la petición, 96 peticiones | 2,24 | 3,22 | +0,98 [0,75; 1,22] |
| Imagen, entrada en devanagari (36) | 2,25 | 2,92 | +0,67 [0,42; 0,92] |
| Imagen, entrada en letras latinas (36) | 1,72 | 3,19 | +1,47 [1,11; 1,83] |
| Imagen, entrada mixta (24) | 3,00 | 3,71 | +0,71 [0,21; 1,25] |

La app anterior utilizaba NLLB-200 1.3B con glosario y búsqueda palabra por palabra. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3 GB de CUDA libres durante la traducción, con pesos en 4 bits NF4.
- Memoria en RAM del sistema entre peticiones: hasta 3,6 GB, ya que el traductor se descarga de la GPU antes de que el modelo de imagen dibuje.
- GPU recomendadas: L40S medida en producción; T4 de Colab soportada pero más lenta (el tiempo de traducción en T4 no se midió). Cualquier GPU con 3 GB o más de VRAM libre debería poder alojar el modelo, aunque no hay mediciones publicadas en consumer GPU.
- Despliegue: bitsandbytes para la cuantización 4 bits NF4; la clase `GemmaTranslator` del repositorio de la aplicación muestra el mapeo bidireccional de identificadores de token con `token_ids.json`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,8 segundos por petición de media en una L40S, incluyendo transferencias a y desde la GPU; la petición más lenta tardó 10 segundos. En la primera ejecución la aplicación descarga 17 GB del modelo klein y después 5 GB del traductor.
- Sin GPU, la aplicación recurre a NLLB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nepali Prompt Translator (este modelo) | no disponible (repo de 5,0 GB en 4 bits) | no disponible | 3,56/5 en fidelidad del texto inglés; 3,22/5 en seguimiento de la imagen | Apache 2.0 | Hugging Face |
| NLLB-200 1.3B más glosario y búsqueda palabra por palabra | 1,3 B | no disponible | 2,02/5 en fidelidad; 2,24/5 en seguimiento de la imagen | no disponible en la información proporcionada | usado en la app anterior |
| `google/gemma-4-E4B-it` (modelo base) | no disponible | no disponible | no evaluado en esta tarea | no disponible en la información proporcionada | Hugging Face |

La comparación con el modelo base no es directa: el derivado elimina las torres de visión y audio, recorta el vocabulario y cuantiza a 4 bits, por lo que los pesos no son intercambiables.

## Limitaciones y advertencias

- Pierde acciones y objetos poco frecuentes; confunde grafías cortas en latín con dos significados posibles y mezcla acciones en peticiones largas. Ejemplo documentado: "shaking off snow" se tradujo como "kneading snow".
- La evaluación la escribió un modelo de IA como generador de peticiones y la puntuó un único juez de IA, con una semilla por petición. Ningún hablante nativo de nepalí ha valorado las traducciones.
- La lista de palabras la generó un modelo de IA y una segunda pasada eliminó formas ambiguas; un hablante nativo aún no la ha revisado. Los últimos retoques pequeños de la lista se hicieron después de la última evaluación.
- La traducción general fuera del dominio de vestimenta y escenas nepalís está fuera del uso previsto y no está evaluada.
- El uso directo de los ficheros exige mapear los identificadores de token del tokenizer original a las filas del vocabulario reducido en la entrada y hacer el mapeo inverso antes de decodificar; sin ese paso los resultados son incorrectos.
- La licencia Apache 2.0 del derivado no exime de comprobar las condiciones del modelo base Gemma, que no se detallan en la información proporcionada.
- No hay datos publicados de longitud de contexto, número de parámetros ni rendimiento en GPU de consumo, lo que dificulta planificar despliegues fuera del escenario medido (L40S y T4 de Colab).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HFprasha/nepali-prompt-translator
- Repositorio del proyecto Nepali Traditional Dress Generator: https://github.com/Prasha0x0/nepali-dress-lora
- Sitio del proyecto: https://dress.prashansa.com.np
- Notebook de la aplicación en Colab: https://colab.research.google.com/github/Prasha0x0/nepali-dress-lora/blob/main/nepali_dress_lora.ipynb
- Código de la aplicación (clase `GemmaTranslator`): https://github.com/Prasha0x0/nepali-dress-lora/blob/main/nepali_dress_lora.py
- Resultados y ficheros de test del traductor: https://github.com/Prasha0x0/nepali-dress-lora/tree/main/results/translator
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
