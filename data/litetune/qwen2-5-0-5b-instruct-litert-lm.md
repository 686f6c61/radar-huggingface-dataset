# litetune/qwen2.5-0.5b-instruct-litert-lm

## Resumen

`litetune/qwen2.5-0.5b-instruct-litert-lm` es una conversion cuantizada de `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae55760`) preparada por litetune para ejecutarse con LiteRT-LM 0.21.0 en CPU, GPU y NPUs de Qualcomm Snapdragon. El modelo base es un transformer denso de 0,5 mil millones de parametros de la familia Qwen2.5, ajustado con instrucciones y con una ventana de contexto de 32.768 tokens.

El repositorio distribuye cuatro bundles `.litertlm` para CPU y GPU (fp32 de 2,53 GB, fp16 de 1,27 GB, int8 de 647 MB e int4 de 359 MB) y cuatro builds compilados especificamente para las NPU de los SoC SM8550, SM8650, SM8750 y SM8850, destinados a dispositivos como Galaxy S23 Ultra, S24, S25 Ultra y S26+. La relevancia de esta ficha esta en que ofrece un pipeline listo para inferencia en dispositivo (on-device) sobre moviles de gama alta, con metricas de calidad y velocidad medidas en telefono real.

La licencia Apache-2.0 del modelo base y los pesos ya empaquetados hacen de este repositorio un punto de partida practico para prototipos offline, clasificacion de texto corta y asistentes embebidos en aplicaciones Android o iOS, sin depender de un servidor externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajustado con instrucciones |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana del modelo base); los bundles NPU compilados usan KV cache de 1.024 posiciones y prefill de 128 tokens |
| Tipos de cuantizacion | fp32, fp16, int8, int4 (bundles CPU/GPU); builds NPU compilados por SoC con QAIRT 2.53.0 |
| Idiomas soportados | no disponible (la model card cita "over 29 languages" para la serie Qwen2.5, sin listado para esta conversion) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (formato propietario de LiteRT-LM, libreria `litert-lm`) |

Detalles de los bundles disponibles (tamano de `model.litertlm`):

| Variante | Ejecuta en | Tamano |
|---|---|---|
| `fp32/` | CPU, GPU | 2,53 GB |
| `fp16/` | CPU, GPU | 1,27 GB |
| `int8/` | CPU, GPU | 647 MB |
| `int4/` | CPU, GPU | 359 MB |
| `npu-SM8550/` | NPU Qualcomm SM8550 | 654.741.203 bytes |
| `npu-SM8650/` | NPU Qualcomm SM8650 | 654.708.435 bytes |
| `npu-SM8750/` | NPU Qualcomm SM8750 | 654.315.219 bytes |
| `npu-SM8850/` | NPU Qualcomm SM8850 | 655.183.571 bytes |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica los pesos: convierte y cuantiza el modelo oficial `Qwen/Qwen2.5-0.5B-Instruct` con litetune 0.13.2 mediante el comando `litetune convert litertlm`, y verifica el resultado con `litetune verify` sobre LiteRT-LM 0.21.0. La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer denso con atencion por rotacion de posiciones (RoPE) y 32.768 tokens de contexto; no se proporcionan datos sobre el corpus de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos detalles quedan referidos a la model card del modelo base y no estan disponibles en esta ficha.

La innovacion relevante de esta conversion es el empaquetado de los pesos en el formato `.litertlm`, que LiteRT-LM carga directamente en el runtime y aplica la plantilla de chat incluida en el propio bundle. Los builds para NPU se compilan con `litert-lm-builder` 0.22.0.dev20261221 y `ai-edge-litert` 2.6.0.dev20261221 (nightly), con calibracion sobre prompts de hasta 896 tokens renderizados y con limites estrictos de prefill (128 tokens) y KV cache (1.024 posiciones). Cada carpeta incluye un `convert.json` con versiones de toolchain, longitud de calibracion y sha256.

## Capacidades

- Generacion de texto y respuesta a instrucciones conversacionales en formato de chat, con plantilla incluida en el bundle.
- Clasificacion y etiquetado de texto corto, validado sobre el dataset `dair-ai/emotion` con seis categorias (sadness, joy, love, anger, fear, surprise).
- Razonamiento basico y generacion de codigo, heredados del modelo base Qwen2.5-0.5B-Instruct (no se detallan capacidades adicionales en la model card de esta conversion).
- Ejecucion en dispositivo (on-device) en CPU y GPU mediante LiteRT-LM, y en NPU en SoC Snapdragon seleccionados.
- Backends disponibles en LiteRT-LM: `Backend.CPU()`, `Backend.GPU()` y backend NPU.
- Idiomas: no disponible en la informacion proporcionada para esta conversion; la serie Qwen2.5 declara mas de 29 idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido en esta model card.

## Casos de uso

- Clasificacion de emociones en texto corto: la model card demuestra el uso con `dair-ai/emotion` y seis etiquetas; el bundle int4 obtiene 51,2% en CPU y 52,2% en GPU frente al 41,7% del modelo original float32. Es util en apps de analisis de comentarios o feedback con inferencia local.
- Asistente conversacional offline en movil: el bundle int4 (359 MB) corre en CPU/GPU y los builds NPU corren en SoC Snapdragon con 92-109 tokens/s de decodificacion, suficiente para un chat de baja latencia sin conexion.
- Clasificacion y moderacion en la propia app: con prompts de hasta 128 tokens de prefill y KV cache de 1.024 posiciones en los builds NPU, encaja en tareas de una o dos frases por peticion.
- Prototipado de IA en dispositivo para Android, iOS, web o Flutter: los bundles incluyen la plantilla de chat y LiteRT-LM la aplica en tiempo de ejecucion; el flujo de integracion en apps esta documentado por litetune.
- Procesamiento de formularios o notas de voz transcritas en un dispositivo con NPU: el prefill es de 128 tokens por prompt en las compilaciones NPU, asi que se puede procesar por fragmentos cortos con varias llamadas encadenadas.
- Pruebas de cuantizacion para desarrolladores: el repositorio expone las cuatro precisiones (fp32, fp16, int8, int4) con metricas de exactitud comparadas frente a float32, utiles como referencia al elegir un compromiso tamano/calidad.
- Inferencia privada en entornos sin red: al ejecutarse en CPU/GPU con LiteRT-LM, el modelo no requiere enviar datos a un servidor externo, lo que encaja en aplicaciones con requisitos de privacidad.

## Benchmarks y rendimiento

Benchmark de calidad de la conversion: `dair-ai/emotion`, 1.000 frases, respuesta exacta con una de seis palabras de emocion. La comparativa es siempre contra `Qwen/Qwen2.5-0.5B-Instruct` float32 en Transformers (41,7%).

| Variante | Accuracy CPU | Cambio vs. original (CPU) | Accuracy GPU | Cambio vs. original (GPU) |
|---|---|---|---|---|
| Original float32 | 41,7% | — | 41,7% | — |
| `fp32/` | 41,7% | sin diferencia clara | 41,7% | sin diferencia clara |
| `fp16/` | 41,7% | sin diferencia clara | 41,7% | sin diferencia clara |
| `int8/` | 40,0% | sin diferencia clara (-1,7 puntos) | 41,3% | sin diferencia clara (-0,4 puntos) |
| `int4/` | 51,2% | +9,5 puntos, claramente superior | 52,2% | +10,5 puntos, claramente superior |

Rendimiento de los builds NPU en telefono (mediana sobre las mismas 1.000 filas):

| Build | Telefono | Accuracy | ms por prompt | tokens/s prefill | tokens/s decode |
|---|---|---|---|---|---|
| `npu-SM8850/` | Galaxy S26+ | 44,4% | 43 | 3.888 | 109 |
| `npu-SM8750/` | Galaxy S25 Ultra | 44,4% | 48 | 3.409 | 102 |
| `npu-SM8650/` | Galaxy S24 | 44,0% | 72 | 2.172 | 92 |
| `npu-SM8550/` | Galaxy S23 Ultra | 44,0% | 97 | 1.563 | 63 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La prueba de emociones mide si la conversion altera las respuestas del modelo, no su calidad general.

## Requisitos de hardware

- VRAM/RAM: los bundles CPU/GPU ocupan 359 MB (int4), 647 MB (int8), 1,27 GB (fp16) y 2,53 GB (fp32); los bundles NPU ocupan aproximadamente 655 MB cada uno, y ademas hay que prever la memoria del entorno de ejecucion.
- GPU probadas: Apple M5 Pro, en CPU y GPU, con LiteRT-LM 0.21.0. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, el int4 (359 MB) y el int8 (647 MB) caben en practicamente cualquier GPU consumer; el fp16 (1,27 GB) y el fp32 (2,53 GB) tambien caben en GPU de 4 GB o mas.
- Dispositivos NPU soportados: Qualcomm SM8550 (Galaxy S23 Ultra), SM8650 (Galaxy S24), SM8750 (Galaxy S25 Ultra) y SM8850 (Galaxy S26+), con QAIRT 2.53.0.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`litert_lm.Engine` con `Backend.CPU()` o `Backend.GPU()`), CLI `litert-lm run`, y la ruta de descarga desde Hugging Face con `hf download`; en aplicaciones Android, iOS, web y Flutter mediante la guia de litetune. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.litertlm` es especifico de LiteRT-LM.
- Latencia y throughput: en NPU, de 43 a 97 ms por prompt, 1.563 a 3.888 tokens/s de prefill y 63 a 109 tokens/s de decode segun el SoC. No se informan cifras de latencia para CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/qwen2.5-0.5b-instruct-litert-lm` | 0,5 B denso | 32.768 tokens (bundles NPU: KV cache 1.024, prefill 128) | `.litertlm` sobre LiteRT-LM (CPU, GPU, NPU Snapdragon) | Apache-2.0 | Hugging Face, 137 descargas, 0 likes |
| `Qwen/Qwen2.5-0.5B-Instruct` (modelo base) | 0,5 B denso | 32.768 tokens | safetensors en Transformers; sin paquete `litertlm` | Apache-2.0 | Hugging Face, catalogo general de Qwen |
| Alternativas de 0,5 B para on-device (p. ej. variantes GGUF/LiteRT de Llama o Gemma) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas solida es frente al modelo base: la conversion conserva la precision en fp32 y fp16, pierde sin diferencia estadisticamente clara en int8 y mejora la metrica de emociones en int4; a cambio, gana en portabilidad a LiteRT-LM y en soporte de NPU Snapdragon. No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos para esta conversion; se heredan los del modelo base Qwen2.5-0.5B-Instruct.
- Alucinacion: al ser un modelo de 0,5 B, la tasa de errores factuales es alta; se recomienda usarlo en tareas acotadas (clasificacion, respuestas cortas) y con verificacion externa en cualquier caso sensible.
- Contexto: aunque el modelo base admite 32.768 tokens, los builds NPU estan compilados con KV cache de 1.024 posiciones y prefill de 128 tokens, por lo que el uso en NPU queda limitado a conversaciones cortas y prompts de una o dos frases.
- Idiomas: no hay listado especifico de idiomas para esta conversion; la serie Qwen2.5 declara mas de 29 idiomas, pero no se verifican aqui ni la cobertura ni la calidad por idioma.
- Licencia: Apache-2.0 permite uso comercial con obligaciones de atribucion y redistribucion; las compilaciones NPU usan QAIRT 2.53.0 y nightly builds de `litert-lm-builder` y `ai-edge-litert`, cuyas condiciones concretas no se detallan en la model card.
- Compatibilidad frágil: los bundles NPU estan compilados para un SoC exacto; un `npu-<SoC>/model.litertlm` no es portable a otro Snapdragon. Los cuatro bundles CPU/GPU comparten `model.litertlm` y dependen de LiteRT-LM 0.21.0.
- Herramientas en nightly: los builds NPU se generaron con versiones dev de la toolchain (`0.22.0.dev20261221`, `2.6.0.dev20261221`), lo que implica riesgo de cambios de API o de formato.
- La prueba de calidad es un test de fidelidad de la conversion (si la cuantizacion cambia las respuestas), no una evaluacion exhaustiva del modelo; el resultado elevado de int4 en emociones no debe extrapolarse a otras tareas.
- No consta soporte documentado de tool calling, agentes ni modo de razonamiento extendido en esta conversion.
- El repositorio ocupa 10 GB e incluye todas las variantes; conviene descargar solo la carpeta necesaria (`--include "int4/*"`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/qwen2.5-0.5b-instruct-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ficha en litetune.dev: https://litetune.dev/models/qwen2-5-0-5b-instruct
- Proyecto litetune en GitHub: https://github.com/DenisovAV/litetune
- Guia de uso de los archivos en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Web de litetune: https://litetune.dev
- Dataset de evaluacion `dair-ai/emotion`: https://huggingface.co/datasets/dair-ai/emotion
