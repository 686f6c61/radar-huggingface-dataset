# mohammedkhas/unsloth_Llama-3.2-1B-Instruct-finetuned-v2

## Resumen

El modelo `mohammedkhas/unsloth_Llama-3.2-1B-Instruct-finetuned-v2` es un ajuste fino (fine-tuning) del modelo Llama 3.2 1B Instruct de Meta, realizado por el usuario mohammedkhas. Se trata de un modelo de generación de texto de 1.235.814.400 parámetros (aproximadamente 1,2 mil millones) derivado de la versión cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.2-1B-Instruct-unsloth-bnb-4bit`) y exportado posteriormente en precisión FP16.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado únicamente para el idioma inglés. Su relevancia es limitada: se trata de un experimento de fine-tuning comunitario sin métricas publicadas, sin documentación sobre el dataset de entrenamiento y sin descargas ni interacciones registradas en Hugging Face. No obstante, resulta útil como ejemplo de flujo de trabajo con Unsloth y TRL para ajustar modelos pequeños en hardware de consumo.

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atención por grupos (GQA) y una ventana de contexto de 128.000 tokens en su versión original. El autor no documenta modificaciones arquitectónicas ni cambios en el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 1B soporta 128.000 tokens) |
| Tipos de cuantizacion | pesos publicados en FP16; el modelo base se entrenó desde una versión bnb-4bit; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `unsloth/Llama-3.2-1B-Instruct-unsloth-bnb-4bit`, que a su vez deriva de Llama 3.2 1B Instruct de Meta. La arquitectura es un transformer decoder-only estándar de la familia Llama 3, con normalización RMSNorm, activación SwiGLU y atención por grupos (GQA). El autor no especifica ninguna modificación estructural sobre el modelo base.

El entrenamiento se realizó con la librería Unsloth y TRL de Hugging Face, según indica la model card, que menciona que el modelo "fue entrenado 2x más rápido con Unsloth". No se documenta el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF, DPO o SFT, ni la configuración de hiperparámetros. Tampoco se indica si el fine-tuning se realizó sobre la versión cuantizada en 4 bits (QLoRA) o sobre pesos completos. La ausencia de esta información impide evaluar la calidad y el alcance del ajuste.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo Llama 3.2 1B Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja o media.
- Generación de código sencillo y tareas de matemáticas elementales, limitadas por el tamaño del modelo.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3 (no verificada en esta ficha).
- Capacidades multilingües muy limitadas: solo se declara inglés.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking).
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el modelo cabe en GPUs de consumo y permite iterar sobre prompts y plantillas de chat sin infraestructura dedicada.
- Experimentación académica con fine-tuning: sirve como punto de partida para estudiar el efecto de Unsloth y TRL en modelos de 1B parámetros.
- Clasificación y extracción de información simple: con prompts adecuados puede etiquetar textos cortos o extraer entidades en inglés, aunque con fiabilidad limitada.
- Generación de texto asistida en entornos con recursos restringidos: su tamaño permite desplegarlo en portátiles con GPU de 8 GB o en CPU con cuantización adicional.
- Base para ajustes posteriores (continued fine-tuning): al estar en FP16 y con licencia Apache 2.0, puede reutilizarse como checkpoint intermedio en pipelines de entrenamiento.
- Demostraciones educativas de despliegue con transformers y text-generation-inference: el repositorio incluye la etiqueta `endpoints_compatible`, lo que facilita su uso en Hugging Face Inference Endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 3-4 GB en total para contextos cortos).
- VRAM estimada en cuantización 8 bits: aproximadamente 1,3-1,5 GB; en 4 bits: aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Para despliegue en producción, una T4 o L4 es suficiente.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión). El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1B parámetros, se espera un throughput alto (decenas a cientos de tokens por segundo) en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mohammedkhas/unsloth_Llama-3.2-1B-Instruct-finetuned-v2 | 1,24 B | no disponible (base: 128k) | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning comunitario sin benchmarks |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128k | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32k | Apache 2.0 | Hugging Face | Alternativa multilingüe con licencia permisiva |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,71 B | 8k | Apache 2.0 | Hugging Face | Modelo pequeño con documentación y benchmarks |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, hiperparámetros y metodología, lo que impide evaluar la calidad del ajuste.
- No se han publicado benchmarks ni evaluaciones cualitativas; el rendimiento real es desconocido.
- Riesgo elevado de alucinación, inherente a modelos de 1B parámetros y agravado por la falta de validación.
- Sesgos potenciales heredados de Llama 3.2 y del dataset de fine-tuning no documentado.
- Soporte limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License, cuyos términos pueden aplicar en cadena; conviene revisarlos antes de un uso comercial.
- El modelo se entrenó desde un checkpoint cuantizado en 4 bits (bnb-4bit) y se exportó a FP16; puede existir una pérdida de calidad respecto a un fine-tuning sobre pesos completos.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su funcionamiento en pipelines que dependan de estas capacidades.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso en producción ni de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohammedkhas/unsloth_Llama-3.2-1B-Instruct-finetuned-v2
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Modelo oficial Llama 3.2 1B Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
