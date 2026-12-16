# flintglass/Gemma-4-E4B-PrismK8s

## Resumen

Gemma-4-E4B-PrismK8s es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario `flintglass`. Su objetivo es especializar un modelo pequeno de 4B parametros en la generacion de manifiestos YAML de Kubernetes de nivel produccion, cubriendo invariantes como versiones de API validas, coincidencia de selectores de etiquetas y puertos entre recursos, limites de CPU y memoria con probes coherentes, y endurecimiento de seguridad de pods restringido.

El adaptador se entrena exclusivamente sobre `flintglass/PrismK8s-Hard-Corpus`, un corpus 100 % sintetico y verificado de forma determinista que abarca 14 dominios de microservicios en produccion. Su relevancia radica en que, con un modelo de 4B parametros y licencia Apache-2.0, supera en la suite de evaluacion `PrismK8s-Hard` a modelos frontera mucho mayores como DeepSeek-V3.2 o Gemma-4-31B-IT en la tarea concreta de generar bundles Kubernetes correctos.

El repositorio contiene unicamente el adaptador PEFT (`adapter_model.safetensors`), no los pesos completos; para inferencia local independiente se distribuye una version GGUF separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (modelo base E4B, aproximadamente 4B; el adaptador LoRA es compacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-E4B-PrismK8s-GGUF`); cuantizaciones concretas no especificadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF en repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado mediante PEFT sobre el modelo base `google/gemma-4-e4b-it`. No se especifica en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones), ni el rango o los modulos objetivo del adaptador LoRA.

El entrenamiento es un SFT supervisado sobre `flintglass/PrismK8s-Hard-Corpus`, un corpus 100 % sintetico generado por un pipeline de oraculo de verificacion Kubernetes de doble modelo (`google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`) bajo licencia Apache-2.0. El corpus cubre 14 dominios de microservicios en produccion, con splits estrictamente disjuntos entre dominios. El checkpoint seleccionado fue el de la epoca 2, elegido exclusivamente sobre `validation.jsonl` (300 tareas), con un mejor All-Pass@1 de validacion del 99,67 %. No se indica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en manifiestos YAML de Kubernetes de nivel produccion.
- Generacion de bundles multi-documento con versiones de API validas.
- Coherencia entre recursos: coincidencia de selectores de etiquetas y puertos entre servicios, deployments y otros objetos.
- Gestion de recursos y probes: `requests <= limits` de CPU y memoria, liveness y readiness probes coherentes.
- Endurecimiento de seguridad de pods segun el estandar Restricted Pod Security.
- Capacidades conversacionales y de generacion de texto heredadas del modelo base `gemma-4-e4b-it`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion de manifiestos Kubernetes en pipelines de despliegue: el modelo produce bundles YAML multi-documento con versiones de API validas y coherencia entre recursos, adecuado para integrarse en flujos de GitOps donde se requiere validacion automatica antes de aplicar cambios.
- Revision y correccion de configuraciones existentes: dado un YAML con errores de selectores, puertos o limites de recursos, el modelo puede regenerar una version que cumpla las invariantes de produccion evaluadas.
- Endurecimiento de seguridad de pods: el modelo aplica por defecto configuraciones compatibles con Restricted Pod Security (securityContext, capabilities, seccomp), util para equipos que necesitan cumplir politicas de seguridad sin revisar manualmente cada manifiesto.
- Generacion de plantillas para nuevos microservicios: con 14 dominios de microservicios en el corpus de entrenamiento, el modelo puede producir esqueletos de deployment, service, configmap y probes adaptados a un dominio concreto.
- Asistente de desarrollo en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B parametros con licencia Apache-2.0, puede desplegarse en GPU de consumo o en local para asistir a desarrolladores que redactan manifiestos K8s.
- Validacion automatizada en CI/CD: el modelo puede actuar como generador de configuraciones candidatas en pruebas de integracion, comparando la salida contra oraculos de verificacion deterministas.
- Formacion y documentacion tecnica: generacion de ejemplos de manifiestos correctos para guias internas de plataforma, dado que el corpus de entrenamiento es sintetico y verificable.

## Benchmarks y rendimiento

Evaluacion sobre `PrismK8s-Hard` (`hard_test`, n = 500 bundles de produccion, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1536`:

| Modelo | All-Pass@1 | Selectors/Ports | Resources/Probes | Pod Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismK8s` (Ep 2) | 99,60 % | 99,60 % | 100,00 % | 100,00 % | 700,9 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 84,00 % | 94,00 % | 93,80 % | 84,20 % | 695,7 |
| `DeepSeek-V3.2` | 98,80 % | 99,00 % | 98,80 % | 99,00 % | 621,0 |
| `Gemma-4-31B-IT` | 98,00 % | 98,00 % | 98,20 % | 98,20 % | 697,0 |
| `Qwen3.6-35B-A3B` | 94,40 % | 96,80 % | 96,60 % | 95,00 % | 674,8 |
| `Qwen3.8-27B` | 91,20 % | 96,80 % | 96,80 % | 91,20 % | 768,3 |
| `GPT-OSS-120B` | 71,20 % | 98,80 % | 98,80 % | 71,40 % | 783,5 |

Nota de la model card: los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus, y todos los splits emplean dominios de microservicios sinteticos disjuntos generados por el mismo pipeline de oraculo de verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de aproximadamente 4B parametros, la inferencia requiere cargar el modelo base completo mas el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el modelo base de ~4B y la disponibilidad de GGUF en repositorio separado sugieren viabilidad en GPU de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: PEFT + Transformers para el adaptador; Ollama y llama.cpp mediante la version GGUF (`flintglass/Gemma-4-E4B-PrismK8s-GGUF`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismK8s-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismK8s` | ~4B (base E4B) + LoRA | No disponible | 99,60 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-e4b-it` | ~4B (E4B) | No disponible | 84,00 % | No disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 31B | No disponible | 98,00 % | No disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B | No disponible | 91,20 % | No disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 98,80 % | No disponible en la informacion | OpenRouter / Hugging Face |

La comparativa se limita a la tarea especifica de generacion de bundles Kubernetes evaluada en el corpus del autor; no se dispone de datos comparativos en tareas generales.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado exclusivamente a manifiestos Kubernetes en ingles; su rendimiento en otras tareas puede degradarse respecto al modelo base.
- Solo ingles: la model card declara unicamente `en` como idioma soportado.
- Corpus 100 % sintetico: todos los datos de entrenamiento y evaluacion son sinteticos y generados por un pipeline de doble modelo; el rendimiento en manifiestos reales de produccion no esta validado en la informacion disponible.
- Evaluacion auto-referenciada: los benchmarks provienen del propio autor y del mismo pipeline que genero el corpus, lo que introduce riesgo de sesgo de evaluacion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir campos YAML, versiones de API o nombres de recursos inexistentes; se recomienda validacion determinista antes de aplicar en clusters.
- No se especifican sesgos conocidos ni limitaciones de longitud de contexto.
- Licencia Apache-2.0 declarada para el adaptador; las condiciones de la licencia del modelo base `google/gemma-4-e4b-it` no se detallan en la informacion proporcionada y deben verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismK8s
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismK8s-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
