# JamieBradfield/qwen3.8-9b-hermes-fc-todo-GGUF

## Resumen

Qwen3.8-9B Hermes FC — Todo (GGUF) es una cuantización del ajuste fino `JamieBradfield/qwen3.8-9b-hermes-fc-todo`, un modelo derivado de `Empero/Qwen3.8-9B` (9.195 millones de parámetros) especializado en function calling y gestión autónoma de listas de tareas. El autor, JamieBradfield, aplica un QLoRA sobre el modelo base para reforzar el uso de herramientas y la planificación multi-paso orientada a tareas tipo "todo", y publica posteriormente esta versión cuantizada en formato GGUF para inferencia local.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino con 180 descargas y 1 like, orientado a un nicho muy concreto (tool use y autonomía en tareas de lista) y con un formato de cuantización propietario, `Q4_0_ROCMFP4_FAST`, generado con un fork de llama.cpp llamado `llama-rocmfpx` y pensado para GPUs AMD con arquitectura RDNA3 bajo ROCm. No es un modelo de propósito general ni un lanzamiento oficial de Alibaba.

La model card reporta una evaluación interna de 40 sondas: 13/20 en el conjunto held-out de nivel 1 y 7/10 en "autonomous todo reach-for" de nivel 2, frente a 3/10 de la versión v26. No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-9B; detalles internos no disponibles) |
| Parametros totales | 9.195.119.616 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el autor reporta servicio a 245k tokens de contexto con KV cache q8_0/turbo3 en su equipo |
| Tipos de cuantizacion | Q4_0_ROCMFP4_FAST (4,69 GB); el repo padre contiene el merge en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo) |

## Arquitectura y entrenamiento

El modelo parte de `Empero/Qwen3.8-9B`, un modelo de 9,2 mil millones de parámetros etiquetado por el autor con el tag `qwen3.5`. Sobre esa base se aplica un QLoRA (cuantización de bajo rango) para el ajuste fino, según los tags de la model card (`qlora`, `finetune`). El resultado es un merge en BF16 que se publica en el repositorio padre `JamieBradfield/qwen3.8-9b-hermes-fc-todo`; esta ficha corresponde únicamente a la conversión a GGUF de ese merge.

El pipeline de conversión documentado es: `convert_hf_to_gguf.py --outtype bf16` seguido de `llama-quantize Q4_0_ROCMFP4_FAST`, ambos ejecutados con el fork `llama-rocmfpx`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica declarada no está en la arquitectura sino en el formato de cuantización: kernels ROCmFPX optimizados para RDNA3, con un "fast-path" sobre el merge BF16. El autor advierte que, para uso portable, conviene reconvertir desde el BF16 del repo padre en lugar de usar este GGUF.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Function calling y tool use, reforzados mediante el ajuste fino específico (`function-calling`, `tool-use`).
- Gestión autónoma de listas de tareas ("todo"): planificación y selección de la siguiente acción, evaluada en la sonda de nivel 2.
- Razonamiento multi-paso orientado a agentes, según el enfoque declarado del ajuste.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue tras una API compatible con el ecosistema Hugging Face.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agente de gestión de tareas personales: el ajuste está específicamente orientado a decidir qué herramienta invocar para crear, actualizar o cerrar elementos de una lista, por lo que encaja en asistentes tipo "todo list" con backend de herramientas.
- Orquestación de function calling en pipelines internos: el modelo puede actuar como planificador que traduce lenguaje natural en llamadas JSON a APIs, dado el refuerzo de tool use del QLoRA.
- Automatización de flujos multi-paso con verificación: la sonda de "autonomous todo reach-for" mide la capacidad de seleccionar la acción correcta sin intervención, útil en agentes con bucles de razonamiento y ejecución.
- Prototipado local en equipos con GPU AMD: al estar cuantizado con kernels ROCmFPX para RDNA3, permite probar agentes de herramientas en una RX 7700 XT de 12 GB sin depender de CUDA.
- Asistente conversacional de dominio acotado en inglés: con 9,2 B de parámetros y licencia Apache 2.0, sirve para desplegar un chatbot especializado en gestión de tareas en infraestructura propia.
- Evaluación comparativa de técnicas de ajuste fino: el repositorio incluye una batería de 40 sondas y métricas por versión (v26 frente a v27), lo que lo hace útil como referencia metodológica para quien investigue QLoRA aplicado a tool calling.
- Servicio con contexto muy largo en hardware modesto: el autor reporta 245k tokens de contexto servidos con KV cache cuantizada, escenario aplicable a resúmenes de historiales largos de conversación o de repositorios de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación reportada es la batería interna de 40 sondas del autor:

| Evaluacion | Resultado v27 | Referencia v26 |
|---|---|---|
| Tier-1 held-out | 13/20 | no disponible |
| Tier-2 autonomous todo reach-for | 7/10 | 3/10 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_0_ROCMFP4_FAST ocupa 4,69 GB, por lo que cabe holgadamente en GPUs de 8 GB; el autor lo sirve en una RX 7700 XT de 12 GB.
- GPU recomendadas: AMD RDNA3 bajo ROCm (RX 7700 XT verificada por el autor); en GPUs NVIDIA o en hardware no AMD el formato ROCMFP4 no es el adecuado y conviene reconvertir desde el BF16 del repo padre.
- Cabe en GPU de consumo: sí, en AMD RX 7000 series con 8-12 GB; para NVIDIA, usar una cuantización GGUF estándar derivada del BF16.
- Opciones de despliegue: fork `llama-rocmfpx` de llama.cpp para este archivo; llama.cpp, Ollama o vLLM tras reconvertir desde el merge BF16.
- Latencia y throughput: no disponibles. El autor menciona servicio a 245k tokens de contexto con KV cache q8_0/turbo3, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-9B Hermes FC — Todo (GGUF) | 9,2 B | no disponible (servido a 245k por el autor) | Function calling y tareas todo vía QLoRA | Apache 2.0 | GGUF en HF, 180 descargas |
| Empero/Qwen3.8-9B (base) | 9,2 B | no disponible | Propósito general | no disponible | HF |
| JamieBradfield/qwen3.8-9b-hermes-fc-todo (padre) | 9,2 B | no disponible | Mismo ajuste, merge BF16 | Apache 2.0 | HF |

No se dispone de datos de benchmarks comparables con otras familias de modelos de 8-9 B en la información proporcionada, por lo que la comparación se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Modelo de nicho con adopción mínima (180 descargas, 1 like) y evaluación exclusivamente interna del autor; no hay validación independiente.
- La evaluación reportada se basa en 40 sondas propias, no en benchmarks estándar, y los tamaños de muestra (20 y 10 casos) son demasiado pequeños para extraer conclusiones robustas.
- Soporte únicamente en inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en llamadas a herramientas: un ajuste orientado a tool use puede generar argumentos plausibles pero incorrectos, por lo que en producción conviene validar el esquema JSON de cada llamada.
- El formato Q4_0_ROCMFP4_FAST está atado a kernels ROCmFPX para AMD RDNA3; no es portable a CUDA ni a otras arquitecturas sin reconversión.
- El contexto de 245k tokens reportado depende de configuración de KV cache y del fork utilizado; no está confirmado como límite nativo del modelo.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base `Empero/Qwen3.8-9B` no están detalladas en la información disponible y conviene verificarlas antes de un despliegue comercial.
- No se documentan sesgos conocidos, composición del dataset de ajuste ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-fc-todo-GGUF
- Repositorio padre (merge BF16): https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-fc-todo
- Modelo base: https://huggingface.co/Empero/Qwen3.8-9B
- Apoyo al autor (Ko-fi): https://ko-fi.com/jamesonbradfield
- Fork de cuantización `llama-rocmfpx`: no disponible como enlace en la información proporcionada
