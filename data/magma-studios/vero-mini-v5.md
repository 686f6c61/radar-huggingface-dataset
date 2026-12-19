# Magma-Studios/VERO-Mini-V5

## Resumen

VERO-Mini-V5 es un modelo de generacion de texto de 8.000 millones de parametros desarrollado por Magma Studios, obtenido mediante fine-tuning con QLoRA 4-bit sobre el modelo base Qwen/Qwen3-8B. Forma parte de la familia VERO AI y esta orientado a chat conversacional bilingue (espanol e ingles), razonamiento matematico paso a paso y generacion y depuracion de codigo.

El modelo se entreno sobre un dataset propio de 16.808 conversaciones (16.472 de entrenamiento y 336 de validacion) repartidas en tres bloques: matematicas y razonamiento (5.774 filas), codigo y web (5.717 filas) y chat bilingue (5.317 filas). El adaptador LoRA se fusiono en los pesos y se publica en formato safetensors estandar, con licencia Apache 2.0.

Su relevancia radica en que demuestra que es posible obtener un modelo de chat bilingue competitivo con recursos muy limitados: el entrenamiento completo se realizo en una GPU Google Colab T4 de 15 GB en 74 minutos, con 600 pasos y una perdida final de 0,72. La ventana de contexto declarada es de 4.096 tokens de posicion, aunque el entrenamiento se hizo con 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B, con adaptador LoRA fusionado) |
| Parametros totales | 8B (87,3 M parametros entrenables en el LoRA, 1,05 % del total) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de posicion (entrenado con 1.024 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el entrenamiento uso 4-bit nf4 con doble cuantizacion) |
| Idiomas soportados | Espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards estandar), con adaptador LoRA incluido en `lora_adapter/` |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repositorio | 17,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

VERO-Mini-V5 parte del modelo base Qwen/Qwen3-8B, cargado en 4-bit nf4 con doble cuantizacion para caber en una GPU T4 de 15 GB. Sobre esa base se aplico un adaptador LoRA con rango 32, alpha 64 y dropout 0,05, cubriendo las siete proyecciones (q, k, v, o, gate, up, down), lo que supone 87,3 millones de parametros entrenables, un 1,05 % del total. El adaptador se fusiono posteriormente en los pesos y se publico en shards safetensors estandar, ademas de conservarse en `lora_adapter/`.

El entrenamiento consistio en 600 pasos con batch efectivo de 16 (2 x 8), longitud maxima de 1.024 tokens, tasa de aprendizaje 1e-4 con schedule coseno y un 3 % de warmup, completandose en 74 minutos sobre una T4 con una perdida final de 0,72. El dataset contiene 16.808 conversaciones en formato de mensajes: 5.774 de matematicas y razonamiento con respuestas paso a paso, 5.717 de codigo y web (Python, JavaScript, HTML/CSS, depuracion) y 5.317 de chat bilingue e identidad. Por idioma, 14.048 filas estan en ingles y 2.760 en espanol. Antes del entrenamiento se deduplico el dataset contra el split de evaluacion de matematicas del benchmark utilizado (coincidencia exacta, normalizada y por shingles de 8 palabras), de modo que cero filas del test llegaron al entrenamiento.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con soporte de conversaciones multi-turno en formato de mensajes.
- Razonamiento matematico paso a paso, con salida estructurada en forma de respuesta `#### N`.
- Generacion, explicacion y depuracion de codigo en Python, JavaScript, HTML y CSS, incluyendo paginas web completas.
- Seguimiento de instrucciones y control de formato en las respuestas.
- Identidad propia: el modelo conoce su nombre y su pertenencia a la familia VERO-Mini-V5.
- Compatibilidad con plantilla de chat de transformers (`apply_chat_template`) y con el parametro `enable_thinking=False` heredado de la base Qwen3.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente de chat bilingue ES/EN: el modelo puede gestionar conversaciones multi-turno en espanol e ingles con un contexto de hasta 4.096 tokens, adecuado para atencion al cliente o asistentes internos que operen en ambos idiomas.
- Tutor de matematicas paso a paso: su entrenamiento especifico en 5.774 problemas resueltos con respuesta estructurada lo hace util para explicar procedimientos aritmeticos y algebraicos de forma didactica, verificable por la marca `#### N`.
- Generacion de codigo en flujos de desarrollo: puede escribir fragmentos de Python, JavaScript y HTML/CSS y ayudar en tareas de depuracion, integrándose en editores o scripts de asistencia local.
- Creacion de paginas web basicas: el bloque de 5.717 ejemplos de codigo y web incluye paginas completas, por lo que el modelo puede generar prototipos HTML/CSS funcionales a partir de una descripcion.
- Despliegue en entornos con recursos limitados: al estar basado en un modelo de 8B con pesos safetensors y licencia Apache 2.0, puede servirse en una unica GPU consumer o en infraestructura modestas mediante vLLM, llama.cpp u Ollama.
- Chatbot de identidad controlada: el bloque de identidad propio permite usar el modelo en aplicaciones donde se requiera una personalidad y un nombre de marca definidos, sin necesidad de prompts de sistema extensos.
- Evaluacion comparativa de modelos bilingues: su dataset publico y su resultado en GSM8K lo convierten en un punto de referencia para experimentos de fine-tuning con QLoRA en espanol.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| GSM8K | exact-match (flexible-extract) | 85,29 | test, 1.319 muestras, 5-shot CoT, decodificacion greedy |
| GSM8K | strict-match | 84,84 | test, 1.319 muestras, 5-shot CoT, decodificacion greedy |

Los resultados se midieron sobre la copia 4-bit publicada en su momento (`MagmaStudios/VERO-Mini-V5-4bit`, retirada del Hub el 16 de diciembre). Segun la model card, los pesos bf16 actuales dan las mismas respuestas. No se han publicado resultados de otros benchmarks (MMLU, HumanEval y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los pesos de 8B mas overhead de activaciones y KV cache; con contexto de 4.096 tokens la KV cache anade una cantidad adicional no cuantificada en la informacion disponible.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 5-6 GB para los pesos, mas overhead; no se proporcionan cifras oficiales de cuantizacion publicada.
- GPU recomendadas: A100, H100 o L40S para produccion en bf16; RTX 4090 (24 GB) cabe en bf16 para contextos moderados.
- GPU consumer: cabe en una RTX 4090 en bf16 y en GPUs de 8-12 GB si se cuantiza a 4-bit; el entrenamiento se realizo en una T4 de 15 GB con QLoRA 4-bit.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama son opciones tecnicas habituales para pesos safetensors/GGUF, aunque no se documentan explicitamente en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Mini-V5 | 8B | 4.096 tokens | 85,29 (flexible-extract) | Apache 2.0 | Hugging Face (MagmaStudios/VERO-Mini-V5) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| VERO-Coder | 7B | No disponible | No disponible | No disponible en la informacion proporcionada | Familia VERO (Magma Studios) |
| VERO-Mini-V4-Expanded | 3B | No disponible | No disponible | No disponible en la informacion proporcionada | Familia VERO (Magma Studios) |

La comparacion con alternativas de la misma categoria (modelos de 7-8B para chat bilingue) no puede completarse con datos verificados en la informacion disponible; solo se dispone de los datos del propio VERO-Mini-V5 y de la existencia de otros modelos de la familia VERO.

## Limitaciones y advertencias

- Ventana de contexto efectiva limitada: aunque se declaran 4.096 tokens de posicion, el entrenamiento se realizo con 1.024 tokens, por lo que el rendimiento en contextos largos puede degradarse.
- Cobertura idiomatica desequilibrada: el dataset tiene 14.048 filas en ingles frente a 2.760 en espanol, lo que puede traducirse en un rendimiento inferior en espanol en tareas complejas.
- Riesgo de alucinacion: como cualquier modelo de 8B, puede generar contenido factual incorrecto; no se documentan mecanismos de mitigacion especificos.
- Sin datos de sesgo: no se han publicado analisis de sesgos en la informacion disponible.
- Capacidades no verificadas: no se documentan tool calling, function calling, agentes multi-paso ni vision; no deben asumirse en produccion.
- Evaluacion limitada: solo se reporta GSM8K; no hay resultados de MMLU, HumanEval ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el dataset mezcla conjuntos publicos con licencias permisivas cuyos creditos estan en la tarjeta del dataset; conviene revisarlos antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion independiente por la comunidad.
- La copia 4-bit utilizada para la evaluacion fue retirada del Hub; los resultados reportados corresponden a esos pesos y no se han vuelto a medir de forma independiente sobre los pesos bf16 actuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magma-Studios/VERO-Mini-V5
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Mini-V5-Dataset
- Space en vivo: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Organizacion Magma Studios: https://huggingface.co/MagmaStudios
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Mini-V5/tree/main/lora_adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
