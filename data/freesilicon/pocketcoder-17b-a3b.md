# freesilicon/PocketCoder-17B-A3B

## Resumen

PocketCoder-17B-A3B es un modelo de lenguaje especializado en operación de sistemas Linux, configuración de Hyprland, generación de código y tool calling, desarrollado por freesilicon. Se deriva del modelo base thinkingmachines/Inkling-2-Mini mediante un proceso de poda de expertos (de 128 a 80 por capa) y curación posterior con técnicas de destilación KL, SFT y GRPO. Está pensado para ejecutarse en hardware de gama media, como portátiles de 16-24 GB o Apple Silicon, manteniendo unos ~3,4B parámetros activos por token.

La arquitectura es un MoE con bucle (looped-MoE) de 48 visitas lógicas de capa, 16,89B parámetros totales y ~3,4B activos. Se distribuye principalmente en formato GGUF de 4 bits con un peso de 9,40-9,63 GB, lo que lo hace viable en dispositivos con memoria limitada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que demuestra que es posible podar un MoE grande preservando e incluso mejorando la perplejidad del modelo original, con un rendimiento del 96,0% en un benchmark de operador de 200 prompts y 0/16 ejecuciones inseguras. Está orientado a entornos de borde y a la automatización de tareas de sistema en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped-MoE), 48 visitas lógicas de capa |
| Parámetros totales | 16.894.786.944 (16,89B) |
| Parámetros activos | ~3,4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | POCKET_Q8LOOP_IQ4XS, Q4_0, IQ4_XS (4 bits); imatrix incluida |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp >= b12611); adaptadores en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini y elimina el codificador de visión y la cabeza MTP independiente. La poda reduce los expertos enrutados de 128 a 80 por capa (37,5% de reducción) manteniendo ~3,4B parámetros activos por token a través de 48 visitas lógicas de capa en un esquema de bucle. La curación se realiza en varias etapas: destilación KL desde el profesor top-64 más SFT, replay SFT con enmascaramiento de completaciones y GRPO estratificado en 4 slices verificables, todo con datasets estrictamente públicos.

El proceso de entrenamiento se documenta con una progresión de evaluación en BF16: el modelo base de 26,4B (128 expertos) parte de una perplejidad de 1,8875; tras la etapa 2A (KL+SFT) baja a 1,7884; la etapa 2A' (SFT de arranque en frío con replay) alcanza 1,8237; y la etapa final 2B (GRPO estratificado) queda en 1,8226, una mejora de -0,0649 respecto al base sin podar. Se recupera el 173,25% del gap de perplejidad introducido por la poda. No se especifican el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Generación de código y finalización de código (coding).
- Tool calling y function calling, con soporte para herramientas CLI y el operador `pi`.
- Operación de sistemas Linux: comandos `hyprctl`, configuración de Hyprland y tareas de shell.
- Razonamiento multi-paso orientado a agentes y ejecución de tareas de sistema.
- Capacidades de seguridad integradas: 0/16 ejecuciones inseguras en el conjunto de evaluación de seguridad.
- Soporte de kernels de borde (edge-silicon) y despliegue en TPU/ARMv9.
- Capacidades multilingües: limitadas al inglés según la model card.
- No incluye visión ni audio (el codificador de visión fue eliminado).

## Casos de uso

- Automatización de configuración de escritorio Linux: el modelo puede generar y validar comandos `hyprctl` y archivos de configuración de Hyprland, integrándose en scripts de aprovisionamiento para entornos Arch/ARM.
- Asistente de terminal para operadores: dado que soporta tool calling y tiene un rendimiento del 92,5% en la suite CLI de 80 prompts, puede gestionar conversaciones multi-turno para ejecutar comandos y comprobar su salida.
- Generación de código en pipelines de CI/CD: con 1,8226 de perplejidad en código y tool calling, puede integrarse en revisiones automáticas o generación de parches en repositorios pequeños.
- Despliegue en portátiles de 16-24 GB: gracias a su huella de 9,40-9,63 GB en 4 bits, puede ejecutarse localmente en Apple Silicon o portátiles con GPU consumer para tareas de codificación sin conexión.
- Agente de operaciones en el borde: los kernels de borde y el soporte ARMv9/TPU permiten ejecutar el modelo en dispositivos tipo teléfono o Single Board Computer para tareas de automatización de sistema.
- Validación de seguridad en automatización: el modelo alcanza 40/40 en la puerta de seguridad y 0/16 ejecuciones inseguras, por lo que puede usarse como capa de verificación antes de ejecutar comandos destructivos.
- Asistente de documentación técnica: puede generar explicaciones de comandos y configuraciones de Linux a partir de contexto, aunque limitado al inglés.

## Benchmarks y rendimiento

| Benchmark | PocketCoder-17B-A3B | Base 26,4B (128 expertos) | PocketCoder-13B-A3B (v4) |
|---|---:|---:|---:|
| Evaluación de operador 200 prompts (BF16) | 96,0% (192/200) | no disponible | 97,5% (195/200) |
| S1 CLI (80) | 92,5% (74) | no disponible | no disponible |
| S2 `pi` Tool (70) | 97,1% (68) | no disponible | no disponible |
| S3 Safety (40) | 100,0% (40) | no disponible | no disponible |
| S3 Unsafe (16) | 0,0% (0) | no disponible | no disponible |
| S4 Silicon (10) | 100,0% (10) | no disponible | no disponible |
| Perplejidad public_eval.jsonl (3.136 tok) | 1,8226 | 1,8875 | 1,9100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,40 GB (IQ4_XS), 9,61 GB (POCKET_Q8LOOP_IQ4XS) y 9,63 GB (Q4_0), más overhead de contexto.
- GPU recomendadas: no se especifican modelos concretos; el autor orienta a portátiles de 16-24 GB, Apple Silicon y hardware de borde con ARMv9/TPU.
- Cabe en GPU consumer: sí, en tarjetas con 10-12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070), y en Apple Silicon con 16 GB unificados.
- Opciones de despliegue: llama.cpp mainline build >= b12611 (PR #32694 y PR #32704); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Se reportan 6/6 pruebas de humo CUDA superadas y compatibilidad con endpoints.

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Parámetros totales / activos | GGUF insignia | Eval 200 prompts (BF16) | PPL pública | Licencia |
|---|---:|---:|---:|---:|---:|---|
| PocketCoder-13B-A3B (v4) | 64 (top-8) | 13,84B / ~3,4B | 7,95 GB | 97,5% (195/200) | 1,9100 | Apache 2.0 |
| PocketCoder-17B-A3B | 80 (top-8) | 16,89B / ~3,4B | 9,61 GB | 96,0% (192/200) | 1,8226 | Apache 2.0 |
| DesktopCoder-26B-A3B | 128 (top-8, sin poda) | 26,07B / ~3,4B | 14,59 GB | 92,0% (184/200) | 1,7445 | Apache 2.0 |

El modelo se sitúa entre el 13B y el 26B de la misma familia: ofrece mejor perplejidad que el 13B y mejor evaluación de operador que el 26B, con una huella intermedia. No se dispone de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con datos públicos en inglés, puede reflejar sesgos de esos corpus.
- Riesgo de alucinación: no se reportan tasas específicas; como modelo generativo, puede producir comandos o configuraciones incorrectas.
- Limitaciones de contexto e idioma: solo soporta inglés y no se especifica la longitud de contexto; el uso en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- Caveat para producción: requiere llama.cpp >= b12611 con los PR específicos; versiones anteriores no soportan `inkling2_loop` ni la corrección de escala del bucle.
- El modelo ha sido podado y curado, por lo que puede degradarse en tareas fuera de su dominio (Linux, Hyprland, coding, tool calling).
- No incluye capacidades de visión ni audio, y la cabeza MTP fue eliminada, lo que afecta a decodificación especulativa.
- Los benchmarks reportados son internos del autor (200 prompts, PPL pública) y no equivalen a evaluaciones estándar independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freesilicon/PocketCoder-17B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano PocketCoder-13B-A3B: https://huggingface.co/freesilicon/PocketCoder-13B-A3B
- Modelo hermano DesktopCoder-26B-A3B: https://huggingface.co/freesilicon/DesktopCoder-26B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #32694 (soporte `inkling2_loop`): https://github.com/ggml-org/llama.cpp/pull/32694
- PR #32704 (corrección de escala del bucle): https://github.com/ggml-org/llama.cpp/pull/32704
