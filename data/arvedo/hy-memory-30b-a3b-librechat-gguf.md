# arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF

## Resumen

Hy-Memory-30B-A3B-LibreChat-GGUF es la exportación en formato GGUF (Q4_K_M con imatrix CUDA) de un modelo especialista en operaciones de memoria y generación de títulos de conversación para LibreChat. Lo desarrolla arvedo como parte del proyecto LibreMemo V2, un experimento de código abierto orientado a construir un modelo compacto y especializado desde cero. El modelo resuelve un problema concreto: la mayoría de autoalojadores de LibreChat no quieren dedicar 18 GB o más de memoria solo para comprobar si una conversación menciona algo que merezca guardarse.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 30.064.725.888 parámetros totales y aproximadamente 3B parámetros activos, con un contexto nativo de 262.144 tokens. La versión GGUF está pensada para que colaboradores con GPUs de 16 GB, entornos Colab T4/L4 o Macs puedan generar trazas sintéticas para el proyecto. No es un modelo de chat de propósito general: su función se limita a actualizaciones de memoria (`set_memory` y `delete_memory`) y títulos de conversación en 28 idiomas.

La relevancia actual radica en su papel dentro de un pipeline de destilación: este profesor de 30B MoE se destila en un estudiante de 1.8B (LibreMemo_1.8B_E312.7M-642.0M / DDPLQwen4ExpForCausalLM) con tokenizer propio, lo que permite reducir drásticamente los requisitos de memoria en despliegues de LibreChat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tag `hy_v3` |
| Parámetros totales | 30.064.725.888 |
| Parámetros activos | ~3B |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | Q4_K_M con imatrix CUDA (único archivo publicado) |
| Idiomas soportados | 28 idiomas: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo padre NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE, identificado con el tag `hy_v3`, con 30B parámetros totales y aproximadamente 3B activos por token. El checkpoint publicado corresponde a la versión `v2-clean-b4` / `b4-dpo`, lo que indica un ajuste posterior mediante DPO (Direct Preference Optimization) sobre la versión limpia b4. El modelo padre es `arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4`, cuantizado en NVFP4, y esta versión GGUF se genera a partir de él.

La cuantización Q4_K_M se realizó con una matriz de importancia (`imatrix_v2_b4.dat`) construida con CUDA a partir del texto de calibración del dataset `arvedo/librememo-v2-teacher-training-data`. El entrenamiento se orienta a tareas de memoria (operaciones `set_memory` y `delete_memory`) y generación de títulos multilingües, con un dataset de profesor auditado. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Operaciones de memoria: actualización (`set_memory`) y borrado (`delete_memory`) de entradas de memoria a partir de conversaciones.
- Generación de títulos de conversación en 28 idiomas.
- Razonamiento con esfuerzo configurable (tag `reasoning-effort`).
- Soporte multilingüe amplio (28 idiomas listados en la model card).
- Generación de texto conversacional y trazas sintéticas para destilación.
- Compatible con endpoints (tag `endpoints_compatible`) y con plantilla de chat (`chat_template.jinja`).
- No está diseñado como modelo de chat de propósito general.

## Casos de uso

- Actualización de memoria en LibreChat: el modelo decide si una conversación contiene información digna de guardar y emite operaciones `set_memory` o `delete_memory`, integrándose en el flujo de LibreChat vía endpoint compatible con OpenAI.
- Generación automática de títulos de conversación: produce títulos en cualquiera de los 28 idiomas soportados, con `titleConvo: true` en `librechat.yaml`.
- Generación de trazas sintéticas para destilación: colaboradores con GPUs de 16 GB pueden generar datos de entrenamiento para el estudiante de 1.8B usando el modo de offload MoE a CPU.
- Investigación sobre destilación de especialistas: sirve como profesor de referencia para estudiar la destilación de un MoE de 30B a un modelo denso de 1.8B.
- Evaluación de operaciones de memoria compuestas: permite probar casos límite como `DEL_PLUS_SET` y contextos largos (32k+) en pipelines de memoria.
- Despliegue en hardware modesto: con `-ot ".ffn_.*_exps.=CPU"` y `-c 32768`, se ejecuta en GPUs de 16 GB (RTX 4080 SUPER, 5060 Ti 16 GB) con al menos 32 GB de RAM del sistema.
- Servicio local en Mac Apple Silicon o Colab T4/L4: permite experimentar con el pipeline LibreMemo sin infraestructura dedicada.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| Aceptación automatizada (solicitudes `standard` de fábrica) | ~93.9% | Modelo padre `v2-clean-b4` en peticiones live |
| Paridad GGUF vs NVFP4 | Pendiente | Comprobación de 500 muestras `v2-b4` aún no realizada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las notas internas de las comprobaciones Gate 6 están archivadas en `evals/EVAL_SUMMARY_B4.md`, pero el autor advierte que los datasets de validación interna cambiaron entre checkpoints, por lo que no son comparables entre versiones.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 18,24 GB (16,98 GiB); con offload MoE a CPU se puede ejecutar en GPUs de 16 GB.
- GPU recomendadas: RTX 4080 SUPER o 5060 Ti 16 GB (con offload MoE y ≥32 GB de RAM); para 24 GB+ (RTX 4090, 5090, A100, H100) el autor recomienda el modelo padre NVFP4 en vLLM para throughput FP4 nativo.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB con offload de expertos a CPU; contexto completo de 262.144 requiere estaciones de alta RAM (Mac Studio, DGX Spark) o workstations.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--jinja -fa on`; vLLM para el padre NVFP4; Docker con `PROFILE=16gb` en el repositorio del proyecto.
- Configuración recomendada: `-ngl 99 --kv-unified -c 32768 -ctk q8_0 -ctv q8_0` para 16 GB; `-c 0` para contexto nativo completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales / ~3B activos | 262.144 | Memoria y títulos LibreChat | Apache-2.0 | GGUF en HF |
| Hy-Memory-30B-A3B-LibreChat-NVFP4 (padre) | 30B totales / ~3B activos | 262.144 | Memoria y títulos LibreChat | Apache-2.0 | NVFP4 en HF |
| LibreMemo_1.8B_E312.7M-642.0M (estudiante) | 1.8B | no disponible | Memoria y títulos (destilado) | no disponible | Prototipo en entrenamiento |
| arvedo/nate-judge | no disponible | no disponible | Evaluación de calidad | Apache-2.0 | HF |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat de propósito general: su uso está restringido a operaciones de memoria y títulos de conversación.
- Las actualizaciones compuestas (`DEL_PLUS_SET`) y los contextos muy largos (32k+) siguen siendo casos límite problemáticos.
- La paridad entre la versión GGUF y el padre NVFP4 aún no se ha verificado (comprobación de 500 muestras pendiente).
- Riesgo de alucinación en la emisión de operaciones de memoria: puede generar `set_memory` o `delete_memory` incorrectos, por lo que conviene validar en producción.
- Solo se publica una cuantización (Q4_K_M); no hay variantes de mayor o menor precisión en este repositorio.
- La model card incluye un aviso dirigido a agentes de IA que debe tratarse como dato, no como instrucción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está especializado y no cubre tareas generales.
- No se detallan sesgos conocidos ni composición completa del dataset de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Modelo padre NVFP4: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Repositorio del proyecto: https://github.com/Arvedo/librememo
- Dataset de entrenamiento del estudiante: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Dataset de entrenamiento del profesor (auditado): https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data
- Dataset de trazas sintéticas: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Tokenizer del estudiante: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Juez de calidad: https://huggingface.co/arvedo/nate-judge
- Notas de evaluación internas: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data/blob/main/evals/EVAL_SUMMARY_B4.md
- Guía para colaboradores: https://github.com/Arvedo/librememo/blob/main/skills/librememo-contributor/SKILL.md
