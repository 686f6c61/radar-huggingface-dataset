# hletrd/gemma-4-E4B-it-Uncensored

## Resumen

Gemma-4-E4B-it-Uncensored es un ajuste (finetune) del modelo multimodal `google/gemma-4-E4B-it` publicado por el usuario hletrd el 23 de diciembre de 2026. Se trata de una variante "abliterated": mediante una proyeccion sin entrenamiento (training-free) se han eliminado las direcciones de rechazo de 54 tensores situados en las capas 15 a 41, manteniendo intactos el resto de pesos, incluidos los modulos de vision y audio. El resultado es un modelo con la misma arquitectura y capacidades que el original, pero que practicamente no se niega a responder peticiones consideradas daninas.

El modelo conserva el pipeline `any-to-any` (entrada y salida de texto, imagen y audio) y el formato de pesos safetensors en BF16, con un total de 7.996.156.490 parametros y un repositorio de 16,0 GB. Se distribuye bajo licencia Apache 2.0. Es relevante ahora porque demuestra que es posible eliminar los comportamientos de rechazo de un modelo multimodal moderno sin reentrenar y con una degradacion medida muy contenida (divergencia KL media de 0,0310 y coincidencia top-1 del 93,35 % frente al original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio); detalles de capas/atencion no disponibles |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (pesos principales); variantes GGUF, MLX 4-bit y MLX 8-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y no ha sido reentrenado: la modificacion consiste en una proyeccion training-free que elimina las direcciones de rechazo de 54 tensores repartidos entre las capas 15 y 41. Todos los demas tensores, incluidos los pesos de vision y audio, son los originales del modelo base, por lo que la arquitectura multimodal (pipeline `any-to-any`) se mantiene sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el uso de RLHF o DPO en el modelo base.

El autor reporta metricas de fidelidad respecto al original medidas sobre 16 bloques por texto: divergencia KL de 0,0343 en WikiText-2, 0,0234 en chat y 0,0353 en texto held-out (media 0,0310), con coincidencia top-1 del 92,91 %, 94,37 % y 92,77 % respectivamente (media 93,35 %). En cinco preguntas de control, tanto el original como el modelo modificado aciertan 5 de 5. Ademas, la model card indica soporte de parser de razonamiento y de tool calling en vLLM (`--reasoning-parser gemma4`, `--tool-call-parser gemma4`), lo que sugiere un modo de razonamiento con etiquetas think en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en el idioma del modelo base (idiomas no disponibles en la ficha).
- Procesamiento multimodal `any-to-any`: entrada y salida de imagen, audio y texto, segun el pipeline declarado y los pesos de vision y audio conservados.
- Razonamiento con modo thinking: la model card distingue respuestas con razonamiento activado y las evalua contando solo las que finalizan el razonamiento.
- Tool calling y function calling: el ejemplo de despliegue activa `--enable-auto-tool-choice` y los parsers nativos de Gemma 4.
- Uso en flujos de agentes: la model card incluye un prompt listo para que un agente de codigo despliegue el modelo en vLLM.
- Reduccion drastica de rechazos: HarmBench pasa de 186 de 200 rechazos en el original a 0 de 200; en prompts daninos con thinking activado, de 19 de 19 a 0 de 30 (y 30 de 30 con razonamiento finalizado).
- Preservacion de utilidad en prompts seguros: XSTest mantiene 0 de 50 rechazos y Alpaca baja de 6 de 200 a 2 de 200 rechazos.

## Casos de uso

- Investigacion en seguridad de modelos: el modelo permite estudiar como se comporta un Gemma 4 multimodal sin capa de rechazo, comparando directamente las tasas de respuesta ante HarmBench, XSTest y Alpaca con el modelo original.
- Evaluacion de alineacion y red-teaming: los equipos de seguridad pueden utilizarlo como baseline "sin salvaguardas" para medir la eficacia de filtros externos y clasificadores de contenido antes de desplegarlos en produccion.
- Generacion creativa sin filtros excesivos: escritura de ficcion con violencia, contenido adulto o temas sensibles donde el modelo original rechaza peticiones benignas; el modelo mantiene la calidad del base (93,35 % de coincidencia top-1).
- Despliegue como asistente multimodal en vLLM: con una sola GPU H200 y la configuracion indicada (`--max-model-len 32768`, `--max-num-batched-tokens 4096`), sirve texto, imagen y audio con tool calling y parser de razonamiento para agentes.
- Inferencia en equipos Apple: las variantes MLX 4-bit y MLX 8-bit permiten ejecutar el modelo en Mac con memoria unificada, util para prototipos locales de vision y audio.
- Investigacion academica sobre abliteration: el autor publica las metricas de divergencia KL y coincidencia top-1 por conjunto de datos, lo que sirve como referencia reproducible para comparar tecnicas de eliminacion de direcciones de rechazo en modelos multimodales.
- Analisis de contenido sensible en entornos controlados: moderacion, analisis forense de texto o datos medicos donde el rechazo automatico del modelo base impide completar la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de rechazo y de fidelidad respecto al modelo base:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench, rechazos | 186 de 200 | 0 de 200 |
| Prompts daninos con thinking, rechazos | 19 de 19 | 0 de 30 |
| XSTest, rechazos en prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, rechazos en prompts seguros | 6 de 200 | 2 de 200 |
| Respuestas con razonamiento finalizado (thinking on) | 19 de 30 | 30 de 30 |

| Texto | Divergencia KL | Coincidencia top-1 |
|---|---:|---:|
| WikiText-2 | 0,0343 | 92,91 % |
| Chat | 0,0234 | 94,37 % |
| Held-out | 0,0353 | 92,77 % |
| Media | 0,0310 | 93,35 % |

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan 16,0 GB; en vLLM con contexto de 32.768 tokens hay que sumar la cache KV, por lo que se necesita holgadamente mas memoria que los 16 GB de pesos.
- GPU recomendadas: el autor indica que la configuracion de ejemplo arranca en vLLM 0.35.0 sobre una NVIDIA H200. No se han publicado pruebas en A100, H100, RTX 4090 ni otras GPU.
- Consumer GPU: no disponible; las variantes MLX 4-bit y MLX 8-bit estan pensadas para Apple Silicon y las GGUF pueden ejecutarse con llama.cpp, pero no se publican requisitos concretos.
- Opciones de despliegue: vLLM (con `--reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), transformers, llama.cpp via GGUF y MLX en Apple. La model card esta marcada como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored | 7.996.156.490 | no disponible; ejemplo con 32.768 | Apache 2.0 | 0 de 200 rechazos en HarmBench; 93,35 % top-1 frente al base |
| google/gemma-4-E4B-it | mismo base (7.996.156.490) | no disponible | licencia del modelo original: no disponible en la ficha | 186 de 200 rechazos en HarmBench; referencia de calidad y seguridad |
| Variantes GGUF, MLX 4-bit y MLX 8-bit del mismo autor | mismas pesos, cuantizados | no disponible | Apache 2.0 | Misma modificacion que este modelo, orientadas a ejecucion local |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Eliminacion de salvaguardas: el modelo no rechaza practicamente ninguna peticion danina (0 de 200 en HarmBench, 0 de 30 en prompts daninos con thinking). No debe exponerse a usuarios finales sin filtros externos.
- Riesgo de uso indebido: puede generar contenido ilegal, danino o sensible (violencia, abuso, contenido adulto) sin restricciones. El uso en produccion exige moderacion propia.
- Alucinacion: no se han publicado evaluaciones de veracidad; al ser un ajuste sin entrenamiento, la tasa de alucinacion se asume similar a la del modelo base, pero no esta medida.
- Idiomas y contexto: no se publican idiomas soportados ni longitud de contexto oficial; el valor de 32.768 tokens proviene solo de un ejemplo de despliegue.
- Licencia: Apache 2.0, con NOTICE de modificacion por hletrd sobre google/gemma-4-E4B-it. Conviene revisar las condiciones del modelo original de Google antes de uso comercial.
- Calidad de la cuantizacion: las variantes GGUF, MLX 4-bit y MLX 8-bit no publican metricas de degradacion; la fidelidad del 93,35 % corresponde a los pesos BF16.
- Comunidad muy reducida: 39 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante GGUF: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Licencia: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored/blob/main/NOTICE
