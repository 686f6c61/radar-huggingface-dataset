# Foolian/Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2 es un contenedor `.rad` del modelo vision-lenguaje denso Muse-Glimmer-1.5-30B-Unbound, una variante sin censura (abliterated) publicada por nokeep labs a partir de Muse-Glimmer-1.5-30B-assistant de Meta. El contenedor lo ha generado el usuario Foolian con la herramienta Radiance, cuantizando el tronco a IQ4R-V4 (trellis de 4 bits con rotacion FWHT) e incluyendo el drafter DFlash2 de Meta para decodificacion especulativa.

El paquete pesa 21,90 GiB, mantiene la torre de vision en BF16 y anade una plantilla de chat corregida para clientes que no usan modo thinking. Su relevancia practica es que permite ejecutar un modelo de 30B con vision y tool calling en una unica GPU de 32 GB (probado en una Radeon AI PRO R9700) con 262.144 tokens de contexto, algo inviable con los pesos BF16 originales.

La ficha describe el contenedor tal como se publica: no es un GGUF ni un repositorio de safetensors estandar, y solo funciona con el motor Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (tronco de 52 capas, torre de vision BF16) |
| Parametros totales | 30B (nominal, segun el nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuracion de prueba con KV cache i8) |
| Tipos de cuantizacion | IQ4R-V4 (trellis 4 bits, U4 en Q/K/V, gate/up/down MLP; U5 en salida de atencion; rotacion fwht128); drafter DFlash2 en U3/U4; embeddings, head, norms y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE y USAGE_POLICY.md heredados del upstream) |
| Formato de pesos | `.rad` (contenedor Radiance; no es GGUF, no compatible con llama.cpp, vLLM ni transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 30B con torre de vision para entrada image-text-to-text. El contenedor conserva la torre de vision, los embeddings, la cabeza de salida y las normalizaciones en BF16, y cuantiza unicamente las proyecciones lineales del tronco. Las proyecciones gate/up y down del MLP se ajustaron con GPTQ usando Hessians de calibracion (104 ficheros RADGRAM2, 86 GiB, cubriendo las 52 capas); las proyecciones de atencion, sin Hessians publicados, usan el fallback no-Gram de redondeo al vecino mas cercano documentado en la receta. La conversion declara cero fallos `rtn-without-calib`.

Se incluye el drafter DFlash2 de Meta para decodificacion especulativa (7 tokens especulativos en la configuracion de ejemplo, ventana adaptativa). La conversion se hizo con Radiance 2.11.0 sobre una Radeon AI PRO R9700 (gfx1201) con parches locales para Muse Glimmer 1.5, presupuestos de thinking, encadenamiento, qkv/act_mul fusionados y correccion de cabecera de canal de herramientas. El proceso tardo 7.080 s y escribio 1.261 pesos (395 cuantizados, 866 retenidos, un plano compartido entre `output.weight` y `dflash.draft_head.weight`). No hay informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y presupuesto configurable de tokens de razonamiento (`thinking_token_budget`).
- Codigo y matematicas: la prueba de ejemplo resuelve correctamente el conteo de primos menores que 200 (46).
- Vision: descripcion de imagenes y contenido tecnico (la prueba con `matmul.png` describe correctamente los layouts row-major y column-major de matrices).
- Tool calling y function calling por API directa, con salida limpia de argumentos JSON.
- Razonamiento multi-paso y uso en agentes, con encadenamiento y reanudacion de prefijo.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Variante abliterated: sin rechazos de seguridad ni guardarrailes, lo que permite respuestas sin filtros pero elimina cualquier proteccion integrada.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno muy largas y adjuntar historial de tickets o capturas, usando tool calling para consultar sistemas internos.
- Analisis de documentos tecnicos con imagenes: el modelo acepta image-text-to-text, por lo que sirve para extraer informacion de diagramas, tablas y figuras junto con el texto circundante en un mismo prompt.
- Generacion de codigo asistida con herramientas: el soporte de tool calling limpio permite integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas (por ejemplo, ejecutar tests o consultar documentacion).
- Agentes de investigacion multi-paso: el encadenamiento y la reanudacion de prefijo facilitan tareas largas con muchas llamadas a herramientas y contexto acumulado.
- Despliegue en estacion de trabajo con GPU unica: al caber en 32 GB con KV cache i8, es adecuado para prototipos locales de vision-lenguaje sin infraestructura de servidor.
- Evaluacion de modelos sin censura: util para estudiar comportamiento de modelos abliterated en tareas de red teaming o analisis de sesgos, siempre con las advertencias legales correspondientes.
- Procesamiento por lotes de imagenes y texto: con `max-num-seqs: 6` y 188,9 tok/s agregados en 4 flujos concurrentes, sirve para clasificacion o resumen de lotes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si hay metricas de ejecucion local del autor:

| Metrica | Valor (R9700 32 GB, 300 W) |
|---|---|
| Decode medio (xbench, 256 tokens, sin thinking) | 70,2 tok/s (ensayo 75,9 / codigo 70,7 / explicacion 64,1) |
| Prefill a 4K / 16K | 2.749 / 2.772 tok/s |
| Concurrencia (4 flujos) | 188,9 tok/s agregado (54,8 por flujo) |
| Decode a 225 W | 64,1 tok/s (~10% menos que a 300 W) |
| Prefill a 225 W | 2.300 tok/s (~19% menos que a 300 W) |
| Carga en frio | 26,9 s, 25,32 GiB en tarjeta incluyendo KV/arena |
| `qtest` robust / coding / office | 60/68 (2 flags) / 44/44 (1 flag de bucle) / 8/9 |

## Requisitos de hardware

- VRAM estimada: 25,32 GiB en tarjeta incluyendo KV cache y arena, con 256 MiB de margen, para 262.144 tokens de contexto y KV i8.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB, gfx1201) es la unica verificada; por capacidad, cualquier GPU de 32 GB o mas deberia poder alojarlo, pero solo Radiance sobre hardware AMD con soporte gfx1201 esta probado.
- Cabe en GPU de consumo: no hay datos de prueba en RTX 4090 u otras; el requisito de 25,3 GiB deja poco margen en tarjetas de 24 GB.
- Opciones de despliegue: exclusivamente Radiance 2.11.0 con los parches indicados; no es compatible con llama.cpp, vLLM, Ollama ni transformers.
- Latencia y throughput: 70,2 tok/s de decode y 2.749-2.772 tok/s de prefill en la configuracion probada; 4 flujos concurrentes a 188,9 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2 | 30B denso | 262.144 | `.rad` (Radiance) | Apache 2.0 | Cuantizado IQ4R-V4, drafter DFlash2, solo Radiance |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B denso | no disponible | safetensors BF16 | no disponible | Modelo fuente sin cuantizar; requiere mucha mas VRAM |
| meta-models/Muse-Glimmer-1.5-30B-assistant | 30B denso | no disponible | safetensors | no disponible | Version asistente de Meta, con guardarrailes; origen del drafter |

No hay datos de benchmarks comparativos publicados en la informacion disponible para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- El modelo es abliterated y no tiene rechazos de seguridad ni guardarrailes: cumplira instrucciones daninas o ilegales. La model card incluye un aviso explicito al respecto.
- Riesgo de alucinacion y de respuestas descuidadas en modo sin thinking: la evaluacion local registra fallos por bucles y respuestas poco cuidadosas con `think=0`.
- La plantilla de chat original de nokeep ignora `enable_thinking=false`; es necesario usar la plantilla corregida incluida en el repositorio para clientes sin modo thinking.
- Compatibilidad muy restringida: solo funciona con Radiance y con los parches concretos listados; no hay soporte para llama.cpp, vLLM, Ollama ni transformers.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento multilingue.
- La licencia Apache 2.0 se hereda del upstream, pero el repositorio incluye `USAGE_POLICY.md` y `NOTICE` que deben revisarse y conservarse antes de uso comercial.
- La cuantizacion de las proyecciones de atencion usa un fallback sin calibracion (no-Gram), lo que puede degradar ligeramente la calidad frente a una cuantizacion calibrada.
- El contexto maximo de 262.144 tokens se ha probado con KV i8 y `max-num-seqs: 6`; con contextos muy largos y concurrencia alta el margen de VRAM es estrecho.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Foolian/Muse-Glimmer-1.5-30B-Unbound-Radiance-IQ4R-V4-DFlash2
- Modelo base sin cuantizar: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo asistente de Meta (origen del drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/muse-glimmer-30b-iq4r-v4-calibration
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
