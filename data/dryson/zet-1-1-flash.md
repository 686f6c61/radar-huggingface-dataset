# dryson/zet-1.1-flash

## Resumen

`zet-1.1-flash` es un ajuste fino (fine-tune) del modelo `microsoft/Phi-4-mini-instruct` (3.8B parametros, licencia MIT) desarrollado por el usuario `dryson` y publicado en Hugging Face. Su proposito es actuar como asistente de programacion compacto especializado en escenas 3D standalone en HTML con Three.js, patrones de codigo asistido por IA y estructura de codigo disciplinada. El modelo se distribuye como checkpoint completo en fp16, con el adaptador LoRA ya fusionado en los pesos base.

El entrenamiento se realizo sobre el dataset `dryson/zet-1-data-v4`, un corpus de instrucciones de 60 GB compuesto por 16 plantillas curadas expandidas, donde cada ejemplo contiene una peticion profesional junto con una respuesta estructurada que cubre implementacion, justificacion y plan de pruebas. El ajuste se llevo a cabo con QLoRA de 4 bits en una unica GPU NVIDIA T4, lo que condiciona tanto la profundidad del entrenamiento (150 pasos de optimizador) como la diversidad semantica resultante.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de fine-tuning de bajo coste sobre un modelo base abierto y pequeno, con benchmarks publicados y comparados frente a otros checkpoints de la misma familia. No obstante, sus limitaciones de entrenamiento y evaluacion deben tenerse en cuenta antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Phi-4-mini-instruct) |
| Parametros totales | 3.8B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 1024 tokens) |
| Tipos de cuantizacion | no disponible (repo en fp16; base entrenada en QLoRA 4-bit NF4) |
| Idiomas soportados | no disponible (explicaciones en ingles segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de `microsoft/Phi-4-mini-instruct`, sin modificaciones en el modelo base: se trata de un checkpoint derivado independiente. El ajuste se realizo mediante QLoRA de 4 bits (NF4 con doble cuantizacion), rango 32, alpha 64, dropout 0.05, aplicado a las proyecciones de atencion y MLP. Se ejecutaron 150 pasos de optimizador con batch 1, acumulacion de gradiente 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, y longitud de secuencia de 1024 tokens en una sola NVIDIA T4. El adaptador LoRA se fusiono en el modelo base y el repositorio contiene el modelo completo en fp16.

Los datos de entrenamiento provienen de `dryson/zet-1-data-v4`, un corpus de 60 GB de estilo instruccion (no pares correcto/incorrecto) generado a partir de 16 plantillas curadas expandidas. Cada ejemplo combina una peticion profesional con una respuesta estructurada que incluye implementacion, justificacion y plan de pruebas. No se documenta el uso de RLHF ni DPO. La model card indica que se descarto el plan inicial de partir de `Inkling-2-Mini-3D-Coder` porque ese modelo ocupa aproximadamente 52 GB y no era entrenable en la T4 disponible.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de chat de Phi-4-mini).
- Generacion de codigo orientada a escenas 3D standalone en HTML con Three.js (modulo ES core, sin addons ni rutas legacy `examples/js`).
- Implementacion de controles de camara y orbit controls dentro de un unico archivo HTML.
- Patrones de codigo asistido por IA y estructura de codigo disciplinada.
- Respuestas estructuradas con implementacion, justificacion y plan de pruebas.
- Comentarios en ingles en el codigo generado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (explicaciones en ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de escenas 3D standalone para prototipado rapido: el modelo produce un unico archivo HTML con Three.js core y controles de camara implementados manualmente, adecuado para demos y pruebas de concepto que se abren directamente en el navegador.
- Asistencia en proyectos de visualizacion web: util para generar esqueletos de escenas con objetos rotatorios, iluminacion basica y orbit controls, que el desarrollador revisa y amplia.
- Educacion y aprendizaje de Three.js: el modelo devuelve implementacion, justificacion y plan de pruebas, lo que sirve como material didactico estructurado para quienes aprenden a montar escenas 3D sin dependencias externas.
- Generacion de codigo con estructura disciplinada: al estar entrenado con respuestas que separan implementacion, razonamiento y pruebas, encaja en flujos donde se requiere codigo acompanado de justificacion tecnica.
- Prototipado de interfaces 3D en entornos con restricciones de red: al generar HTML autocontenido con un unico import de Three.js, facilita demos offline o en entornos con dependencias limitadas.
- Evaluacion comparativa de fine-tunes pequenos: el modelo y sus benchmarks publicados sirven como referencia reproducible para investigar el efecto de QLoRA de bajo presupuesto sobre modelos de 3.8B.
- Base para nuevos ajustes en el dominio 3D: al ser MIT y estar en fp16 con safetensors, puede reutilizarse como punto de partida para fine-tunes adicionales en el mismo dominio.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (`0.4.14.dev0`) en una NVIDIA T4. Tareas core: 0-shot, 100 ejemplos por tarea, `acc_norm`. Tareas expandidas: 0-shot, 50 ejemplos por tarea. Precision fp16 salvo `redmask-coder-merged` en 4-bit NF4.

### Tareas core (n=100, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0.61 | 0.50 | 0.68 |
| zet-1-granite-v4 | 0.77 | 0.58 | 0.73 |
| zet-1.1-flash | 0.78 | 0.65 | 0.73 |
| zet-1.3-flash | 0.47 | 0.57 | 0.73 |
| redmask-1.0 | 0.29 | 0.28 | 0.50 |
| redmask-1.0-chat | 0.29 | 0.25 | 0.46 |
| redmask-coder-merged | 0.80 | 0.68 | 0.84 |

### Tareas expandidas (n=50)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0.48 | 0.30 | 0.51 | 0.24 | 78.73 |
| zet-1-granite-v4 | 0.74 | 0.38 | 0.62 | 0.44 | 10.10 |
| zet-1.1-flash | 0.72 | 0.50 | 0.56 | 0.44 | 11.66 |
| zet-1.3-flash | 0.66 | 0.32 | 0.38 | 0.34 | 25.43 |
| redmask-1.0 | 0.50 | 0.26 | 0.46 | 0.00 | 4.41e6 |
| redmask-1.0-chat | 0.52 | 0.28 | 0.43 | 0.00 | 5.59e7 |
| redmask-coder-merged | 0.72 | 0.38 | 0.60 | 0.62 | 4.87 |

Benchmarks no ejecutados: TerminalBench y DeepSWE (requieren Docker/agentes y endpoint externo, no disponibles en el entorno Colab); GSM8K (el harness usa `max_new_tokens=4096`, demasiado lento en la cuota de T4); HumanEval (requiere ejecucion de codigo en sandbox). No se ejecuto ningun benchmark con muestra completa; con muestras pequenas el error estandar es aproximadamente 0.04-0.07, por lo que diferencias inferiores a ~0.05 no son significativas. Resultados crudos en `dryson/model-benchmarks`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 7.8 GB en fp16; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la documentacion. El entrenamiento se realizo en una NVIDIA T4, lo que sugiere que la inferencia en cuantizacion baja es viable en GPUs de gama media, pero no hay datos publicados de consumo.
- Cabe en consumer GPU: no disponible como dato verificado.
- Opciones de despliegue: transformers (ejemplo de uso en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference y endpoints compatibles (segun tags del repositorio). No se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (ARC-e / HellaSwag / PIQA) |
|---|---|---|---|---|
| zet-1.1-flash | 3.8B (sin verificar) | no disponible | MIT | 0.78 / 0.65 / 0.73 |
| zet-1-granite-v4 | no disponible | no disponible | no disponible | 0.77 / 0.58 / 0.73 |
| zet-1.3-flash | no disponible | no disponible | no disponible | 0.47 / 0.57 / 0.73 |
| redmask-coder-merged | no disponible | no disponible | no disponible | 0.80 / 0.68 / 0.84 |

La comparativa se limita a los checkpoints de la misma familia evaluados con el mismo harness. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Diversidad semantica limitada: entrenado a partir de 16 plantillas curadas expandidas sobre 60 GB, lo que puede producir respuestas repetitivas o poco variadas.
- Entrenamiento muy corto: solo 150 pasos de optimizador en una unica T4, lo que limita la profundidad del ajuste.
- Escenas 3D sin verificacion en navegador: no se ejecuto ninguna comprobacion de WebGL durante el entrenamiento; el codigo generado debe probarse manualmente en el navegador.
- Explicaciones solo en ingles: la model card indica que las explicaciones son en ingles; no hay datos de soporte multilingue.
- Riesgo de alucinacion: no evaluado con benchmarks especificos; TruthfulQA de 0.56 en muestra de 50 ejemplos sugiere margen de mejora en veracidad.
- Benchmarks incompletos: no se ejecutaron TerminalBench, DeepSWE, GSM8K ni HumanEval; no hay evaluacion de codigo ejecutable ni de tareas de agente.
- Muestras pequenas: los resultados de benchmarks usan 50-100 ejemplos por tarea, con error estandar de ~0.04-0.07; diferencias menores de ~0.05 no son significativas.
- Licencia MIT: permite uso comercial, pero hereda las condiciones del modelo base `microsoft/Phi-4-mini-instruct`; conviene revisar la licencia del base antes de produccion.
- Recuento de parametros sin verificar: no debe inferirse el tamano de pesos ni la VRAM a partir del dato de 3.8B ni del tamano del repositorio (7.8 GB).
- Contexto de entrenamiento de 1024 tokens: las secuencias largas pueden degradar la calidad aunque el modelo base soporte ventanas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1.1-flash
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v4
- Resultados crudos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Three.js (version referenciada en el prompt de ejemplo): https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.module.min.js
