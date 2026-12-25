# MohamedQiqa/Bayan-1.7B-Arabic-Instruct

## Resumen

Bayan-1.7B-Arabic-Instruct es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B orientado a tareas de pregunta-respuesta y conversación en árabe. Lo ha desarrollado Mohamed Samy (usuario MohamedQiqa en Hugging Face) y se publica bajo licencia Apache 2.0. El modelo está pensado para ejecutarse en una única GPU de consumo, lo que lo hace accesible para prototipado y despliegues de bajo coste.

El ajuste se realizó mediante LoRA (r=16, alpha=32) fusionado en los pesos finales, sobre aproximadamente 2.448 ejemplos en árabe extraídos del dataset CohereLabs/aya_dataset, con un entrenamiento muy corto (153 pasos, unos 5 minutos en una Kaggle T4). La arquitectura subyacente es la del transformer Qwen3-1.7B, con soporte de modo de razonamiento (thinking mode) heredado del modelo base, aunque el ajuste se hizo con dicho modo desactivado.

Su relevancia radica en que cubre el hueco de asistentes en árabe de tamaño reducido y licencia permisiva, con mejoras medidas frente al modelo original en comprensión lectora (Belebele árabe: +1,9 puntos) y en ajuste a respuestas de calidad (loss en Aya held-out: -42,8%), aunque con cambios muy modestos en conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usó max length 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (árabe estándar y varios dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B. El ajuste se hizo con LoRA de rango 16 y alpha 32, cuyos pesos se fusionaron posteriormente en el modelo final. Los datos de entrenamiento consisten en unos 2.448 ejemplos en árabe tomados de CohereLabs/aya_dataset, con una tasa de aprendizaje de 1e-4 y longitud máxima de secuencia de 512 tokens. El entrenamiento completo requirió 153 pasos, aproximadamente 5 minutos en una GPU Kaggle T4.

No se documenta el uso de RLHF o DPO, ni el número de tokens totales de preentrenamiento del modelo base. El ajuste se realizó con el modo de razonamiento desactivado (enable_thinking=False), por lo que el comportamiento esperado es de respuesta directa sin cadenas de pensamiento extendidas. El autor advierte de que se trata de un ajuste corto sobre un modelo pequeño.

## Capacidades

- Generación de texto en árabe, incluyendo árabe estándar moderno y varios dialectos.
- Pregunta-respuesta sobre conocimiento general (evaluado con ArabicMMLU).
- Comprensión lectora (evaluado con Belebele árabe).
- Escritura corta: redacción de mensajes, correos y textos breves.
- Explicaciones de conceptos en dos o más frases.
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- Función de modo de razonamiento (thinking mode) heredada del modelo base, aunque el ajuste se realizó con enable_thinking=False.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente conversacional en árabe para soporte al cliente: el modelo gestiona preguntas frecuentes y explica conceptos con respuestas concisas; es adecuado por su tamaño reducido y su ajuste específico al árabe.
- Redacción de correos y mensajes breves en árabe (por ejemplo, disculpas a clientes por retrasos, avisos internos): el ajuste mejora la fluidez y elimina artefactos de idioma mezclado que aparecen en el modelo original.
- Resumen y explicación de textos cortos en árabe: el modelo puede explicar conceptos en dos frases, como demuestra el ejemplo de la model card sobre inteligencia artificial.
- Prototipado en entornos con GPU de consumo (RTX 3060, 4060, T4): permite iterar sobre aplicaciones árabes sin infraestructura dedicada.
- Educación y tutoría básica: respuesta a preguntas de conocimiento general y ciencias (ArabicMMLU STEM 48,3%, Social Science 40,9%).
- Clasificación y respuesta a preguntas de opción múltiple en árabe: útil como base para pipelines de evaluación o anotación asistida.
- Integración en aplicaciones locales mediante transformers con plantilla de chat y enable_thinking=False.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismo código, prompts y preguntas para ambos modelos):

| Benchmark | Qué mide | Original (Qwen3-1.7B) | Bayan-1.7B | Cambio |
|---|---|---|---|---|
| ArabicMMLU (accuracy) | Conocimiento, 1.000 preguntas | 45,3% | 45,8% | +0,5 puntos |
| Belebele árabe (accuracy) | Comprensión lectora, 900 preguntas | 63,0% | 64,9% | +1,9 puntos |
| Aya árabe held-out (loss) | Ajuste de calidad de respuesta, 200 ejemplos | 3,759 | 2,152 | -42,8% |

Desglose de ArabicMMLU por área:

| Área | Preguntas | Original | Bayan-1.7B | Cambio (puntos) |
|---|---|---|---|---|
| Humanidades | 241 | 49,8% | 43,6% | -6,2 |
| Lengua | 113 | 40,7% | 40,7% | +0,0 |
| Otros | 174 | 48,9% | 55,7% | +6,9 |
| STEM | 230 | 46,1% | 48,3% | +2,2 |
| Ciencias sociales | 242 | 39,7% | 40,9% | +1,2 |

Condiciones de medición: zero-shot con opción múltiple, el modelo elige la letra más probable (A-D), con thinking mode desactivado. ArabicMMLU usa una muestra aleatoria de 1.000 preguntas (seed 42), no directamente comparable con resultados de leaderboard. El autor advierte de que diferencias de 1 a 3 puntos pueden ser casualidad y que las áreas con menos preguntas varían más.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,4 GB de pesos (1,7B parámetros x 2 bytes) más overhead de activaciones y contexto; en la práctica, unos 4-5 GB con contexto moderado. Los datos de cuantización no están documentados.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 con fp16 o bf16; en GPU con menos VRAM requeriría cuantización, pero el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers (probado oficialmente), vLLM, TGI y llama.cpp/Ollama si se dispone de conversión a GGUF (no se publican variantes GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bayan-1.7B-Arabic-Instruct | 1,7B | no disponible | Apache 2.0 | Hugging Face | Ajuste LoRA corto sobre Qwen3-1.7B en árabe |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | Hugging Face | Modelo base multilingüe; ArabicMMLU 45,3% |
| CohereLabs/aya-expanse o aya-23 (referencia del dataset) | 8B+ | no disponible en la información | Apache 2.0 | Hugging Face | No ajustado específicamente; usado como fuente de datos |
| Otros modelos árabes pequeños (por ejemplo, variantes de Jais o ALMA) | 1,3B-7B | no disponible en la información | varía | Hugging Face | No comparados por el autor |

Nota: no se han encontrado comparativas directas con modelos árabes pequeños de tamaño comparable en la información disponible; la comparación más fiable es contra el modelo base Qwen3-1.7B, presentada arriba.

## Limitaciones y advertencias

- Modelo pequeño (1,7B) con ajuste muy corto (153 pasos, unos 2.448 ejemplos): puede producir datos incorrectos y requiere verificación en respuestas importantes, según el propio autor.
- Ajustado con thinking mode desactivado; activar el modo de pensamiento puede degradar la coherencia.
- Regresión en Humanidades en ArabicMMLU (-6,2 puntos respecto al base), lo que indica pérdida de conocimiento en esa área.
- Riesgo de alucinación inherente a modelos de este tamaño.
- Multilingüismo limitado al árabe: el modelo no está ajustado para otros idiomas y puede mezclarlos en las respuestas.
- Contexto de entrenamiento limitado a 512 tokens; no se documenta la longitud de contexto efectiva del modelo base Qwen3-1.7B en esta ficha.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones estándar de atribución y avisos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia externa de uso en producción.
- Los benchmarks provienen de una única evaluación con muestra aleatoria reproducible (seed 42), no de leaderboards oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohamedQiqa/Bayan-1.7B-Arabic-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Perfil del autor: https://huggingface.co/MohamedQiqa
