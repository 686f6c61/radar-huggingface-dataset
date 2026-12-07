# Natebots/qwen4-35b-a3b-hermes-rl-112e-mlx

## Resumen

Qwen4-35B-A3B Hermes-RL 112E (MLX, oQ4e) es un artefacto derivado publicado por Natebots que combina dos linajes: los pesos afinados con RL para uso agéntico tipo Hermes de `rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx` y la máscara de poda REAP-112 del modelo `baytizzel/Qwen4-35B-A3B-Coder-112E-MLX`. No se trata de un fine-tune nuevo ni de un reentrenamiento: es un transplante de máscara de expertos aplicado sobre las 40 capas MoE del backbone, reduciendo el número de expertos de 256 a 112 en el modelo de texto y manteniendo intactos el torre de visión, la tabla PLE de n-gramas, la cabeza MTP (256 expertos) y los expertos compartidos.

El objetivo declarado es práctico: el tune Hermes original ocupa unos 20 GB residentes a ancho completo, lo que ahoga una máquina de 32 GB bajo contexto agéntico. La poda a 112 expertos reduce aproximadamente a la mitad la memoria residente, permitiendo ejecutar el modelo con contexto de 64K en un Mac de 32 GB (medido en un Apple M5 con oMLX 0.8.5 y PLE offloaded a SSD). El checkpoint proyecta unos 13 GB de footprint físico en esa configuración.

La relevancia es doble: por un lado, demuestra una técnica de cirugía de pesos (slicing de 400 tensores en el eje de expertos) para adaptar modelos MoE a hardware de consumo; por otro, advierte explícitamente de que el resultado es un artefacto derivado sin validación por parte del autor del tune original. El modelo es MLX-only, en cuantización 4-bit, y no está pensado para vLLM ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión, tabla PLE de n-gramas y cabeza MTP |
| Parametros totales | 38.692.072.083 (dato real de safetensors) |
| Parametros activos | no disponible (config declara num_experts 112 en texto; activos no publicados) |
| Longitud de contexto | 65.536 tokens (max_context_window configurado en oMLX) |
| Tipos de cuantizacion | 4-bit (oQ4e, cuantización MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según model card, siguiendo a ambos padres) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 40 capas de backbone MoE. La intervención consiste en aplicar la máscara de poda REAP-112 sobre el eje de expertos: se recortan 400 tensores (router más tres proyecciones switch_mlp, cada una con pesos, escalas y sesgos) en las 40 capas, pasando de 256 a 112 expertos en `text_config.num_experts`. La cabeza MTP conserva sus 256 expertos, y los expertos compartidos, la torre de visión y la tabla PLE no se tocan. No hubo reentrenamiento: los pesos RL de origen se transplantan tal cual y se podan después.

El linaje de entrenamiento es el tune Hermes con RL de rdsm sobre Qwen4-35B-A3B, orientado a comportamiento agéntico (disciplina de parada, esquemas de herramientas, edición multi-hunk). La calibración de la máscara de poda proviene de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`. La innovación técnica destacable es la propia cirugía de pesos y el uso de offload de la tabla PLE a SSD (`qwen4_ple_ssd_offload`), imprescindible en 32 GB: sin él, el checkpoint proyecta unos 26 GB residentes.

## Capacidades

- Generación de texto y razonamiento en modo agéntico, heredado del tune Hermes-RL.
- Generación de código: validado en HumanEval con 29/32 pass@1 en modo instruct.
- Soporte de tool calling y function calling (parte de la suite agéntica de cinco tareas: esquema de herramientas, disciplina de parada, edición multi-hunk, recuperación a 30K, implementación de LRU).
- Razonamiento multi-paso y uso como agente en harness tipo Hermes.
- Capacidad de visión: la torre se conserva, pero no se ha probado tras la poda.
- Decodificación especulativa vía cabeza MTP (256 expertos, intacta).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo cabe en 32 GB con contexto de 64K y ofrece 90,6% pass@1 en HumanEval, adecuado para autocompletado y generación de funciones en un IDE sin depender de la nube.
- Agentes autónomos de edición de código: la disciplina de parada y la edición multi-hunk validadas permiten integrarlo en harness que aplican parches sobre repositorios, con la ventaja de ejecutarse en hardware de consumo.
- Recuperación aumentada con contexto largo: los 64K tokens y la prueba de recuperación a 30K lo hacen apto para consultar documentación extensa o bases de código medianas en una sola pasada.
- Prototipado de pipelines agénticos: útil para desarrolladores que quieren iterar sobre tool calling y esquemas de herramientas sin coste de API, aceptando las limitaciones de validación del artefacto.
- Evaluación de técnicas de poda MoE: sirve como caso de estudio reproducible de transplante de máscara REAP sobre un tune RL, con métricas comparativas frente al modelo podado sin RL.
- Inferencia privada en estación de trabajo Apple: al ser MLX-only y ejecutarse en local, encaja en escenarios con requisitos de confidencialidad donde no se puede enviar código a servicios externos.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5, 32 GB, oMLX 0.8.5, PLE en SSD, contexto 64K, temperatura 0, n=32:

| Metrica | Este build | coder-112e (misma maquina) |
|---|---|---|
| HumanEval pass@1, instruct | 29/32 (90,6%) | 26/32 (81,3%) |
| Tokens de salida medios | 537 | 688 |
| Tiempo de pared medio | 11,5 s | 14,8 s |
| phys_footprint | 13 GB | 12 GB |

Los fallos en HumanEval de este build fueron los problemas 139, 163 y 71; el modelo incumbent también falló 39, 40 y 59. El resultado completo sobre 164 problemas se publicará en `EVAL.md` cuando termine la ejecución. Estas cifras son de una sola máquina, con n=32 en la comparación directa, y el autor advierte que no sustituyen a una evaluación propia. No hay datos de MMLU, GSM8K ni SWE-bench.

## Requisitos de hardware

- VRAM/RAM estimada: unos 13 GB de footprint físico en Apple M5 de 32 GB con PLE offloaded a SSD; sin offload de PLE el checkpoint proyecta unos 26 GB.
- GPU recomendadas: Apple Silicon (M5 de 32 GB validado); el formato es MLX, por lo que no aplica a CUDA de forma nativa.
- Cabe en consumer GPU: sí en Mac de 32 GB; en GPUs NVIDIA no es desplegable directamente por ser MLX-only.
- Opciones de despliegue: oMLX 0.8.5 (`omlx serve --model-dir ... --port 8000`); no es GGUF ni vLLM.
- Configuración requerida: `trust_remote_code: true`, `mtp_enabled: true`, `qwen4_ple_ssd_offload: true`, `max_context_window: 65536`, temperature 1.0, top_p 0.95, top_k 20, min_p 0.05.
- Latencia y throughput: 11,5 s de media por problema en HumanEval con 537 tokens de salida en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | HumanEval pass@1 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este build (Hermes-RL 112E) | 38,69 B | 112 (texto) | 64K | 90,6% (n=32) | Apache-2.0 | MLX safetensors 4-bit |
| baytizzel/Qwen4-35B-A3B-Coder-112E-MLX | no disponible | 112 | no disponible | 81,3% (n=32) | no disponible | MLX |
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx | no disponible | 256 | no disponible | no disponible | Apache-2.0 | MLX |

La comparación directa disponible es únicamente frente al modelo podado sin RL (coder-112e), sobre el mismo equipo y protocolo. No hay datos públicos del tune original a ancho completo en la información proporcionada.

## Limitaciones y advertencias

- Artefacto derivado: los pesos se podaron después del RL y el autor del tune original no validó el resultado; las afirmaciones de benchmark del tune (`frontier_20`, `sec_audit_12`, `blind_30`) no se transfieren y no se reclaman aquí.
- Validación limitada: solo HumanEval y una suite agéntica de cinco tareas; sin SWE-bench ni trayectorias agénticas largas.
- Solo MLX: no es GGUF ni vLLM, lo que restringe el despliegue a Apple Silicon.
- Visión sin probar tras la poda: la torre se conserva pero no hay evaluación.
- La poda puede degradar capacidades no cubiertas por las pruebas realizadas; el propio autor lo enmarca como artefacto derivado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 según la model card, pero conviene verificar `LICENSE` y `build_meta.json` antes de uso comercial, dado que la licencia de los padres no se detalla por completo.
- En 32 GB el offload de PLE a SSD no es opcional; sin él el modelo no cabe.

## Enlaces

- Hugging Face: https://huggingface.co/Natebots/qwen4-35b-a3b-hermes-rl-112e-mlx
- Pesos de origen (tune RL): https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Máscara de poda REAP-112: https://huggingface.co/baytizzel/Qwen4-35B-A3B-Coder-112E-MLX
- Base de calibración de la máscara: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
