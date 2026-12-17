# flintglass/Gemma-4-26B-A4B-PrismK8s

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismK8s` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su objetivo es especializar el modelo en la generación de manifiestos de Kubernetes (YAML multi-documento) para entornos de produccion, cubriendo validacion de versiones de API, coincidencia de selectores de etiquetas y puertos entre recursos, coherencia de `requests <= limits` y sondas de salud, y endurecimiento de seguridad segun el estandar Restricted Pod Security.

El adaptador se entrena exclusivamente sobre el corpus sintetico `flintglass/PrismK8s-Hard-Corpus`, compuesto por bundles multi-documento verificados de forma determinista en 14 dominios de microservicios durante el entrenamiento, con 4 dominios no vistos reservados para evaluacion. El modelo base es una arquitectura MoE de 26B parametros totales con 4B parametros activos (de ahi el sufijo A4B) y una ventana de contexto no especificada en la informacion disponible.

La relevancia del modelo radica en que, segun la evaluacion publicada por el autor sobre el conjunto `hard_test` (n = 500 bundles, 4 dominios no vistos), el adaptador alcanza un 99,60% de All-Pass@1 frente al 91,80% del modelo base sin ajustar, superando tambien a referencias de mayor tamano como DeepSeek-V3.2 (98,80%), Gemma-4-31B-IT (98,00%) y Qwen3.6-35B-A3B (94,40%). El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base `google/gemma-4-26b-a4b-it`) |
| Parametros totales | 26B en el modelo base (el adaptador LoRA es un subconjunto) |
| Parametros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-26B-A4B-PrismK8s-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-26b-a4b-it`, un modelo de mezcla de expertos (MoE) con 26B parametros totales y 4B activos por token. El ajuste es un SFT LoRA de bajo rango, por lo que no modifica la arquitectura del base y se carga mediante PEFT (`PeftModel.from_pretrained`) sobre el modelo original. El repositorio aloja solo el adaptador (0,3 GB), no el modelo base completo.

El entrenamiento se realizo exclusivamente con el corpus `flintglass/PrismK8s-Hard-Corpus`, generado de forma sintetica y verificada deterministamente mediante un pipeline oracle dual con `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`. El corpus cubre 14 dominios de microservicios en entrenamiento y 4 dominios no vistos para test. El checkpoint seleccionado (epoch 1) se eligio estrictamente por mejor All-Pass@1 en `validation.jsonl` (300 tareas, 100,00%). No se publican datos sobre numero de tokens de entrenamiento, hiperparametros del LoRA (rango, alpha), ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de manifiestos YAML multi-documento para Kubernetes con versiones de API validas.
- Coherencia entre recursos: coincidencia de selectores de etiquetas (`label selectors`) y puertos entre Deployments, Services y otros objetos.
- Configuracion correcta de recursos: `requests <= limits` de CPU y memoria, y definicion de sondas (`liveness`, `readiness`, `startup`).
- Endurecimiento de seguridad segun Restricted Pod Security (contexto de seguridad de pod y contenedor, capabilities, etc.).
- Generacion de texto general heredada del modelo base Gemma-4-26B-A4B-IT.
- Capacidad de seguir instrucciones en ingles (unico idioma declarado).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de manifiestos de produccion para pipelines de CI/CD: el adaptador produce bundles YAML multi-documento coherentes (Deployment, Service, ConfigMap, etc.) con selectores y puertos alineados, lo que permite integrarlo en un paso de generacion previo a `kubectl apply --dry-run=server` y reducir errores de validacion.
- Revision automatica de configuracion Kubernetes: dado un bundle existente, el modelo puede reescribirlo cumpliendo invariantes de recursos y sondas, util como paso de remediacion en pull requests sobre repositorios de infraestructura.
- Migracion de versiones de API: al estar entrenado sobre versiones de API validas, puede usarse para actualizar manifiestos heredados a versiones soportadas manteniendo coherencia entre recursos.
- Endurecimiento de seguridad de pods: el 100,00% de All-Pass en la suite de Pod Security Restricted lo hace adecuado para generar o corregir `securityContext` en cargas de trabajo que deben cumplir politicas restrictivas.
- Generacion de configuracion para nuevos microservicios: en un scaffolding interno, el modelo puede producir el bundle completo de un servicio nuevo a partir de una descripcion breve, con sondas y limites ya configurados.
- Asistente de infraestructura en IDE o CLI: integrado como modelo local (via GGUF y llama.cpp/Ollama), puede ofrecer autocompletado y correccion de YAML de Kubernetes sin enviar configuracion sensible a servicios externos.
- Evaluacion y benchmarking de politicas de cluster: el modelo puede generar casos de prueba que cumplan invariantes conocidas para validar admission controllers y politicas OPA/Kyverno.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre `PrismK8s-Hard` (`hard_test`, n = 500 bundles, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1536`:

| Modelo | All-Pass@1 | Selectors/Ports | Resources/Probes | Pod Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismK8s` (Ep 1) | 99,60% | 99,80% | 99,80% | 100,00% | 701,3 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 91,80% | 91,80% | 91,80% | 91,80% | 733,4 |
| `DeepSeek-V3.2` | 98,80% | 99,00% | 98,80% | 99,00% | 621,0 |
| `Gemma-4-31B-IT` | 98,00% | 98,00% | 98,20% | 98,20% | 697,0 |
| `Qwen3.6-35B-A3B` | 94,40% | 96,80% | 96,60% | 95,00% | 674,8 |
| `Qwen3.8-27B` | 91,20% | 96,80% | 96,80% | 91,20% | 768,3 |
| `GPT-OSS-120B` | 71,20% | 98,80% | 98,80% | 71,40% | 783,5 |

Nota del autor: los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus, y todos los splits proceden de dominios disjuntos sintetizados por el mismo pipeline oracle dual Apache-2.0.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Como referencia, el modelo base MoE de 26B con 4B activos en precision BF16 requiere del orden de 50-55 GB de VRAM para pesos completos; en cuantizacion 4-bit puede reducirse a aproximadamente 15-18 GB, aunque estos valores son estimaciones no publicadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, serian necesarias GPUs de datacenter (A100 80GB, H100) para BF16 completo, o GPUs consumer de gama alta (RTX 4090 24GB) con cuantizacion agresiva.
- Compatibilidad con GPU consumer: posible solo con cuantizacion GGUF de baja precision, segun el repositorio GGUF referenciado; niveles concretos no disponibles.
- Opciones de despliegue: PEFT + Transformers para el adaptador; llama.cpp u Ollama para la version GGUF fusionada (`flintglass/Gemma-4-26B-A4B-PrismK8s-GGUF`). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismK8s-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismK8s` | 26B MoE (4B activos) + LoRA | no disponible | 99,60% | Apache-2.0 | HF (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B MoE (4B activos) | no disponible | 91,80% | no disponible en la ficha | HF |
| `google/gemma-4-31b-it` | 31B | no disponible | 98,00% | no disponible en la ficha | HF |
| `Qwen3.6-35B-A3B` | 35B MoE (3B activos) | no disponible | 94,40% | no disponible en la ficha | HF |
| `DeepSeek-V3.2` | no disponible | no disponible | 98,80% | no disponible en la ficha | API / HF |

La comparativa se limita a la tarea especifica de generacion de manifiestos Kubernetes evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Limitaciones y advertencias

- El modelo esta especializado en Kubernetes y YAML; su rendimiento en tareas generales puede degradarse respecto al base sin ajustar, aunque no se publican datos al respecto.
- Todos los datos de entrenamiento y evaluacion son sinteticos y generados por un pipeline oracle dual; el rendimiento en manifiestos reales de produccion puede diferir del reportado.
- Solo soporta ingles (`en`); no hay soporte multilingue declarado.
- La evaluacion se realizo con `temperature=0.0`; el comportamiento con muestreo estocastico no esta caracterizado.
- El repositorio contiene solo el adaptador LoRA (0,3 GB); es necesario descargar el modelo base `google/gemma-4-26b-a4b-it` para usarlo con PEFT, o bien usar el repositorio GGUF separado.
- No se publican datos sobre sesgos, tasa de alucinacion en YAML, ni restricciones adicionales de licencia mas alla de Apache-2.0.
- La licencia del modelo base debe verificarse por separado antes de uso comercial, ya que la ficha solo declara Apache-2.0 para el adaptador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismK8s
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismK8s-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
