# Animateus/gemma-4-E4B-zh-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-zh-en-GGUF` es una conversion a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion cuantizada y modificada del modelo original, pensada para su uso en llama.cpp. La modificacion principal consiste en un recorte del vocabulario: de los 262.144 tokens originales se conservan 97.019, seleccionados por frecuencia en texto web en chino y en ingles estadounidense.

El modelo resuelve un problema de eficiencia en despliegue local: al eliminar las filas de las tablas de embeddings asociadas a tokens poco frecuentes, el fichero pasa de 6,22 GB (version completa GGUF del mismo autor) a 4,40 GB, manteniendo intactas las capas y los pesos restantes. El resultado es un checkpoint de 5.319.925.290 parametros totales, cuantizado en Q6_K con matriz de importancia, orientado a sugerencias de texto en dispositivo (on-device) para la aplicacion TypeSeer.

Es relevante ahora porque demuestra una tecnica de compresion de vocabulario aplicada a un modelo grande con licencia Apache 2.0, con mediciones publicas del impacto en calidad por idioma. La contrapartida es que el recorte degrada de forma severa el rendimiento en idiomas no contemplados, como el polaco, y que se trata de un checkpoint base sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), segun el modelo base; detalles de capas no disponibles |
| Parametros totales | 5.319.925.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix); unico fichero publicado |
| Idiomas soportados | Chino y ingles estadounidense (vocabulario recortado para estos); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 4,40 GB |
| SHA-256 | `f8ed5f07f9e7fbf09709ced8cf7130c8a6c73656329b36def471a6171d7da3b9` |
| Vocabulario | 97.019 tokens (frente a 262.144 del original) |
| Encoders de audio y vision | no incluidos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `google/gemma-4-E4B`, de la familia Gemma 4 de Google. La informacion disponible no detalla el numero de capas, el tipo de atencion ni la composicion exacta del dataset de entrenamiento original. Lo que si se documenta es el proceso de conversion: los pesos se convirtieron a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), se recortaron y despues se cuantizaron a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`.

La innovacion tecnica destacable es el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos con el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizador y sus merges. Los identificadores de token se renumeraron y los identificadores de tokens especiales se remapearon. Las capas y los pesos restantes no se modificaron. El autor indica que el proceso se realizo con scripts propios de TypeSeer y que no hubo un reentrenamiento posterior.

## Capacidades

- Generacion de texto autoregresiva como modelo base: continua texto a partir de un prompt en bruto, no de instrucciones con formato de chat.
- Prediccion de texto en chino y en ingles estadounidense con calidad practicamente identica a la version completa, segun las mediciones del autor.
- Sugerencia de texto en dispositivo (autocompletado), que es el caso de uso para el que fue construido.
- Soporte de otros idiomas de forma degradada: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, lo que empeora la prediccion.
- No incluye capacidades de vision ni de audio, ya que los encoders correspondientes no se incluyen en el fichero.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento; al ser un checkpoint base, no cabe esperar un comportamiento instruccional fiable.
- Compatible con endpoints y con el ecosistema llama.cpp.

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones de escritorio o moviles: el modelo esta disenado para TypeSeer y funciona en CPU con un consumo de memoria de 419 MB en pico durante una prueba de 120 pulsaciones, lo que lo hace adecuado para ejecucion local sin GPU.
- Procesamiento de texto en chino en local: mantiene el 100 % de coincidencia de tokens y el 84,5 % de sugerencias identicas respecto al modelo completo, por lo que sirve para tareas de continuacion de texto en este idioma sin depender de la nube.
- Generacion de texto en ingles estadounidense en entornos con recursos limitados: conserva el 97,6 % de coincidencia de tokens y el 71,9 % de sugerencias identicas, con un ahorro de caracteres por posicion de 2,38 frente a 2,36 del modelo completo.
- Prototipado e investigacion sobre compresion de vocabularios: el repositorio documenta el metodo de recorte y las mediciones por idioma, lo que permite reproducir o evaluar la tecnica en otros modelos.
- Despliegue en dispositivos de bajos recursos mediante llama.cpp: el fichero de 4,40 GB y la ejecucion en CPU permiten integrarlo en aplicaciones de escritorio sin infraestructura de servidor.
- Pruebas de continuacion de texto en pipelines de generacion: al ser un modelo base, se puede usar para tareas de completado sin instrucciones, como rellenar plantillas o generar variaciones de texto a partir de un prefijo.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la version completa `Animateus/gemma-4-E4B-GGUF`. No son benchmarks estandar (MMLU, HumanEval, GSM8K), sino pruebas propias de continuacion de texto de TypeSeer (longitud media, temperatura 0).

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | si | 100,0 % | 84,5 % | 0,37 → 0,36 | 29,8 % → 30,1 % |
| en | si | 97,6 % | 71,9 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 13,3 % | 1,84 → 0,38 | 42,8 % → 15,8 % |

Prueba de rendimiento con 120 pulsaciones: version completa 3,2 s, 1,0 s de CPU y 540 MB de pico de memoria; version recortada 3,1 s, 0,6 s de CPU y 419 MB de pico.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 4,40 GB, por lo que se necesita al menos esa cantidad de memoria, ya sea en GPU o en RAM.
- GPU recomendadas: no disponibles en la informacion. Por tamano, una GPU consumer con 8 GB o mas de VRAM podria alojar el modelo cuantizado, aunque no se confirma oficialmente.
- Cabe en GPU consumer: probablemente en tarjetas con 8 GB o mas de VRAM, sin confirmacion del autor.
- Ejecucion en CPU: documentada. La prueba de 120 pulsaciones registro 0,6 s de CPU y 419 MB de pico de memoria, lo que indica que el modelo puede funcionar en CPU.
- Opciones de despliegue: llama.cpp, con el comando `llama-cli -hf Animateus/gemma-4-E4B-zh-en-GGUF:Q6_K`. No se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: solo se conoce la medicion de la prueba de continuacion (3,1 s para 120 pulsaciones en el entorno del autor); no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-zh-en-GGUF | 5.319.925.290 | no disponible | 97.019 tokens | Apache 2.0 con restricciones Gemma | Hugging Face, 0 descargas |
| Animateus/gemma-4-E4B-GGUF | no disponible (mismo modelo base) | no disponible | 262.144 tokens | Apache 2.0 con restricciones Gemma | Hugging Face |
| google/gemma-4-E4B | no disponible | no disponible | 262.144 tokens | Apache 2.0 con restricciones Gemma | Hugging Face (modelo base oficial) |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria. No se dispone de benchmarks estandar para comparar con otras familias.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no contemplados: en polaco, la coincidencia de tokens cae al 0,0 %, la misma sugerencia al 13,3 % y los caracteres ahorrados por posicion pasan de 1,84 a 0,38.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar respuestas a ordenes; hay que alimentarlo con texto en bruto para continuar.
- No incluye los encoders de vision ni de audio, por lo que no puede procesar imagenes ni audio.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado, respaldado ni patrocinado por Google.
- Aunque la licencia es Apache 2.0, Google aplica restricciones de uso adicionales a la familia Gemma que no quedan anuladas por la etiqueta Apache: los Terminos de uso de Gemma, la Politica de uso prohibido y la Declaracion de uso previsto. Al descargar o usar el checkpoint se acepta cumplir la Politica de uso prohibido.
- Riesgo de alucinacion: no se documenta, pero es inherente a un modelo base de generacion de texto; no hay evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion indicada (2026-12-12) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-zh-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
