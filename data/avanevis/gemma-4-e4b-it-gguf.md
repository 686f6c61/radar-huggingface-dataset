# avanevis/gemma-4-e4b-it-gguf

## Resumen

`avanevis/gemma-4-e4b-it-gguf` es un repositorio de distribución que contiene una copia sin modificaciones, en cuantización Q4_0 y formato GGUF, de Gemma 4 E4B instruct, el modelo de Google DeepMind identificado como `google/gemma-4-E4B-it`. Lo publica AvaNevis con el objetivo concreto de disponer de un archivo estable que su aplicación pueda usar para resumir grabaciones y responder preguntas sobre ellas en local ("on device").

El archivo GGUF procede de la conversión oficial de ggml-org (`ggml-org/gemma-4-E4B-it-GGUF`, commit `8903cb408c7df39cde2ed15fac397e6d7be92951`), es idéntico byte a byte al original y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 4,6 GB y los metadatos del Hub declaran 7.463.013.674 parámetros en los pesos, una cifra que conviene contrastar con la nomenclatura "E4B" del modelo base.

La relevancia de esta ficha es práctica: no introduce mejoras técnicas sobre el modelo de Google, sino que documenta un artefacto listo para inferencia local con llama.cpp y derivados. Los datos de arquitectura, entrenamiento, idiomas y benchmarks del modelo base no se detallan en la model card de esta copia y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de `google/gemma-4-E4B-it`) |
| Parametros totales | 7.463.013.674 (metadatos del Hub sobre los pesos del artefacto GGUF) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales del artefacto:

| Dato | Valor |
|---|---|
| Archivo | `gemma-4-E4B-it-Q4_0.gguf` |
| Tamano del archivo | 4.590.807.392 bytes |
| Tamano del repo | 4,6 GB |
| SHA-256 | `a555b900214b477d8880e7832e0b8925e139b0159640036b09fe472b6f2097f2` |
| Commit original | `8903cb408c7df39cde2ed15fac397e6d7be92951` |
| Libreria | gguf |
| Pipeline | text-generation |
| Tag conversacional | si (`conversational`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO/SFT) del modelo base; toda esa información pertenece a la ficha de `google/gemma-4-E4B-it` y no está replicada aquí, por lo que se considera no disponible.

Sobre el proceso de conversión sí hay datos verificables: el GGUF se generó con la conversión de ggml-org en cuantización Q4_0 y AvaNevis no introdujo cambios ("The model file is byte-for-byte identical to the original"). La verificación de integridad se puede realizar con `sha256sum` en Linux, `shasum -a 256` en macOS o `Get-FileHash` en PowerShell, comparando el resultado con la tabla de hashes que publica el autor. Los archivos del repositorio solo se añaden, nunca se reemplazan, y cada versión usada por un release de AvaNevis lleva una etiqueta (tag).

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y el pipeline declarado es `text-generation`.
- Resumen de grabaciones y preguntas sobre el contenido: es el caso de uso explícito documentado por el publicador para su producto AvaNevis, ejecutado en el dispositivo.
- Compatibilidad con endpoints: el repo lleva el tag `endpoints_compatible`, lo que indica que puede servirse desde infraestructura compatible con la API de Hugging Face.
- Inferencia local: al ser GGUF, es consumible por llama.cpp, Ollama y otros runtimes del ecosistema ggml.
- Function calling, agentes, razonamiento extendido, visión o audio: no disponibles en la información proporcionada.
- Multilingüismo: no disponible; el campo de idiomas del Hub aparece vacío.

## Casos de uso

- Resumen de grabaciones en local: es el uso para el que se creó esta copia. La aplicación transcribe audio y pasa el texto al modelo GGUF en el propio dispositivo, sin enviar contenido a servidores externos.
- Preguntas y respuestas sobre transcripciones: sobre el texto de una reunión o clase, el modelo responde consultas concretas; la ventana de contexto no está documentada, por lo que habrá que validar la longitud máxima con el runtime.
- Asistente de notas offline en escritorio: integrado vía llama.cpp u Ollama en una aplicación de escritorio para resumir notas de voz y generar actas breves sin conexión.
- Prototipado con la API de Hugging Face: gracias al tag `endpoints_compatible`, puede servirse como endpoint para pruebas de integración antes de moverlo a producción propia.
- Base de evaluación de cuantización Q4_0: útil para medir la pérdida de calidad frente al modelo base en tareas de resumen y QA, reutilizando este hash como referencia reproducible.
- Distribución reproducible en pipelines: el repositorio fija un commit y un SHA-256, de modo que un sistema de build puede descargar y verificar el archivo sin depender de que el repo original mantenga la ruta.
- Comparación de runtimes: permite contrastar latencia y memoria de llama.cpp, Ollama y servidores compatibles usando siempre el mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamano del artefacto: 4,59 GB en disco para el Q4_0 único publicado.
- VRAM estimada: aproximadamente 5-6 GB para carga completa en GPU con overhead de contexto y buffers; el cálculo exacto depende de la arquitectura del modelo base, que no está documentada, y de la longitud de contexto configurada.
- Ejecución parcial en CPU: soportada por el formato GGUF; no se proporcionan cifras de utilización ni de layers offload.
- GPU recomendadas: no disponibles en la información proporcionada; como referencia orientativa, el tamaño de 4,6 GB encaja en GPUs de 8 GB o más, pero no hay datos de rendimiento que lo confirmen.
- Consumo en consumer GPU: por tamaño, es plausible en tarjetas de 8 GB que admitan Q4_0; no hay mediciones del autor.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere despliegue también en endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Esta copia (`avanevis/gemma-4-e4b-it-gguf`) | `ggml-org/gemma-4-E4B-it-GGUF` | `google/gemma-4-E4B-it` |
|---|---|---|---|
| Rol | Copia de distribución | Conversión GGUF original | Modelo base instruct |
| Formato | GGUF Q4_0 | GGUF (GGUF de ggml-org) | Pesos del modelo base |
| Cuantizaciones | Solo Q4_0 | No disponible en la información | No disponible en la información |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Mantenimiento | Mirrors por release con tags | Repo canónico | Repo de Google DeepMind |
| Integridad verificable | SHA-256 publicado | No disponible en la información | No disponible en la información |
| Soporte del autor | No respalda el producto; solo replica | Equipo de ggml-org | Google DeepMind |

No se dispone de información sobre otros modelos comparables (por ejemplo, LLaMA o Qwen de tamaño parecido) en la documentación consultada.

## Limitaciones y advertencias

- No es un modelo propio: los derechos son de Google DeepMind y el autor de la copia indica explícitamente que no respalda el producto AvaNevis.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; la continuidad depende de que AvaNevis mantenga el mirror.
- Documentación mínima: faltan el contexto máximo, los idiomas, la arquitectura y los benchmarks del modelo base; cualquier decisión de producción requiere consultar el repositorio original.
- Una única cuantización: solo Q4_0, lo que limita la elección entre calidad y memoria; no hay versiones Q5_K_M, Q8_0 ni FP16 en este repo.
- Riesgo de alucinación: inherente a los modelos de lenguaje generativos; sin datos de evaluación en este repositorio no se puede acotar su magnitud.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la ficha recomienda verificar términos adicionales de Gemma en la documentación de Google.
- Integridad: conviene verificar el SHA-256 tras la descarga, ya que el repositorio incluye un archivo único y no el repositorio original completo.
- Incompatibilidad potencial de API: al ser GGUF y no safetensors, no puede cargarse con `transformers` sin conversión ni con librerías que esperen pesos en formato Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/gemma-4-e4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Conversión GGUF original: https://huggingface.co/ggml-org/gemma-4-E4B-it-GGUF
- Commit específico copiado: https://huggingface.co/ggml-org/gemma-4-E4B-it-GGUF/tree/8903cb408c7df39cde2ed15fac397e6d7be92951
- Sitio del publicador: https://avanevis.com
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
