# EastonS/qwen3-1.7b-conlang

## Resumen

Qwen3-1.7b-conlang es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, publicado por el desarrollador independiente EastonS. El modelo está especializado en un dominio muy concreto: resolver puzles de traducción en lenguas construidas (conlangs), un tipo de tarea lingüística que exige inducir gramática y léxico a partir de un conjunto reducido de ejemplos o de un esbozo gramatical. El problema que aborda es la escasa capacidad de los modelos pequeños para el razonamiento lingüístico abstracto, que en el modelo base es prácticamente nula en este benchmark.

El ajuste se realizó sobre 8.223 trazas de razonamiento correctas generadas por modelos mayores (principalmente gpt-oss-120b y DeepSeek-V4.1-Flash), lo que lo convierte en un caso de destilación de razonamiento hacia un modelo de 1.700 millones de parámetros. La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso con modo de pensamiento (etiquetas think) y plantilla de chat propia. Los pesos publicados incluyen el modelo fusionado en safetensors y el adaptador LoRA por separado.

Su relevancia es acotada pero instructiva: demuestra que un ajuste LoRA de bajo coste (3,5 horas en 2x Tesla T4) puede llevar a un modelo de 1.7B de un 0 % a un 10,4 % de acierto en un benchmark de traducción de lenguas inventadas, aunque sigue muy lejos de modelos frontera como gemini-3.8-flash, que alcanza 0,733 en la misma tarea. Es un modelo de investigación, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento filtro trazas a 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | en (ingles); las tareas implican traduccion entre ingles y lenguas construidas, algunas escritas en alfabeto hebreo o arabe sin vocales |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado) y adaptador LoRA en `lora-adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atención estándar y plantilla de chat que admite modo de razonamiento explícito mediante etiquetas think. El ajuste es un LoRA de rango 32 y alpha 64, con dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down. La optimización usó AdamW con tasa de aprendizaje 0,0002, 11 pasos de calentamiento, decaimiento coseno, 374 pasos de 22 ejemplos cada uno (un ejemplo por pasada, sin padding), recorte de gradiente 1,0 y precisión mixta fp16 con la base congelada en fp16. Todo el entrenamiento se ejecutó en Kaggle sobre 2x Tesla T4 en 3,5 horas; la pérdida pasó de 2,220 en el primer paso a 1,062 en los últimos 20.

Los datos de entrenamiento son 8.223 trazas del split `solved` de EastonS/conlang-reasoning-traces (de 8.722 disponibles), seleccionadas porque prompt, razonamiento y respuesta caben en 8.192 tokens: 22.097.491 tokens en total, de los cuales 16.637.218 corresponden a razonamiento y respuestas. La distribución por modo es muy desigual: 8.173 trazas de modo *grammar* (esbozo gramatical con tres frases de ejemplo) y solo 50 de modo *olympiad* (8 a 16 frases de ejemplo sin gramática explícita). El formato de entrenamiento coloca el puzle como turno de usuario y, como turno del asistente, etiquetas think con el razonamiento del profesor seguidas de la respuesta, con pérdida calculada únicamente sobre el turno del asistente. No se documenta RLHF ni DPO; la señal de aprendizaje proviene íntegramente de la destilación de trazas de modelos mayores.

## Capacidades

- Traducción de frases entre inglés y lenguas construidas inventadas, tanto hacia la lengua como desde ella.
- Inducción de gramática a partir de un esbozo gramatical y tres frases de ejemplo (modo *grammar*).
- Razonamiento explícito en modo pensamiento con etiquetas think, con cierre del bloque de razonamiento antes de emitir la respuesta.
- Emisión de la respuesta final dentro de una etiqueta `<answer>`, formato aprendido del profesor.
- Manejo de alfabetos no latinos en el material de entrada: hebreo y árabe sin vocales.
- Comprensión de instrucciones en inglés como lengua de trabajo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Investigación en razonamiento lingüístico: el modelo sirve como banco de pruebas para estudiar si un transformer pequeño puede inducir gramáticas a partir de ejemplos, comparando su comportamiento con el del modelo base.
- Evaluación de técnicas de destilación: al publicar generaciones base y ajustadas en `eval/`, permite analizar qué mejora exactamente la destilación de trazas y qué no.
- Generación de material didáctico de lingüística: se puede usar para resolver puzles de olimpiadas lingüísticas de modo *grammar*, un formato con el que obtuvo 20,4 % de acierto, y revisar después las respuestas manualmente.
- Prototipado de asistentes para lenguas inventadas en ficción o videojuegos: dado un esbozo gramatical y frases de ejemplo, el modelo puede proponer traducciones de apoyo para *worldbuilding*, siempre con validación humana.
- Estudio de formatos de respuesta estructurada: el modelo aprende a cerrar razonamiento y emitir `<answer>`, lo que lo hace útil para investigar el cumplimiento de formatos en modelos pequeños (70 % de uso de la etiqueta frente al 44 % del base).
- Base para nuevos ajustes en tareas lingüísticas: al publicarse el adaptador LoRA por separado, se puede reutilizar como punto de partida para otros dominios de traducción o análisis gramatical con presupuesto de cómputo mínimo.
- Docencia sobre ajuste fino eficiente: el repositorio incluye scripts de entrenamiento y puntuación ejecutados en 2x T4, lo que lo convierte en un ejemplo reproducible de LoRA de bajo coste.

## Benchmarks y rendimiento

Resultados sobre los 240 puzles del benchmark de Kaggle Conlang Translation Puzzles (test split, sin solapamiento con entrenamiento), con temperatura 0,6, top-p 0,95, top-k 20, hasta 7.168 tokens nuevos y dos muestras por puzle:

| Metrica | Qwen3-1.7B | Fine-tuned | Cambio |
|---|---|---|---|
| Global | 0,000 ± 0,000 | 0,104 ± 0,034 | +10,4 pts |
| Modo grammar | 0,000 | 0,204 | +20,4 pts |
| Modo olympiad | 0,000 | 0,004 | +0,4 pts |
| Alfabeto latino | 0,000 | 0,179 | +17,9 pts |
| Alfabeto hebreo | 0,000 | 0,017 | +1,7 pts |
| Alfabeto arabe | 0,000 | 0,042 | +4,2 pts |
| Hacia la lengua | 0,000 | 0,079 | +7,9 pts |
| Hacia el ingles | 0,000 | 0,129 | +12,9 pts |
| Respuesta correcta, con o sin etiqueta | 0,000 | 0,104 | +10,4 pts |
| Uso de la etiqueta `<answer>` | 44 % | 70 % | |
| Cierre del razonamiento | 50 % | 70 % | |
| Limite de tokens alcanzado | 5 % | 13 % | |
| Sin terminar al limite de tiempo | 46 % | 18 % | |
| Tokens de salida medianos | 2.419 | 2.287 | |

El cambio global es de +10,4 puntos con intervalo de confianza del 95 % de ±3,4, emparejado por puzle. Como referencia de escala, gemini-3.8-flash obtiene 0,733 en los mismos 240 puzles (una muestra por puzle). La misma receta aplicada a Qwen3-0.6B (EastonS/qwen3-0.6b-conlang) pasó de 0,000 a 0,069.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de 1,7B en fp16 requiere del orden de 3,4 GB solo para pesos, más caché KV y activaciones; en 8 bits alrededor de 1,7 GB y en 4 bits alrededor de 0,9 GB, aunque el autor no publica cuantizaciones ni cifras verificadas.
- GPU recomendadas: el propio autor entrenó en 2x Tesla T4 (16 GB cada una); para inferencia basta una GPU consumer con suficiente VRAM para el contexto elegido.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o más en fp16 y en tarjetas de 4-6 GB con cuantización de 4 bits, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (ejemplo oficial de la model card), PEFT para cargar solo el adaptador sobre Qwen/Qwen3-1.7B, y text-generation-inference por los tags del repositorio. No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El benchmark usó hasta 7.168 tokens nuevos por respuesta y una mediana de 2.287 tokens de salida, lo que implica generaciones largas; el tiempo de puntuación se limitó a 2 horas por modelo en 2x T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EastonS/qwen3-1.7b-conlang | 1,7B | no disponible | 0,104 global | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | 0,000 global | apache-2.0 | Hugging Face |
| EastonS/qwen3-0.6b-conlang | 0,6B | no disponible | 0,069 global | no disponible en la informacion | Hugging Face |
| gemini-3.8-flash | no disponible | no disponible | 0,733 global | propietaria | API de Google |

La comparación se limita al benchmark de conlangs, el único con datos publicados. Frente al modelo base, la mejora es clara en modo grammar y en alfabeto latino, y marginal en modo olympiad. Frente al ajuste sobre Qwen3-0.6B, el de 1.7B rinde mejor, lo que sugiere que la capacidad del modelo base importa para esta tarea. Frente a gemini-3.8-flash, la diferencia de casi 63 puntos porcentuales sitúa al modelo en otra liga.

## Limitaciones y advertencias

- Entrenado casi exclusivamente con puzles de modo grammar (8.173 de 8.223 trazas); el modo olympiad está infrarrepresentado y su rendimiento es de 0,004, prácticamente nulo.
- El 13 % de las respuestas ajustadas agotan el límite de 7.168 tokens sin dar respuesta, en su mayoría por repetición; el 18 % seguía sin terminar al límite de tiempo de puntuación.
- El límite de 2 horas por modelo en 2x T4 truncó el 46 % de las muestras del modelo base y el 18 % de las del ajustado, que cuentan como incorrectas; el ajustado acertó 50 de las 396 muestras que sí terminó (12,6 %).
- Los 240 puzles dan intervalos de confianza amplios: cambios pequeños están dentro del ruido estadístico.
- Las trazas del profesor son respuestas correctas, pero su razonamiento puede contener errores, que el modelo puede haber aprendido a imitar.
- El modelo solo trabaja en inglés como lengua de instrucción y no se documenta soporte multilingüe general.
- Riesgo de alucinación alto fuera del dominio: es un ajuste estrecho sobre un modelo de 1,7B y no debe usarse como asistente generalista.
- No se documentan sesgos específicos, pero al derivar de Qwen3-1.7B hereda los del modelo base, no evaluados en esta ficha.
- La licencia apache-2.0 permite uso comercial, pero la naturaleza experimental del ajuste y su bajísimo rendimiento absoluto desaconsejan producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Dataset de puzles de traducción: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Tarea de benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
- Modelo hermano sobre Qwen3-0.6B: https://huggingface.co/EastonS/qwen3-0.6b-conlang
