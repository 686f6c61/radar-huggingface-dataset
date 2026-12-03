# AyyyyCn/gemma-4-E4B-it-latin-GGUF

## Resumen

`AyyyyCn/gemma-4-E4B-it-latin-GGUF` es una derivación del modelo `google/gemma-4-E4B-it` de Google, publicada por el usuario AyyyyCn en Hugging Face. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos del transformer son idénticos a los del modelo original. Lo único que se ha modificado es el vocabulario del tokenizador, del que se han eliminado todas las filas correspondientes a escrituras no latinas (chino, cirílico, árabe, devanagari y otras), conservando únicamente los 166.086 tokens especiales, de byte, ASCII, latinos, de puntuación, símbolos y emoji del vocabulario original de 262.144 tokens.

El objetivo es reducir el tamaño del fichero GGUF en aproximadamente un 19 % (de 4,59 GB a 3,74 GB en cuantización Q4_0) eliminando la parte de la matriz de embeddings que el modelo no va a usar en contextos de lenguas de escritura latina. Para idiomas como inglés, francés, español o alemán, la tokenización es idéntica a la del fichero original y, según el autor, las respuestas son byte a byte iguales a temperatura 0 en una batería de 17 peticiones.

El repositorio incluye además una cabeza draft de 41 MB para decodificación especulativa (MTP, multi-token prediction), también adaptada al vocabulario reducido. Es relevante para desarrolladores que despliegan Gemma 4 E4B con llama.cpp en entornos con recursos limitados y que solo necesitan lenguas de alfabeto latino, ya que permite ahorrar espacio en disco y memoria de la matriz de embeddings sin tocar las capas del transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), derivado del modelo base `google/gemma-4-E4B-it` |
| Parametros totales | 6.184.289.578 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 24576`) |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado) |
| Idiomas soportados | Lenguas de escritura latina (ingles, frances, espanol, aleman y otras); el autor advierte de que las escrituras eliminadas se procesan mal |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero principal | 3,74 GB (Q4_0) frente a 4,59 GB del original |
| Cabeza draft (especulativa) | 41 MB, `mtp-gemma-4-E4B-it-latin-Q4_0.gguf` |
| Vocabulario | 166.086 tokens (original: 262.144) |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `google/gemma-4-E4B-it`, un transformer decoder-only instruction-tuned de aproximadamente 6.180 millones de parametros. Esta ficha no modifica ni reentrena ninguna capa del transformer: el autor indica explicitamente que "no transformer layer was touched" y que las filas de vocabulario conservadas se copiaron tal cual, sin recuantizar.

La intervencion se limita al tokenizador y a las tablas de embeddings. Se eliminaron las filas correspondientes a tokens de escrituras no latinas (chino, cirílico, árabe, devanagari y otras) junto con las reglas de merges que los generan. Las filas restantes se cuantizaron una a una, de modo que las conservadas mantienen exactamente los valores del fichero original. El resultado es un GGUF compatible con llama.cpp en el que la tokenizacion de textos latinos coincide con la del modelo de referencia (el autor cita una comprobacion sobre 207 KB de texto mixto y respuestas identicas byte a byte en 17 peticiones a temperatura 0).

El repositorio incluye tambien una cabeza draft para decodificacion especulativa mediante el mecanismo MTP (multi-token prediction) de llama.cpp, invocable con `--spec-type draft-mtp --spec-draft-model`. Esta cabeza solo es compatible con este fichero concreto, ya que los numeros de token difieren de los del modelo original y la cabeza estandar solo funciona con el fichero estandar.

## Capacidades

- Generacion de texto conversacional en lenguas de escritura latina, heredada del modelo base instruction-tuned.
- Razonamiento y respuesta a instrucciones en formato chat, al ser una variante `-it`.
- Generacion de codigo y matematicas: capacidades propias del modelo base Gemma 4 E4B, no documentadas de forma especifica en esta model card.
- Decodificacion especulativa con cabeza draft MTP incluida en el repositorio, que acelera la generacion en llama.cpp.
- Tokenizacion identica a la del modelo original para textos en ingles, frances, espanol, aleman y demas lenguas latinas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta derivacion; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a escrituras latinas; las escrituras eliminadas se procesan como bytes crudos y el autor desaconseja su uso.

## Casos de uso

- Despliegue en llama.cpp con presupuesto de disco ajustado: al reducir el GGUF Q4_0 de 4,59 GB a 3,74 GB, encaja mejor en entornos con almacenamiento limitado (contenedores, imagenes de despliegue, dispositivos de borde) sin perder calidad en lenguas latinas.
- Asistentes conversacionales en espanol o ingles: la tokenizacion es identica a la del original para estas lenguas, por lo que se puede usar como sustituto directo del fichero estandar en chatbots de atencion al usuario.
- Generacion de texto en produccion con decodificacion especulativa: la cabeza draft MTP de 41 MB permite activar `--spec-type draft-mtp` en `llama-server` para reducir la latencia por token en comparacion con la decodificacion autoregresiva estandar.
- Prototipado local en equipos de desarrollo: el tamano reducido del fichero facilita su distribucion en equipos de trabajo y su carga en sesiones de prueba con llama.cpp u Ollama (si se convierte el GGUF).
- Procesamiento de documentos en lenguas latinas: resumen, extraccion y reescritura de textos en ingles, frances, espanol, aleman, portugues o italiano, donde el vocabulario reducido no afecta a la tokenizacion.
- Evaluacion comparativa de tecnicas de poda de vocabulario: sirve como caso de estudio reproducible para medir el impacto de eliminar filas de embeddings en el tamano del fichero y en la calidad de salida.
- Pipelines de CI/CD con modelos embebidos: el menor peso del artefacto simplifica el versionado y la descarga en runners con cuotas de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta dos comprobaciones de equivalencia funcional con el fichero original: tokenizacion identica sobre 207 KB de texto mixto y respuestas identicas byte a byte a temperatura 0 en una bateria de 17 peticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para el fichero Q4_0 de 3,74 GB, mas el espacio de contexto y la cache KV. Con contexto de 24.576 tokens (el del ejemplo de la model card) el consumo adicional de cache KV puede ser de varios GB, por lo que se recomienda al menos 8 GB de VRAM para esa configuracion.
- GPU recomendadas: tarjetas consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para el modelo completo en GPU; A100 o H100 si se busca mayor throughput o contextos muy largos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM para contextos moderados; con contextos largos conviene 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). La cabeza draft MTP requiere llama.cpp con soporte de `--spec-type draft-mtp`.
- Latencia y throughput: no disponible en la informacion proporcionada. La decodificacion especulativa con la cabeza MTP deberia reducir la latencia por token respecto a la generacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `AyyyyCn/gemma-4-E4B-it-latin-GGUF` (este) | 6.184 M | no disponible | GGUF Q4_0 | Apache 2.0 | Vocabulario reducido a 166.086 tokens; solo escrituras latinas |
| `ggml-org/gemma-4-E4B-it-GGUF` (original) | 6.184 M | no disponible | GGUF Q4_0 | Apache 2.0 | Vocabulario completo de 262.144 tokens; fichero de 4,59 GB |
| `google/gemma-4-E4B-it` | 6.184 M | no disponible | safetensors | Apache 2.0 | Pesos originales en precision completa; referencia para re-cuantizar |

La diferencia practica frente al fichero GGUF original de `ggml-org` es exclusivamente el tamano (3,74 GB frente a 4,59 GB) y la cobertura de escrituras. El rendimiento en lenguas latinas es, segun el autor, identico. No se dispone de datos de benchmarks que permitan comparar con otros modelos de tamano similar.

## Limitaciones y advertencias

- El modelo no soporta correctamente lenguas con escrituras no latinas: los tokens de chino, cirilico, arabe, devanagari y otras escrituras fueron eliminados y el texto se procesa como bytes crudos, lo que degrada gravemente la calidad. El autor recomienda usar el fichero original para esos idiomas.
- La cabeza draft MTP solo es compatible con este fichero concreto; no funciona con el modelo original ni viceversa, porque los numeros de token difieren.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad especificas para esta derivacion; los riesgos heredados del modelo base Gemma 4 E4B no estan documentados en la informacion proporcionada.
- La licencia declarada es Apache 2.0, con enlace a la licencia de Gemma 4 de Google; conviene verificar los terminos exactos del modelo base antes de un uso comercial, ya que el autor indica que se trata de una copia modificada.
- El repositorio tiene un unico formato de cuantizacion (Q4_0) y no ofrece variantes Q5, Q8 ni ficheros en precision completa; para otras cuantizaciones hay que partir del modelo base.
- La model card no documenta la longitud de contexto oficial del modelo base ni los idiomas soportados de forma explicita; el ejemplo de uso emplea 24.576 tokens de contexto.
- El modelo solo ha recibido 305 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AyyyyCn/gemma-4-E4B-it-latin-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF original de referencia: https://huggingface.co/ggml-org/gemma-4-E4B-it-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
