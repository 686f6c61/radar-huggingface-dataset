# cosmicstack/cosmic-lightning

## Resumen

Cosmic Lightning es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicado por el usuario cosmicstack en Hugging Face. El modelo se ha entrenado mediante destilacion a nivel de secuencia usando respuestas generadas por Qwen/Qwen3-8B como profesor, con el objetivo de trasladar parte de las capacidades conversacionales de un modelo de 8.000 millones de parametros a un modelo base de aproximadamente 1.700 millones.

Se trata de un modelo de generacion de texto con 1.728.801.536 parametros y pesos en formato safetensors, compatible con la libreria transformers (requiere transformers>=5.23.0). El ajuste se realizo entrenando un adaptador LoRA que posteriormente se fusiono con los pesos base, modificando 142 de los 286 tensores de peso del modelo original.

Su relevancia radica en que muestra un caso de destilacion ligera y de bajo coste (1.360 ejemplos de entrenamiento a partir de prompts de OpenAssistant/oasst2) sobre una arquitectura reciente como LFM3, con una licencia abierta para uso comercial bajo condiciones (LFM Open License v1.0). Es un modelo orientado a conversacion en ingles y a despliegues con requisitos moderados de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/LFM3-1.7B (detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se detallan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y aplica un ajuste fino supervisado por destilacion de secuencia: se generaron respuestas con Qwen/Qwen3-8B para 1.360 prompts procedentes de OpenAssistant/oasst2 y se entreno un adaptador LoRA sobre el modelo base para imitar esas respuestas. El adaptador se fusiono posteriormente en los pesos, afectando a 142 de los 286 tensores. No se especifica en la informacion disponible si hubo etapas adicionales de RLHF o DPO, ni la composicion exacta del dataset mas alla de los prompts de oasst2.

El entrenamiento se realizo con el modo de pensamiento desactivado (enable_thinking=False), lo que implica que el modelo no genera cadenas de razonamiento explicitas con etiquetas think. Como metrica de evaluacion se reporta la perdida sobre 78 respuestas del profesor mantenidas fuera del entrenamiento: 1,0438 antes del ajuste y 0,7917 despues. El propio autor advierte de que esta perdida mide similitud con las respuestas del profesor y no constituye un benchmark de calidad general.

## Capacidades

- Generacion de texto en ingles con orientacion conversacional (etiqueta conversational).
- Destilacion de respuestas de un modelo profesor de mayor tamano (Qwen3-8B), lo que busca mejorar la calidad de las respuestas respecto al modelo base.
- Modo de pensamiento desactivado durante el entrenamiento (enable_thinking=False): no se espera razonamiento explicito con etiquetas think.
- Compatibilidad con la libreria transformers (>=5.23.0) y con endpoints compatibles segun los metadatos del Hub.
- Capacidades de tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Asistente conversacional en ingles: el modelo esta ajustado sobre prompts de oasst2, un dataset de conversaciones multi-turno, por lo que es adecuado para chatbots de proposito general en ingles con requisitos de hardware moderados.
- Destilacion de conocimiento en produccion: sirve como ejemplo reproducible de como trasladar respuestas de un modelo profesor (Qwen3-8B) a un modelo de 1,7B para reducir costes de inferencia manteniendo un estilo de respuesta similar.
- Prototipado rapido con transformers: al cargarse directamente con transformers>=5.23.0 y pesos safetensors, permite integrarse en pipelines de Python sin conversiones adicionales.
- Evaluacion de tecnicas de ajuste LoRA fusionado: el modelo documenta exactamente cuantos tensores se modificaron (142 de 286) y la perdida antes y despues, lo que lo convierte en un caso de estudio para investigadores que comparan metodos de destilacion.
- Generacion de respuestas en entornos con GPU de gama media: con 1,7B de parametros, es viable desplegarlo en GPUs consumer para tareas de generacion de texto en ingles.
- Base para ajustes posteriores: al estar bajo LFM Open License v1.0 y con pesos abiertos, puede utilizarse como punto de partida para fine-tunes especificos de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion reportado es la perdida sobre 78 respuestas del profesor mantenidas fuera del entrenamiento: 1,0438 antes del ajuste y 0,7917 despues, metrica que el autor indica explicitamente que no es un benchmark de calidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.728.801.536 parametros, en precision completa (fp32) requeriria aproximadamente 6,9 GB de VRAM; en fp16/bf16, alrededor de 3,5 GB; en cuantizacion de 8 bits, en torno a 1,8 GB; en 4 bits, aproximadamente 1 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: por tamano (1,7B), es compatible con GPUs consumer de gama media y alta, aunque el autor no publica requisitos especificos.
- Opciones de despliegue: transformers (>=5.23.0) es la via documentada; endpoints compatibles segun los metadatos del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cosmicstack/cosmic-lightning | 1.728.801.536 | No disponible | LFM Open License v1.0 | Hugging Face (0 descargas, 20 likes) | Fine-tune por destilacion de LFM3-1.7B con Qwen3-8B |
| LiquidAI/LFM3-1.7B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face | Modelo base del que deriva Cosmic Lightning |
| Qwen/Qwen3-8B | No disponible en la informacion proporcionada (aproximadamente 8B por el nombre) | No disponible | No disponible en la informacion proporcionada | Hugging Face | Profesor usado para generar las respuestas de destilacion |

Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada mas alla de lo indicado.

## Limitaciones y advertencias

- Entrenado unicamente en ingles: no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion: es un modelo de 1,7B ajustado por imitacion de un profesor de 8B; la perdida reportada mide similitud con el profesor, no veracidad.
- El conjunto de entrenamiento es pequeno (1.360 ejemplos), lo que puede limitar la generalizacion a dominios no representados en oasst2.
- Modo de pensamiento desactivado (enable_thinking=False): no se espera razonamiento explicito con etiquetas think; el autor indica que fue entrenado asi y no cubre ese regimen.
- Requiere transformers>=5.23.0, lo que puede suponer problemas de compatibilidad con entornos con versiones anteriores.
- Licencia LFM Open License v1.0 (license: other): es necesario revisar los terminos del archivo LICENSE antes de uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- El modelo tiene 0 descargas y 20 likes en el momento de la consulta: es un proyecto reciente (creado el 2026-10-29) sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicstack/cosmic-lightning
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hotheadhacker/cosmic-lightning
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de prompts: https://huggingface.co/datasets/OpenAssistant/oasst2
