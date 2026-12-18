# dryson/zet-1.1-flash

## Resumen

zet-1.1-flash es un modelo de lenguaje compacto de 3,8 mil millones de parametros, desarrollado por dryson como un ajuste fino (fine-tuning) de microsoft/Phi-4-mini-instruct. Su proposito es actuar como asistente de programacion especializado en escenas 3D autonomas en HTML (Three.js), patrones de codigo asistido por IA y estructura de codigo disciplinada. Se distribuye bajo licencia MIT y en formato safetensors fp16.

El modelo se entrena mediante QLoRA de 4 bits sobre un corpus de instrucciones de 60 GB (dryson/zet-1-data-v4), con 150 pasos de optimizacion en una unica GPU NVIDIA T4. Es relevante para desarrolladores que necesitan un asistente de codigo ligero, desplegable en hardware modesto, que genere archivos HTML autocontenidos con escenas 3D funcionales sin dependencias externas complejas.

Al derivar de Phi-4-mini-instruct, hereda su arquitectura transformer y su licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Phi-4-mini-instruct) |
| Parametros totales | 3,8 mil millones (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 1024 tokens) |
| Tipos de cuantizacion | fp16 en el repo; QLoRA 4-bit NF4 durante entrenamiento |
| Idiomas soportados | no disponible (explicaciones en ingles segun limitaciones) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct (3,8B, MIT) sin modificar el checkpoint base; zet-1.1-flash es un checkpoint derivado independiente. El ajuste se realizo con QLoRA de 4 bits (NF4 con doble cuantizacion), rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atencion y MLP. Se ejecutaron 150 pasos de optimizacion con batch 1, acumulacion de gradiente 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, y longitud de secuencia de 1024 tokens en una unica NVIDIA T4.

El corpus de entrenamiento, dryson/zet-1-data-v4, es un conjunto de 60 GB de estilo instruccion donde cada ejemplo combina una peticion profesional con una respuesta estructurada que cubre implementacion, justificacion y plan de pruebas. El adaptador LoRA se fusiono en el modelo base y el repositorio contiene el modelo completo en fp16. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo especializada en escenas 3D autonomas en HTML con Three.js.
- Generacion de patrones de codigo asistido por IA y estructura de codigo disciplinada.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Generacion de texto general heredada del modelo base Phi-4-mini-instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las explicaciones se generan en ingles.
- Capacidad especial: generacion de archivos HTML autocontenidos con comentarios en ingles y escenas 3D performantes.

## Casos de uso

- Generacion de escenas 3D autonomas en HTML: el modelo produce un unico archivo `index.html` con Three.js importado desde CDN, controles de camara implementados manualmente y comentarios en ingles, listo para abrir en un navegador.
- Prototipado rapido de visualizaciones 3D: desarrolladores que necesitan una escena interactiva (por ejemplo, un coche rojo rotatorio con orbit control) pueden obtener el codigo en una sola generacion sin instalar toolchains.
- Asistente de codigo en entornos con recursos limitados: al ser un modelo de 3,8B en fp16, puede desplegarse en GPUs consumer y servir como asistente local de generacion de codigo.
- Generacion de codigo estructurado con justificacion: el corpus de entrenamiento incluye rationale y plan de pruebas, por lo que el modelo tiende a devolver implementacion, explicacion y verificacion en la misma respuesta.
- Integracion en pipelines de generacion de contenido web: el modelo puede generar fragmentos HTML/JS autocontenidos para demos, documentacion interactiva o paginas de producto.
- Educacion y formacion en Three.js: el modelo explica patrones de codigo y estructura mientras entrega codigo ejecutable, util para talleres y materiales didacticos.
- Evaluacion comparativa de modelos pequenos: el modelo publica resultados en lm-evaluation-harness, lo que permite usarlo como referencia en estudios de modelos compactos.

## Benchmarks y rendimiento

Evaluado con lm-evaluation-harness (0.4.14.dev0) en una NVIDIA T4. Tareas core con 100 ejemplos por tarea (acc_norm, 0-shot); tareas expandidas con 50 ejemplos por tarea.

### Tareas core (n=100, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| **zet-1.1-flash** | **0,78** | **0,65** | **0,73** |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |
| redmask-coder-superflash | 0,65 | 0,52 | 0,65 |

### Tareas expandidas (n=50)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| **zet-1.1-flash** | **0,72** | **0,50** | **0,56** | **0,44** | **11,66** |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |
| redmask-coder-superflash | 0,64 | 0,34 | 0,46 | 0,08 | 378,35 |

Benchmarks no ejecutados: TerminalBench y DeepSWE (requieren Docker y endpoint externo), GSM8K y HumanEval (no ejecutados en esta pasada). No se ejecuto ningun benchmark con muestra completa; con muestras pequenas el error estandar es de 0,04-0,07, por lo que diferencias inferiores a ~0,05 no son significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,6 GB en fp16 (3,8B parametros x 2 bytes); reducible a ~2-3 GB con cuantizacion 4-bit.
- GPU recomendadas: NVIDIA T4 (usada para entrenamiento e inferencia de benchmarks), A100, H100, RTX 4090.
- Cabe en GPU consumer: si, en RTX 3060/4060 con cuantizacion 4-bit; en fp16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: transformers (ejemplo oficial en model card), text-generation-inference (tag en Hugging Face), endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (ARC-e / HellaSwag / PIQA) |
|---|---|---|---|---|
| zet-1.1-flash | 3,8B | no disponible | MIT | 0,78 / 0,65 / 0,73 |
| redmask-1-flash | no disponible | no disponible | no disponible | 0,80 / 0,68 / 0,84 |
| zet-1-granite-v4 | no disponible | no disponible | no disponible | 0,77 / 0,58 / 0,73 |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible | MIT | no disponible en la informacion |

En las tareas core, zet-1.1-flash supera a zet-1-granite-v4 en ARC-e y HellaSwag y empata en PIQA, pero queda por debajo de redmask-1-flash en las tres metricas. En tareas expandidas, zet-1.1-flash obtiene el mejor OBQA (0,50) de la lista y un LAMBADA ppl de 11,66, por encima de zet-1-granite-v4 (10,10) y redmask-1-flash (4,87).

## Limitaciones y advertencias

- Diversidad semantica limitada: entrenado a partir de 16 plantillas curadas expandidas sobre 60 GB.
- Solo 150 pasos de optimizacion, lo que limita la profundidad del ajuste.
- Las escenas 3D generadas deben probarse en navegador; no se ejecuto ninguna comprobacion de WebGL durante el entrenamiento.
- Las explicaciones se generan en ingles.
- TerminalBench y DeepSWE no se ejecutaron; GSM8K y HumanEval tampoco.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad mas alla de TruthfulQA (0,56).
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion correspondiente.
- Caveat de produccion: los benchmarks usan muestras pequenas (50-100 ejemplos), con error estandar de 0,04-0,07; no se ejecuto ningun benchmark con muestra completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1.1-flash
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v4
- Dataset de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
