# EastonS/qwen3-0.6b-conlang

## Resumen

qwen3-0.6b-conlang es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, publicado por el usuario independiente EastonS. El modelo está especializado en resolver puzles de traducción en lenguas inventadas (conlangs): recibe un esbozo gramatical o un conjunto de frases de ejemplo de un idioma ficticio y debe traducir una oración hacia o desde ese idioma. Se trata de un experimento de destilación de razonamiento, ya que se entrena sobre trazas de razonamiento generadas por modelos mucho mayores (gpt-oss-120b y DeepSeek-V4.1-Flash) que resolvieron correctamente los mismos puzles.

El modelo base Qwen3-0.6B es un transformer denso de aproximadamente 596 millones de parámetros con modo de razonamiento explícito (etiquetas think), y el ajuste se aplica sobre las proyecciones de atención y MLP con un adaptador de rango 32. El resultado es un modelo muy pequeño (1,3 GB en el repositorio) que pasa de una precisión del 0 % al 6,9 % en un benchmark de 240 puzles de lenguas no vistas, un salto modesto pero medible.

Su relevancia es principalmente metodológica: demuestra que es posible transferir parte de la capacidad de razonamiento de modelos de centenares de miles de millones de parámetros a un modelo de 0,6B mediante destilación de trazas, aunque con limitaciones severas (modo olympiad sin mejoras, bucles de repetición en el 22 % de las respuestas y una precisión absoluta todavía muy baja). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento trunca a 8.192 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp16/bf16; el adaptador LoRA se puede fusionar y cuantizar con herramientas externas) |
| Idiomas soportados | Ingles (declarado); el modelo manipula ademas lenguas inventadas en escritura latina, hebrea y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo completo y adaptador LoRA en `lora-adapter/`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso con atención causal estándar y plantilla de chat que incluye etiquetas think para el razonamiento. Sobre él se aplica un adaptador LoRA de rango 32, alpha 64 y dropout 0,05 en las proyecciones q/k/v/o y gate/up/down, dejando el modelo base congelado en fp16. El entrenamiento usó AdamW con learning rate 2e-4, 11 pasos de calentamiento, decaimiento coseno, clipping de gradiente 1.0 y precisión mixta fp16, durante 374 pasos de 22 ejemplos (un ejemplo por pasada, sin padding), en 2 GPU Tesla T4 durante 2,3 horas. La pérdida bajó de 2,230 en el primer paso a 1,150 en los últimos 20.

Los datos de entrenamiento son 8.223 trazas de razonamiento correctas del split `solved` de EastonS/conlang-reasoning-traces (de 8.722 disponibles), con un total de 22.097.491 tokens, de los cuales 16.637.218 corresponden a razonamiento y respuesta. La distribución por modo es muy desigual: 8.173 trazas de modo grammar (esbozo gramatical con tres frases de ejemplo) y solo 50 de modo olympiad (8 a 16 frases de ejemplo sin gramática), porque las trazas de olympiad son más largas y pocas caben en el límite de 8.192 tokens. El formato de entrenamiento coloca el puzle como turno de usuario y, como turno del asistente, las etiquetas think con el razonamiento del profesor seguidas de la respuesta; la pérdida se calcula solo sobre el turno del asistente. Algunas lenguas del dataset usan escritura hebrea o árabe sin vocales.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con etiquetas think, sobre puzles lingüísticos.
- Traducción de oraciones entre inglés y lenguas inventadas, tanto en modo grammar como en modo olympiad.
- Inducción de gramática a partir de ejemplos: el modelo debe inferir reglas morfológicas y sintácticas de un idioma ficticio a partir de un esbozo o de frases de ejemplo.
- Manejo de escrituras latina, hebrea y árabe (esta última sin vocales) en el contexto de los puzles.
- Capacidad limitada de seguir un formato de respuesta estructurado con etiqueta `<answer>` (el 78 % de las respuestas la usan).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Investigación en destilación de razonamiento: sirve como caso de estudio reproducible de cómo transferir trazas de modelos grandes a un modelo de 0,6B, con scripts de entrenamiento y evaluación incluidos en el repositorio.
- Evaluación de modelos pequeños en tareas lingüísticas: permite medir hasta qué punto un modelo de menos de 1.000 millones de parámetros puede inducir gramáticas a partir de ejemplos, usando el benchmark de 240 puzles incluido.
- Generación de datos sintéticos para lingüística computacional: el modelo puede producir traducciones candidatas en lenguas inventadas que luego se filtran con el checker del benchmark.
- Docencia y divulgación sobre lenguas construidas: útil para demostrar en clase cómo un modelo pequeño aborda puzles de olimpiada lingüística, siempre con revisión humana.
- Pruebas de robustez y detección de bucles: su tasa de bucles de repetición (22 % de respuestas que agotan los 7.168 tokens) lo convierte en un banco de pruebas para técnicas de control de generación.
- Prototipado de bajo coste en GPU consumer: al caber en una sola GPU con 8-16 GB, permite experimentar con ajustes LoRA y plantillas de chat sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados sobre los 240 puzles del benchmark Conlang Translation Puzzles (split de test, lenguas no vistas), con temperatura 0,6, top-p 0,95, top-k 20 y hasta 7.168 tokens nuevos; precisión media con 2 muestras por puzle e intervalo de confianza del 95 %:

| Metrica | Qwen3-0.6B | Fine-tuned | Cambio |
|---|---|---|---|
| Global | 0,000 ± 0,000 | 0,069 ± 0,029 | +6,9 pts |
| Modo grammar | 0,000 | 0,138 | +13,8 pts |
| Modo olympiad | 0,000 | 0,000 | +0,0 pts |
| Escritura latina | 0,000 | 0,121 | +12,1 pts |
| Escritura hebrea | 0,000 | 0,017 | +1,7 pts |
| Escritura arabe | 0,000 | 0,017 | +1,7 pts |
| Hacia la lengua inventada | 0,000 | 0,046 | +4,6 pts |
| Hacia el ingles | 0,000 | 0,092 | +9,2 pts |
| Respuesta correcta, con o sin etiqueta | 0,002 | 0,069 | +6,7 pts |
| Uso de la etiqueta `<answer>` | 40 % | 78 % | — |
| Cierra el razonamiento | 100 % | 78 % | — |
| Alcanza el limite de tokens | 0 % | 22 % | — |
| Tokens de salida (mediana) | 779 | 2.598 | — |

Como referencia de escala, gemini-3.8-flash obtuvo 0,733 en los mismos 240 puzles en el benchmark de Kaggle (una muestra por puzle). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en fp16 para los pesos del modelo base más el adaptador; en cuantización de 8 bits cabe en torno a 0,8 GB y en 4 bits alrededor de 0,5 GB, aunque estas cifras no están verificadas en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; Tesla T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe holgadamente en GPU consumer; el propio autor entrenó con 2x Tesla T4.
- Opciones de despliegue: transformers (código de ejemplo incluido), text-generation-inference (etiqueta `text-generation-inference` en el repositorio) y endpoints compatibles; llama.cpp u Ollama requerirían convertir los pesos a GGUF, no documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; la generación puede llegar a 7.168 tokens por respuesta, lo que implica latencias altas en GPU pequeñas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark conlang (240 puzles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EastonS/qwen3-0.6b-conlang | 596 M | No disponible | 0,069 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible | 0,000 | Apache 2.0 | Hugging Face |
| gemini-3.8-flash (referencia del autor) | No disponible | No disponible | 0,733 | Propietaria | API de Google |

No se dispone de datos de otros modelos pequeños ajustados específicamente para puzles de lenguas inventadas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado casi exclusivamente con puzles de modo grammar (8.173 de 8.223 trazas); el modo olympiad apenas está representado y no muestra mejora alguna.
- El 22 % de las respuestas del modelo ajustado entran en bucles de repetición y agotan el límite de 7.168 tokens sin dar respuesta, lo que cuenta como fallo.
- Solo el 78 % de las respuestas cierran el razonamiento y usan la etiqueta `<answer>`, frente al 100 % y 40 % del modelo base respectivamente.
- La precisión absoluta es muy baja (6,9 % global), lejos de modelos frontera como gemini-3.8-flash (73,3 %); no es apto para traducción real de lenguas inventadas sin verificación humana.
- Los intervalos de confianza son amplios (±2,9 puntos con 240 puzles); cambios pequeños entre versiones pueden ser ruido estadístico.
- Las trazas de los profesores corresponden a respuestas correctas, pero su razonamiento puede contener errores, que el modelo puede haber aprendido.
- El modelo declara únicamente inglés como idioma; no se ha evaluado su comportamiento en castellano ni en otras lenguas naturales.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propios términos que conviene revisar.
- Riesgo de alucinación alto en tareas fuera del dominio de puzles lingüísticos; no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-0.6b-conlang
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Dataset de puzles de traduccion: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Tarea de benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
