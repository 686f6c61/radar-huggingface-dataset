# MagmaStudios/VERO-Mini-V5

## Resumen

VERO-Mini-V5 es un modelo de chat de 8.000 millones de parámetros desarrollado por Magma Studios, obtenido mediante un ajuste fino con LoRA (r=32, α=64) fusionado sobre la base Qwen/Qwen3-8B. El modelo está orientado a conversación general bilingüe (español e inglés), resolución de problemas matemáticos paso a paso y generación y depuración de código. Su entrenamiento se realizó con QLoRA en 4 bits sobre un dataset propio de 16.808 ejemplos, lo que permite reproducir el proceso en una GPU de consumo como la T4 de Google Colab.

La relevancia del modelo radica en su enfoque de ajuste con un dataset curado y deduplicado frente al conjunto de evaluación de matemáticas, lo que reduce el riesgo de contaminación en las métricas publicadas. Con una ventana de contexto de 4.096 tokens (entrenado con 1.024) y licencia Apache 2.0, se posiciona como una opción ligera y de código abierto para aplicaciones de chat y asistencia técnica en español, un nicho con menos oferta que el inglés.

El modelo se publica en formato safetensors estándar (el adaptador LoRA está fusionado en los pesos) e incluye el adaptador original en el subdirectorio `lora_adapter/` del repositorio. El repositorio ocupa 20,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-8B) con ajuste LoRA fusionado |
| Parametros totales | 8B (aproximadamente 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de posición (entrenado con 1.024 tokens) |
| Tipos de cuantizacion | No se especifican formatos publicados; el entrenamiento usó QLoRA 4-bit nf4 con doble cuantización |
| Idiomas soportados | Español e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards estándar); adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-8B, un transformer denso de 8.000 millones de parámetros. Sobre esta base se aplicó un ajuste fino con LoRA de rango 32 y α=64, con dropout de 0,05, sobre las siete proyecciones de atención y MLP (`q`, `k`, `v`, `o`, `gate`, `up`, `down`), lo que supone 87,3 millones de parámetros entrenables (el 1,05 % del total). El adaptador resultante se fusionó en los pesos base y se publicó en shards safetensors estándar.

El entrenamiento se llevó a cabo con QLoRA en 4 bits (nf4 con doble cuantización) sobre una GPU T4 de 15 GB, durante 600 pasos con un batch efectivo de 16 (2 × 8), longitud máxima de 1.024 tokens, tasa de aprendizaje de 1e-4 con schedule coseno y un 3 % de warmup. La pérdida final fue de 0,72 en 74 minutos de entrenamiento. El dataset propio consta de 16.808 conversaciones (16.472 de entrenamiento y 336 de validación), repartidas en 5.774 ejemplos de matemáticas y razonamiento con respuestas paso a paso (formato `#### N`), 5.717 de código y web (Python, JavaScript, HTML/CSS, depuración) y 5.317 de chat bilingüe ES/EN. Del total, 14.048 filas están en inglés y 2.760 en español. Antes del entrenamiento se deduplicó contra el split de evaluación de matemáticas del benchmark utilizado (coincidencia exacta, normalizada y por shingles de 8 palabras), con cero filas del test en el entrenamiento.

## Capacidades

- Generación de texto conversacional en español e inglés, con soporte de plantilla de chat (`apply_chat_template`) y modo de pensamiento desactivable mediante el parámetro `enable_thinking`.
- Razonamiento matemático paso a paso, entrenado con respuestas en formato `#### N`.
- Generación y depuración de código en Python, JavaScript y HTML/CSS.
- Identidad propia del modelo (conoce su nombre y su familia VERO).
- Seguimiento de instrucciones y formato de respuesta.
- Capacidad multilingüe limitada a español e inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia matemática educativa: el modelo está entrenado específicamente con 5.774 ejemplos de problemas resueltos paso a paso, por lo que puede explicar procedimientos de resolución a estudiantes en español o inglés, mostrando el desarrollo intermedio y la respuesta final en el formato aprendido.
- Chat de atención al cliente en español: con una ventana de 4.096 tokens y entrenamiento bilingüe, puede gestionar conversaciones multi-turno de complejidad media en castellano, un idioma con menos modelos ajustados disponibles que el inglés.
- Generación de código en entornos de desarrollo: entrenado con 5.717 ejemplos de Python, JavaScript y HTML/CSS, es adecuado para autocompletar funciones, generar páginas web completas y depurar errores en un asistente de IDE o en un pipeline de revisión de código.
- Prototipado rápido en GPU de consumo: al haberse entrenado en una T4 de 15 GB y publicarse en safetensors, puede desplegarse en estaciones de trabajo con una sola GPU de gama media para experimentación y demos internas.
- Educación y tutoría bilingüe: puede actuar como tutor de matemáticas y programación en contextos de formación, alternando entre español e inglés según el idioma del usuario.
- Generación de documentación técnica: con capacidad de seguir instrucciones y formato, puede redactar explicaciones de código y documentación en ambos idiomas a partir de fragmentos de código.
- Evaluación comparativa de ajustes LoRA: el repositorio incluye el adaptador original en `lora_adapter/`, lo que permite a investigadores reproducir el ajuste, comparar hiperparámetros o continuar el entrenamiento sobre la misma base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GSM8K (test, 1.319 muestras, 5-shot CoT) | 85,29 exact-match (flexible-extract) | Decodificación greedy, medido sobre la copia 4-bit publicada entonces (`MagmaStudios/VERO-Mini-V5-4bit`, retirada del Hub el 16 de diciembre) |
| GSM8K (test, 1.319 muestras, 5-shot CoT) | 84,84 strict-match | Decodificación greedy, misma copia 4-bit |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. El autor indica que los pesos en bf16 dan las mismas respuestas que la copia 4-bit evaluada y que el set de entrenamiento se deduplicó contra el split de evaluación de matemáticas para evitar contaminación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa para un modelo de 8B en bf16, se requieren aproximadamente 16 GB de VRAM; en cuantización 4-bit, alrededor de 5-6 GB. Estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: el autor entrenó en una T4 de 15 GB con QLoRA 4-bit, lo que sugiere que la inferencia en cuantización baja cabe en GPUs de gama media como la T4, RTX 3060 de 12 GB o RTX 4070. Para bf16 se recomiendan GPUs con 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cuantización 4-bit u 8-bit en GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan instrucciones para vLLM, llama.cpp ni Ollama, aunque al estar en safetensors es compatible con las herramientas habituales que soporten ese formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Mini-V5 | 8B | 4.096 tokens | GSM8K 85,29 (flexible-extract) | Apache 2.0 | Hugging Face (146 descargas, 1 like) |
| Qwen3-8B (base) | 8B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 (según la base) | Hugging Face |
| VERO-Coder | 7B | No disponible | No disponible | No disponible | Hugging Face (familia VERO) |
| VERO-Mini-V4-Expanded | 3B | No disponible | No disponible | No disponible | Hugging Face (familia VERO) |

La comparativa con otros modelos de 8B ajustados para español no está disponible en la información proporcionada. El modelo base Qwen3-8B es la referencia directa, pero no se han incluido sus resultados de benchmarks en la información disponible para comparar directamente.

## Limitaciones y advertencias

- Ventana de contexto efectiva limitada: aunque el modelo declara 4.096 tokens de posición, fue entrenado con 1.024 tokens, por lo que el rendimiento más allá de esa longitud puede degradarse.
- Dataset pequeño y desequilibrado en idiomas: 14.048 de las 16.808 filas están en inglés frente a 2.760 en español, lo que puede producir un rendimiento inferior en castellano en tareas complejas.
- Riesgo de alucinación: como todo modelo de 8B ajustado con un dataset relativamente pequeño, puede generar información incorrecta con aparente seguridad, especialmente fuera de los dominios de matemáticas y código.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgos ni de seguridad en la información disponible.
- Capacidades no documentadas: no hay evidencia de soporte de tool calling, agentes, visión o audio; no debe asumirse su disponibilidad en producción.
- Evaluación limitada a un único benchmark: solo se publica GSM8K; no hay resultados de MMLU, HumanEval ni otras pruebas que permitan valorar el rendimiento general.
- La copia 4-bit sobre la que se midió GSM8K fue retirada del Hub; los resultados se extrapolan a los pesos bf16 publicados según el autor, pero no se han publicado mediciones independientes sobre los pesos actuales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los conjuntos públicos incluidos en el dataset de entrenamiento, cuyos créditos están en la tarjeta del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Mini-V5
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Mini-V5-Dataset
- Space de demostración: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Mini-V5/tree/main/lora_adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
