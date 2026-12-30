# mryesiller/devtools-assistant-360m-v2-q0f16-MLC

## Resumen

DevTools Assistant 360M v2 — MLC for WebLLM es un ajuste fino del modelo base HuggingFaceTB/SmolLM2-360M-Instruct, desarrollado por el usuario mryesiller, cuyo proposito es mapear una descripcion de problema en ingles a una de las 1.178 herramientas disponibles en el catalogo de devtools.tools. El modelo se distribuye en formato MLC-LLM para su ejecucion directa en el navegador mediante WebLLM y WebGPU, sin necesidad de servidor.

Se trata de la segunda iteracion del asistente, que amplia el catalogo cubierto de 210 a 1.178 herramientas y adopta una cuantizacion q0f16 (fp16) para preservar la calidad del checkpoint entrenado. Con 360 millones de parametros y arquitectura Llama heredada del modelo base, esta pensado para tareas de enrutamiento de herramientas (tool routing) con baja latencia y despliegue completamente local en el cliente.

El modelo resulta relevante para desarrolladores que quieran incorporar un asistente de seleccion de herramientas en aplicaciones web sin depender de APIs externas, aunque su ambito esta estrictamente limitado al catalogo de devtools.tools y al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (prefill chunk de 8192 segun la model card) |
| Tipos de cuantizacion | q0f16 (fp16) y q4f16_1 (int4), ambas en formato MLC |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC-LLM (7 shards, 323 tensores), libreria WebGPU .wasm |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, de arquitectura Llama, con hidden size de 960 y vocabulario de 49152 tokens (pad_token_id = 2). El ajuste se realizo mediante LoRA de rango 32 y alpha 64 aplicado a las proyecciones q, k, v, o, gate, up y down. Los datos de entrenamiento son registros de chat en ingles construidos a partir del catalogo actual de herramientas, con listas de candidatos inyectadas del mismo modo en que las construye el sitio web; la perdida se calcula unicamente sobre las respuestas del asistente.

El checkpoint publicado corresponde al paso 1500 de una ejecucion planificada de 1938 pasos (2 epocas) con esquema lineal. El adaptador LoRA se fusiono en el modelo base en bf16. Adicionalmente, se elimino una fila extra de embedding (id 49152, token `<|PAD_TOKEN|>`) anadida por la exportacion de Unsloth, restaurando el pad token a `<|im_end|>` para mantener la compatibilidad de vocabulario con el modelo base.

## Capacidades

- Enrutamiento de consultas en lenguaje natural hacia una de las 1.178 herramientas del catalogo de devtools.tools, devolviendo la herramienta seleccionada en un bloque con etiquetas tool.
- Deteccion de consultas fuera de alcance (out of scope): el modelo puede indicar que ninguna herramienta del catalogo cubre la peticion.
- Generacion de texto conversacional de chat en ingles.
- Ejecucion completamente en el navegador mediante WebLLM y WebGPU, sin backend.
- No soporta tool calling generico ni function calling arbitrario: su salida esta orientada al formato especifico de devtools.tools.
- Modelo solo en ingles, sin capacidades multilingues declaradas.
- No dispone de modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Asistente de seleccion de herramientas en el propio sitio devtools.tools: el modelo recibe la descripcion del problema del usuario y la lista de herramientas candidatas, y devuelve la herramienta mas adecuada en un bloque con etiquetas tool, todo ejecutado en el navegador del visitante.
- Widget de ayuda integrado en documentacion tecnica: un buscador en la pagina de docs puede usar el modelo para sugerir la utilidad concreta que resuelve un caso descrito en lenguaje natural, sin enviar datos a un servidor.
- Prototipado de enrutadores de herramientas (tool routers): sirve como referencia ligera para evaluar tecnicas de tool routing con modelos de 360M antes de escalar a modelos mayores.
- Aplicaciones web con privacidad estricta: al ejecutarse con WebLLM y WebGPU, las consultas no salen del navegador, lo que es adecuado para entornos con requisitos de confidencialidad.
- Demostraciones offline o en redes restringidas: el repositorio publico de Hugging Face y la libreria .wasm permiten cargar el modelo sin backend propio, util en entornos de formacion o demos.
- Investigacion sobre cuantizacion en el navegador: el modelo documenta de forma explicita la perdida de calidad entre q0f16 (122/153 en WebLLM) y q4f16_1 (62/153), lo que lo convierte en un caso de estudio para comparar esquemas de cuantizacion en WebGPU.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto dificil de 153 preguntas con las mismas listas de candidatos para todos los modelos:

| Modelo | Total | Herramienta esperada (133) | Fuera de alcance (20) |
|---|---|---|---|
| Modelo anterior (bf16) | 63 | 48 | 15 |
| Modelo anterior, q4f16_1 en WebLLM | 61 | 44 | 17 |
| v2 checkpoint-1500, adaptador (bf16) | 125 | 107 | 18 |
| v2 checkpoint-1500, fusionado (bf16) | 124 | 105 | 19 |
| v2 q4f16_1 en WebLLM | 62 | 49 | 13 |
| v2 q0f16 (ida y vuelta fp16) | 123 | no disponible | no disponible |
| v2 q0f16 en WebLLM 0.2.84 (Edge headless, RX 9070 XT) | 122 | 104 | 18 |

El checkpoint sin cuantizar en bf16 obtiene 124/153. La version q0f16 conserva practicamente todo el rendimiento (122-123/153), mientras que q4f16_1 pierde la mayor parte de la mejora (62/153), aproximadamente el mismo resultado que el modelo publico anterior.

## Requisitos de hardware

- VRAM estimada: el build q0f16 ocupa aproximadamente 725 MB en disco; el q4f16_1 ocupa 206 MB. La inferencia se ejecuta en WebGPU sobre la GPU del cliente.
- GPU recomendadas: cualquier GPU con soporte WebGPU; el autor verifico el q0f16 en una AMD RX 9070 XT con Edge headless. No se han publicado mediciones en GPU de NVIDIA o Apple.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 360M en fp16 o int4 con soporte WebGPU.
- Opciones de despliegue: WebLLM (libreria mlc-llm para navegador) con la libreria precompilada `SmolLM2-360M-Instruct-q0f16_cs1k-webgpu.wasm` para q0f16, o `web-llm-models/v0_2_84/base/SmolLM2-360M-Instruct-q4f16_1_cs1k-webgpu.wasm` para q4f16_1.
- Latencia y throughput: no disponible. No se han publicado cifras de tokens por segundo.
- Nota de despliegue: el repositorio debe ser publico, porque WebLLM descarga los archivos desde el navegador sin autenticacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el conjunto de 153 preguntas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevTools Assistant 360M v2 q0f16 (este modelo) | 360M | 8192 | 122/153 en WebLLM | Apache-2.0 | Hugging Face, MLC/WebLLM |
| DevTools Assistant 360M (build anterior) | 360M | 8192 | 61/153 en WebLLM (q4f16_1) | Apache-2.0 | Hugging Face, MLC/WebLLM |
| SmolLM2-360M-Instruct (base) | 360M | 8192 | no disponible en este conjunto | Apache-2.0 | Hugging Face |

No hay datos publicados de otros modelos comparables en esta tarea especifica de enrutamiento sobre el catalogo de devtools.tools.

## Limitaciones y advertencias

- Solo entiende y responde en ingles.
- Puede recomendar una herramienta aunque la peticion quede fuera del alcance del sitio; la tasa de acierto en preguntas fuera de alcance es de 18 sobre 20 en el mejor caso.
- La cuantizacion q4f16_1 degrada gravemente el rendimiento (62/153 frente a 122/153 con q0f16) y produce respuestas truncadas dentro del bloque con etiquetas tool; no es adecuada para este checkpoint.
- El modelo esta especializado en un catalogo concreto (1.178 herramientas de devtools.tools); no es un asistente generalista ni un enrutador generico de herramientas.
- El checkpoint publicado corresponde al paso 1500 de una ejecucion planificada de 1938 pasos, por lo que no es el modelo final del entrenamiento.
- Requiere la libreria .wasm especifica para q0f16 y un repositorio publico para funcionar en WebLLM.
- Licencia Apache-2.0, heredada del modelo base; no se han documentado restricciones adicionales para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mryesiller/devtools-assistant-360m-v2-q0f16-MLC
- Build anterior: https://huggingface.co/mryesiller/devtools-assistant-360m-q4f16_1-MLC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Sitio de herramientas: https://www.devtools.tools
- Librerias MLC-LLM para WebGPU: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_84/base/SmolLM2-360M-Instruct-q0f16_cs1k-webgpu.wasm
