# jones46/DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.80bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.80bpw es una cuantización en formato EXL3 del checkpoint comunitario 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated, que a su vez deriva del modelo DeepSeek V4.1 Flash 1214 de DeepSeek. Lo publica el usuario jones46 en Hugging Face con licencia MIT y está orientado a generación de texto conversacional. El objetivo de esta variante es reducir el peso del modelo hasta una media de 2,796758 bits por peso cuantizado (2,761965 bpw en el backbone), manteniendo la arquitectura original de 40 capas transformer, cabeza de salida y módulo MTP.

La relevancia de esta ficha radica en que documenta una cuantización extrema (por debajo de 3 bits por peso) pensada para ejecutarse en hardware de gama alta con memoria limitada, como dos NVIDIA DGX Spark con paralelismo tensorial TP2 sobre RoCE. El autor reporta métricas de rendimiento medidas con TensorFold 1.4.7-dgx.1 y una ventana de contexto de 263.168 tokens, lo que convierte a esta variante en un caso de estudio de cuantización agresiva aplicada a modelos de contexto largo.

El repositorio ocupa 201,2 GB y contiene 42 shards safetensors indexados. No se dispone de información sobre el número de parámetros totales, los idiomas soportados ni resultados de benchmarks de calidad, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4.1, 40 capas transformer + cabeza de salida + MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 263.168 tokens (configuración medida en el benchmark del autor) |
| Tipos de cuantizacion | EXL3, 2,796758 bpw de media (2,761965 bpw en el backbone) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards indexados) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia DeepSeek V4.1 en su variante Flash 1214, con 40 capas transformer, cabeza de salida y un módulo MTP (multi-token prediction). El checkpoint cuantizado conserva los tensores nativos y los tensores de escala, y aplica codificación EXL3 sobre los pesos del backbone, la cabeza y el MTP. Según la model card, la tasa media de 2,796758 bpw incluye cabeza y MTP, mientras que el backbone por sí solo promedia 2,761965 bpw, valor registrado en `config.json`. Estas tasas excluyen tensores de escala, tensores nativos y cabeceras de fichero.

Un detalle técnico relevante es que la variante EXL3 requiere por separado las tablas de embedding sin modificar de las capas 1 y 14, procedentes de los shards 47 y 48 del checkpoint upstream de 0xSero. El autor indica que la configuración medida emplea el empaquetado TP2 de TensorFold y el mapa de tokenizer correspondiente, y que es necesario un runtime compatible con este layout EXL3 de DeepSeek V4.1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en pipeline `text-generation`.
- Razonamiento con modo thinking configurable (el benchmark usa `thinking disabled` en las pruebas de velocidad y `thinking enabled` con `reasoning effort: xhigh` en las pruebas de código).
- Generación de código Python: el autor reporta pruebas de dos turnos con respuestas de seguimiento.
- Decodificación especulativa (DSpark) soportada en el runtime TensorFold.
- Contexto largo de hasta 263.168 tokens, con reutilización de caché en peticiones de replay.
- Soporte de múltiples slots de petición concurrentes (hasta 4 en las pruebas reportadas).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo soporta hasta 263.168 tokens de contexto, lo que permite mantener conversaciones multi-turno con historial extenso y documentación adjunta sin truncar. El TTFT medido en replay con 262.144 tokens es de 0,616 s, adecuado para interacciones con caché caliente.
- Generación de código en producción: las pruebas del autor muestran 62,77 tokens/s de media en generación de código Python con decodificación especulativa y modo thinking activado, lo que lo hace viable para asistentes de código integrados en editores o pipelines de CI/CD.
- Procesamiento de documentos extensos: la ventana de 263.168 tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con prefill medido de 2.325,21 tokens/s en frío a 262.144 tokens.
- Servicio de inferencia con concurrencia moderada: con 4 slots concurrentes el throughput agregado medido es de 80,79 tokens/s, suficiente para despliegues internos con pocos usuarios simultáneos sobre 2 × DGX Spark.
- Razonamiento multi-paso con esfuerzo configurable: el modo thinking con `reasoning effort: xhigh` permite ajustar la profundidad de razonamiento según la tarea, útil en análisis técnico o resolución de problemas complejos.
- Evaluación de cuantización extrema: como caso de estudio para investigadores que quieran medir el impacto de EXL3 a 2,8 bpw sobre la calidad de un modelo de la familia DeepSeek V4.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de velocidad medidas con TensorFold 1.4.7-dgx.1 sobre 2 × NVIDIA DGX Spark con TP2 sobre RoCE, contexto de 263.168 tokens y 4 slots de petición, con decodificación greedy, decodificación especulativa activada y thinking desactivado (medianas de tres ensayos):

| Input tokens | Cache | Prefill (tokens/s) | Decode (tokens/s) | TTFT (s) |
| ---: | :--- | ---: | ---: | ---: |
| 32.768 | Cold | 1.945,39 | 40,64 | 16,870 |
| 32.768 | Replay | 56,77 | 42,48 | 0,309 |
| 65.536 | Cold | 2.284,09 | 40,03 | 28,758 |
| 65.536 | Replay | 56,63 | 43,23 | 0,354 |
| 131.072 | Cold | 2.245,61 | 41,04 | 58,492 |
| 131.072 | Replay | 55,35 | 43,21 | 0,415 |
| 262.144 | Cold | 2.325,21 | 39,23 | 113,031 |
| 262.144 | Replay | 51,57 | 40,29 | 0,616 |

Throughput agregado con peticiones concurrentes (caché vacía al inicio, incluye prefill):

| Peticiones concurrentes pico | Input tokens por petición | Output tokens por petición | Tokens/s agregados |
| ---: | ---: | ---: | ---: |
| 1 | 47 | 1.024 | 40,33 |
| 2 | 47 o 49 | 512 | 60,47 |
| 4 | 47 o 49 | 512 | 80,79 |

Generación de código Python, una petición a la vez: 62,77 tokens/s de media en tres ensayos de dos turnos; mediana de decodificación de 58,22 tokens/s en el primer turno y 68,05 tokens/s en el seguimiento. El cálculo divide 3.856 tokens contados por TensorFold entre 61,427 s de tiempo total de decodificación en las seis respuestas, con DSpark y thinking activados, `reasoning effort: xhigh`, temperatura 1,0, top-p 0,95 y top-k 20.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio ocupa 201,2 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria distribuida entre las GPUs que alojan los shards.
- Configuración de referencia del autor: 2 × NVIDIA DGX Spark con paralelismo tensorial TP2 sobre RoCE y TensorFold 1.4.7-dgx.1.
- No cabe en una GPU consumer individual (RTX 4090, 24 GB) dado el tamaño del checkpoint.
- Opciones de despliegue: TensorFold (runtime empleado en las mediciones); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tablas de benchmarks; TTFT en frío de 16,870 s a 32.768 tokens y de 113,031 s a 262.144 tokens; TTFT en replay por debajo de 0,7 s en todos los tamaños medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jones46/DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.80bpw | no disponible | 263.168 tokens (medido) | MIT | Hugging Face, 0 descargas, 0 likes | Cuantización EXL3 a 2,80 bpw; repo de 201,2 GB |
| 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) | Modelo upstream del que deriva esta cuantización |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (modelo original) | Modelo base de DeepSeek |

No se dispone de datos suficientes para comparar rendimiento de calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2,80 bpw es agresiva y puede degradar la calidad respecto al modelo original; no se han publicado benchmarks de calidad que cuantifiquen esa pérdida.
- Requiere las tablas de embedding sin modificar de las capas 1 y 14 procedentes de los shards 47 y 48 del checkpoint upstream; sin ellas el modelo no funciona correctamente.
- Requiere un runtime compatible con el layout EXL3 de DeepSeek V4.1 (TensorFold en las mediciones del autor); no se confirma soporte en otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay validación comunitaria ni evidencia de uso en producción.
- Licencia MIT: permite uso comercial, pero el autor indica que los pesos retienen la licencia MIT y el aviso de copyright de DeepSeek; conviene revisar los términos del modelo original.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es inherente a los modelos de lenguaje.
- Idiomas soportados: no disponible.
- Sesgos conocidos: no disponible.
- El alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/jones46/DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.80bpw
- Modelo base (checkpoint upstream): https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated
- Revisión concreta del checkpoint upstream: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated/tree/b31f078146a93c8c025dfa0b77c4d338a48213d7
- Shard 47 (embeddings capa 1): https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated/blob/b31f078146a93c8c025dfa0b77c4d338a48213d7/model-00047-of-00048.safetensors
- Shard 48 (embeddings capa 14): https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated/blob/b31f078146a93c8c025dfa0b77c4d338a48213d7/model-00048-of-00048.safetensors
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Perfil del autor: https://huggingface.co/jones46
