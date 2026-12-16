# asf0/Qwen3.8-27B-opencode-adapted-IQ8R-DFlash2-rad

## Resumen

Qwen3.8-27B-opencode-adapted-IQ8R-DFlash2-rad es un contenedor cuantizado en formato `.rad` del modelo Qwen3.8-27B (27.000 millones de parametros, base de Qwen) con el adaptador LoRA de harness-hub para el agente OpenCode fusionado y el drafter DFlash2 de z-lab incorporado para decodificacion especulativa. Lo publica el usuario asf0 y esta pensado para el motor de inferencia radiance 2.2.0 sobre GPUs AMD RDNA4 con ROCm, no para el ecosistema habitual de safetensors/GGUF.

El modelo resuelve un problema muy concreto: ejecutar tareas de agente (uso de herramientas, edicion de codigo, razonamiento multi-paso) con menos tokens de salida y menos pasos que el modelo base, manteniendo la precision en benchmarks generales. La cuantizacion es IQ8R por redondeo al mas cercano (W8A8, int8 en pesos y activaciones, rotacion Hadamard cada 128 elementos de K), sin datos de calibracion, y el contenedor ocupa 28,76 GiB.

Es relevante ahora porque demuestra un flujo completo de adaptacion + cuantizacion + decodificacion especulativa empaquetado en un unico fichero para hardware AMD, con resultados medidos en Terminal-Bench 2.1 sobre dos Radeon AI PRO R9700 en tensor parallel 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con drafter de difusion por bloques DFlash2 para decodificacion especulativa |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio indicada) |
| Tipos de cuantizacion | IQ8R-RTN: int8 W8A8 en lineales del trunk, escala u8 por fila y escala bf16 cada 256 de K, rotacion Hadamard cada 128 de K; lm_head en int8; drafter DFlash2 con codebook de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance); receta `q38-27b-iq8r-rtn.recipe` incluida en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. Sobre el se fusiona el adaptador LoRA de harness-hub/Qwen3.8-27B-opencode-adapted (256 pesos LoRA, con un cambio relativo maximo de 0,0026 respecto al base en bf16), entrenado para el agente OpenCode con el modo de pensamiento desactivado. Despues se cuantiza a IQ8R por redondeo al mas cercano sin datos de calibracion: cada lineal del trunk pasa a int8 con escala u8 por fila, escala bf16 cada 256 elementos de K y rotacion Hadamard cada 128 de K, con activaciones tambien en int8 (W8A8). El lm_head queda en int8.

La innovacion principal es la integracion del drafter z-lab/Qwen3.8-27B-DFlash2, un modelo de difusion por bloques con codebook de 4 bits, fusionado en el mismo contenedor para decodificacion especulativa. Todo se empaqueta en un unico fichero `.rad` de 28,76 GiB para el motor radiance 2.2.0 sobre AMD RDNA4 con ROCm. No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" activable o desactivable (reasoning effort `none` o `xhigh`).
- Ejecucion de tareas de agente: el adaptador esta entrenado para el harness OpenCode, con uso de herramientas y razonamiento multi-paso.
- Generacion y edicion de codigo en entornos de agente (Terminal-Bench 2.1 con OpenCode 2.2.7).
- Matematicas y resolucion de problemas (GSM8K 97,7% en la evaluacion rapida).
- Seguimiento de instrucciones (IFEval 85,5-90,9% segun configuracion).
- Function calling / tool calling (BFCL 85,0-90,0%).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.
- Decodificacion especulativa integrada mediante DFlash2, que acelera la generacion en el motor radiance.

## Casos de uso

- Agentes de programacion autonomos en terminal: el adaptador esta entrenado especificamente para OpenCode y obtiene 53/89 en Terminal-Bench 2.1 con thinking off y 60/89 con `xhigh`, frente a 44 y 57 del modelo base, con una mediana de 55% menos tokens de salida. Es adecuado para pipelines de CI/CD que resuelven tareas de codigo en repositorios.
- Edicion de codigo asistida con contexto largo: con 131.072 tokens de ventana puede cargar ficheros completos, diffs y trazas de error en una sola peticion, util en revisiones de PR y refactorizaciones.
- Atencion al cliente automatizada: el soporte de tool calling (BFCL 85-90%) y el modo thinking desactivable permiten respuestas rapidas y economicas para conversaciones multi-turno con contexto largo.
- Automatizacion de tareas de sistema y administracion: el modelo puede invocar comandos, interpretar salidas y encadenar pasos, como demuestra su rendimiento en Terminal-Bench con tareas de tipo QEMU y Debian.
- Evaluacion comparativa de cuantizaciones: el contenedor incluye la receta IQ8R-RTN y resultados frente a GPTQ y RTN, por lo que sirve como referencia para medir el impacto de la cuantizacion en modelos de 27B.
- Despliegue en hardware AMD: es un caso de uso de infraestructura, ya que el contenedor esta optimizado para RDNA4 y ROCm, lo que permite servir modelos grandes en GPUs Radeon AI PRO R9700 sin depender de CUDA.
- Generacion de codigo en produccion con function calling: integrable en pipelines que necesitan llamar a APIs externas y validar resultados, con el modo thinking off para latencia baja.

## Benchmarks y rendimiento

Terminal-Bench 2.1 (agente OpenCode, 89 tareas, 1 hora por tarea, contexto 131.072, temperatura 0,8, top-p 1,0, dos Radeon AI PRO R9700 en tensor parallel 2):

| Configuracion | Resueltas (de 89) | Easy (4) | Medium (55) | Hard (30) | Tokens de salida | Tokens procesados |
|---|---|---|---|---|---|---|
| Qwen3.8-27B stock, thinking off | 44 (49%) | 3 | 33 | 8 | 2,98M | 413M |
| OpenCode adapter, thinking off | 53 (60%) | 3 | 43 | 7 | 1,78M | 182M |
| ThinkingCap + OpenCode adapter, thinking off | 48 (54%) | 3 | 35 | 10 | 1,94M | 220M |
| Qwen3.8-27B stock, xhigh | 57 (64%) | 2 | 41 | 14 | 4,80M | 183M |
| ThinkingCap, xhigh | 58 (65%) | 2 | 42 | 14 | 4,39M | 175M |
| OpenCode adapter, xhigh | 60 (67%) | 3 | 41 | 16 | 4,02M | 182M |
| ThinkingCap + OpenCode adapter, xhigh | 60 (67%) | 4 | 43 | 13 | 3,56M | 152M |

QualityBench quick (una decima parte de cada tarea, thinking off salvo indicacion):

| Tarea | Stock (GPTQ), off | Stock (RTN), off | OpenCode adapter, off |
|---|---|---|---|
| GSM8K (132) | 97,7 | 97,7 | 97,7 |
| IFEval (55) | 87,3 | 90,9 | 85,5 |
| MMLU-Pro (100) | 82,0 | 77,0 | 82,0 |
| HumanEval (17) | 94,1 | 94,1 | 94,1 |
| MBPP (38) | 81,6 | 81,6 | 81,6 |
| BFCL (40) | 90,0 | 90,0 | 85,0 |
| LiveCodeBench v6 (18) | 50,0 | 61,1 | 55,6 |

Los resultados de QualityBench no difieren del stock mas alla de lo permitido por sus intervalos de confianza del 95% (la comprobacion T5 de QualityBench pasa 7/7). En Terminal-Bench, las pruebas pareadas de McNemar indican que el efecto grande es el modo thinking (stock pasa de 44 a 57, p = 0,04); la ganancia del adaptador con thinking off (53 frente a 44, p = 0,15) no es significativa, pero reduce los pasos de agente a la mitad y los tokens de salida en una mediana del 55% en tareas resueltas por ambos. Con thinking on, las cuatro configuraciones empatan (57-60, todos los pares p >= 0,55).

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 28,76 GiB en disco; en inferencia con W8A8 se necesita aproximadamente esa cifra mas la cache KV (en i8 segun la configuracion de servicio), por lo que se recomienda un minimo de 32-40 GB para contexto corto y bastante mas para 131.072 tokens.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 en tensor parallel 2 (configuracion usada en las pruebas), con ROCm y arquitectura RDNA4.
- Cabe en GPU consumer: no disponible; el motor radiance 2.2.0 esta orientado a RDNA4 y el tamano del contenedor excede la VRAM de las consumer actuales de 16-24 GB salvo con tensor parallel o cuantizacion adicional no documentada.
- Opciones de despliegue: motor radiance 2.2.0 (`radiance --config radiance.yaml`), con parametros `tp: 2`, `max-model-len: 131072`, `max-num-seqs: 8`, `kv-cache-dtype: i8` y `reasoning-effort: xhigh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato `.rad` propietario.
- Latencia y throughput: no se publican cifras directas; los datos de la comparativa muestran 2,98M de tokens de salida en 89 tareas para stock con thinking off y 1,78M para el adaptador, lo que indica una reduccion sustancial de la carga de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B stock (IQ8R-RTN) | 27B | 131.072 | 44/89 (off), 57/89 (xhigh) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B stock (GPTQ) | 27B | 131.072 | no evaluado en Terminal-Bench; QualityBench: MMLU-Pro 82,0 | Apache 2.0 | Hugging Face |
| OpenCode adapter + ThinkingCap | 27B | 131.072 | 48/89 (off), 60/89 (xhigh) | Apache 2.0 | Hugging Face |
| Este modelo (OpenCode adapter + DFlash2) | 27B | 131.072 | 53/89 (off), 60/89 (xhigh) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el adaptador esta entrenado para el agente OpenCode y puede degradar el comportamiento fuera de ese harness.
- Riesgo de alucinacion: el modelo base Qwen3.8-27B puede alucinar en tareas abiertas; la cuantizacion W8A8 sin calibracion (RTN) introduce un error adicional, aunque los benchmarks rapidos no muestran diferencias significativas frente al stock.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados en la informacion disponible; el contexto maximo practico depende de la cache KV en i8 y de la VRAM disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenedor depende del motor radiance 2.2.0 y del formato `.rad`, cuya licencia y soporte deben verificarse por separado.
- Caveats para produccion: el formato `.rad` solo es compatible con radiance sobre ROCm/RDNA4, lo que limita el despliegue a hardware AMD; no hay soporte documentado para CUDA ni para motores estandar. Las pruebas en Terminal-Bench usan una sola ejecucion por configuracion (salvo stock y adaptador con thinking off, ejecutados dos veces), y el propio autor advierte que diferencias de unos pocos casos pueden ser azar. El stock RTN con thinking on no completo la evaluacion de QualityBench. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Qwen3.8-27B-opencode-adapted-IQ8R-DFlash2-rad
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
