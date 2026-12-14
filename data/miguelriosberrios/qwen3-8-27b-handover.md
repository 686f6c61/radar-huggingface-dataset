# miguelriosberrios/qwen3.8-27b-handover

## Resumen

SOUP-2 es un ajuste fino de Qwen3.8-27B orientado a la generación de flujos de trabajo en JavaScript para el entorno AgentRun, desarrollado por Miguel Ríos (equipo @miguelrios) como submission seleccionada para la competición White Circle Halo. El modelo parte del checkpoint stock `Qwen/Qwen3.8-27B` y se especializa en escribir scripts que invocan herramientas, formulan preguntas tipadas y derivan casos inciertos a un operador humano (abstención calibrada).

La propuesta diferencial es la calibración de la abstención: el modelo no solo genera código, sino que aprende a decidir cuándo no responder y delegar, usando pérdida de Brier sobre cuatro tipos de decisión. Esto lo hace relevante para pipelines de agentes en producción donde un fallo silencioso es más costoso que una derivación explícita a revisión humana.

Arquitectura y tamaño corresponden íntegramente al modelo base (transformer denso de 27 781 427 952 parámetros, ~27,8 B), sin cambios estructurales; el ajuste es puramente de pesos vía SFT en dos etapas más un merge por media aritmética de cinco ajustes RFT-1. El contexto máximo no se documenta en la información disponible y debe asumirse el del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.8-27B) |
| Parametros totales | 27 781 427 952 (~27,8 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB, shards con digest original) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.8-27B stock (checkpoint `37561816e66b5b9153b1b64c10968c18c1e6f4a0`). El entrenamiento se organiza en dos etapas. La etapa 1 (SFT) usa 201 filas de replay, 80 ejemplos de bucle y reparación generados por programa y 101 scripts de primer intento escritos por el modelo stock; cada script nuevo debía compilar a la primera, pasar una verificación de workflow con dos semillas, ejecutarse correctamente en QuickJS y superar filtros de filas y solapamiento. La etapa 2 calibra cuatro tipos de decisión con pérdida de Brier manteniendo los ejemplos de escritura de scripts.

Sobre esa base se realizaron cinco ajustes RFT-1 (semillas 42–46) desde el mismo padre de etapa 1 (`15cc4475...a1e8331`). Cada ajuste se plegó por separado y se promediaron todos los tensores flotantes correspondientes con peso 1/5, acumulando en FP32 y volviendo al dtype original. Cada llamada de inferencia usa un único modelo. El pipeline completo se reconstruye con `recipe/soup2_chain.sh` en 212,9 minutos y 7,1253 H100-horas sobre dos H100 (presupuesto de 275 minutos y ~250 GB de scratch). No se usó texto servido por DeepSeek ni Fireworks para el entrenamiento.

## Capacidades

- Generación de código JavaScript para workflows AgentRun: scripts que llaman herramientas, formulan preguntas tipadas y derivan casos inciertos.
- Abstención calibrada: cuatro tipos de decisión entrenados con pérdida de Brier para decidir cuándo delegar a un humano.
- Reparación de scripts: capacidad de corregir un script tras un rechazo del compilador (un turno de reparación en el ejecutor de workflow).
- Tool calling / function calling: soportado vía `--tool-call-parser qwen3_xml` en vLLM.
- Razonamiento multi-paso dentro de un workflow (llamadas encadenadas a herramientas).
- Modo thinking desactivable: la plantilla del Hub lo desactiva por defecto; para evaluación se usa `chat_template_kwargs={"enable_thinking": false}`.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Orquestación de agentes con derivación humana: el modelo escribe el workflow y, ante ambigüedad, emite una pregunta tipada o deriva el caso a un operador, lo que reduce fallos silenciosos en producción.
- Generación de scripts de automatización en JavaScript: útil en pipelines donde el código generado debe compilar a la primera y ejecutarse en un motor QuickJS restringido.
- Reparación automática de workflows: tras un rechazo del compilador, el modelo recibe un turno para corregir el script, lo que encaja en bucles de CI/CD con validación estática.
- Atención al cliente con escalado: al calibrar la abstención, puede gestionar conversaciones multi-turno y escalar a humano cuando la confianza cae por debajo del umbral aprendido.
- Evaluación de calidad de agentes: sirve como referencia para medir tasas de aprobación en conjuntos de 300 ítems con múltiples semillas (ver benchmarks).
- Extracción y clasificación con tool calling: integrable en pipelines que requieren invocar APIs tipadas y validar la respuesta antes de continuar.
- Investigación en calibración: el uso de pérdida de Brier sobre tipos de decisión lo hace útil como baseline para estudiar abstención en modelos de 27 B.

## Benchmarks y rendimiento

Datos publicados en la model card (ejecuciones aprobadas de 300 por semilla, comparando stock → SOUP-2 en el mismo job):

| Ejecutor | Stock → SOUP-2 | Semillas 0-2 (stock) | Semillas 0-2 (SOUP-2) |
|---|---|---|---|
| Workflow (por defecto de la competición) | 199,33 → **286,33** | 199 / 195 / 204 | 284 / 288 / 287 |
| JavaScript plano (QuickJS) | 209,67 → **277,33** | 217 / 204 / 208 | 282 / 274 / 276 |

Además, la sonda congelada de compilador de 72 ejecuciones registró un único rechazo final, y SOUP-2 obtuvo 0,9000 en la comprobación general sin caídas claras. Los experimentos históricos de transferencia y coste del writeup midieron checkpoints anteriores. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~55,6 GB en BF16 (tamaño del repo de pesos); en FP8 o cuantizaciones de 4 bits no se documenta, pero el modelo base de 27,8 B cabe holgadamente en 24 GB con cuantización de 4 bits.
- GPU recomendadas: H100 80 GB (configuración usada en la evaluación), A100 80 GB; en consumer, RTX 4090 (24 GB) solo con cuantización agresiva.
- Despliegue: vLLM 0.32.0 con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_xml`; plantilla Halo Qwen3.8 con thinking desactivado.
- Latencia y throughput: no disponibles; el coste de reconstrucción del pipeline fue de 7,1253 H100-horas para el job completo de entrenamiento, no de inferencia.
- Almacenamiento: ~250 GB de scratch para reconstruir la receta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOUP-2 (este) | 27,8 B | no disponible | Workflows AgentRun + abstención calibrada | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (stock) | 27,8 B | no disponible | Modelo generalista base | Apache-2.0 | Hugging Face |
| Alternativas de 27-30 B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa relevante es contra el modelo base: SOUP-2 mejora de 199,33 a 286,33 ejecuciones aprobadas sobre 300 en el ejecutor de workflow y de 209,67 a 277,33 en QuickJS. No se dispone de datos frente a otros ajustes finos de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a workflows AgentRun y JavaScript; su rendimiento en tareas generales puede degradarse respecto al base.
- Sesgos: no documentados; hereda los del corpus de Qwen3.8-27B y de los prompts de replay (SmolTalk y Nemotron).
- Alucinación: riesgo presente como en cualquier modelo generativo; la abstención calibrada mitiga pero no elimina los fallos silenciosos.
- Contexto e idiomas: no documentados; no asumir capacidades multilingües sin verificación.
- Licencia: Apache-2.0 para el modelo, pero el dataset de entrenamiento tiene licencias separadas (CC BY 4.0 para los prompts de NVIDIA); revisar obligaciones de atribución antes de uso comercial.
- Reproducibilidad: los resultados publicados se midieron sobre los ítems de la competición, que informaron la selección de la receta; las métricas en semillas nuevas miden variación sobre los mismos ítems, no generalización a datos no vistos.
- Advertencia de evaluación: usar thinking desactivado y la plantilla del Hub; cambios en la plantilla pueden alterar el comportamiento.
- Trazas de identidad: el directorio mergeado y los pesos tienen SHA-256 publicados; verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miguelriosberrios/qwen3.8-27b-handover
- Dataset de entrenamiento: https://huggingface.co/datasets/miguelriosberrios/qwen3.8-27b-handover-train
- Código de la release: https://github.com/miguelrios/halo/tree/ft-hf-handover
- Evidencia de reconstrucción: https://github.com/miguelrios/halo/tree/ft-hf-handover/competition/evidence/repro-soup2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Nemotron Post-Training v1: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Papers referenciados en los tags: arXiv:2502.02737 y arXiv:2505.00949
