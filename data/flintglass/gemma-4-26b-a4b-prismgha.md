# flintglass/Gemma-4-26B-A4B-PrismGHA

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismGHA` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) construido sobre el modelo base `google/gemma-4-26b-a4b-it`. Lo desarrolla el usuario `flintglass` y está especializado en la generación y verificación de flujos de trabajo YAML de GitHub Actions para entornos de CI/CD, DevOps y seguridad. El entrenamiento se realizó exclusivamente sobre el corpus sintético `flintglass/PrismGHA-Hard-Corpus`, con workflows verificados de forma determinista en 14 stacks de ingeniería.

La relevancia de este adaptador radica en que mejora de forma sustancial el rendimiento del modelo base en la tarea concreta: según la model card, el adaptador alcanza un 87,20 % de All-Pass@1 frente al 48,20 % del modelo base sin ajustar, una mejora de 39 puntos, y reduce el consumo medio de tokens en un 25 %. El repositorio contiene únicamente el adaptador LoRA (0,3 GB), no los pesos completos del modelo base, que deben descargarse por separado.

El modelo está orientado a un dominio muy específico y en inglés, con licencia Apache-2.0, y se distribuye también en formato GGUF a través de un repositorio hermano para inferencia local con Ollama o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer (modelo base `google/gemma-4-26b-a4b-it`) |
| Parámetros totales | No disponible para el adaptador; el modelo base es de 26B (A4B, presumiblemente MoE con 4B activos, dato no confirmado en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible para el adaptador; existe repositorio GGUF hermano |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base `google/gemma-4-26b-a4b-it`, un transformer de la familia Gemma 4 con 26B de parámetros totales y nomenclatura A4B que sugiere una arquitectura de mezcla de expertos con aproximadamente 4B de parámetros activos, aunque la model card no detalla la arquitectura interna. El ajuste es un SFT con LoRA entrenado exclusivamente sobre el corpus sintético `flintglass/PrismGHA-Hard-Corpus`, compuesto por workflows de GitHub Actions verificados de forma determinista en 14 stacks de ingeniería.

La evaluación se realizó con un protocolo estricto de cinco comprobaciones deterministas: estructura YAML válida, triggers/inputs/concurrency, DAG acíclico de `needs` y matrices, resolución de referencias cruzadas (`needs.<job>.outputs.<key>`, `matrix.<k>`, `inputs.<k>`) e higiene de seguridad (permisos de mínimo privilegio, acciones con versión fijada, ausencia de inyección de shell). El checkpoint seleccionado (época 1) se eligió sobre `validation.jsonl` (300 tareas) con un All-Pass@1 de validación del 89,67 %. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de workflows YAML de GitHub Actions válidos y verificables.
- Razonamiento sobre DAG de jobs, matrices y dependencias `needs`.
- Resolución de referencias y expresiones entre jobs (`needs`, `matrix`, `inputs`).
- Aplicación de buenas prácticas de seguridad en CI/CD: permisos de mínimo privilegio, acciones fijadas por versión y prevención de inyección de shell.
- Generación de texto en inglés orientada a dominios DevOps, CI/CD y seguridad.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Generación automática de workflows de GitHub Actions: el adaptador produce YAML válido con triggers, matrices y dependencias correctas, lo que permite a los equipos de plataforma crear pipelines de CI/CD desde una descripción en lenguaje natural con una tasa de acierto All-Pass@1 del 87,20 % en el conjunto de evaluación.
- Auditoría y corrección de workflows existentes: el modelo puede revisar un YAML y detectar problemas de seguridad como permisos excesivos, acciones sin versión fijada o riesgos de inyección de shell, gracias a su entrenamiento específico en higiene de seguridad (97,60 % en la métrica Security).
- Revisión de pull requests en pipelines de CI: integrado como paso de un workflow, el adaptador puede validar cambios en ficheros `.github/workflows/*.yaml` antes de fusionar, reduciendo errores de sintaxis y referencias rotas entre jobs.
- Migración entre stacks de ingeniería: al haber sido entrenado en 14 stacks, el adaptador puede adaptar workflows de un ecosistema a otro (por ejemplo, de Node a Python o de Maven a Gradle) manteniendo la estructura DAG y las referencias correctas.
- Asistente de documentación de CI/CD: generar explicaciones en inglés de workflows complejos, resumiendo la cadena de dependencias y los permisos efectivos para onboarding de nuevos miembros del equipo.
- Generación de plantillas reutilizables: crear workflows parametrizados con `inputs` y `matrix` para reutilización entre repositorios, aprovechando la capacidad del adaptador de resolver expresiones y referencias entre jobs (89,80 % en Refs & Expr).
- Detección de problemas en pipelines de seguridad: validar que los workflows de escaneo o despliegue cumplen políticas de mínimo privilegio y acciones fijadas, un caso de uso directamente alineado con la métrica de seguridad del modelo.

## Benchmarks y rendimiento

Evaluación sobre `PrismGHA-Hard` (`hard_test`, n = 500 workflows, 4 stacks de ingeniería no vistos), con `temperature=0.0` y `max_tokens=1536`:

| Modelo | All-Pass@1 ↑ | DAG & Jobs ↑ | Refs & Expr ↑ | Security ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismGHA` (Ep 1) | 87,20 % | 94,60 % | 89,80 % | 97,60 % | 669,6 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 48,20 % | 54,60 % | 63,60 % | 96,60 % | 893,2 |
| `Gemma-4-31B-IT` | 89,40 % | 96,60 % | 90,20 % | 97,40 % | 779,6 |
| `Qwen3.6-35B-A3B` | 81,20 % | 95,40 % | 83,20 % | 97,20 % | 956,6 |
| `GPT-OSS-120B` | 80,00 % | 95,00 % | 80,40 % | 95,80 % | 987,6 |
| `Qwen3.8-27B` | 76,80 % | 87,00 % | 85,60 % | 96,60 % | 846,7 |
| `DeepSeek-V3.2` | 76,20 % | 89,00 % | 78,00 % | 92,40 % | 936,6 |

Nota de la model card: todos los splits usan stacks de ingeniería estrictamente disjuntos sintetizados por el mismo pipeline oráculo de verificación de GitHub Actions (basado en `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). Los modelos frontier de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base de 26B parámetros, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base de 26B, que previsiblemente requiere cuantización agresiva para caber en GPUs de consumo.
- Opciones de despliegue: PEFT + Transformers (cargando el adaptador sobre el modelo base), y Ollama o llama.cpp mediante el repositorio GGUF hermano `flintglass/Gemma-4-26B-A4B-PrismGHA-GGUF`.
- Latencia y throughput estimados: no disponible. La model card reporta un consumo medio de 669,6 tokens por workflow, un 25 % menos que el modelo base (893,2 tokens), lo que reduce el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (PrismGHA-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismGHA` | 26B base (adaptador LoRA) | No disponible | 87,20 % | Apache-2.0 | Hugging Face + GGUF |
| `google/gemma-4-26b-a4b-it` | 26B | No disponible | 48,20 % | No disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | 31B | No disponible | 89,40 % | No disponible en la información | Hugging Face |
| `Qwen3.6-35B-A3B` | 35B (A3B) | No disponible | 81,20 % | No disponible en la información | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 76,20 % | No disponible en la información | OpenRouter |

El adaptador supera a todos los modelos comparados excepto a `Gemma-4-31B-IT`, que obtiene 2,2 puntos más en All-Pass@1 pero con un modelo de mayor tamaño y sin ajuste específico sobre el corpus. Frente a `Qwen3.6-35B-A3B` y `DeepSeek-V3.2` la ventaja es de 6 y 11 puntos respectivamente, con menor consumo de tokens que todos ellos.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente sobre un corpus sintético generado por un pipeline oráculo; su rendimiento en workflows reales de producción no está validado en la información disponible.
- El idioma soportado es únicamente inglés (`en`).
- El dominio es muy restringido: GitHub Actions CI/CD. El modelo puede degradar su comportamiento generalista del base al estar ajustado solo en esta tarea.
- El checkpoint seleccionado es la época 1, lo que sugiere un ajuste corto; no se reporta evaluación de sobreajuste más allá de la validación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que debe verificarse antes de uso en producción; la información disponible no detalla la licencia del base.
- El repositorio contiene solo el adaptador LoRA, no los pesos completos; es necesario cargar el modelo base por separado.
- Riesgo de alucinación en la generación de YAML: aunque las métricas de verificación determinista son altas, un 12,8 % de workflows no supera todas las comprobaciones en el conjunto de evaluación.
- No se dispone de información sobre sesgos, contexto máximo ni restricciones adicionales de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGHA
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGHA-GGUF
