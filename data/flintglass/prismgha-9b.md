# flintglass/PrismGHA-9B

## Resumen

PrismGHA-9B es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre Qwen/Qwen3.5-9B, desarrollado por flintglass y publicado bajo licencia Apache-2.0. Su dominio es muy concreto: la generación de workflows de GitHub Actions (YAML) correctos, seguros y verificables para pipelines de CI/CD y DevOps, cubriendo 14 stacks de ingeniería en entrenamiento.

El adaptador se entrena exclusivamente con el corpus sintético flintglass/PrismGHA-Hard-Corpus, generado y verificado de forma determinista por un oráculo de verificación de GitHub Actions. El repositorio pesa 0,5 GB, lo que confirma que contiene únicamente los pesos del adaptador y no el modelo base completo. Para inferencia local autónoma el autor publica una versión GGUF mergeada (flintglass/PrismGHA-9B-GGUF).

Su relevancia radica en que demuestra que un ajuste LoRA de ~9B parámetros puede superar en una tarea estructurada y verificable a modelos frontera mucho mayores (Gemma-4-31B-IT, Qwen3.6-35B-A3B, GPT-OSS-120B, DeepSeek-V3.2) evaluados zero-shot, con un All-Pass@1 del 92,20 % frente al 67,00 % del base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | ~9B (heredados del base Qwen/Qwen3.5-9B; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible en este repo; el autor publica GGUF en flintglass/PrismGHA-9B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

PrismGHA-9B no es un modelo entrenado desde cero, sino un adaptador LoRA de ajuste supervisado (SFT) acoplado a Qwen/Qwen3.5-9B, un transformer decoder-only de ~9B parámetros. El adaptador se carga con PEFT sobre el modelo base y, para despliegue local, el autor ofrece una versión GGUF mergeada. No se especifican en la información disponible el rango del LoRA, los módulos objetivo, la tasa de aprendizaje ni el número de pasos.

El entrenamiento utiliza únicamente flintglass/PrismGHA-Hard-Corpus, un corpus 100 % sintético de workflows de GitHub Actions verificados de forma determinista, distribuido en 14 stacks de ingeniería en entrenamiento, con splits disjuntos (incluidos 4 stacks no vistos en test). El corpus se sintetizó mediante un pipeline oráculo de verificación dual con google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. El checkpoint seleccionado (Epoch 2) se eligió estrictamente sobre validation.jsonl (300 tareas, mejor All-Pass@1 de validación del 91,00 %). No se mencionan RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Generación de workflows de GitHub Actions en YAML válido y estructurado.
- Resolución de referencias cruzadas entre jobs: needs.<job>.outputs.<key>, matrix.<k> e inputs.<k>.
- Construcción de grafos de dependencias acíclicos (DAG de needs) y matrices de jobs.
- Configuración correcta de triggers, inputs y concurrency.
- Higiene de seguridad: permisos de mínimo privilegio, acciones fijadas por versión (pinned actions) y ausencia de inyección de shell.
- Especialización en 14 stacks de ingeniería de CI/CD y DevOps.
- Generación de texto en inglés (único idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generación automática de pipelines de CI/CD: dado un stack y unos requisitos (build, test, lint, despliegue), el adaptador produce un workflow YAML completo con triggers, jobs, matrices y dependencias correctas, reduciendo el tiempo de redacción manual y los errores de sintaxis.
- Revisión y endurecimiento de seguridad de workflows existentes: el modelo puede reescribir un workflow para aplicar permisos de mínimo privilegio, fijar acciones a versiones concretas y eliminar patrones de inyección de shell, gracias a su entrenamiento explícito en higiene de seguridad (98,20 % en el check de seguridad).
- Migración entre stacks de ingeniería: al haber sido entrenado en 14 stacks, puede traducir un pipeline de un ecosistema a otro manteniendo la estructura de jobs, matrices y referencias entre jobs.
- Asistente en el editor para desarrolladores: integrado como autocompletado o generación bajo demanda de fragmentos YAML (jobs, steps, matrices) dentro de un IDE o de una extensión de GitHub, con respuestas más cortas que el base (656,3 tokens de media frente a 840,9) y por tanto menor coste y latencia.
- Validación asistida en pipelines de integración: el modelo puede generar el workflow esperado a partir de una especificación y compararlo con el existente para detectar desviaciones en el DAG de needs o en las referencias matrix/inputs.
- Plantillas parametrizadas para equipos: generar workflows reutilizables con inputs y concurrency bien definidos para monorepos o plantillas organizativas, aprovechando la resolución correcta de inputs.<k>.
- Formación y documentación interna: producir ejemplos comentados de workflows seguros para guías de onboarding de equipos DevOps.

## Benchmarks y rendimiento

Evaluación sobre PrismGHA-Hard (hard_test, n = 500 workflows, 4 stacks de ingeniería no vistos), con temperature=0.0 y max_tokens=1536, y 5 comprobaciones deterministas estrictas: estructura YAML válida, triggers/inputs/concurrency, DAG de needs y matrices acíclico, resolución de referencias needs.<job>.outputs.<key> / matrix.<k> / inputs.<k>, e higiene de seguridad.

| Modelo | All-Pass@1 ↑ | DAG & Jobs ↑ | Refs & Expr ↑ | Security ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismGHA-9B (Trained, Ep 2) | 92,20 % (+25,20 pts) | 97,60 % | 92,60 % | 98,20 % | 656,3 (-22,0 %) |
| Qwen/Qwen3.5-9B (Untuned Base) | 67,00 % | 87,60 % | 75,80 % | 97,80 % | 840,9 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 89,40 % | 96,60 % | 90,20 % | 97,40 % | 779,6 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 81,20 % | 95,40 % | 83,20 % | 97,20 % | 956,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 80,00 % | 95,00 % | 80,40 % | 95,80 % | 987,6 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 76,80 % | 87,00 % | 85,60 % | 96,60 % | 846,7 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 76,20 % | 89,00 % | 78,00 % | 92,40 % | 936,6 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus, y todos los splits usan stacks de ingeniería estrictamente disjuntos sintetizados por el mismo pipeline oráculo. En validación, el mejor All-Pass@1 fue del 91,00 % sobre 300 tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de ~9B, las estimaciones habituales serían del orden de 18-20 GB en fp16/bf16, ~10-12 GB en 8 bits y ~5-7 GB en cuantizaciones de 4 bits (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: no especificadas por el autor; por tamaño del base, cabría esperar A100/H100 para fp16 y RTX 4090 o GPUs consumer de 16-24 GB para cuantizaciones de 4-8 bits (orientativo).
- Cabe en GPU consumer: previsiblemente sí en cuantización GGUF de 4-8 bits, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: PEFT + transformers para el adaptador LoRA; llama.cpp u Ollama para la versión GGUF publicada en flintglass/PrismGHA-9B-GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El único dato de coste es la media de tokens generados (656,3 frente a 840,9 del base, un 22,0 % menos), lo que reduce el coste de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (PrismGHA-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGHA-9B | ~9B (LoRA sobre Qwen3.5-9B) | no disponible | 92,20 % | Apache-2.0 | Adaptador PEFT y GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base sin ajustar) | ~9B | no disponible | 67,00 % | no disponible en la información | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 89,40 % | no disponible en la información | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 81,20 % | no disponible en la información | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 80,00 % | no disponible en la información | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 76,20 % | no disponible en la información | Hugging Face |

La comparación se limita a la tarea específica de generación de workflows de GitHub Actions; no implica superioridad general del adaptador en otras capacidades.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste está especializado en workflows de GitHub Actions; su rendimiento fuera de esa tarea no está evaluado y probablemente se degrade respecto al base.
- Idioma único: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Corpus 100 % sintético: los datos de entrenamiento y evaluación proceden de un oráculo sintético dual, con stacks disjuntos entre splits; el rendimiento en workflows reales de producción no está medido.
- Riesgo de alucinación: aunque el modelo está entrenado para producir YAML verificable, no se documentan tasas de error en entornos reales ni mecanismos de verificación en tiempo de inferencia.
- Sesgos: no se documentan sesgos conocidos; al ser un corpus sintético, puede reflejar los sesgos de los modelos generadores del oráculo.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de desplegar el adaptador en producción.
- El repositorio contiene solo el adaptador LoRA (0,5 GB); no es un modelo autónomo y requiere el base Qwen/Qwen3.5-9B o la versión GGUF mergeada.
- Sin métricas de latencia, throughput ni requisitos de hardware publicados; las estimaciones de VRAM son orientativas.
- Sin soporte documentado de tool calling, agentes, visión ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGHA-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismGHA-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
