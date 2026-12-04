# EliovpAI/Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4

## Resumen

Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4 es un conjunto de pesos cuantizados a 3 bits (INT3) para las proyecciones del decodificador de Qwen/Qwen3.8-27B, calibrados mediante un proceso GPTQ propio del autor y con escalas de grupo rotadas (Hadamard) para reducir el error de cuantización. No es un checkpoint autónomo: funciona como complemento sobre el checkpoint objetivo `unsloth/Qwen3.8-27B-NVFP4` y el drafter especulativo `tcclaviger/Qwen3.8-27B-DFlash2-FP8`, servido con el plugin Paiton sobre vLLM en una GPU AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB).

El objetivo es doble: reducir la huella de memoria del modelo servido y acelerar la decodificación en hardware AMD consumer/prosumer. Según la model card, frente a la imagen MXFP4 previa la decodificación ponderada mejora un 19,9 %, el prefill entre un 5 y un 13 %, y la memoria del modelo baja de 19,18 a 15,89 GiB, a costa de unos 3 puntos de recall de conocimiento en MMLU-Pro (parcialmente recuperados en la actualización del 12 de octubre).

El modelo hereda la arquitectura, el contexto y las capacidades del Qwen3.8-27B base (contexto por defecto de 65.536 tokens, ampliable a 262.144 y 524.288 de forma opcional), pero su uso está fuertemente condicionado al stack de inferencia: imagen Docker concreta, launcher específico y revisiones exactas de cada checkpoint. Es relevante para quienes despliegan modelos de 27B en una única GPU AMD de 32 GB y necesitan maximizar throughput con decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8), con capas Gated DeltaNet segun la model card; pesos de decodificador cuantizados a INT3 |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 por defecto; hasta 262.144; 524.288 opcional |
| Tipos de cuantizacion | INT3 (3 bits) W3A4 con escalas de grupo rotadas (Hadamard), GPTQ; complementado con checkpoint NVFP4 y drafter FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios del runtime Paiton (repo de 33,4 GB); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros. La model card menciona capas Gated DeltaNet cuyas filas b/a rotadas se derivaron de los bytes de la revisión objetivo, lo que sugiere una arquitectura híbrida con componentes de atención lineal/estado recurrente junto a atención estándar. Los pesos de este repositorio sustituyen únicamente las proyecciones del decodificador por versiones INT3 de 3 bits, manteniendo el resto de tensores del checkpoint NVFP4.

La cuantización se realizó con un run GPTQ propio sobre datos con licencias permisivas, aplicando rotaciones Hadamard a las escalas de grupo para reducir el error. Sobre esa base se han aplicado tres actualizaciones sucesivas: el 12 de octubre de 2026 se destilaron las escalas BF16 hacia el modelo bf16 (KL divergencia −20,9 % en decode y −23,8 % en prefill); el 24 de octubre se repitió la destilación sobre 4,2 millones de tokens nuevos (KL −3,0 %, gap de log-likelihood −17 a −22 %); y el 7 de noviembre se destilaron las escalas de gate y up del MLP de las capas 32 a 63 sobre trayectorias de agentes de código (SWE-bench Verified en bf16), cambiando el 1,3 % de los valores de escala. La decodificación especulativa se apoya en el drafter DFlash2 con kernels nativos en la imagen r2.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen3.8-27B base.
- Conocimiento factual y recall medido en MMLU-Pro (con una pérdida de ~3 puntos frente a MXFP4, parcialmente recuperada).
- Generación de código: evaluado en HumanEval y en tareas de SWE-bench Verified.
- Razonamiento matemático: evaluado en GSM8K.
- Comportamiento agéntico multi-paso: bucles de agente sobre repositorios de código, con mejora medible en tareas resueltas y reducción de bucles fallidos.
- Decodificación especulativa integrada mediante drafter DFlash2, lo que acelera la generación sin cambiar la semántica del modelo.
- Capacidades multimodales: la model card menciona caché de 555.128 tokens "with images", lo que apunta a soporte de entrada de imágenes en el stack, aunque no se detalla la naturaleza del encoder visual.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de código autónomos sobre repositorios: el ajuste del 7 de noviembre se destiló específicamente sobre trayectorias SWE-bench Verified, y en las 500 tareas completas resolvió 323 frente a 284 de los pesos anteriores, lo que lo hace adecuado para pipelines de resolución automática de issues.
- Asistencia de programación en producción: con tool calling heredado del base y decodificación especulativa, encaja en entornos de autocompletado y revisión de código donde el throughput por GPU es crítico.
- Despliegue en una única GPU AMD de 32 GB: la reducción a 15,89 GiB de memoria del modelo deja margen para caché KV de hasta 628.877 tokens, permitiendo servir sesiones concurrentes en una R9700.
- Procesamiento de documentos largos: el contexto de hasta 262.144 tokens (524.288 opcional) y la mejora del 1–2 % en documentos de 8K a 131K tokens respecto a bf16 lo hacen viable para análisis de contratos, informes o bases de código extensas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de INT3 con rotaciones Hadamard frente a MXFP4 y bf16 en tareas de conocimiento y agénticas.
- Investigación en decodificación especulativa: el stack DFlash2 con drafter FP8 permite estudiar el equilibrio entre tasa de aceptación, latencia y calidad en hardware RDNA4.
- Atención al cliente con contexto largo: conversaciones multi-turno mantenidas dentro de la ventana de 65K–262K tokens, con la advertencia de la pérdida de recall de conocimiento.

## Benchmarks y rendimiento

| Benchmark | Estos pesos (7 nov) | Pesos previos | bf16 | Notas |
|---|---|---|---|---|
| SWE-bench Verified (500 tareas) | 323 resueltas | 284 | 390 | p 0,0006 frente a previos |
| SWE-bench Verified (250 held-out) | 165 resueltas | 134 | no disponible | p 0,0002 |
| SWE-bench Verified (80 tareas) | 49 resueltas; 7 bucles | 41 resueltas; 16 bucles | no disponible | p 0,12, no significativo |
| MMLU-Pro | ~3 puntos por debajo de MXFP4, +0,5–1 recuperado | no disponible | no disponible | Recall de conocimiento |
| GSM8K | Sin cambio significativo | no disponible | no disponible | — |
| HumanEval | Sin cambio significativo | no disponible | no disponible | — |
| KL divergencia a bf16 (decode) | −20,9 % (12 oct) y −3,0 % adicional (24 oct) | — | referencia | Servido en R9700 |
| KL divergencia a bf16 (prefill) | −23,8 % (12 oct) | — | referencia | — |
| Decode ponderado | +19,9 % vs MXFP4 | — | — | Throughput |
| Prefill | +5–13 % vs MXFP4 | — | — | Throughput |
| Memoria del modelo | 15,89 GiB | 19,18 GiB (MXFP4) | mayor | R9700 32 GB |

## Requisitos de hardware

- GPU: una AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB). No hay soporte indicado para NVIDIA ni para otras GPU AMD.
- Memoria: 15,89 GiB para los pesos del modelo; la caché KV puede llegar a 628.877 tokens (555.128 con imágenes) dentro de los 32 GB.
- Host: Linux x86-64, Python 3, Docker y acceso a `/dev/kfd` y `/dev/dri`.
- Runtime: imagen `ghcr.io/eliovp/paiton-vllm-plugin:qwen38-rocm10-vllm029-20261107-r2` (ROCm 10, vLLM 0.29) y launcher `models/Qwen3.8-MXFP4-DFlash2/run-3bit.sh`.
- Dependencias: checkpoint objetivo `unsloth/Qwen3.8-27B-NVFP4` en la revisión `f0b7c9e7…` y drafter `tcclaviger/Qwen3.8-27B-DFlash2-FP8` en `ee0cb26a…`; los pesos de este repo en `cbf5b2a0…`.
- Cabe en GPU consumer de gama alta con 32 GB (R9700); no se documenta funcionamiento en GPU con menos VRAM.
- Opciones de despliegue: exclusivamente el stack Paiton sobre vLLM con ROCm; no hay soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo, solo mejoras relativas (+19,9 % decode, +5–13 % prefill frente a MXFP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| Este modelo (W3Rot INT3) | 27B | 65K–524K | INT3 W3A4 + NVFP4 + drafter FP8 | Apache 2.0 | R9700 32 GB | 323/500 SWE-bench; 15,89 GiB |
| EliovpAI/Qwen3.8-27B-W3Rot-SB-Paiton-RDNA4 | 27B | 65K–524K | W3SB 3 bits | Apache 2.0 | R9700, imagen r8 | Más cercano a 16 bits según el autor |
| Qwen3.8-27B en MXFP4 (release Paiton previo) | 27B | 65K–524K | MXFP4 | Apache 2.0 | R9700 32 GB | 19,18 GiB; base de la comparación de velocidad |
| Qwen3.8-27B bf16 | 27B | 65K–524K | bf16 | Apache 2.0 | No cabe en 32 GB | 390/500 SWE-bench; referencia de calidad |

## Limitaciones y advertencias

- No es un checkpoint autónomo: requiere el checkpoint objetivo NVFP4, el drafter DFlash2 y revisiones exactas; usar otras revisiones puede romper la derivación de las filas rotadas de Gated DeltaNet.
- Pérdida de calidad medible: unos 3 puntos de MMLU-Pro frente a MXFP4, con solo 0,5–1 recuperado; en texto general la concordancia top-1 en decode cae 0,32 puntos frente a bf16.
- Las mejoras agénticas en 80 tareas no son estadísticamente significativas (p 0,12); solo son sólidas en el conjunto completo de 500 tareas.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización a 3 bits en conocimiento factual.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equivalente al base.
- Dependencia de un runtime propietario (Paiton + imagen Docker concreta) y de hardware AMD RDNA4; sin soporte para ecosistemas estándar como GGUF o llama.cpp.
- Los datos de calibración incluyen código de repositorios SWE-bench con licencias propias, una de ellas GPL-2.0 (pylint), lo que conviene revisar en CALIBRATION.md antes de un uso comercial.
- Licencia Apache 2.0 en los pesos, pero las restricciones de las dependencias (checkpoint objetivo, drafter, imagen) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4
- Pesos W3SB más recientes: https://huggingface.co/EliovpAI/Qwen3.8-27B-W3Rot-SB-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint objetivo NVFP4: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4/tree/f0b7c9e722f5565102fff8481c99e4d86ae099c7
- Drafter DFlash2: https://huggingface.co/tcclaviger/Qwen3.8-27B-DFlash2-FP8/tree/ee0cb26a8279b7910cc28d82a8a3e15e4728d56f
- Repositorio del plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- README del release Paiton Qwen3.8: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Qwen3.8-MXFP4-DFlash2/README.md
- Detalles de calibración: CALIBRATION.md en el repositorio del modelo
