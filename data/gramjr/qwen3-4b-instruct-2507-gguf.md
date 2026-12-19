# Gramjr/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Gramjr/Qwen3-4B-Instruct-2507-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo Qwen de Alibaba y redistribuido por el usuario Gramjr. El repositorio no introduce cambios en los pesos mas alla de la cuantizacion: contiene dos ficheros, un espejo byte a byte de la cuantizacion Q4_K_M de unsloth y una cuantizacion Q4_0 propia generada desde los pesos BF16 originales. La relevancia de este repositorio radica en que el formato Q4_0 es el tipo de peso que el backend Hexagon de llama.cpp puede descargar en la NPU de los chips Snapdragon, lo que permite ejecutar el modelo en movil con aceleracion NPU.

El modelo base tiene 4.022.468.096 parametros (aproximadamente 4.000 millones) y esta orientado a generacion de texto conversacional. El repositorio esta pensado para un caso de uso concreto de dispositivo: una funcionalidad de resumen en movil que descarga un fichero fijo desde una ubicacion estable. Los idiomas declarados son ruso, ingles y kazajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-4B-Instruct-2507; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha del modelo; en las mediciones se uso contexto de 8192 tokens |
| Tipos de cuantizacion | Q4_K_M y Q4_0 |
| Idiomas soportados | ruso (ru), ingles (en), kazajo (kk) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base original) |

Detalle de los ficheros del repositorio:

| Fichero | Origen | Tamano | SHA-256 |
|---|---|---|---|
| Qwen3-4B-Instruct-2507-Q4_K_M.gguf | Copia byte a byte de unsloth/Qwen3-4B-Instruct-2507-GGUF (revision a06e946bb6b655725eafa393f4a9745d460374c9) | 2.497.281.120 bytes | 3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597 |
| Qwen3-4B-Instruct-2507-Q4_0.gguf | Cuantizacion Q4_0 propia desde los safetensors BF16 originales, con llama.cpp b13171 (convert_hf_to_gguf.py --outtype bf16 y llama-quantize ... Q4_0) | 2.369.545.504 bytes | f330e685b35fc3839f232aceb6420364ca46f4fb52ab763552255641dd1be8f2 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3-4B-Instruct-2507. Se sabe que es un modelo de generacion de texto de 4.022.468.096 parametros, que el repositorio se deriva de los pesos BF16 en safetensors del modelo original y que la cuantizacion Q4_0 se genero con llama.cpp b13171 sin imatrix y sin ajuste fino. La cuantizacion Q4_K_M es una copia sin modificaciones de la publicada por unsloth.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el formato de cuantizacion: Q4_0 es el tipo de peso que el backend Hexagon de llama.cpp puede ejecutar en la NPU de los chips Snapdragon, mientras que Q4_K_M no se descarga a la NPU. El repositorio no documenta detalles de RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Resumen de transcripciones largas: en las mediciones del autor se resume una transcripcion en ruso de unos 10 minutos (3479 tokens de prompt) con plantilla de reunion.
- Soporte multilingue limitado a los idiomas declarados: ruso, ingles y kazajo.
- Ejecucion en dispositivo (on-device) en moviles con chip Snapdragon, tanto en CPU como en NPU Hexagon.
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni etiquetas think.

## Casos de uso

- Resumen de reuniones en movil: el modelo puede resumir transcripciones de audio de unos 10 minutos (en torno a 3500 tokens de prompt) con una plantilla de reunion, ejecutandose en la NPU de un Snapdragon 8 Gen 3 en unos 43 segundos o en CPU en unos 4 minutos, lo que permite ofrecer resumenes sin conexion.
- Funcionalidad de resumen integrada en aplicaciones Android: el repositorio existe precisamente para que una aplicacion descargue un fichero fijo desde una URL estable, con dos variantes segun el hardware objetivo (Q4_0 para NPU, Q4_K_M para CPU).
- Procesamiento de texto en ruso y kazajo sin conexion: al declarar soporte para ru, en y kk, es adecuado para aplicaciones dirigidas a usuarios de esos idiomas que necesiten generar o resumir texto localmente.
- Prototipado de inferencia en dispositivo con llama.cpp: los ficheros incluyen SHA-256 verificables y estan generados con una version concreta de llama.cpp (b13171), lo que facilita reproducir el entorno de ejecucion.
- Asistente conversacional ligero en movil: con un modelo de 4.000 millones de parametros cuantizado a 4 bits (unos 2,4-2,5 GB), cabe en la memoria de un telefono de gama alta y puede gestionar conversaciones multi-turno con contexto de 8192 tokens.
- Evaluacion comparativa de cuantizaciones en hardware movil: el repositorio permite comparar Q4_0 en NPU frente a Q4_K_M en CPU sobre el mismo modelo base, con mediciones publicadas de prompt y generacion en tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye mediciones de rendimiento en moviles, con una ejecucion por fila (N = 1), del 18 de diciembre de 2026, sobre la tarea de resumir una transcripcion en ruso de unos 10 minutos (3479 tokens de prompt), plantilla de reunion, contexto 8192, 4 hilos de CPU, build Android de llama.cpp b13171, con -ngl 99 -dev HTP0 en las filas de NPU:

| Telefono | Chip / NPU | Modelo | Ubicacion | Prompt (t/s) | Salida (t/s) | Total |
|---|---|---|---|---|---|---|
| Samsung Galaxy S24 Ultra | Snapdragon 8 Gen 3 / Hexagon v75 | Q4_0 (este fichero) | NPU, --no-host | 1265 | 9.3 | 43 s |
| Samsung Galaxy S24 Ultra | Snapdragon 8 Gen 3 | Q4_K_M | CPU | 20.7 | 4.5 | 3 min 56 s |
| Samsung Galaxy S25 | Snapdragon 8 Elite / Hexagon v79 | Q4_0 recuantizado desde Q4_K_M | NPU | 2032 | 13.6 | 34 s |

Notas del autor: la fila 3 uso un Q4_0 anterior recuantizado desde Q4_K_M, no el fichero Q4_0 de este repositorio, que se genero desde los pesos originales. En el S24 (Hexagon v75) el modelo completo solo cabe en la NPU con --no-host; sin esa opcion, llama.cpp b13171 aborta con contexto 8192 por un fallo de mapeo de buffer (posible falta de espacio IOVA). En la muestra medida, el resumen en NPU tuvo el mismo contenido que el resumen en CPU con Q4_K_M (mismos hechos, sin elementos de accion), pero se trata de una sola muestra y no de una evaluacion de calidad.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,4 GB para el fichero Q4_0 (2.369.545.504 bytes) y aproximadamente 2,5 GB para el Q4_K_M (2.497.281.120 bytes), mas el espacio de trabajo del contexto.
- Hardware objetivo: moviles con chip Snapdragon. El Q4_0 se ejecuta en la NPU Hexagon (probado en Hexagon v75 del Snapdragon 8 Gen 3 y Hexagon v79 del Snapdragon 8 Elite); el Q4_K_M no se descarga a la NPU y se ejecuta en CPU.
- Cabe en GPU de consumo: no se proporcionan datos de ejecucion en GPU de escritorio; el repositorio esta orientado a moviles.
- Opciones de despliegue: llama.cpp (build Android, release b13171), con soporte del backend ggml-hexagon para la NPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: segun las mediciones del autor, 43 s en total en S24 Ultra con NPU (1265 t/s de prompt, 9.3 t/s de salida) y 34 s en S25 con NPU (2032 t/s de prompt, 13.6 t/s de salida); en CPU con Q4_K_M en S24 Ultra, 3 min 56 s (20.7 t/s de prompt, 4.5 t/s de salida).
- Caveat de memoria en NPU: en Hexagon v75 es necesario usar --no-host con contexto 8192 para que el modelo quepa en la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gramjr/Qwen3-4B-Instruct-2507-GGUF (este) | 4.022.468.096 | no disponible (medido con 8192) | Mediciones en movil: hasta 2032 t/s prompt y 13.6 t/s salida en NPU Snapdragon 8 Elite | Apache-2.0 | Hugging Face, 359 descargas, 2 likes |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | mismos pesos que el modelo base | no disponible | no disponible | Apache-2.0 (heredada del modelo base) | Hugging Face; origen del fichero Q4_K_M de este repositorio |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base, BF16 safetensors) | 4.022.468.096 | no disponible | no disponible | Apache-2.0 | Hugging Face; origen de los pesos del fichero Q4_0 |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de 4.000 millones de parametros para comparar rendimiento o calidad.

## Limitaciones y advertencias

- El repositorio es una redistribucion de cuantizaciones; no aporta mejoras de calidad respecto al modelo base ni al Q4_K_M de unsloth.
- Las mediciones de rendimiento son de una sola ejecucion por fila (N = 1) y no constituyen una evaluacion de calidad; el propio autor indica que la comparacion de contenido entre NPU y CPU es una sola muestra.
- La fila de medicion del Galaxy S25 uso un Q4_0 recuantizado desde Q4_K_M, no el fichero Q4_0 de este repositorio, por lo que sus cifras no corresponden exactamente al fichero publicado.
- En Hexagon v75 (Snapdragon 8 Gen 3), llama.cpp b13171 aborta con contexto 8192 si no se usa --no-host, por un posible agotamiento del espacio IOVA.
- El Q4_K_M no se puede descargar a la NPU Hexagon; solo el Q4_0.
- Idiomas declarados limitados a ruso, ingles y kazajo; no se documenta cobertura de otros idiomas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; como todo modelo de lenguaje, requiere verificacion en produccion.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de copyright y licencia, indicar cambios). Todos los derechos del modelo pertenecen a sus autores originales.
- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos BF16 originales; no se incluyen evaluaciones que cuantifiquen esa perdida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gramjr/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion Q4_K_M de origen: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
