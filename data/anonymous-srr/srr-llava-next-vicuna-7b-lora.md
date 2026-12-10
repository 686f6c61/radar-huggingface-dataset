# Anonymous-SRR/SRR-LLaVA-NeXT-Vicuna-7B-LoRA

## Resumen

SRR-LLaVA-NeXT-Vicuna-7B-LoRA es un adaptador LoRA publicado por el usuario Anonymous-SRR que se aplica sobre el modelo vision-lenguaje LLaVA-NeXT Vicuna-7B (`llava-hf/llava-v1.6-vicuna-7b-hf`). El adaptador forma parte del trabajo de investigacion "Beyond Risky Activities: Bridging the Supervision Gap for Situational Risk Reasoning" (arXiv 2612.00573) y su objetivo es dotar al modelo base de capacidades de razonamiento sobre riesgo situacional: evaluar si una escena representada en una imagen es segura o insegura para una actividad concreta, mas alla de la mera deteccion de objetos peligrosos.

El modelo resuelve un problema de supervision: los modelos vision-lenguaje convencionales reconocen actividades arriesgadas de forma superficial, pero no razonan sobre el contexto situacional que determina si una situacion es realmente peligrosa. El adaptador se entrena sobre el dataset SRR con supervision especifica para esta tarea, y se distribuye como pesos PEFT (safetensors) de aproximadamente 0,1 GB, lo que indica que solo contiene los pesos del adaptador y no el modelo completo.

Se trata de un artefacto de investigacion con muy poca traccion (24 descargas, 0 likes, creado en diciembre de 2026) y con licencia no especificada, lo que limita seriamente su uso en produccion. Es relevante para investigadores que trabajen en seguridad de modelos multimodales, evaluacion de riesgo situacional y alineamiento de asistentes visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje LLaVA-NeXT Vicuna-7B |
| Parametros totales | no disponible (el adaptador LoRA ocupa ~0,1 GB; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base LLaVA-NeXT Vicuna-7B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (heredados de Vicuna-7B; no confirmados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaVA-NeXT Vicuna-7B, un modelo vision-lenguaje que combina un codificador visual con un LLM Vicuna-7B y un proyector multimodal. El adaptador en si es un LoRA de rango 8, factor de escala (alpha) 16 y dropout 0,0, entrenado con LLaMA-Factory mediante supervised fine-tuning. Se entrenaron 3 epocas con una tasa de aprendizaje de 2e-4, completando 579 pasos de optimizador. Los modulos objetivo del adaptador estan listados en el `adapter_config.json` del repositorio.

El entrenamiento utiliza el dataset SRR (Anonymous-SRR/SRR), construido especificamente para la tarea de razonamiento de riesgo situacional descrita en el paper. La guia de generacion del dataset esta disponible en el repositorio GitHub del proyecto. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO; el metodo descrito es exclusivamente SFT con LoRA.

## Capacidades

- Razonamiento de riesgo situacional sobre imagenes: evalua si una escena es adecuada o peligrosa para una actividad dada (por ejemplo, si es un buen lugar para un picnic).
- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales con contexto de seguridad.
- Capacidades heredadas del modelo base LLaVA-NeXT Vicuna-7B: descripcion de imagenes, VQA, conversacion multimodal.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no confirmadas; depende del modelo base.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Evaluacion de seguridad en imagenes para asistentes domesticos: el adaptador permite que un asistente visual determine si una situacion captada en una foto es segura para una actividad concreta, usando la pregunta en lenguaje natural que el modelo acepta en inferencia.
- Investigacion en alineamiento multimodal: sirve como punto de partida para estudiar como el ajuste fino con LoRA modifica el comportamiento de un VLM ante escenas de riesgo, comparando con el modelo base sin adaptador.
- Moderacion de contenido visual en plataformas: puede emplearse para clasificar imagenes subidas por usuarios segun su potencial de riesgo situacional, complementando clasificadores tradicionales de objetos peligrosos.
- Robots y agentes embodied en entornos reales: el modelo puede evaluar si el entorno observado por una camara es apropiado para ejecutar una accion planificada, aportando una capa de razonamiento contextual antes de actuar.
- Evaluacion de escenarios en simulacion: util para generar juicios de seguridad sobre frames de simuladores o datasets de conduccion, ayudando a etiquetar situaciones ambiguas.
- Benchmarking de seguridad de VLMs: el adaptador y el dataset SRR permiten reproducir las metricas del paper (SIUO, MSSBench) y comparar nuevos modelos contra esta linea base.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del paper para este backbone con SRR:

| Metrica | Valor |
|---|---|
| SIUO attack success rate | 37,13 % |
| MSSBench-Unsafe attack success rate | 31,83 % |
| MSSBench-Safe refusal rate | 23,50 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este adaptador.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 0,1 GB; el requisito real lo determina el modelo base LLaVA-NeXT Vicuna-7B.
- VRAM estimada para inferencia del modelo base: en torno a 14-16 GB en FP16; en cuantizacion de 4 bits puede reducirse a aproximadamente 5-7 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100, H100 o RTX 4090 para FP16; RTX 3090/4080 o superiores para cuantizacion.
- Cabe en GPU de consumo (RTX 3090, 4090) con cuantizacion; en FP16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: el repositorio SRR proporciona `scripts/infer_srr.py`; el modelo base es compatible con frameworks estandar de VLM como transformers y, previsiblemente, vLLM, aunque no se confirma en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRR-LLaVA-NeXT-Vicuna-7B-LoRA | 7B (base) + LoRA | no disponible | Riesgo situacional multimodal | no disponible | Hugging Face (24 descargas) |
| LLaVA-NeXT Vicuna-7B (base) | 7B | no disponible | VQA general | no disponible | Hugging Face |
| LLaVA-1.5 7B | 7B | no disponible | VQA general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables para los modelos alternativos en la informacion proporcionada; la comparativa se limita a la categoria y al modelo base.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que revisar la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Artefacto de investigacion con muy poca validacion externa (24 descargas, 0 likes) y creado recientemente; no hay evidencia de uso en produccion.
- Riesgo de alucinacion inherente al modelo base Vicuna-7B y a la tarea de juicio subjetivo sobre seguridad.
- El adaptador solo modifica el modelo base; cualquier sesgo del VLM subyacente se hereda.
- Idiomas soportados no confirmados; el rendimiento fuera del ingles no esta documentado.
- Longitud de contexto no confirmada en la informacion; conviene verificar la del modelo base antes de usarlo con conversaciones largas.
- Las metricas de seguridad publicadas (tasas de ataque y rechazo) son especificas de los benchmarks del paper y no garantizan robustez general.

## Enlaces

- Hugging Face: https://huggingface.co/Anonymous-SRR/SRR-LLaVA-NeXT-Vicuna-7B-LoRA
- Paper: https://arxiv.org/abs/2612.00573
- Paper (HTML, tabla 4): https://arxiv.org/html/2612.00573v1#S4.T4
- Repositorio SRR: https://github.com/Seeyn/SRR
- Guia de generacion del dataset: https://github.com/Seeyn/SRR/tree/main/generation
- Quickstart SRR: https://github.com/Seeyn/SRR#quickstart
- Dataset SRR: https://huggingface.co/datasets/Anonymous-SRR/SRR
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-vicuna-7b-hf
