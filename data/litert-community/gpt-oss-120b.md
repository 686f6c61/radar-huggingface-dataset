# litert-community/gpt-oss-120b

## Resumen

`litert-community/gpt-oss-120b` es la conversion a LiteRT-LM de `openai/gpt-oss-120b`, el modelo de razonamiento de pesos abiertos de OpenAI. La ficha corresponde a la version empaquetada por la comunidad LiteRT para ejecutarse con la libreria `litert-lm` 0.19.1 en formato `.litertlm`, un unico archivo por backend (CPU y GPU WebGPU) construido capa a capa con la LiteRT Tensor API y empaquetado con `litert-lm-builder` 0.19.1.

El modelo original es un transformer MoE de 36 capas que alternan atencion de ventana deslizante de 128 tokens y atencion completa, con 128 expertos por capa y 4 expertos enrutados por token. Cuenta con 117B parametros totales y 5,1B activos, y escribe su razonamiento en un canal `analysis` antes de la respuesta final siguiendo el formato harmony de OpenAI. La relevancia de esta conversion radica en que permite ejecutar el modelo fuera de una GPU de datacenter, por ejemplo en un Mac con 128 GB de memoria, mediante un runtime ligero y dos artefactos de 77,26 GB cada uno.

Esta ficha documenta la conversion de la comunidad, no el modelo original de OpenAI. Las diferencias de cuantizacion y de funcion de activacion respecto al modelo fuente estan detalladas en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 36 capas; atencion alterna de ventana deslizante (128 tokens) y atencion completa; 128 expertos por capa, 4 enrutados por token |
| Parametros totales | 117B (segun la model card del modelo fuente) |
| Parametros activos | 5,1B (segun la model card del modelo fuente) |
| Longitud de contexto | 4096 tokens en los artefactos publicados (`ekv4096`) |
| Tipos de cuantizacion | Expertos int4 blockwise (bloque 32, escalas fp32); atencion q/k/v/o y `lm_head` int8 por canal; router, sesgos, sinks, normas y tabla de tokens en fp32; cache KV fp32 en CPU y activaciones fp16 en GPU |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `gpt_oss_120b_mixed_int4_ekv4096.litertlm` (CPU) y `gpt_oss_120b_mixed_int4_gpu_ekv4096.litertlm` (GPU), 77,26 GB cada uno |
| Tamano del repositorio | 154,5 GB |
| Libreria | litert-lm (runtime minimo 0.19.1 para el archivo GPU; 0.19.0 como suelo) |
| Modelo base | openai/gpt-oss-120b |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo fuente: 36 capas de transformer con 128 expertos por capa en disposicion MoE y enrutamiento de 4 expertos por token, lo que reduce el calculo por token a 5,1B parametros activos sobre un total de 117B. La atencion alterna capas de ventana deslizante de 128 tokens con capas de atencion completa. El modelo genera primero un razonamiento en un canal `analysis` y despues una respuesta en el canal `final`, siguiendo el formato harmony de OpenAI.

La conversion introduce cambios tecnicos concretos: cada capa agrupa sus 128 expertos en una unica operacion personalizada de TFLite llamada `moe`, de modo que solo se evaluan los 4 expertos enrutados por token. Los pesos MXFP4 de los expertos se recuantizan a int4 blockwise (bloque 32), y la activacion de los expertos se sustituye por GELU en forma tanh sin el clamp a 7 del original, ya que la operacion `moe` de LiteRT-LM 0.19.1 no dispone de clamp ni de SiLU. Segun las mediciones del autor, con esa activacion y los pesos MXFP4 sin modificar el modelo elige el token siguiente del modelo fuente en 399 de 413 posiciones de respuesta (96,6 %, en modo teacher-forced).

El archivo GPU divide cada entrada de RMSNorm por su valor absoluto maximo, transporta el flujo residual a 1/8, escala q antes de q·k y usa 1/64 como unidad de sesgo de los expertos para evitar desbordamientos en un grafo fp16. Ademas, la suma residual posterior a `moe` se escribe como `(x + moe) + moe * 0` para impedir que un delegado GPU fusione la suma dentro del kernel `moe`. No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo fuente.

## Capacidades

- Generacion de texto y razonamiento: el modelo emite su cadena de razonamiento en el canal `analysis` y la respuesta final en `final`.
- Formato harmony: la respuesta final se obtiene como mensaje `final`; el razonamiento queda en `channels["analysis"]`.
- Tool calling: las llamadas a herramientas se devuelven como texto con metadato de tipo `generic_model`.
- Ejecucion en dos backends: WebGPU para GPU y CPU multihilo, con un fichero especifico para cada uno.
- Contexto configurado a 4096 tokens en los artefactos publicados.
- Muestreo con sampler `TOP_P` (top_k 50, top_p 1.0, temperature 1.0) y tokens de parada 200002, 199999 y 200012.
- Idiomas: solo ingles; no se documentan capacidades multilingues.
- No se documentan capacidades de vision, audio ni modo thinking adicional fuera del canal `analysis`.

## Casos de uso

- Razonamiento local en estaciones de trabajo Apple: ejecutar el archivo GPU con LiteRT-LM en un Mac con 128 GB de memoria permite obtener respuestas de un modelo de 117B parametros totales sin GPU de datacenter, con 1.012,98 tokens/s de prefilling y 66,72 tokens/s de decodificacion en un M4 Max.
- Inferencia sobre CPU sin acelerador grafico: el archivo CPU mapea los 77,3 GB completos en memoria y alcanza 55,00 tokens/s de prefilling y 4,82 tokens/s de decodificacion con 8 hilos, adecuado para lotes offline o entornos donde no hay GPU disponible.
- Generacion de texto y razonamiento en un solo turno: en las 12 preguntas evaluadas con decodificacion greedy, el archivo GPU obtiene el mismo veredicto que el modelo fuente en 12/12 casos y termina con token de parada en 12/12, por lo que sirve para tareas de pregunta-respuesta aisladas con un limite de 4096 tokens.
- Prototipado de pipelines de tool calling: las llamadas a herramientas se devuelven como texto con metadato `generic_model`, lo que permite integrar el modelo en un cliente que parsee esas llamadas antes de ejecutarlas.
- Conversion y validacion de pesos en formato LiteRT: el repositorio incluye el codigo de reproduccion de la conversion en `john-rocky/hf-to-litertlm`, util para quien necesite convertir otros checkpoints al formato `.litertlm`.
- Investigacion sobre cuantizacion int4 en MoE: los artefactos documentan el impacto de recuantizar MXFP4 a int4 blockwise 32 y de sustituir la activacion clampada por GELU tanh, con mediciones comparativas frente al modelo fuente.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Max (128 GB, macOS 27.0), LiteRT-LM 0.19.1 de PyPI, 1.024 tokens de prefilling y 256 de decodificacion, el 2026-11-12:

| Fichero | Backend | Prefill (tok/s) | Decode (tok/s) | Time to first token | Peak footprint | Memoria residente pico |
|---|---|---:|---:|---:|---:|---:|
| `gpt_oss_120b_mixed_int4_gpu_ekv4096.litertlm` | GPU (WebGPU) | 1.012,98 | 66,72 | 1,03 s | 85,83 GB | 55,5 GB |
| `gpt_oss_120b_mixed_int4_ekv4096.litertlm` | CPU, 8 hilos | 55,00 | 4,82 | 18,8 s | 6,98 GB | 82,1 GB |

Precision frente al modelo fuente (greedy, veredicto del canal final juzgado con la misma funcion que en el modelo fuente):

| Fichero | Backend | Mismo veredicto que el modelo fuente | Termina con token de parada | 3 turnos, ninguno peor que el modelo fuente |
|---|---|---:|---:|---:|
| `gpt_oss_120b_mixed_int4_gpu_ekv4096.litertlm` | GPU (WebGPU), CLI C++, `--sampler_handles_input=false` | 12 / 12 | 12 / 12 | 3 / 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: ambos ficheros ocupan 77,26 GB; la model card los vincula a un equipo con 128 GB de memoria. El pico de huella del archivo GPU es de 85,83 GB (55,5 GB residentes) y el del archivo CPU es de 82,1 GB residentes en el benchmark y 80,6 GB en el ejemplo Python.
- GPU: el archivo GPU usa WebGPU y esta medido en Apple M4 Max. Las pruebas de CPU usan 8 hilos y no requieren GPU.
- GPU de consumo: no se dispone de datos para GPU NVIDIA o AMD; la memoria requerida (77,26 GB de fichero) supera la VRAM de las GPU de consumo actuales, por lo que no cabe en tarjetas consumer.
- Despliegue: runtime LiteRT-LM 0.19.1 desde PyPI (API Python y CLI C++ compilado desde la etiqueta v0.19.1). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: en M4 Max, 1,03 s hasta el primer token en GPU (prefill de 1.024 tokens) y 18,8 s en CPU.
- Runtime minimo: LiteRT-LM 0.19.0 como suelo, porque el kernel `moe` de la version 0.18 en GPU solo admite `activation='gelu'`; la version 0.19.1 es la usada en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente al fuente | Licencia | Formato |
|---|---|---:|---|---|---|
| `litert-community/gpt-oss-120b` (esta ficha) | 117B totales, 5,1B activos | 4096 | Mismo veredicto en 12/12 preguntas greedy; 96,6 % de coincidencia de token siguiente (399/413) | Apache-2.0 | `.litertlm` |
| `openai/gpt-oss-120b` | 117B totales, 5,1B activos | no disponible en la informacion | Modelo de referencia | Apache-2.0 | safetensors (inferido del modelo base) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base de OpenAI; no se proporcionan datos de modelos alternativos de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Conversacion multiturno en GPU con la API Python: en una ejecucion de 3 turnos, las respuestas segunda y tercera del archivo GPU fueron solo caracteres "!"; segun la model card, la causa no se determino. Con el CLI C++ compilado desde v0.19.1 y `--sampler_handles_input=false` el comportamiento fue correcto en los 3 turnos.
- Contexto limitado a 4096 tokens en los artefactos publicados, inferior al del modelo fuente si este tiene una ventana mayor; no se dispone de ese dato.
- Solo ingles: no hay soporte multilingue documentado.
- Diferencias numericas respecto al modelo fuente: expertos recuantizados de MXFP4 a int4 blockwise 32 y activacion GELU tanh sin clamp a 7 en lugar de la SwiGLU clampada original; la coincidencia de token siguiente medida es del 96,6 %, no del 100 %.
- La evaluacion de precision se limita a 12 preguntas y una conversacion de 3 turnos con decodificacion greedy; no hay benchmarks publicados y las metricas de velocidad estan en proceso de ajuste segun el autor.
- El ejemplo de ejecucion Python del archivo CPU requiere alrededor de 80,6 GB de memoria residente, por lo que es inviable en equipos con menos de 128 GB.
- Riesgo de alucinacion propio del modelo fuente: no se documenta evaluacion especifica de tasas de alucinacion en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero la cadena de licencias del modelo base de OpenAI debe verificarse en `openai/gpt-oss-120b`; la conversion remite a `LICENSE` del repositorio fuente.
- Las llamadas a herramientas se devuelven como texto con metadato `generic_model`, no como un formato estructurado de tool calling; el cliente debe parsearlas.
- Repositorio con 393 descargas y 0 likes en el momento de la consulta; la conversion procede de una contribucion comunitaria y no de OpenAI.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/litert-community/gpt-oss-120b
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia del modelo fuente: https://huggingface.co/openai/gpt-oss-120b/blob/main/LICENSE
- Artefacto GPU: https://huggingface.co/litert-community/gpt-oss-120b/blob/main/gpt_oss_120b_mixed_int4_gpu_ekv4096.litertlm
- Artefacto CPU: https://huggingface.co/litert-community/gpt-oss-120b/blob/main/gpt_oss_120b_mixed_int4_ekv4096.litertlm
- Mediciones de conversion y rendimiento: https://huggingface.co/litert-community/gpt-oss-120b/blob/main/MEASUREMENTS.md
- Codigo de reproduccion de la conversion: https://github.com/john-rocky/hf-to-litertlm/tree/main/gpt_oss_120b_work
- Runtime LiteRT-LM (PyPI): https://pypi.org/project/litert-lm/
