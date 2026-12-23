# loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-GGUF`, concretamente el fichero `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf`. El modelo subyacente es una variante "abliterated" (eliminación de rechazos) de Qwen3-30B-A3B-Instruct-2507, un transformer MoE de Qwen con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicado originalmente por el usuario `huihui-ai` y reempaquetado en GGUF por `mradermacher`.

La relevancia de este paquete es de infraestructura: permite ejecutar ese GGUF cuantizado en Q4_K_M sobre aceleradores AMD (en concreto GPUs Strix Halo) mediante el runtime `hrx-loom` y el servidor `loom-serve`, con una API compatible con OpenAI. La model card publica mediciones de rendimiento frente a `llama.cpp` ROCm en el mismo hardware, lo que lo convierte en una referencia útil para evaluar el estado del stack Loom en GPUs AMD.

El repositorio tiene 44 descargas, 0 likes, tamaño de 0,0 GB (los pesos no se alojan aquí, solo los artefactos de despliegue) y licencia MIT. El paquete se marca explícitamente como "draft runtime": requiere `loom-serve` compilado desde un commit concreto de `loom-port`, y ni `hrx-loom 0.3.0` publicado ni Lemonade pueden servirlo todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-30B-A3B-Instruct-2507, variante abliterated); el paquete Loom no aporta arquitectura propia, solo programas de ejecución |
| Parametros totales | 30B (según la denominación del modelo base Qwen3-30B-A3B) |
| Parametros activos | Aproximadamente 3B por token (MoE, según la denominación A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el modelo base Qwen3-30B-A3B-Instruct-2507 declara contexto nativo mayor, no confirmado en esta ficha |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras cuantizaciones en este repositorio |
| Idiomas soportados | No disponible (la model card no los declara; el modelo base Qwen3 es multilingüe, pero no se detalla aquí) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` para el runtime Loom |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-GGUF` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B-Instruct-2507 en su versión "abliterated" de `huihui-ai`: una modificación de los pesos orientada a suprimir el comportamiento de rechazo, sin datos públicos en esta ficha sobre el procedimiento exacto, el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicional. La arquitectura es un transformer con mezcla de expertos (MoE) de 30B parámetros totales y unos 3B activos por token, lo que permite un coste de inferencia por token comparable a un modelo denso de ~3B manteniendo la capacidad de uno de 30B.

La innovación técnica de este repositorio no está en el modelo, sino en el empaquetado: `loom-port` (commit `85a695125d`) traduce el GGUF a programas `.loom` y una tarjeta `model.json` para el runtime `hrx-loom` sobre ROCm (commit `cffb8e5e85`), con backports de runtime. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificación especulativa no está disponible. El servidor expone opciones relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición en el preset publicado.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: no determinado en la model card.
- Modo razonamiento / thinking: no determinado en la model card (el modelo base Qwen3 admite etiquetas think, pero el paquete no confirma su disponibilidad).
- Razonamiento multi-paso y uso como agente: no verificado en esta ficha.
- Capacidades multilingües: no declaradas en el repositorio; dependen del modelo base.
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación del stack Loom en GPUs AMD: el paquete sirve como banco de pruebas reproducible para medir `loom-serve` frente a `llama.cpp` ROCm en Strix Halo, con prompts y configuraciones idénticas, tal como documenta la propia model card.
- Desarrollo de aplicaciones de chat locales sobre ROCm: el endpoint `/v1/chat/completions` permite integrar el modelo en clientes que ya hablan la API de OpenAI sin cambiar el código de cliente, con 40.960 tokens de contexto por petición.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.036 tok/s a 16k y 660 tok/s a 32k en Strix Halo, es viable resumir o extraer información de documentos de decenas de miles de tokens en una máquina de escritorio con GPU AMD.
- Prototipado de asistentes sin filtros de rechazo: la variante abliterated está pensada para casos donde se necesita que el modelo no decline peticiones legítimas (por ejemplo, análisis de seguridad ofensiva o redacción de contenido sensible en entornos controlados), aunque requiere revisión humana.
- Inferencia de un solo flujo en hardware de consumo: con 86,8 tok/s de decodificación en prompt corto y 75,9 tok/s a 2k de contexto en Strix Halo a 85 W, es adecuado para asistentes interactivos de un usuario.
- Benchmarking y validación de kernels: el repositorio incluye puertas de corrección (`kernel_tests`, `golden`, `compare`) pensadas para verificar que los kernels generados reproducen la salida de referencia de `llama.cpp` sobre el mismo GGUF.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con `llama.cpp` ROCm `llamacpp-rocm/b1412` usando el mismo GGUF, los mismos prompts y el mismo runner. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 86,8 | +13 % |
| Decode tok/s, contexto 2k | 75,9 | +5 % |
| Decode tok/s, contexto 32k | 26,4 | -28 % |
| Prefill tok/s, documento 1k | 1.711,4 | -2 % |
| Prefill tok/s, documento 2k | 1.728,0 | +3 % |
| Prefill tok/s, documento 8k | 1.490,6 | +2 % |
| Prefill tok/s, documento 16k | 1.036,0 | -9 % |
| Prefill tok/s, documento 32k | 660,0 | -19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no publicada de forma explícita. Con 30B parámetros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso ronda los 17-18 GB, más overhead de contexto y pool de memoria; el preset Loom usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo del paquete: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- GPU recomendadas: no se documentan otras; el runtime es ROCm/`hrx-loom`, orientado a AMD. No hay datos para NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí en el sentido de que Strix Halo es hardware de consumo con memoria unificada; no hay datos de VRAM dedicada para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom`). `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlo todavía.
- Latencia y throughput: ver tabla de benchmarks (86,8 tok/s de decode en prompt corto, 26,4 tok/s a 32k; prefill entre 660 y 1.728 tok/s según longitud del documento).
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated Q4_K_M, Loom) | 30B totales / ~3B activos | 40.960 tokens (preset Loom) | 86,8 tok/s decode corto, 26,4 tok/s a 32k en Strix Halo | MIT | Repositorio Loom; requiere `loom-serve` de un commit concreto |
| `mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-GGUF` | 30B totales / ~3B activos | Según runtime (llama.cpp) | Base de la comparación; mismo GGUF Q4_K_M | MIT (según este repo) | GGUF estándar, ejecutable con llama.cpp, Ollama y otros |
| `huihui-ai/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated` | 30B totales / ~3B activos | Según runtime | No medido en esta información | No disponible en esta información | Pesos originales en safetensors, presumiblemente |
| Qwen3-30B-A3B-Instruct-2507 (original, no abliterated) | 30B totales / ~3B activos | Según runtime | No medido en esta información | No disponible en esta información | Publicado por Qwen |

No hay datos de benchmarks de calidad para ninguno de los comparadores en la información disponible, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Paquete en estado "draft runtime": requiere `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; las versiones publicadas de `hrx-loom` (0.3.0) y Lemonade no pueden servirlo.
- La variante "abliterated" suprime los rechazos del modelo; esto aumenta el riesgo de generar contenido dañino o inapropiado y exige filtros y supervisión en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo de lenguaje de 30B con 3B activos, sujeto a los sesgos y errores del modelo base Qwen3.
- Concurrencia limitada a 1 petición simultánea en el preset publicado, lo que restringe su uso en servicios multiusuario.
- Salida máxima de 4.096 tokens por respuesta, insuficiente para tareas de generación muy larga.
- Contexto efectivo limitado a 40.960 tokens por petición en este preset, por debajo de lo que puede soportar el modelo base.
- Tool calling, modo razonamiento y parámetros de muestreo figuran como "no determinado": no se debe asumir su funcionamiento sin verificación.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`) no tienen evidencia publicada, por lo que la fidelidad numérica de los kernels generados frente a `llama.cpp` no está verificada.
- Rendimiento inferior a `llama.cpp` en contextos largos: -28 % en decode a 32k y -19 % en prefill a 32k.
- Idiomas soportados no declarados en el repositorio; el comportamiento multilingüe depende del modelo base y no está verificado aquí.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base Qwen3 no se detalla en esta información; conviene verificar la licencia original antes de uso comercial.
- El repositorio no aloja los pesos (tamaño 0,0 GB): la descarga de los mismos depende del paquete GGUF referenciado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50597436225
