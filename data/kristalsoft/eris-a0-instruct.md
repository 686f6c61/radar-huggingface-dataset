# kristalsoft/Eris-A0-Instruct

## Resumen

Eris A0 Instruct es un modelo de lenguaje conversacional de 338 millones de parámetros desarrollado desde cero por Kristalsoft (Eren Koçakgöl). Se trata de la versión ajustada por instrucciones del modelo base Eris A0 Base, e incluye tokenizador propio, arquitectura propia y un entrenamiento de preentrenamiento completo seguido de un ajuste supervisado (SFT). Su objetivo es ofrecer un modelo pequeño, rápido y ejecutable en CPU de portátil, orientado a experimentación, investigación y fine-tuning específico de tarea, no como sustituto de asistentes generales de gran tamaño.

El modelo emplea una arquitectura transformer decoder-only de 24 capas con atención de consultas agrupadas (GQA) y atención híbrida: tres de cada cuatro capas usan ventana local deslizante de 1.024 tokens y cada cuarta capa es global, lo que acota buena parte de la caché KV en entradas largas. El contexto máximo es de 4.096 tokens y el vocabulario de 65.536 tokens con BPE a nivel de byte entrenado específicamente para turco e inglés.

Es relevante ahora porque demuestra que es posible entrenar un modelo bilingüe turco-inglés funcional con recursos muy limitados (un único chip TPU de Google Cloud) y publicarlo con licencia Apache-2.0, incluyendo exportación ONNX int8 para inferencia en navegador. La ficha se basa exclusivamente en la información publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, 24 capas, atención híbrida local/global, GQA, SwiGLU, RMSNorm |
| Parametros totales | 338,1 M (271,0 M cuerpo transformer + 67,1 M embedding atado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | ONNX int8 (exportación oficial con caché KV); bfloat16 en safetensors; cuantizaciones GGUF no disponibles |
| Idiomas soportados | Turco, inglés (además de algo de código y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), ONNX (int8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 24 capas pre-norm, tamaño oculto 1024 y feed-forward SwiGLU de dimensión 2816. La atención usa GQA con 16 cabezas de consulta, 4 cabezas de clave/valor y dimensión de cabeza 64. La innovación principal es la atención híbrida: 3 de cada 4 capas emplean una ventana local deslizante de 1.024 tokens y cada cuarta capa es global, manteniendo acotada la mayor parte de la caché KV. Incorpora QK-norm, una puerta sigmoide de salida por cabeza de atención, RoPE con base 10.000 en capas locales y 1.000.000 en capas globales, embeddings de entrada/salida atados y soft-capping de logits con tanh (30). El tokenizador es BPE a nivel de byte con 65.536 tokens, normalización NFC, dígitos separados uno a uno y sin reglas de contracción inglesas para preservar sufijos turcos tras apóstrofo; la fertilidad medida es de aproximadamente 1,53 tokens por palabra turca y 1,29 por palabra inglesa.

El preentrenamiento consumió 9.630 millones de tokens en 18.360 pasos de 524.288 tokens (128 secuencias de 4.096 tokens), con schedule de learning rate warmup-stable-decay, en bfloat16 y sobre un único chip TPU de Google Cloud (Colab TPU v6e-1 y v5e-1). La mezcla de tokens fue 35% web turca, 45% web inglesa, 13% código y 7% matemáticas. El ajuste supervisado se realizó durante 2 épocas, 1.604 pasos de 32 secuencias empaquetadas de 2.048 tokens (unos 105 M de tokens procesados, 70 M de ellos tokens de respuesta), calculando la pérdida solo sobre las respuestas del asistente. La pérdida de respuesta en validación bajó de 2,43 (modelo base) a 1,91, decreciendo en cada evaluación sin señales de sobreajuste, y el entrenamiento tardó 75 minutos en una TPU v5e-1. Los datos de SFT (unas 140.000 conversaciones tras limpieza) provienen de aya_dataset (turco, 4.046 ejemplos), Turkish-LLM-v10-Training (109.562 tras eliminar 34.460 filas), smol-smoltalk (25.000 en inglés), un conjunto de honestidad de 340 ejemplos multiplicado por 5 y un conjunto de identidad de 120 ejemplos multiplicado por 25, todos Apache-2.0.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Razonamiento básico y respuesta a preguntas factuales (por ejemplo, capitales, definiciones científicas).
- Generación de código y matemáticas a nivel básico, según la mezcla de preentrenamiento (13% código, 7% matemáticas).
- Formato de chat con etiquetas de plantilla propias (`<|im_start|>` y `<|im_end|>`), con parada de generación en el token de fin.
- Método `model.chat()` que acepta cadena o lista de mensajes con roles y aplica penalización de repetición (1.15) y bloqueo de repetición de 4-gramas solo sobre tokens generados.
- Conjunto de honestidad entrenado para corrección de premisas falsas y respuestas de "no lo sé".
- Conjunto de identidad entrenado para conocer quién es el modelo y quién lo creó.
- Exportación ONNX int8 con caché KV para inferencia en navegador (demo local sin envío a servidor).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Experimentación e investigación en modelos pequeños desde cero: sirve como referencia reproducible para estudiar tokenizadores propios, atención híbrida y schedules de entrenamiento en un único chip TPU, dado que el autor publica código de modelo, evaluación y demo en GitHub.
- Fine-tuning específico de tarea en turco: al ser un modelo de 338 M con licencia Apache-2.0, se puede reentrenar en dominios concretos (atención al cliente, clasificación, extracción) con coste de cómputo muy bajo.
- Asistente conversacional ligero en CPU: con unos 30 tokens por segundo en float32 en CPU de portátil, es adecuado para prototipos de chat que deban ejecutarse sin GPU.
- Despliegue en navegador: la exportación ONNX int8 con caché KV permite una demo local que no envía datos a ningún servidor, útil para demostraciones de privacidad.
- Corrección de premisas falsas y respuestas de abstención: el conjunto de honestidad lo hace apropiado para tareas donde se requiere que el modelo reconozca desconocimiento en lugar de inventar.
- Generación de texto bilingüe turco-inglés en entornos con recursos limitados: útil para resúmenes, paráfrasis o borradores en ambas lenguas.
- Base para destilación o comparación de arquitecturas: su tamaño y su arquitectura documentada permiten usarlo como línea base en estudios de eficiencia de atención local/global.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de respuesta en validación de 1,91 tras SFT (frente a 2,43 del modelo base), aproximadamente 30 tokens por segundo en CPU de portátil en float32 y un incremento de pérdida de en torno al 0,1% en la exportación ONNX int8 respecto a PyTorch, con salidas greedy coincidentes.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,7 GB para los pesos (338 M parámetros), más la caché KV, que es reducida gracias a la ventana local de 1.024 tokens en la mayoría de capas.
- VRAM estimada en ONNX int8: aproximadamente 0,35 GB para los pesos, más caché KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo está pensado para ejecutarse incluso sin GPU. No se documentan requisitos mínimos de GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de memoria, y también en CPU de portátil.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura propia), ONNX Runtime para la exportación int8, y la demo en Hugging Face Spaces. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 30 tokens por segundo en CPU de portátil en float32, según el autor. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Eris A0 Instruct | 338 M | 4.096 | Turco, inglés | Apache-2.0 | Entrenado desde cero, tokenizador y arquitectura propios, exportación ONNX int8 |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada |

No se han publicado comparaciones con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Modelo pequeño (338 M) pensado para experimentación, no como sustituto de asistentes generales de gran tamaño; su calidad en tareas complejas será limitada.
- Riesgo de alucinación inherente a modelos de este tamaño; el conjunto de honestidad mitiga parcialmente las premisas falsas, pero no lo elimina.
- Contexto limitado a 4.096 tokens; aunque la atención híbrida acota la caché KV, no amplía la ventana efectiva.
- Idiomas limitados a turco e inglés, con capacidades de código y matemáticas básicas; no se garantiza un rendimiento multilingüe fuera de esos idiomas.
- Requiere `trust_remote_code=True` por el uso de arquitectura propia (`modeling_eris.py`), lo que implica ejecutar código del autor; conviene revisarlo antes de desplegar.
- La licencia Apache-2.0 permite uso comercial, pero los datos de SFT y los conjuntos de identidad y honestidad también son Apache-2.0 según el autor; no se documentan restricciones adicionales.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- El rendimiento reportado (30 tokens/s) corresponde a CPU en float32; no hay cifras publicadas para GPU ni para producción a escala.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kristalsoft/Eris-A0-Instruct
- Modelo base: https://huggingface.co/kristalsoft/Eris-A0-Base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kristalsoft/Eris-A0
- Código fuente (modelo, evaluación, demo): https://github.com/kristalsoft-software/eris-a0
- Perfil del autor: https://huggingface.co/kristalsoft
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Turkish-LLM-v10-Training: https://huggingface.co/datasets/ogulcanaydogan/Turkish-LLM-v10-Training
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
