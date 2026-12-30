# jejeso/SmolLM2-135M-FI-Instruct

## Resumen

SmolLM2-135M-FI-Instruct es un ajuste fino por instrucciones en finés del modelo base HuggingFaceTB/SmolLM2-135M, publicado por el usuario jejeso. El ajuste se realizó con LoRA (r = 16, alpha = 32) sobre todos los módulos de proyección lineal, y el adaptador resultante se fusionó con los pesos base, que se almacenan en bfloat16. El objetivo es un asistente conversacional muy pequeño que responda en finés siguiendo el formato ChatML de SmolLM2.

El modelo resuelve un caso de uso muy concreto: demostrar que es posible ajustar instrucciones en finés con recursos mínimos, incluyendo un entrenamiento LoRA implementado íntegramente en NumPy sin PyTorch. La relevancia actual es experimental y educativa: con apenas 135 millones de parámetros apenas cubre tareas simples de conversación, aritmética elemental y traducción de frases cortas.

La ventana de contexto durante el entrenamiento fue de 256 tokens, aunque el modelo base soporta hasta 8192. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), 30 capas, dimensión oculta 576 |
| Parámetros totales | 135M (según la model card; el recuento no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; el modelo base soporta 8192 |
| Tipos de cuantización | No disponible (pesos en bfloat16; el repositorio incluye pesos safetensors) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo fusionado) y adaptador LoRA en la carpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia SmolLM2 con 30 capas y dimensión oculta 576. El ajuste fino se aplicó mediante LoRA con r = 16 y alpha = 32 sobre todos los módulos de proyección lineal, con 4.884.480 parámetros entrenables (el 3,63 % del modelo base). La implementación de LoRA es una versión pura en NumPy, sin PyTorch, y el adaptador se fusionó posteriormente con los pesos base en bfloat16.

El entrenamiento usó el conjunto `jejeso/suomi-instruct-2747`, con 2.747 ejemplos (2.591 de entrenamiento y 156 de evaluación) repartidos en 12 categorías (small talk, conocimiento general, matemáticas, traducción, escritura, how-to cotidiano, código, procesamiento de texto, conversación multi-turno, seguridad, listas y roleplay). Se realizó una sola época con tasa de aprendizaje máxima de 1,5e-3 con warmup y decaimiento coseno, 1.296 pasos del optimizador y un tiempo de entrenamiento aproximado de 463,7 minutos. La pérdida se calculó únicamente sobre las respuestas del asistente, incluyendo el token de fin de turno. La pérdida de evaluación final fue de 1,8523 y la de entrenamiento, de 0,1484.

## Capacidades

- Generación de texto conversacional en finés con formato ChatML.
- Seguimiento de instrucciones sencillas: preguntas directas y frases cortas.
- Aritmética elemental: en la partición de evaluación acierta sumas como 17 + 25 = 42.
- Traducción de frases muy cortas, con calidad limitada.
- Conversación multi-turno a nivel básico (la categoría de conversación es la segunda más pequeña del conjunto de datos, con 33 ejemplos).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Demostración educativa de ajuste fino con LoRA en NumPy: el repositorio incluye el adaptador y la receta completa, lo que permite reproducir el proceso sin PyTorch y estudiar el efecto de LoRA en un modelo pequeño.
- Asistente de chat en finés para entornos de recursos muy limitados: puede desplegarse en CPU o en una GPU modesta para conversar sobre temas generales, siempre con respuestas breves y verificables.
- Generación de respuestas plantilla en finés: útil para prototipos de chatbots en los que solo se requieren saludos, preguntas frecuentes o respuestas cortas.
- Clasificación y etiquetado de texto sencillo en finés: tareas de listas o procesamiento de texto con prompts cortos.
- Ejercicios de aritmética de un paso: el modelo acierta sumas simples, por lo que puede servir como ejemplo didáctico de razonamiento numérico elemental.
- Evaluación comparativa de modelos pequeños: puede usarse como línea base para medir técnicas de cuantización, destilación o nuevos métodos de ajuste en modelos de 135M.
- Pruebas de formato ChatML y plantillas de conversación: permite validar pipelines de inferencia y tokenización con el formato de SmolLM2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdida de evaluación (1,8523), pérdida final de entrenamiento (0,1484) y ejemplos cualitativos de la partición de evaluación en modo greedy, sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB; con pesos en bfloat16 la inferencia requiere en torno a 0,5-1 GB, y en cuantización de 4 bits podría bajar de 0,5 GB.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer con más de 2 GB de VRAM es suficiente, e incluso puede ejecutarse en CPU.
- Cabe en tarjetas consumer como la RTX 4090, la RTX 3060 o cualquier iGPU con memoria compartida.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM`, PEFT para cargar el adaptador LoRA, y conversión a GGUF para llama.cpp u Ollama (no documentada en la model card, pero viable por el formato de pesos).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| SmolLM2-135M-FI-Instruct | 135M | 256 en entrenamiento (base 8192) | Finés | Apache 2.0 | No disponible |
| SmolLM2-135M-Instruct (HuggingFaceTB) | 135M | 8192 | Multilingüe (inglés principal) | Apache 2.0 | Benchmarks oficiales del modelo base |
| SmolLM2-360M-Instruct (HuggingFaceTB) | 360M | 8192 | Multilingüe (inglés principal) | Apache 2.0 | Benchmarks oficiales del modelo base |

La comparativa con modelos ajustados específicamente en finés de tamaño comparable no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido (135M parámetros): la model card advierte de errores factuales y repeticiones; los ejemplos de evaluación muestran respuestas incoherentes o bucles en preguntas de conocimiento y escritura.
- Conocimiento limitado y desactualizado: no debe usarse para hechos verificables sin comprobación externa.
- Ventana de contexto efectiva de 256 tokens durante el entrenamiento; conversaciones y prompts deben ser muy cortos.
- No es adecuado para decisiones críticas (médicas, legales o financieras).
- El conjunto de datos de evaluación es muy pequeño (156 ejemplos), por lo que las métricas reportadas tienen poca significancia estadística.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento real no está validado para producción.
- El recuento de parámetros del repositorio está marcado como no verificado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Adaptador LoRA separado: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct-LoRA
- Dataset de instrucciones: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Partición de evaluación: https://huggingface.co/datasets/jejeso/suomi-instruct-eval-156
- Demo: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
