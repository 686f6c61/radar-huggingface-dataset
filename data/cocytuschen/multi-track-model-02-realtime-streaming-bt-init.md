# CocytusChen/multi-track-model-02-realtime-streaming-bt-init

## Resumen

Multi-Track Model 02 (BT, inicialización) es un ajuste fino supervisado (SFT) completo de Qwen3-1.7B desarrollado por CocytusChen, orientado a la investigación en modelos de lenguaje en streaming en tiempo real. El modelo procesa episodios donde el texto del usuario llega de forma progresiva, piensa mientras el usuario habla y abre sus respuestas según su propio reloj interno, en lugar de esperar a un turno completo de entrada.

Su relevancia es metodológica: no es un modelo de chat listo para usar, sino el punto de partida de la fase "build 3" del experimento 02 del repositorio del autor, publicado para poder reproducir el entrenamiento desde sus pesos iniciales. Emplea un formato específico con 42 marcadores de un solo token (ids 151669-151710) y un reloj de 50 tokens del modelo por segundo, y requiere el driver orientado a eventos del repositorio para funcionar correctamente.

El modelo tiene 2.031.739.904 parámetros, licencia Apache-2.0 para los pesos, soporta únicamente inglés y está pensado exclusivamente para investigación, no para producción ni como asistente general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B, ajuste fino completo) |
| Parámetros totales | 2.031.739.904 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 12.288 tokens (longitud máxima de entrenamiento); longitud de contexto nativa no disponible |
| Tipos de cuantización | No disponible (pesos en bfloat16; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos); los datos de entrenamiento incluyen fuentes con otras licencias (CC BY-SA 3.0, ODC-BY 1.0, entre otras) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B con las 42 filas de marcadores inicializadas a partir de sus representaciones en texto plano (script `rtstream/prepare_base.py`). El ajuste fino es completo, de 3 épocas, 1.491 pasos de optimizador, batch global de 64, learning rate 1e-5 con warmup de 0.1 y decaimiento coseno, weight decay 1e-4, gradiente clipping de 0.5, longitud máxima de 12.288 tokens y semilla 0. La pérdida es entropía cruzada por token sobre los tokens generados por el modelo (incluidos los marcadores), sin pérdida de temporización. El entrenamiento se realizó en una sola GPU durante 2,9 horas.

Los datos de entrenamiento suman 31.806 filas y 21,8 millones de tokens por época, divididos en tres bloques: 18.209 episodios de streaming (pensamiento y respuestas del profesor sobre entrada transmitida de forma progresiva), 9.555 ramas de recuperación (el modelo "duerme" durante su apertura y da la misma respuesta tarde) y 4.042 filas de chat plano. La regla de frontera ("boundary rule") que da nombre al modelo desplaza una apertura de respuesta que cortaría el pensamiento del profesor a mitad de frase hasta el siguiente límite de frase, o recorta la frase incompleta y convierte el hueco en sueño. Los datos provienen de GSM8K, databricks-dolly-15k, MATH, NuminaMath-1.5, AQuA-RAT, OpenAssistant oasst2, WildChat-1M, anotaciones del AMI Meeting Corpus, transcripciones de NVIDIA FastConformer y síntesis de voz de Kokoro-82M.

## Capacidades

- Generación de texto en inglés con formato de streaming basado en reloj (50 tokens del modelo por segundo).
- Pensamiento durante la entrada del usuario y apertura de respuestas controlada por temporización, mediante 42 marcadores especiales (ids 151669-151710).
- Manejo de episodios con entrada progresiva y ramas de recuperación tras aperturas tardías.
- Compatibilidad con text-generation-inference y endpoints compatibles según los metadatos del Hub.
- No incluye soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito documentado.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en modelos de lenguaje en streaming: usar el modelo como punto de partida de la fase build 3 del experimento 02 del repositorio del autor, reproduciendo el entrenamiento desde estos pesos iniciales.
- Punto de comparación SFT-only: evaluar el efecto del ajuste fino supervisado frente al modelo reportado "B3 final" en tareas de toma de turnos y temporización.
- Experimentos de full-duplex y turn-taking: estudiar cómo un modelo decide cuándo abrir una respuesta mientras recibe entrada continua, usando el driver orientado a eventos del repositorio.
- Evaluación de reglas de frontera: analizar el comportamiento del modelo bajo la regla de frontera en episodios sintéticos generados con las especificaciones del repositorio (`rtstream.eval.threshold_eval`).
- Estudio de ramas de recuperación: investigar cómo el modelo gestiona aperturas tardías tras "dormir" durante su turno de apertura.
- Reproducción de experimentos académicos: servir como referencia reproducible (con las salvedades de reproducibilidad documentadas) para trabajos sobre temporización en modelos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona comandos de evaluación de decodificación en streaming (`rtstream.eval.threshold_eval`) y filas de comparación con el modelo reportado, pero no incluye cifras de benchmarks en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB en bfloat16 (tamaño del repositorio); en cuantizaciones de 8 bits o 4 bits sería menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; el entrenamiento se realizó en una sola GPU (modelo no especificado) durante 2,9 horas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con margen amplio en bfloat16.
- Opciones de despliegue: transformers (4.57.1 o 5.x, con `dtype="bfloat16"` o `"auto"`), vLLM (entorno del repositorio para evaluación en streaming), text-generation-inference (según metadatos del Hub). No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. El modelo requiere el driver orientado a eventos del repositorio para el formato de streaming, por lo que las métricas de latencia dependen de ese entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multi-Track Model 02 BT (este modelo) | 2,03 B | 12.288 (entrenamiento) | Streaming en tiempo real, investigación | Apache-2.0 (pesos) | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B (aprox.) | No disponible en la información | Chat general, multilingüe | Apache-2.0 (según base) | Hugging Face |
| Multi-Track Model 02 B3 final | No disponible en la información | No disponible | Modelo reportado del experimento | No disponible en la información | Hugging Face (enlace en la model card) |

La comparación con alternativas de la misma categoría (modelos de streaming full-duplex) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat listo para usar: espera el flujo de tokens del driver orientado a eventos del repositorio, que inserta las palabras del usuario en sus tiempos de llegada y avanza un reloj con cada token del modelo.
- Uso previsto exclusivamente de investigación; no destinado a producción ni como asistente general.
- Solo inglés; el flujo del usuario es habla simulada, no audio real.
- Los datos de entrenamiento no están cubiertos por la licencia Apache-2.0 de los pesos e incluyen filas con licencias share-alike (CC BY-SA 3.0 de databricks-dolly-15k) y ODC-BY 1.0 (WildChat-1M); conviene revisar cada fuente antes de su uso.
- Reproducibilidad limitada: el archivo de entrenamiento de BT y los episodios del profesor re-temporizados no se publican, por lo que BT no puede reentrenarse solo con la release; estos pesos son el registro.
- El archivo `generation_config.json` contiene los valores por defecto de chat del modelo base y no es la decodificación usada para los resultados reportados.
- Posible riesgo de alucinación no cuantificado en la información disponible; no hay evaluación publicada de sesgos.
- Al cargar con Transformers 4.57 sin especificar `dtype`, el modelo se carga en float32; se recomienda `dtype="bfloat16"` o `"auto"`.

## Enlaces

- Hugging Face: https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming-bt-init
- Modelo reportado (B3 final): https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming
- Repositorio GitHub: https://github.com/CocytusChen/multi-track-model (carpeta `experiments/02-realtime-streaming/`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
