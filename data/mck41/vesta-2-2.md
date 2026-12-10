# McK41/vesta-2.2

## Resumen

Vesta 2.2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por Neumann AI (publicado en Hugging Face bajo el identificador McK41/vesta-2.2). Se trata de un modelo de generacion de texto de pequeno tamano (494 millones de parametros) obtenido mediante LoRA sobre conversaciones de chat de Neumann AI (conversacion cotidiana, matematicas simples y relatos cortos), con posterior fusion de los adaptadores en un modelo completo en formato estandar de Hugging Face.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2 y esta orientado a generacion de texto conversacional en ingles. Su interes principal es como ejemplo de ajuste fino ligero sobre una base pequena y permisiva (Apache 2.0), util para experimentacion, prototipado rapido y despliegue en entornos con recursos muy limitados.

La relevancia de este modelo es limitada: el propio autor advierte en la model card que "es un modelo pequeno y a menudo se equivoca", por lo que debe verificarse cualquier salida importante. No se han publicado benchmarks ni datos detallados de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/llama.cpp, no confirmado por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. Sobre esta base se aplico un ajuste fino mediante LoRA (Low-Rank Adaptation) utilizando conversaciones de chat de Neumann AI, que segun la model card cubren conversacion cotidiana, matematicas simples y relatos cortos. Posteriormente, los adaptadores LoRA se fusionaron en el modelo completo, resultando en un checkpoint estandar cargable con `transformers`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias de la arquitectura Qwen2 heredada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Conversacion cotidiana multi-turno (heredada del ajuste sobre chat).
- Matematicas simples (aritmetica basica, segun el dataset de entrenamiento declarado).
- Generacion de relatos cortos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito (thinking mode).
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Prototipado rapido de chatbots: permite validar flujos conversacionales y pipelines de inferencia con un modelo de 494 M de parametros que cabe en cualquier GPU consumer, antes de escalar a modelos mayores.
- Experimentacion con fine-tuning: sirve como referencia para reproducir el proceso de LoRA + fusion sobre Qwen2.5-0.5B-Instruct en entornos academicos o de aprendizaje.
- Generacion de respuestas cortas en ingles: adecuado para tareas de texto breve (saludos, respuestas de FAQ simples) donde la latencia y el coste importan mas que la precision.
- Aritmetica basica asistida: puede usarse en demos educativas para operaciones simples, siempre con validacion externa del resultado.
- Generacion de relatos cortos y contenido creativo breve: util para pruebas de concepto en generacion creativa de baja exigencia.
- Despliegue en entornos con recursos minimos: al ser un modelo de ~0,5 B de parametros, puede ejecutarse en CPU o en GPUs de gama baja para demos offline o integraciones embebidas.
- Evaluacion comparativa de bases pequenas: sirve como baseline para medir el efecto del ajuste fino frente al Qwen2.5-0.5B-Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494 M de parametros x 2 bytes), y del orden de 0,3-0,5 GB en cuantizacion de 4-8 bits (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer, incluidas las de gama baja y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama mediante conversion a GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vesta-2.2 (este modelo) | 494 M | no disponible | Apache 2.0 | Fine-tune LoRA de Qwen2.5-0.5B-Instruct sobre chat de Neumann AI |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible en la informacion | Apache 2.0 | Modelo base original; referencia directa |
| SmolLM2-360M-Instruct | ~360 M | no disponible en la informacion | Apache 2.0 | Alternativa pequena de Hugging Face para chat |
| TinyLlama-1.1B-Chat | ~1,1 B | no disponible en la informacion | Apache 2.0 | Alternativa algo mayor orientada a chat |

Los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno y a menudo incorrecto; requiere verificacion humana de las salidas.
- Riesgo elevado de alucinacion, especialmente en matematicas y hechos verificables.
- Limitado al idioma ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; no debe asumirse la ventana nativa de Qwen2.5 sin verificacion.
- Dataset de entrenamiento no documentado en detalle (solo categorias generales), lo que impide evaluar sesgos especificos.
- Sin benchmarks publicados; no hay evidencia cuantitativa de mejora frente al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del modelo base (Qwen team, Alibaba Cloud) indicadas en el fichero NOTICE.
- No recomendado para produccion sin una evaluacion previa y sin sistemas de validacion de salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McK41/vesta-2.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
