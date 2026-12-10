# cpral/instruktor-lotnictwa-7B-2-hf

## Resumen

Instruktor-lotnictwa-7B-2-hf es un ajuste fino (fine-tuning) completo del modelo base speakleash/Bielik-PL-Minitron-7B-v3.0-Instruct, desarrollado por el usuario cpral. Se trata de un modelo de 7.476.678.656 parámetros orientado a la generación de texto y al razonamiento en polaco, entrenado sobre el dataset cpral/nauka-lotnictwa-2. El nombre ("instructor de aviación") hace referencia a la idea de que el Bielik, que rinde mejor en benchmarks que el modelo Poziomka, actúa como instructor para enseñar a este último a "volar".

El modelo se ha sometido a un ajuste completo sobre aproximadamente medio millón de conversaciones, de las cuales unas cien mil incluyen razonamiento en polaco y diez mil son multi-turno de hasta tres turnos, sumando alrededor de 500 millones de tokens. La pérdida se calcula sobre cada token, lo que según el autor lo hace adecuado para destilación tipo magpie a escala industrial. El razonamiento es de tipo híbrido, con soporte de etiquetas think.

Es relevante ahora porque demuestra un flujo de trabajo de ajuste completo sobre un modelo base polaco de 7B con datos sintéticos de razonamiento, licencia Apache 2.0 y despliegue documentado en SGLang. No obstante, el modelo tiene un uso muy limitado (16 descargas, 1 like) y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Bielik-PL-Minitron-7B-v3.0-Instruct, familia Llama) |
| Parametros totales | 7.476.678.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de SGLang) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de speakleash/Bielik-PL-Minitron-7B-v3.0-Instruct, un transformer de la familia Llama con aproximadamente 7,5 mil millones de parámetros. Sobre esta base se realizó un ajuste completo (full fine-tuning), no un ajuste con adaptadores, según indica el autor en la model card. El dataset de entrenamiento es cpral/nauka-lotnictwa-2 y comprende alrededor de medio millón de conversaciones: unas cien mil con razonamiento en polaco y diez mil multi-turno de hasta tres turnos, totalizando aproximadamente 500 millones de tokens. La pérdida se calcula sobre todos los tokens de la secuencia.

Como innovación destacable, el autor señala que el razonamiento es híbrido y que el modelo funciona con el parser de razonamiento de Qwen3 en SGLang (--reasoning-parser qwen3), lo que sugiere que emplea etiquetas think para separar el razonamiento interno de la respuesta final. No se especifican detalles sobre la composición exacta del dataset, el uso de RLHF/DPO ni la procedencia de los datos sintéticos.

## Capacidades

- Generación de texto en polaco con soporte de razonamiento híbrido mediante etiquetas think.
- Razonamiento multi-paso, incluyendo cadenas de pensamiento en polaco antes de la respuesta final.
- Conversación multi-turno de hasta tres turnos, según los datos de entrenamiento.
- Generación creativa (poesía, narración) en polaco, como muestra el ejemplo de la model card.
- Respuesta a preguntas factuales dentro de la respuesta final, aunque el ejemplo de la model card muestra confusión entre la tarea de escritura y la pregunta factual posterior.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al polaco según la etiqueta de idioma.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Generación de contenido creativo en polaco: el modelo puede producir poemas, relatos y textos narrativos, como demuestra el ejemplo de la model card con un poema sobre el águila bielik. Es adecuado por su ajuste sobre conversaciones en polaco y su capacidad de razonamiento previo.
- Asistencia conversacional en polaco: puede gestionar diálogos multi-turno de hasta tres turnos, útil para chatbots de atención al cliente en mercados polacos, aunque el contexto de 16.384 tokens limita conversaciones muy largas.
- Destilación de datos sintéticos: el autor indica que la pérdida por token lo hace idóneo para generar datos tipo magpie a escala industrial, por ejemplo para producir conversaciones con razonamiento en polaco que alimenten el entrenamiento de otros modelos.
- Razonamiento guiado en polaco: al emplear etiquetas think, puede usarse para generar trazas de razonamiento paso a paso que sirvan como datos de entrenamiento o para depurar lógica en tareas educativas.
- Experimentación académica con ajuste completo: al estar bajo Apache 2.0 y con pesos safetensors, sirve como base para estudiar el efecto del ajuste completo sobre un modelo de 7B en un idioma de recursos medios como el polaco.
- Despliegue en SGLang para investigación: la model card documenta una configuración con pipeline-parallel-size 2, data-parallel-size 4, context-length 16384 y max-running-requests 1024, lo que permite reproducir el entorno de inferencia del autor en clústeres pequeños.
- Evaluación de robustez factual: el ejemplo de la model card muestra que el modelo puede mezclar la tarea solicitada con preguntas posteriores, lo que lo convierte en un caso de estudio para analizar alucinaciones y confusión de instrucciones en modelos ajustados con datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 15 GB solo para los pesos, más memoria para el KV cache y activaciones; el repositorio ocupa 15,0 GB.
- VRAM estimada con cuantización a 8 bits: alrededor de 8 GB para los pesos; con 4 bits, alrededor de 4-5 GB. No se publican ficheros GGUF ni cuantizaciones oficiales, por lo que habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en SGLang con la configuración documentada (pipeline-parallel-size 2, data-parallel-size 4); una RTX 4090 (24 GB) puede alojar el modelo en fp16 para inferencia de una sola instancia.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16 (RTX 4080/4090, RTX A4000 16 GB), y en tarjetas de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: SGLang es la opción documentada por el autor, con el parser de razonamiento qwen3. Al ser pesos safetensors de un transformer tipo Llama, también sería compatible con vLLM y TGI, y con llama.cpp/Ollama tras convertir a GGUF, aunque estas rutas no están verificadas en la información disponible.
- Latencia y throughput estimados: no disponible. La configuración de SGLang sugiere un despliegue orientado a alto rendimiento (1024 peticiones concurrentes, 4 réplicas de datos), pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cpral/instruktor-lotnictwa-7B-2-hf | 7,48B | 16.384 | pl | Apache 2.0 | Hugging Face, 16 descargas |
| speakleash/Bielik-PL-Minitron-7B-v3.0-Instruct (base) | ~7,5B | no disponible | pl | no disponible en la información | Hugging Face |
| Modelos Llama 3.1 8B Instruct | 8B | 128.000 | multilingüe | Llama 3.1 Community License | Hugging Face, amplia adopción |
| Qwen3 8B | ~8B | 32.768 (extensible) | multilingüe | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento publicados para el modelo analizado. El modelo base Bielik-PL-Minitron-7B-v3.0-Instruct es la referencia directa; Llama 3.1 8B Instruct y Qwen3 8B son alternativas de tamaño similar con mayor contexto y soporte multilingüe, aunque no están especializadas en polaco.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos sintéticos en polaco, puede heredar sesgos del modelo base y del generador de datos.
- Riesgo de alucinación: alto en tareas factuales; el ejemplo de la model card muestra al modelo confundiendo la tarea de escritura de un poema con una pregunta posterior sobre el comportamiento de las águilas, y generando razonamiento redundante.
- Limitaciones de contexto: 16.384 tokens configurados en el ejemplo de SGLang; no se especifica la longitud nativa del modelo base.
- Limitaciones de idioma: solo polaco según la etiqueta de idioma; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Bielik-PL-Minitron-7B-v3.0-Instruct puede tener sus propias condiciones que conviene verificar antes de un uso comercial.
- Caveats para producción: solo 16 descargas y 1 like, sin benchmarks publicados ni evaluación independiente; el sampler recomendado por el autor (temperatura 0.9, top_p 0.9, top_k 0.9, repetition_penalty 1.01, frequency_penalty 0.05) es provisional ("el mejor sampler aún no se conoce"). El nombre y la documentación están en polaco, lo que dificulta su adopción fuera de ese mercado.
- El razonamiento híbrido con etiquetas think requiere un parser específico (qwen3 en SGLang) para separar el razonamiento de la respuesta; sin él, la salida puede mezclar ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/cpral/nauka-lotnictwa-2
- Modelo base: https://huggingface.co/speakleash/Bielik-PL-Minitron-7B-v3.0-Instruct
- SGLang (framework de despliegue): https://github.com/sgl-project/sglang
