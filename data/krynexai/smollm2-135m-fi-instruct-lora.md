# KrynexAI/SmolLM2-135M-FI-Instruct-LoRA

## Resumen

SmolLM2-135M-FI-Instruct-LoRA es un adaptador LoRA para instrucciones en fines de HuggingFaceTB/SmolLM2-135M, publicado por el usuario KrynexAI en Hugging Face. El adaptador se ha entrenado sobre el conjunto de datos jejeso/suomi-instruct-2747, compuesto por 2.747 ejemplos (2.591 de entrenamiento y 156 de evaluación), con una implementación de LoRA en NumPy puro, sin PyTorch. El objetivo es adaptar un modelo base de 135 millones de parámetros al seguimiento de instrucciones y al diálogo conversacional en fines.

El adaptador tiene rango 16 y alpha 32 sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con 4.884.480 parámetros entrenables (3,63% del modelo base). El modelo resultante es extremadamente pequeño y está pensado para entornos con recursos muy limitados, experimentación educativa o despliegue en dispositivos edge, no para tareas de producción que requieran fiabilidad.

Es relevante como ejemplo de fine-tuning de bajo coste sobre un modelo de 135M y como demostración de entrenamiento LoRA sin frameworks de deep learning convencionales. La licencia Apache 2.0 facilita su reutilización, aunque las capacidades reales están muy acotadas por el tamaño del modelo y la escasez de datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M) con adaptador LoRA |
| Parámetros totales | 135M en el modelo base; 4.884.480 parámetros entrenables en el adaptador (3,63%) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento; la longitud máxima del modelo base no se indica en la información disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en float32) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador en adapter_model.safetensors, float32) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango r=16 y alpha=32 en los módulos de atención (q_proj, k_proj, v_proj, o_proj) y de la MLP (gate_proj, up_proj, down_proj). El entrenamiento se realizó en NumPy puro, sin PyTorch, lo que constituye la innovación técnica más destacable del proyecto.

Los datos de entrenamiento provienen del dataset jejeso/suomi-instruct-2747 (2.591 ejemplos de entrenamiento y 156 de evaluación). Se entrenó durante 1 época, con 1.296 pasos de optimizador, tasa de aprendizaje máxima de 1,5e-3 con warmup y decaimiento coseno, y una longitud de contexto de 256 tokens. La pérdida se calculó únicamente sobre los tokens de respuesta del asistente, incluyendo el token de fin de turno. La pérdida de evaluación final fue de 1,8523. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de texto y diálogo conversacional en finés siguiendo el formato ChatML de SmolLM2.
- Seguimiento básico de instrucciones en finés, entrenado sobre 2.591 ejemplos.
- Respuestas a preguntas simples, incluyendo aritmética elemental en algunos casos (el ejemplo de la model card muestra 17 + 25 = 42).
- Soporte de mensajes de sistema mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al finés; no se documenta soporte de otros idiomas.

## Casos de uso

- Experimentación educativa con LoRA: el adaptador sirve para estudiar cómo se aplica LoRA sobre un modelo de 135M y cómo se entrena sin PyTorch, usando el código de ejemplo con Transformers y PEFT.
- Prototipado de asistentes conversacionales en finés en entornos de muy bajos recursos: el modelo cabe en CPU y en GPUs de gama baja, lo que permite probar pipelines de chat con plantilla ChatML antes de escalar a modelos mayores.
- Despliegue en dispositivos edge o embebidos: con 135M de parámetros, el modelo puede ejecutarse en hardware limitado para tareas de generación de texto muy acotadas.
- Evaluación de conjuntos de datos de instrucciones en finés: el modelo permite medir cualitativamente la calidad de jejeso/suomi-instruct-2747 mediante la pérdida de evaluación (1,8523) y muestras greedy.
- Generación de respuestas cortas en fines para prototipos de chat: útil para validar plantillas ChatML y flujos de mensajes de sistema antes de integrar modelos más capaces.
- Base para fine-tuning adicional: al ser un adaptador LoRA con licencia Apache 2.0, puede servir como punto de partida para experimentos de ajuste con más datos o mayor rango.
- Demostración en espacios de Hugging Face: el autor publica una demo (jejeso/finnish-numpy-lm) que ilustra el funcionamiento del modelo en un entorno interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta la pérdida de evaluación (1,8523) y algunas muestras greedy cualitativas. En ellas se observa que el modelo responde correctamente a "Paljonko on 17 + 25?" con "17 + 25 = 42", pero falla en preguntas factuales como "Mikä on Suomen pääkaupunki?", donde genera texto repetitivo e incorrecto ("Suomen pääkaupunki on Suomen kuuluu. Se on Suomen kuuluu on Suomen kuuluu."). No hay datos de MMLU, HumanEval, GSM8K ni de comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 135M de parámetros; en float32 ocupa aproximadamente 540 MB, y en float16 o bfloat16 alrededor de 270 MB. El adaptador LoRA añade unos 4,88M de parámetros (unos 19,5 MB en float32). No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer puede ejecutar el modelo; no se especifican modelos concretos en la información disponible. Por tamaño, cabría en RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 135M de parámetros.
- Opciones de despliegue: el ejemplo oficial usa Transformers + PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible. El formato de pesos es safetensors, por lo que la integración con llama.cpp requeriría conversión a GGUF no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-FI-Instruct-LoRA | 135M base + 4,88M adaptador | 256 tokens en entrenamiento | Finés | Apache 2.0 | Hugging Face (adaptador LoRA) |
| HuggingFaceTB/SmolLM2-135M | 135M | No disponible en esta ficha | Inglés principalmente | Apache 2.0 | Hugging Face |
| jejeso/SmolLM2-135M-FI-Instruct | 135M (modelo fusionado) | No disponible en esta ficha | Finés | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks para establecer comparativas de rendimiento con alternativas. La diferencia principal frente al modelo base es la adaptación al finés y al formato instructivo; frente a la versión fusionada de jejeso, este repositorio distribuye el adaptador LoRA por separado, lo que requiere PEFT para su uso.

## Limitaciones y advertencias

- El modelo es muy pequeño (135M de parámetros) y los datos de entrenamiento son escasos (2.591 ejemplos), por lo que las respuestas pueden ser repetitivas, incorrectas o excesivamente conservadoras.
- Riesgo alto de alucinación: la model card muestra respuestas incorrectas y repetitivas en preguntas factuales simples, como el ejemplo sobre la capital de Finlandia.
- No conoce eventos actuales ni puede calcular o programar de forma fiable fuera de los datos de entrenamiento.
- Puede reproducir datos de entrenamiento o inventar información; el propio autor advierte de que no debe usarse para decisiones importantes.
- Longitud de contexto de entrenamiento limitada a 256 tokens, lo que restringe conversaciones multi-turno largas.
- Idioma limitado al finés; no se documenta soporte de castellano ni de otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base también es Apache 2.0 y debe respetarse su atribución.
- Al ser un adaptador LoRA, requiere el modelo base HuggingFaceTB/SmolLM2-135M y la librería PEFT para su uso, salvo que se fusione con merge_and_unload.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/KrynexAI/SmolLM2-135M-FI-Instruct-LoRA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Modelo fusionado: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Demo: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
