# AegonInfer/Qwen4-35B-A3B-M-aegon

## Resumen

Qwen4-35B-A3B-M-aegon es un empaquetado cuantizado del modelo base Qwen/Qwen4-35B-A3B, publicado por AegonInfer (Aegon, https://aegoninfer.dev) en formato propietario `.aegon` v1 de tipo zero-copy. El modelo subyacente es un decoder MoE disperso de 40 capas con arquitectura 256×Top-8, 35 000 millones de parametros totales y 3 000 millones de parametros activos por token. Esta variante corresponde al nivel "Tier M" con cuantizacion FITQ 2.0, orientada a inferencia en dispositivos Android.

La relevancia del paquete es que redistribuye un MoE de 35B para ejecutarse en un telefono movil (probado en Galaxy S24 Ultra) aprovechando el NPU Qualcomm Hexagon, la GPU Adreno via Vulkan y la CPU, sin SDK intermedio. El autor declara una memoria activa de 5,72 GB y una velocidad de decodificacion de entre 17,1 y 18,0 tokens por segundo en NPU. El archivo `Qwen4-35B-A3B-M.aegon` pesa 17 260 485 888 bytes (17,26 GB / 16,07 GiB).

No se proporciona informacion sobre longitud de contexto, idiomas soportados ni resultados de benchmarks mas alla de las cifras de velocidad y memoria activa declaradas por el autor. Existe un empaquetado hermano de mayor precision, `AegonInfer/Qwen4-35B-A3B-L-aegon` (Tier L, 18,5 GB, retencion BF16 del 98,7 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer con MoE disperso de 40 capas, 256 expertos, Top-8 activacion |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (Tier M); tier alternativo Tier L disponible en repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo unico zero-copy, 17 260 485 888 bytes, SHA-256 `3cb57fc6b7b341d3d6db7a353dd4403298157a0727479fadcfbaed9b199a6421`) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria / runtime | aegon (motor de inferencia on-device para Android) |
| Hardware objetivo | NPU Qualcomm Hexagon, GPU Adreno via Vulkan, CPU |
| Memoria activa declarada | 5,72 GB |
| Velocidad declarada | 17,1-18,0 tok/s en NPU (Galaxy S24 Ultra) |

## Arquitectura y entrenamiento

El modelo es un decoder MoE disperso de 40 capas con 266 (segun la model card, "256×Top-8", es decir 256 expertos y Top-8 activos por token) y 35B parametros totales frente a 3B activos por token. Esta relacion de activacion de aproximadamente 1:12 reduce la memoria activa necesaria en cada paso de decodificacion, lo que hace viable el despliegue en un dispositivo movil con 5,72 GB de memoria activa declarada.

Los pesos incluidos en este paquete provienen de los safetensors BF16 oficiales de Qwen/Qwen4-35B-A3B, empaquetados por AegonInfer en formato `.aegon` v1 zero-copy y cuantizados con FITQ 2.0 (Tier M). No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO. Tampoco se documentan tecnicas de decodificacion especulativa ni esquemas de atencion concreta en el material proporcionado.

## Capacidades

- Generacion de texto: tarea declarada (`pipeline: text-generation`).
- Arquitectura MoE con 3B parametros activos por token, pensada para reducir consumo de memoria y latencia en dispositivos con recursos limitados.
- Ejecucion on-device en Android sobre NPU Hexagon, GPU Adreno (Vulkan) y CPU.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool/function calling, agentes, modo think ni multilingues en la informacion disponible.

## Casos de uso

- Asistente conversacional en movil: el modelo se ejecuta de forma local en el NPU Hexagon con 5,72 GB de memoria activa y 17,1-18,0 tok/s de decodificacion en Galaxy S24 Ultra, lo que permite mantener la inferencia en el dispositivo sin enviar datos a la nube.
- Redaccion y resumen en aplicaciones Android: integrable desde un motor compatible con `.aegon` v1, con generacion de texto de velocidad cercana a la lectura humana en el dispositivo.
- Uso en entornos sin conectividad: al no requerir servidor, sirve para aplicaciones de campo, distribucion sanitaria o escenarios operativos donde no hay red.
- Prototipado de agentes locales: el MoE de 35B/3B activos ofrece razonamiento de mayor escala que modelos densos de 3B en un marco de memoria equivalente, aunque el autor no detalla capacidades de tool calling.
- Investigacion sobre cuantizacion FITQ 2.0: el archivo sirve como referencia reproducible (hash SHA-256 publicado) para medir retencion de calidad y rendimiento frente a BF16 oficial.
- Comparacion Tier M vs Tier L: el repo hermano `Qwen4-35B-A3B-L-aegon` (18,5 GB, 98,7 % BF16 retention) permite intercambiar precision por tamano dentro de la misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las unicas cifras de rendimiento declaradas son operativas: 5,72 GB de memoria activa y 17,1-18,0 tok/s en NPU para el Galaxy S24 Ultra, y retencion BF16 del 98,7 % para el tier L hermano (no para el tier M de esta ficha).

## Requisitos de hardware

- Tamano del archivo: 17,26 GB (16,07 GiB) en disco; se recomienda espacio de almacenamiento libre en consecuencia.
- Memoria activa declarada: 5,72 GB en ejecucion.
- Hardware objetivo: NPU Qualcomm Hexagon, GPU Adreno con Vulkan, CPU.
- Dispositivo de referencia: Galaxy S24 Ultra.
- Cabe en movil Android de gama alta con NPU Hexagon; no se confirma compatibilidad con GPUs de escritorio, ni con tarjetas A100, H100 o RTX 4090.
- Despliegue: motor Aegon (https://aegoninfer.dev, repositorio https://github.com/azaeldrm/aegon). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,1-18,0 tok/s en NPU sobre Galaxy S24 Ultra segun el autor; sin datos para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Memoria activa | Velocidad declarada | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-M-aegon (esta ficha, Tier M) | 35B | 3B | 5,72 GB | 17,1-18,0 tok/s (NPU, S24 Ultra) | Apache 2.0 | `.aegon` v1 (17,26 GB) |
| AegonInfer/Qwen4-35B-A3B-L-aegon (Tier L) | 35B | 3B | no disponible | no disponible | Apache 2.0 | `.aegon` v1 (18,5 GB, 98,7 % retencion BF16) |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B | 3B | no disponible | no disponible | Apache 2.0 | safetensors BF16 |

No se dispone de datos de contexto ni de benchmarks para comparar con alternativas de la misma categoria fuera del ecosistema Aegon.

## Limitaciones y advertencias

- El paquete esta atado al motor `aegon` y al formato propietario `.aegon` v1; no es utilizable directamente en vLLM, llama.cpp, Ollama, TGI ni otras herramientas habituales.
- La licencia Apache 2.0 del modelo base se mantiene, pero el formato y runtime son especificos del proyecto Aegon; la redistribucion debe respetar la atribucion a Qwen precisada en la model card.
- El tier M es una cuantizacion FITQ 2.0 mas agresiva que el tier L; la model card no publica la retencion BF16 de esta variante concreta (solo la del tier L, 98,7 %).
- No hay datos publicados de benchmarks, longitud de contexto, idiomas soportados ni comportamiento en tool calling, agentes o razonamiento multi-paso.
- La velocidad declarada se refiere exclusivamente a un Galaxy S24 Ultra con NPU Hexagon; no se documenta comportamiento en otros chips o telefonos.
- Riesgo de alucinacion y sesgos propios del modelo base: no se documentan evaluaciones de seguridad ni mitigaciones en la informacion disponible.
- Despliegue orientado a produccion: al ser una version cuantizada para movil, el rendimiento puede degradarse frente al BF16 oficial en tareas sensibles a precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-M-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier L hermano: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-L-aegon
- Motor Aegon: https://aegoninfer.dev
- Repositorio GitHub: https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
