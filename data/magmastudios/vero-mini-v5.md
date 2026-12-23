# MagmaStudios/VERO-Mini-V5

## Resumen

VERO-Mini-V5 es un modelo de chat de 8B parámetros desarrollado por Magma Studios, obtenido mediante fine-tuning con LoRA sobre Qwen/Qwen3-8B. Está diseñado para conversación bilingüe español-inglés, razonamiento matemático paso a paso y generación y depuración de código. Forma parte de la familia VERO, donde ocupa el escalón superior en capacidad frente a VERO-Coder (7B), VERO-Mini-V4-Expanded (3B) y VERO-Mini-V3 (1.5B).

El modelo se entrenó con QLoRA 4-bit sobre un dataset propio de 16.808 conversaciones (16.472 de entrenamiento y 336 de validación), con 600 pasos de entrenamiento y una pérdida final de 0,72 en una Google Colab T4. El adaptador LoRA (r=32, α=64) se fusionó en los pesos publicados en formato safetensors, y la ventana de contexto es de 4.096 tokens de posición, aunque el entrenamiento se realizó con longitud máxima de 1.024 tokens.

Su relevancia radica en ser un fine-tuning accesible y reproducible (entrenado en hardware gratuito) con licencia Apache 2.0, orientado específicamente al español y con resultados de evaluación publicados en GSM8K y MATH-500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B base), LoRA fusionado |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de posición (entrenado con 1.024) |
| Tipos de cuantizacion | bf16 (pesos publicados); QLoRA 4-bit nf4 usada en entrenamiento y evaluación |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards); adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8B parámetros, y se afina mediante LoRA con rango 32, alfa 64 y dropout 0,05 sobre las siete proyecciones (q, k, v, o, gate, up, down), lo que supone 87,3 M parámetros entrenables (1,05 % del total). El entrenamiento se realizó con QLoRA 4-bit nf4 con doble cuantización para caber en una GPU T4 de 15 GB, durante 600 pasos con batch efectivo 16 (2 × 8), longitud máxima de 1.024 tokens, learning rate 1e-4 con schedule coseno y 3 % de warmup. La pérdida final fue de 0,72 en 74 minutos de entrenamiento.

El dataset de entrenamiento contiene 16.808 conversaciones en formato de mensajes: 5.774 de matemáticas y razonamiento (problemas resueltos paso a paso con respuesta en formato `#### N`), 5.717 de código y web (Python, JavaScript, HTML/CSS, depuración) y 5.317 de chat bilingüe ES/EN. La composición por idioma es mayoritariamente inglesa (14.048 filas) frente a 2.760 en español. Se deduplicó contra el split de evaluación de matemáticas del benchmark usado (coincidencia exacta, normalizada y por shingles de 8 palabras) para evitar contaminación. El adaptador se fusionó en los pesos y se publicó en shards safetensors estándar.

## Capacidades

- Generación de texto y conversación multi-turno en español e inglés.
- Razonamiento matemático paso a paso, con cierre en formato `#### respuesta` (ocasionalmente `\boxed{}`).
- Generación y depuración de código en Python, JavaScript, HTML y CSS.
- Seguimiento de instrucciones y formato de chat mediante plantilla de conversación de Qwen3.
- Identidad propia declarada (sabe que es VERO-Mini-V5).
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Capacidad de web (generación de páginas completas según el dataset de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente de chat bilingüe ES/EN: el modelo gestiona conversaciones multi-turno en español e inglés con una ventana de 4.096 tokens, adecuado para atención al usuario en entornos hispanohablantes donde se requiere alternar idiomas.
- Resolución de problemas matemáticos educativos: con entrenamiento específico en razonamiento paso a paso y evaluación de 85,29 en GSM8K, puede usarse en plataformas de tutoría que necesitan mostrar el desarrollo de la solución y no solo el resultado.
- Generación de código en pipelines de desarrollo: produce y depura código Python, JavaScript, HTML y CSS, integrable en asistentes de IDE o herramientas de revisión de código.
- Generación de páginas web completas: el dataset incluye HTML/CSS, por lo que puede emplearse para prototipado rápido de páginas estáticas a partir de descripciones en lenguaje natural.
- Fine-tuning posterior como base: al publicarse el adaptador LoRA en `lora_adapter/` y los pesos fusionados, sirve como punto de partida para ajustes específicos de dominio con recursos limitados (el entrenamiento original cupo en una T4).
- Despliegue en entornos con GPU de gama media: con cuantización 4-bit nf4 el modelo cabe en 15 GB de VRAM, lo que permite servir chat y matemáticas en una T4 o GPU consumer de gama alta.
- Evaluación reproducible de razonamiento matemático: los benchmarks publicados (GSM8K y MATH-500) permiten usar el modelo como referencia en estudios comparativos de fine-tuning en español.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K (test, 1.319 muestras) | 85,29 exact-match (flexible-extract) / 84,84 strict-match | 5-shot CoT, decodificación greedy, medido sobre copia 4-bit |
| MATH-500 (500 problemas) | 63,20 % (316/500) exact-match con equivalencia simbólica | 0-shot, greedy, `enable_thinking=False`, máx. 1.536 tokens, 4-bit nf4, `math_verify` 0.9.0 |

Desglose de MATH-500 por nivel: nivel 1: 36/43 (83,7 %); nivel 2: 73/90 (81,1 %); nivel 3: 79/105 (75,2 %); nivel 4: 77/128 (60,2 %); nivel 5: 51/134 (38,1 %). Por materia: Algebra 103/124 (83,1 %); Counting & Probability 23/38 (60,5 %); Geometry 18/41 (43 %); el resto de materias no está disponible en la información proporcionada. 28 respuestas se cortaron en el límite de 1.536 tokens y 29 terminaron sin marca de respuesta.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15-16 GB en 4-bit nf4 (el entrenamiento y la evaluación se realizaron en una T4 de 15 GB); en bf16 se requiere aproximadamente 16-18 GB para los pesos más overhead de inferencia.
- GPU recomendadas: NVIDIA T4 (15 GB) en 4-bit; RTX 4090 (24 GB) en bf16 o 4-bit con margen; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, en 4-bit cabe en una T4; en bf16 cabe en RTX 4090, RTX 3090 (24 GB) o superiores.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); no se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VERO-Mini-V5 | 8B | 4.096 tokens | Apache 2.0 | Fine-tuning de Qwen3-8B; GSM8K 85,29; MATH-500 63,20 % |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | Apache 2.0 | Modelo base del que deriva VERO-Mini-V5 |
| VERO-Coder | 7B | no disponible | no disponible | Mismo autor; orientado a código puro |
| VERO-Mini-V4-Expanded | 3B | no disponible | no disponible | Mismo autor; versión más ligera |

## Limitaciones y advertencias

- Ventana de contexto efectiva limitada: 4.096 tokens de posición, y el entrenamiento se realizó con 1.024 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Desequilibrio de idiomas en entrenamiento: 14.048 filas en inglés frente a 2.760 en español, lo que puede afectar la calidad relativa en español.
- Riesgo de alucinación inherente a modelos de 8B; no se documentan mecanismos de mitigación.
- En MATH-500, el 38,1 % de acierto en nivel 5 y el 43 % en geometría indican debilidad en problemas matemáticos avanzados; 28 respuestas se truncaron en el límite de tokens.
- El modelo se entrenó con 600 pasos, lo que sugiere un ajuste moderado sobre la base; no se documenta RLHF ni DPO.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines agénticos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios términos que deben verificarse.
- No se documentan sesgos conocidos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Mini-V5
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Mini-V5-Dataset
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Mini-V5/tree/main/lora_adapter
- Space en vivo: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Perfil del autor: https://huggingface.co/MagmaStudios
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
