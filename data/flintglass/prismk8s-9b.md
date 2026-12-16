# flintglass/PrismK8s-9B

## Resumen

`flintglass/PrismK8s-9B` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-9B`, publicado por el usuario flintglass bajo licencia Apache-2.0. Su proposito es especializar al modelo en la generacion y validacion de manifiestos Kubernetes de produccion: YAML multi-documento, selectores de etiquetas, puertos, recursos y endurecimiento de seguridad de pods.

El adaptador se entrena exclusivamente con `flintglass/PrismK8s-Hard-Corpus`, un corpus 100 % sintetico y verificado de forma determinista que cubre 14 dominios de microservicios. El repositorio pesa 0.5 GB y contiene el adaptador (`adapter_model.safetensors`), no los pesos completos; para inferencia local independiente el autor publica una version cuantizada en GGUF en `flintglass/PrismK8s-9B-GGUF`.

Es relevante porque demuestra que un ajuste LoRA compacto sobre un modelo de 9B puede igualar o superar a modelos frontera mucho mayores en una tarea vertical muy concreta (Kubernetes), con una mejora de +14.60 puntos en All-Pass@1 respecto al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder-only (base: Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo; el autor publica GGUF en `flintglass/PrismK8s-9B-GGUF` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste fino supervisado sobre `Qwen/Qwen3.5-9B`, un transformer decoder-only de 9B parametros. El adaptador se entrena exclusivamente con `flintglass/PrismK8s-Hard-Corpus`, un dataset 100 % sintetico generado por un pipeline oraculo de verificacion de Kubernetes con doble modelo (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`), bajo licencia Apache-2.0. El corpus cubre 14 dominios de microservicios cloud-native, con splits estrictamente disjuntos entre dominios.

El checkpoint seleccionado es la epoca 2, elegido estrictamente sobre `validation.jsonl` (300 tareas, mejor All-Pass@1 de validacion del 100.00 %). No se menciona uso de RLHF ni DPO; el entrenamiento es SFT puro sobre pares de instruccion y manifiestos verificados. La evaluacion se realiza con `temperature=0.0` y `max_tokens=1536` sobre cuatro suites deterministas de invariantes de produccion: YAML multi-documento y versiones de API validas, coincidencia de selectores de etiquetas y puertos entre recursos, `requests <= limits` de CPU y memoria con probes, y endurecimiento de Pod Security en modo Restricted.

## Capacidades

- Generacion de manifiestos Kubernetes multi-documento en YAML con versiones de API validas.
- Coincidencia correcta de selectores de etiquetas y puertos entre recursos (Deployments, Services, etc.).
- Configuracion de recursos: `requests` y `limits` de CPU y memoria coherentes, con probes configurados.
- Endurecimiento de seguridad de pods segun el estandar Restricted Pod Security.
- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Especializacion en dominios DevOps, cloud-native, YAML y seguridad.
- Capacidad multilingue limitada al ingles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de manifiestos de despliegue en produccion: el modelo produce YAML multi-documento con versiones de API validas y recursos coherentes, adecuado para pipelines de GitOps donde cada manifiesto debe pasar validacion determinista antes de aplicarse.
- Revision automatica de configuracion Kubernetes en CI/CD: puede generar o corregir manifiestos que cumplan `requests <= limits`, probes y Pod Security Restricted, reduciendo el trabajo manual de revision.
- Asistencia a desarrolladores en la creacion de microservicios cloud-native: dado un dominio de microservicio, el modelo genera los recursos asociados (Deployment, Service, configuracion) con selectores y puertos consistentes.
- Endurecimiento de seguridad de pods: el modelo aplica por defecto configuraciones de Pod Security Restricted, util para equipos que necesitan cumplir politicas de seguridad sin conocer todos los detalles del estandar.
- Generacion de configuracion para entornos multi-dominio: al haberse entrenado en 14 dominios de microservicios, puede adaptarse a arquitecturas con multiples servicios interconectados.
- Validacion y correccion de manifiestos existentes: el modelo puede detectar y corregir incoherencias entre selectores, puertos y recursos en manifiestos aportados por el usuario.
- Despliegue local en herramientas de desarrollo: al existir una version GGUF, puede integrarse en flujos de trabajo locales con Ollama o llama.cpp sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluacion sobre `PrismK8s-Hard` (`hard_test`, n = 500 bundles de produccion, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1536`:

| Modelo | All-Pass@1 | Selectors/Ports | Resources/Probes | Pod Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismK8s-9B` (entrenado, Ep 2) | 99.80% (+14.60 pts) | 100.00% | 99.80% | 100.00% | 684.9 (-7.5%) |
| `Qwen/Qwen3.5-9B` (base sin ajustar) | 85.20% | 98.00% | 97.80% | 85.80% | 740.8 |
| `DeepSeek-V3.2` | 98.80% | 99.00% | 98.80% | 99.00% | 621.0 |
| `Gemma-4-31B-IT` | 98.00% | 98.00% | 98.20% | 98.20% | 697.0 |
| `Qwen3.6-35B-A3B` | 94.40% | 96.80% | 96.60% | 95.00% | 674.8 |
| `Qwen3.8-27B` | 91.20% | 96.80% | 96.80% | 91.20% | 768.3 |
| `GPT-OSS-120B` | 71.20% | 98.80% | 98.80% | 71.40% | 783.5 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus, y todos los splits usan dominios de microservicios estrictamente disjuntos sintetizados por el mismo pipeline oraculo Apache-2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre un modelo base de 9B, los requisitos son los del modelo base (tipicamente en torno a 18-20 GB en fp16, menos con cuantizacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; la existencia de una version GGUF sugiere despliegue en hardware de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: PEFT + Transformers para el adaptador (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-9B`); Ollama y llama.cpp mediante la version GGUF en `flintglass/PrismK8s-9B-GGUF`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismK8s-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismK8s-9B` | 9B (adaptador LoRA) | No disponible | 99.80% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `Qwen/Qwen3.5-9B` (base) | 9B | No disponible | 85.20% | No disponible | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 98.80% | No disponible | OpenRouter |
| `Gemma-4-31B-IT` | 31B | No disponible | 98.00% | No disponible | OpenRouter |
| `GPT-OSS-120B` | 120B | No disponible | 71.20% | No disponible | OpenRouter |

La comparativa se limita a los datos de la evaluacion del autor; no se dispone de comparativas con otros modelos especializados en Kubernetes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el entrenamiento con corpus sintetico puede introducir sesgos derivados del pipeline generador.
- Riesgo de alucinacion: el modelo puede generar manifiestos YAML sintacticamente validos pero semanticamente incorrectos; se recomienda validacion determinista en produccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base (`Qwen/Qwen3.5-9B`) tiene su propia licencia que debe verificarse por separado.
- El corpus de entrenamiento es 100 % sintetico y generado por un pipeline oraculo con doble modelo; su cobertura se limita a 14 dominios de microservicios y puede no generalizar a configuraciones Kubernetes atipicas.
- El repositorio contiene solo el adaptador LoRA (0.5 GB), no los pesos completos; para inferencia independiente es necesario el modelo base o la version GGUF.
- Los baselines frontera de la evaluacion se midieron zero-shot sin ajuste fino, por lo que la comparativa no es completamente equivalente en esfuerzo de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismK8s-9B
- Version GGUF: https://huggingface.co/flintglass/PrismK8s-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
