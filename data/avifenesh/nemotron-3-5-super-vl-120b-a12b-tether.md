# Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-Tether

## Resumen

Tether es una cabeza de borrador (draft head) de decodificación especulativa de 92.394.496 parámetros diseñada para acelerar la inferencia del modelo objetivo NVIDIA Nemotron-3.5-Super-VL-120B-A12B-BF16, un modelo híbrido de 120.000 millones de parámetros totales y 12.000 millones activos. Lo desarrolla el usuario Avifenesh como participación en la competición White Circle Halo (pista `ft-nemotron`), y su propósito es verificar si la técnica Tether transfiere a un objetivo híbrido de mayor tamaño que el caso original de 30B.

No es un modelo generativo autónomo: el repositorio contiene únicamente los pesos de la cabeza de borrador en `model.safetensors` (0,2 GB), que se acoplan a un objetivo congelado mediante código de servicio específico sobre vLLM con soporte de decodificación especulativa y Zero-KV. La relevancia actual radica en que demuestra que una cabeza de ~92M parámetros puede acelerar la decodificación de un modelo híbrido de 120B en GPUs de gama profesional, con ganancias medidas de hasta 813,18 tok/s frente a 590,17 tok/s del modo sin especulación.

Arquitectura de tipo híbrido heredada del objetivo Nemotron-H, entrenada sobre estados cacheados del objetivo con 17.780 conversaciones. La licencia es OpenMDW 1.1 bajo los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador para decodificación especulativa sobre objetivo híbrido Nemotron-H (transformer híbrido) |
| Parametros totales | 92.394.496 (solo la cabeza de borrador) |
| Parametros activos | No aplica a la cabeza; el objetivo asociado tiene 12B activos de 120B totales |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 según el objetivo base) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (`model.safetensors`) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 |
| Dataset de entrenamiento | Avifenesh/nemotron-tether-onpolicy-multidomain |
| Librería | safetensors |
| Pipeline | text-generation |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La cabeza Tether es un módulo de 92.394.496 parámetros que actúa como draft model dentro de un esquema de decodificación especulativa acoplado al objetivo congelado NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16. El objetivo es un modelo híbrido de la familia Nemotron-H con 120B parámetros totales y 12B activos (configuración MoE), lo que motiva comprobar si la técnica Tether —originalmente validada con una cabeza de 30B sobre un objetivo Lightning-30B-A3B— escala a un objetivo híbrido de mayor tamaño. La cabeza lee los estados del objetivo congelado y propone tokens que el objetivo verifica.

El entrenamiento se realizó sobre estados cacheados del objetivo durante 12 épocas con un trainer DDP específico (`train_dual_state_cached_ddp.py`). El corpus contiene 17.780 conversaciones: 4.000 generadas localmente con paralelismo tensorial en cuatro GPUs, 12.000 generadas mediante API en Nebius Token Factory y 1.780 en Baseten. El dataset exportado omite algunos campos de respuesta. No se reportan datos sobre número total de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para que el objetivo Nemotron-3.5-Super-VL-120B-A12B los verifique, acelerando la generación.
- Integración con vLLM mediante el script `serve_vllm_zero_kv.py` de la rama de submission.
- Soporte de Zero-KV, mecanismo asociado al esquema de servicio empleado en la competición.
- Compatibilidad con planificación dinámica de borrador (dynamic schedule) y con MTP (multi-token prediction) del objetivo.
- No es un modelo de propósito general: no genera texto de forma autónoma ni realiza razonamiento, tool calling, agentes o capacidades multilingües por sí mismo; hereda las del objetivo cuando se sirve junto a él.
- Capacidades multimodales (VL) atribuibles al objetivo base, no a la cabeza de borrador.

## Casos de uso

- Aceleración de inferencia de Nemotron-3.5-Super-VL-120B en producción: desplegar el objetivo junto con la cabeza Tether en vLLM para reducir la latencia de decodificación en cargas de texto de dominio general, aprovechando las ganancias medidas de throughput (hasta 813,18 tok/s geométricos frente a 590,17 tok/s sin especulación en 36 cargas de trabajo).
- Servicio de chat multi-turno de alto volumen: al reducir el coste por token generado en el objetivo de 120B, la cabeza permite atender más peticiones concurrentes en el mismo hardware (cuatro RTX PRO 6000) sin cambiar el modelo de calidad.
- Evaluación comparativa de técnicas de decodificación especulativa: usar la cabeza como referencia reproducible (con notas de reproducción y `vllm_120b_matrix_summary.json`) para medir el impacto de Tether frente a MTP y modo plano en un objetivo híbrido grande.
- Investigación sobre transferencia de draft heads: comprobar si una cabeza entrenada para un objetivo de 30B-A3B escala a un objetivo de 120B-A12B, sirviendo de base para experimentos de destilación de borradores en modelos híbridos.
- Despliegue en entornos con restricciones de memoria: al ocupar solo 0,2 GB en disco y ~92M parámetros, la cabeza añade un coste marginal de VRAM sobre el objetivo, lo que la hace viable en configuraciones donde no cabría un draft model completo.
- Integración en pipelines de generación con Zero-KV: servir el objetivo con el esquema Zero-KV y la cabeza Tether para escenarios donde se requiere gestionar la caché KV de forma eficiente en ventanas largas.

## Benchmarks y rendimiento

Datos de throughput reportados por el autor en 36 cargas de trabajo sobre cuatro RTX PRO 6000 (tok/s geométricos):

| Configuracion | Throughput (tok/s) |
|---|---|
| Dynamic schedule | 813,18 |
| Release MTP | 755,96 |
| Plain (sin especulacion) | 590,17 |
| Tether con K=1 fijo | 739,75 |

El autor advierte explícitamente de que estas cifras miden throughput y no establecen salidas equivalentes ni igual calidad de respuesta. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM de la cabeza: ~92M parámetros en BF16, aproximadamente 0,2 GB de pesos; el coste dominante es el del objetivo Nemotron-3.5-Super-VL-120B-A12B-BF16.
- GPU empleadas en las mediciones: cuatro NVIDIA RTX PRO 6000.
- No cabe en GPU de consumo para el objetivo completo; la cabeza por sí sola sí es trivial en cualquier GPU, pero requiere el objetivo para funcionar.
- Opciones de despliegue: vLLM con decodificación especulativa y Zero-KV mediante `serve_vllm_zero_kv.py`; no se documentan soportes para llama.cpp, Ollama o TGI.
- Latencia y throughput: 813,18 tok/s geométricos con planificación dinámica; 755,96 tok/s con MTP de release; 590,17 tok/s en modo plano; 739,75 tok/s con K=1 fijo (36 cargas de trabajo, cuatro RTX PRO 6000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-Tether | 92.394.496 (cabeza de borrador) | No disponible | 813,18 tok/s (dynamic schedule) | OpenMDW 1.1 | Hugging Face |
| Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether | Cabeza de borrador para objetivo 30B-A3B (entrada Halo) | No disponible | No disponible en la información proporcionada | OpenMDW 1.1 | Hugging Face |
| MTP de release (integrado en el objetivo) | No disponible | No disponible | 755,96 tok/s | OpenMDW 1.1 (objetivo) | Incluido en el objetivo |
| Modo plano (sin especulación) | No aplica | No disponible | 590,17 tok/s | OpenMDW 1.1 (objetivo) | vLLM estándar |

## Limitaciones y advertencias

- No es un modelo autónomo: `model.safetensors` contiene solo la cabeza de borrador; sin el objetivo Nemotron-3.5-Super-VL-120B-A12B-BF16 y el código de servicio no produce texto.
- Las métricas publicadas miden throughput, no calidad: el autor indica que no establecen salidas equivalentes ni igual calidad de respuesta frente a MTP o modo plano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; depende del objetivo.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto de la cabeza.
- Licencia: OpenMDW 1.1 bajo los términos del modelo base; los pesos del objetivo siguen siendo propiedad de NVIDIA, por lo que el uso comercial está sujeto a las condiciones del objetivo.
- Dataset de entrenamiento parcial: el corpus exportado omite algunos campos de respuesta, lo que limita la reproducibilidad exacta del entrenamiento.
- Dependencia de código específico: requiere el script `serve_vllm_zero_kv.py` de la rama de submission y una versión de vLLM compatible con decodificación especulativa y Zero-KV.
- Sin descargas ni likes en el momento de la consulta; es un artefacto de competición, no un modelo con soporte de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-Tether
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16/tree/fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe
- Cabeza de 30B (entrada Halo): https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether
- Writeup: https://huggingface.co/spaces/Avifenesh/nemotron-tether
- Notas de reproducción: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/tether/README.md
- Submission: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/submission.yaml
- Generador de datos (API): https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/scripts/data/harvest_120b_api_parallel.py
- Trainer: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/scripts/training/train_dual_state_cached_ddp.py
- Código de servicio: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/scripts/inference/serve_vllm_zero_kv.py
- Resumen de ejecuciones: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/artifacts/nemotron_120b_v4/vllm_120b_matrix_summary.json
- Dataset: https://huggingface.co/datasets/Avifenesh/nemotron-tether-onpolicy-multidomain
- Licencia: https://openmdw.ai/license/1-1/
