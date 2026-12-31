# AegonInfer/Qwen4-35B-A3B-aegon

## Resumen
Qwen4-35B-A3B-aegon es un archivo empaquetado de formato `.aegon` v1 publicado por AegonInfer, derivado por cuantizacion del modelo base Qwen/Qwen4-35B-A3B. Su proposito es servir de archivo listo para usar ("pre-packed") en Aegon, un motor de inferencia on-device sin SDK para Android que aprovecha la NPU Hexagon de Qualcomm, la GPU Adreno mediante Vulkan y la CPU. Se trata de la variante "Tier L", con cuantizacion FITQ 2.0, orientada a un mayor equilibrio entre huella de memoria y rendimiento frente a su hermana "Tier M".

El modelo subyacente es un decodificador MoE disperso de 40 capas con top-8 sobre 256 expertos, 35.000 millones de parametros totales y 3.000 millones activos por token. Este patron de activacion reducida es lo que hace viable ejecutar un modelo de ese tamano en moviles de gama alta mediante streaming desde almacenamiento flash.

Es relevante ahora porque representa un caso poco comun de distribucion de modelos grandes especificamente empaquetada para aceleradores moviles: incluye benchmarks medidos en un Samsung Galaxy S24 Ultra con 12 GB de RAM y un contexto de 4096 tokens, mostrando 12,8 tok/s de prefill y 15,0 tok/s de decodificacion en NPU Hexagon v75 con un pico de 5,51 GiB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador MoE disperso, 40 capas, 256 expertos, top-8 (herencia del base Qwen4-35B-A3B) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B por token |
| Longitud de contexto | 4096 tokens (segun benchmarks publicados en la model card); no disponible el contexto maximo nativo del base |
| Tipos de cuantizacion | FITQ 2.0, tier "L" (archivo `.aegon` v1); existe variante tier "M" de 17,3 GB en otro repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo unico de 18.473.394.560 bytes, aproximadamente 18,47 GB / 17,20 GiB); tags indican `safetensors` como formato de origen |
| Libreria | aegon |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 42,4 GB |
| SHA-256 del archivo | 6a24b197734d3be68410d99db9236b7323c64d89342bdf2d83a40be6211c1d91 |

## Arquitectura y entrenamiento
La arquitectura es la heredada del modelo base Qwen/Qwen4-35B-A3B: un transformer decodificador de tipo Mixture of Experts con 40 capas, 256 expertos y seleccion top-8, lo que da 35B de parametros totales y 3B activos por token. AegonInfer no ha reentrenado el modelo; el archivo se construye empaquetando los safetensors BF16 oficiales del repositorio upstream Qwen/Qwen4-35B-A3B y aplicandoles la cuantizacion FITQ 2.0 en el tier "L".

No se proporcionan detalles sobre el corpus de entrenamiento (numero de tokens, composicion, datos multilingues), sobre fases de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se indica la politica de cuantizacion por capa ni el esquema exacto de bits de FITQ 2.0. Los tags del repositorio apuntan a un enfoque de ejecucion on-device con streaming de pesos desde almacenamiento flash y aceleracion mediada por Hexagon NPU y vulkan.

## Capacidades
- Generacion de texto autoregresiva con un modelo de 35B parametros totales y 3B activos por token.
- Ejecucion on-device en Android mediante Aegon (NPU Hexagon, GPU Adreno con Vulkan y CPU).
- Streaming de pesos desde flash storage, lo que permite operar con menos memoria RAM que el tamano total del archivo.
- Soporte de contexto de 4096 tokens segun los benchmarks publicados (funcionalidad completa del base, como tool calling o modo de razonamiento, no confirmada en la informacion disponible).
- Capacidad multilingue: no disponible.
- Capacidades de vision, audio, agentes, tool calling o function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento o etiquetas think: no se menciona en la model card.

## Casos de uso
- Asistentes de texto offline en Android: el modelo se ejecuta integramente en el dispositivo mediante Aegon, sin depender de servidores externos, gracias al motor on-device y a los 15,0 tok/s de decodificacion medidos en NPU Hexagon sobre un Galaxy S24 Ultra.
- Aplicaciones de privacidad elevada: al enviar los pesos en un archivo `.aegon` y ejecutar en NPU/GPU local, los prompts no salen del terminal; los 5,51 GiB de pico de RAM dejan margen en telefonos de 12 GB para otras tareas.
- Generacion de codigo asistida en el propio terminal: los 3B activos por token permiten un decodificado aceptable para autocompletado de fragmentos cortos (contexto de 4096 tokens) integrado en un IDE movil o en una herramienta de linea de comandos.
- Procesamiento por lotes en movilidad sin conexion: transcripciones, resumenes o extraccion de informacion en escenarios sin cobertura de red, ejecutando el modelo en la NPU mientras el terminal esta conectado a alimentacion.
- Prototipado de aplicaciones Android con LLM: el repositorio incluye el archivo empaquetado y remite a la documentacion del SDK de Aegon, lo que permite integrar el modelo sin necesidad de compilar la libreria de inferencia.
- Evaluacion comparativa de aceleradores moviles: las mediciones publicadas (NPU 12,8 tok/s prefill / 15,0 tok/s decode frente a Adreno Vulkan 6,4 / 5,8 tok/s) sirven como referencia para decidir la ruta de ejecucion en dispositivos con Hexagon y Adreno.
- Investigacion sobre cuantizacion FITQ 2.0: el archivo permite reproducir los resultados de memoria y latencia del tier L frente al tier M (17,3 GB) en el mismo dispositivo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Samsung Galaxy S24 Ultra, 12 GB de RAM, contexto de 4096 tokens:

| Motor | Prefill (tok/s) | Decode (tok/s) | Pico de RAM (GiB) |
|---|---:|---:|---:|
| Aegon NPU (Hexagon v75) | 12,8 | 15,0 | 5,51 |
| Aegon GPU (Adreno 750 Vulkan) | 6,4 | 5,8 | 6,79 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Tamano del archivo: 18,47 GB (17,20 GiB), leido por streaming desde almacenamiento flash, por lo que conviene reservar al menos ese espacio libre.
- RAM pico medida: 5,51 GiB en NPU Hexagon v75 y 6,79 GiB en GPU Adreno 750 con Vulkan, en un dispositivo con 12 GB de RAM.
- Hardware objetivo: SoC Android con NPU Qualcomm Hexagon (la medicion se realizo en Hexagon v75) o GPU Adreno compatible con Vulkan (Adreno 750 en la medicion).
- Cabe en moviles de gama alta con 12 GB de RAM; no hay datos sobre GPUs de escritorio ni sobre consumer GPU como RTX 4090, A100 o H100, dado que el formato `.aegon` no esta pensado para esos entornos.
- Opciones de despliegue: motor Aegon para Android; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 12,8 tok/s de prefill y 15,0 tok/s de decodificacion en NPU Hexagon v75; 6,4 y 5,8 tok/s respectivamente en Adreno 750 con Vulkan. No hay datos de latencia por token en carga concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| AegonInfer/Qwen4-35B-A3B-aegon (Tier L, este) | 35B totales / 3B activos | 4096 tokens (en benchmarks) | Apache 2.0 | Repo HF, 18,47 GB, empaquetado `.aegon` | Cuantizacion FITQ 2.0; pico de 5,51 GiB en NPU Hexagon |
| AegonInfer/Qwen4-35B-A3B-M-aegon (Tier M) | 35B / 3B activos (mismo base) | no disponible | Apache 2.0 | Repo HF, 17,3 GB | Variante mas ligera, orientada a menor huella y decodificacion mas rapida |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Sustituido por safetensors BF16 oficiales | Estado sin cuantizar; no optimizado para on-device |

No se dispone de comparativas frente a otros modelos de la misma categoria en movilidad (por ejemplo, otras variantes on-device de modelos MoE) en la informacion proporcionada: no disponible.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un empaquetado nuevo (creado el 2026-12-22, actualizado el 2026-12-30), sin validacion publica de la comunidad.
- Solo existe una variante tier L documentada; para dispositivos con menos RAM conviene revisar el tier M (17,3 GB), cuya documentacion no detalla todos los datos.
- El contexto medido en los benchmarks es de 4096 tokens; no se documenta el contexto maximo nativo del modelo base.
- No hay datos sobre idiomas soportados ni sobre calidad de las salidas en espanol.
- No hay informacion sobre sesgos, alucinacion, filtros de seguridad o politicas de rechazo del modelo base.
- La licencia Apache 2.0 permite uso comercial y modificacion; sin embargo, la ejecucion depende del motor Aegon y de su soporte para el formato `.aegon` v1, no de herramientas estandar del ecosistema.
- Los rendimientos medidos corresponden a un dispositivo concreto (Galaxy S24 Ultra, 12 GB de RAM); otros SoC pueden tener cifras sensiblemente distintas.
- La cuantizacion FITQ 2.0 puede introducir degradacion de calidad frente al modelo base en BF16; no se han publicado evaluaciones comparativas de calidad para cuantificarla.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante tier M: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-M-aegon
- Motor Aegon (web): https://aegoninfer.dev
- Motor Aegon (GitHub): https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
