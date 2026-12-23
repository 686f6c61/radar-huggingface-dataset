# erenkocakgol/Eris-A0-Instruct

## Resumen
Eris A0 Instruct es un modelo de chat turco-inglés de 338 millones de parámetros desarrollado por Eren Koçakgöl y entrenado desde cero: tokenizador propio, arquitectura propia y preentrenamiento propio, seguido de ajuste supervisado (SFT). Es la versión instruida de Eris A0 Base y el primer modelo de la familia Eris.

El modelo emplea un transformer decoder-only con atención híbrida (ventana local deslizante de 1.024 tokens en 3 de cada 4 capas, capa global cada 4) y una longitud de contexto de 4.096 tokens. Su vocabulario es de 65.536 tokens con BPE a nivel de byte, diseñado específicamente para preservar los sufijos turcos tras apóstrofo. Con 9,63B tokens de preentrenamiento y unos 140K diálogos de SFT, está pensado para experimentación, investigación y ajuste fino específico, no como sustituto de asistentes generales de gran escala.

Su relevancia radica en ser un modelo pequeño y rápido que se ejecuta cómodamente en la CPU de un portátil (aproximadamente 30 tokens por segundo en float32), con exportación ONNX int8 para demostraciones en navegador y licencia Apache-2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (local deslizante + global), pre-norm |
| Parámetros totales | 338,1M (271,0M cuerpo transformer + 67,1M embeddings atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | bfloat16 (pesos originales), int8 (exportación ONNX con KV cache) |
| Idiomas soportados | Turco, inglés (más algo de código y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), ONNX (int8) |

## Arquitectura y entrenamiento
La arquitectura consta de 24 capas decoder con pre-norm, tamaño oculto de 1024, feed-forward SwiGLU de 2816 y RMSNorm. Usa atención de consulta agrupada (GQA) con 16 cabezas de consulta, 4 cabezas clave/valor y dimensión de cabeza 64. La atención es híbrida: 3 de cada 4 capas emplean una ventana local deslizante de 1.024 tokens y cada cuarta capa es global, lo que mantiene acotada la mayor parte de la caché KV en entradas largas. Incluye QK-norm, una puerta de salida sigmoide por cabeza en la atención, RoPE con base 10.000 en capas locales y 1.000.000 en capas globales, embeddings de entrada/salida atados y soft-capping de logits con tanh (30).

El tokenizador es un BPE a nivel de byte entrenado sobre la mezcla de preentrenamiento: los dígitos se separan uno a uno, el texto se normaliza en NFC y se omiten intencionadamente las reglas de contracción inglesas para conservar los sufijos turcos tras apóstrofo. La fertilidad medida es de aproximadamente 1,53 tokens por palabra turca y 1,29 por palabra inglesa.

El preentrenamiento consumió 9,63B tokens en 18.360 pasos de 524.288 tokens (128 secuencias de 4.096), con schedule de learning rate warmup-stable-decay, en bfloat16 y sobre un único chip Google Cloud TPU (Colab TPU v6e-1 y v5e-1). La mezcla fue 35% web turca, 45% web inglesa, 13% código y 7% matemáticas. El SFT se realizó durante 2 épocas, 1.604 pasos de 32 secuencias empaquetadas de 2.048 tokens (unos 105M tokens procesados, 70M de ellos tokens de respuesta), con la pérdida calculada solo sobre las respuestas del asistente. La pérdida de respuesta en validación bajó de 2,43 (modelo base) a 1,91, decreciendo en cada evaluación sin señales de sobreajuste, en 75 minutos sobre una TPU v5e-1.

## Capacidades
- Generación de texto conversacional en turco e inglés con plantilla de chat propia (`<|im_start|>user` / `<|im_start|>assistant`).
- Razonamiento básico y respuesta a preguntas factuales sencillas.
- Generación de código y matemáticas a nivel básico (13% y 7% de la mezcla de preentrenamiento, respectivamente).
- Corrección de premisas falsas y respuestas de "no lo sé" mediante un conjunto de honestidad específico (340 ejemplos x5).
- Identidad de modelo definida mediante un conjunto de identidad específico (120 ejemplos x25).
- Soporte de conversaciones multi-turno mediante `model.chat(...)` con lista de mensajes `{"role", "content"}`.
- Decodificación con penalización de repetición (1,15) y bloqueo de repeticiones de 4-gramas sobre los tokens generados.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Experimentación e investigación en modelos pequeños desde cero: el modelo permite estudiar el efecto de decisiones de arquitectura (atención híbrida, QK-norm, soft-capping) y de tokenizador en un presupuesto de cómputo de una sola TPU.
- Ajuste fino específico de tarea: su tamaño de 338M parámetros permite reentrenar el modelo completo en hardware modesto para dominios concretos (atención al cliente en turco, clasificación conversacional, extracción de información).
- Asistente conversacional en turco para entornos con recursos limitados: con 4.096 tokens de contexto y ejecución en CPU a unos 30 tokens/s, es viable en portátiles o dispositivos sin GPU.
- Demostraciones en navegador: la exportación ONNX int8 con KV cache (batch 1) permite ejecutar el modelo localmente en el navegador sin enviar datos a un servidor, como en la demo publicada.
- Generación de código y matemáticas básicas en pipelines de bajo coste: adecuado para autocompletado simple o resolución de problemas aritméticos elementales, no para tareas complejas.
- Prototipado de chatbots multi-turno: la plantilla de chat y `model.chat(...)` facilitan la integración rápida en aplicaciones de conversación con historial.
- Evaluación de técnicas de cuantización: la comparación entre bfloat16 y ONNX int8 (pérdida de aproximadamente 0,1% y salidas greedy coincidentes) sirve como caso de estudio de cuantización en modelos pequeños.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: pérdida de respuesta en validación de 2,43 (base) a 1,91 (instruct), y una pérdida de aproximadamente 0,1% al exportar a ONNX int8.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 (338M parámetros x 2 bytes) más la caché KV; alrededor de 0,35 GB en int8.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna; también en CPU de portátil.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura propia en `modeling_eris.py`), ONNX Runtime (exportación int8 con KV cache), y despliegue en navegador mediante la demo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 30 tokens por segundo en CPU de portátil en float32. No se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eris A0 Instruct | 338,1M | 4.096 | tr, en | Apache-2.0 | Hugging Face, ONNX, demo en navegador |
| Eris A0 Base | 338,1M | 4.096 | tr, en | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la única referencia interna es Eris A0 Base, del que deriva mediante SFT.

## Limitaciones y advertencias
- Es un modelo de 338M parámetros pensado para experimentación; el propio autor indica que no sustituye a asistentes generales de gran escala.
- Riesgo de alucinación elevado en conocimiento factual y razonamiento complejo, propio de su tamaño y de sus 9,63B tokens de preentrenamiento.
- Contexto limitado a 4.096 tokens; aunque la atención híbrida acota la caché KV, no amplía la ventana efectiva.
- Cobertura lingüística restringida a turco e inglés, con capacidades limitadas de código y matemáticas.
- Requiere `trust_remote_code=True` para cargar la arquitectura personalizada, lo que implica ejecutar código del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero no se han publicado evaluaciones de seguridad, sesgos ni robustez en producción.
- El conjunto de datos Turkish-LLM-v10-Training requirió eliminar 34.460 de 144.022 filas (transcripciones de tool-call, system prompts embebidos, letras de canciones, respuestas truncadas o vacías y respuestas en inglés a preguntas en turco), lo que puede dejar sesgos residuales en el dominio turco.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que dependan de esas capacidades.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/erenkocakgol/Eris-A0-Instruct
- Modelo base: https://huggingface.co/erenkocakgol/Eris-A0-Base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/erenkocakgol/Eris-A0
- Repositorio GitHub (modelo, evaluación y demo): https://github.com/erenkocakgol/eris-a0
- Perfil del autor: https://huggingface.co/erenkocakgol
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset ogulcanaydogan/Turkish-LLM-v10-Training: https://huggingface.co/datasets/ogulcanaydogan/Turkish-LLM-v10-Training
- Dataset HuggingFaceTB/smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
