# BuilderHelm/Kanso-Satori-1.0

## Resumen

Kanso Satori 1.0 es un modelo de lenguaje especializado en la limpieza y el formateo de texto dictado por voz, desarrollado por BuilderHelm para su aplicación ZenVoice. Parte de Qwen3-4B-Instruct-2507 y se ha afinado mediante LoRA (rango 32, alpha 64) para una tarea muy concreta: tomar la salida cruda de un sistema de reconocimiento automático del habla (ASR) y devolver texto escrito correcto, con puntuación, mayúsculas, eliminación de muletillas y reinicios falsos, y normalización inversa de números, fechas, horas, importes, correos, URL y teléfonos.

El modelo se distribuye como un artefacto de 4 bits cuantizado con DWQ (distilled weight quantization), una técnica que ajusta las escalas de cuantización para que la distribución de tokens del modelo de 4 bits coincida con la del modelo bf16 sobre los prompts de entrenamiento de Kanso. Según la model card, esta versión de 4 bits es tan precisa como la bf16 sin cuantizar y pesa 2,26 GB, lo que permite ejecución completamente local en Apple Silicon mediante MLX.

Con 4.022 millones de parámetros y una velocidad de decodificación de unos 47 tok/s en un Apple M5, Kanso Satori 1.0 es relevante porque demuestra que un modelo de 4B cuantizado a 4 bits puede resolver con calidad casi de producción una tarea de postprocesado lingüístico que tradicionalmente se aborda con reglas o modelos mucho mayores. Su licencia Apache 2.0 facilita la integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507), cuantizado a 4 bits con DWQ |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 1.024) |
| Tipos de cuantizacion | 4-bit DWQ (version distribuida); existe variante 3-bit DWQ documentada en la model card; bf16 en el repo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,26 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-4B-Instruct-2507. El proceso de construcción tiene dos etapas: primero se entrenó un adaptador LoRA (rango 32, alpha 64, escala 2.0, dropout 0.05) sobre las 36 capas y todos los módulos lineales, partiendo de `mlx-community/Qwen3-4B-Instruct-2507-4bit` en la revisión `50d4277`. El entrenamiento usó decaimiento coseno de 1e-4 a 1e-6 durante 3.400 pasos, batch de 2, 3.500 iteraciones, longitud máxima de 1.024 y gradient checkpointing. Después, el adaptador se fusionó en los pesos bf16 y el resultado se cuantizó a 4 bits con DWQ, que ajusta las escalas de cuantización para preservar la distribución de tokens del modelo original sobre los prompts de entrenamiento.

Una innovación destacable es el uso obligatorio de la plantilla `chat_template.jinja` incluida: el modelo fue entrenado con un bloque think vacío al inicio de cada respuesta, y la plantilla estándar de Qwen3-4B-Instruct-2507 no lo incluye. Sin ese bloque, el primer token se vuelve impredecible y las versiones de menor precisión degeneran en tokens de tool call. La model card también documenta una variante de 3 bits (1,76 GB) con velocidad de 58 tok/s, lo que confirma que el pipeline de cuantización DWQ se aplicó a varios niveles de precisión.

## Capacidades

- Formateo de dictado: restauración de puntuación y mayúsculas en texto procedente de ASR.
- Eliminación de muletillas, tanto al inicio como en mitad de frase, y de reinicios falsos.
- Normalización inversa de texto: conversión de números, importes monetarios, fechas, horas, porcentajes, correos electrónicos, URL y números de teléfono a su forma escrita.
- Reparación gramatical que preserva el significado y la formulación original del hablante.
- Adaptación de tono y mayúsculas al contexto de una aplicación, si se proporciona una línea `app:` en el prompt.
- Generación de texto conversacional y de instrucciones, heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling heredado del modelo base, aunque la model card advierte que las versiones de baja precisión pueden desviarse hacia tokens de tool call si no se usa la plantilla correcta.
- Ejecución totalmente local en Apple Silicon mediante MLX.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Dictado en aplicaciones de productividad: integración en un editor de texto o una app de notas para convertir la salida cruda de ASR en texto listo para publicar, con puntuación y mayúsculas correctas y sin muletillas.
- Correos y mensajes dictados: el modelo restaura direcciones de correo, URL y nombres propios a partir de formas habladas ("john dot smith at example dot com") y ajusta el tono al contexto de la aplicación, lo que lo hace adecuado para redactar mensajes profesionales por voz.
- Notas de reuniones y actas: con dictados de 50 a 99 palabras el modelo mantiene un WER del 10,3% y una F1 de puntuación de 0,815, suficiente para generar actas legibles sin revisión manual extensa.
- Accesibilidad: usuarios con movilidad reducida o dificultades de escritura pueden dictar y obtener texto formal directamente en el campo de destino, gracias a la ejecución local con 0,32 s de media por dictado y 2,65 GB de memoria pico.
- Privacidad y cumplimiento: al ejecutarse íntegramente en el dispositivo, es apto para sectores regulados (sanidad, legal, banca) donde el audio y el texto no pueden salir del equipo.
- Transcripción de entrevistas y apuntes de campo: el modelo normaliza fechas, horas e importes hablados, lo que reduce el trabajo de postprocesado en flujos de investigación cualitativa o periodismo.
- Preprocesado en pipelines de datos: puede usarse como paso de limpieza antes de alimentar un modelo mayor o un sistema de búsqueda, eliminando ruido de ASR y unificando formatos numéricos.

## Benchmarks y rendimiento

Resultados publicados en la model card, decodificación greedy en Apple M5 con MLX 0.32.2.

**eval_v500** (500 dictados, control de fuga, máximo 200 tokens):

| Metrica | v3.2 4-bit DWQ | v3.2 3-bit DWQ | v2.2 Lite (1.7B) | v3.1 (4B anterior) |
|---|---|---|---|---|
| WER | 4,7% | 4,7% | 5,5% | 13,3% |
| Exact match | 67,2% | 64,2% | 65,8% | 49,8% |
| Punct F1 | 0,859 | 0,838 | 0,863 | 0,772 |
| Sentence-start | 95,1% | 93,4% | 94,4% | 82,3% |
| Pesos | 2,26 GB | 1,76 GB | 1,05 GB | 2,26 GB |
| Velocidad | 47 tok/s | 58 tok/s | 73 tok/s | 47 tok/s |

**Datos retenidos de v2.2** (500 filas no usadas en entrenamiento ni en DWQ):

| Metrica | v3.2 4-bit DWQ | v3.2 3-bit DWQ | v2.2 Lite | v3.1 |
|---|---|---|---|---|
| WER | 8,0% | 9,0% | 8,9% | 26,9% |
| Exact match | 40,6% | 37,0% | 37,0% | 10,4% |

**Dictados medios** (150 dictados de 50 a 99 palabras, máximo 400 tokens):

| Metrica | v3.2 4-bit DWQ | v3.2 3-bit DWQ | v2.2 Lite | v3.1 |
|---|---|---|---|---|
| WER | 10,3% | 15,1% | 11,0% | 13,9% |
| Punct F1 | 0,815 | 0,796 | 0,795 | 0,695 |

**Runtime de la app ZenVoice** (mlx-swift-lm, pipeline propio, eval_v500): WER 3,9%, exact match 64,6% (Lite: 4,0% y 65,4%). Tiempo medio de 0,32 s por dictado, memoria pico de 2,65 GB y ningún dictado superó el presupuesto de tiempo de la app.

## Requisitos de hardware

- VRAM/memoria unificada: 2,26 GB de pesos; la app reporta 2,65 GB de memoria pico en ejecución real.
- Plataforma objetivo: Apple Silicon con MLX (la model card cita Apple M5 a 47 tok/s; no se publican cifras para M1, M2, M3 o M4).
- GPU consumer: no se documenta soporte para CUDA ni para GPUs de escritorio; el formato distribuido es MLX safetensors y la librería es `mlx`.
- Despliegue: `mlx_lm` en Python (ejemplo incluido en la model card) y `mlx-swift-lm` en la app ZenVoice. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47 tok/s en decodificación greedy sobre M5; 0,32 s de media por dictado en el pipeline de la app.
- Existe una variante de 3 bits de 1,76 GB que alcanza 58 tok/s, útil en equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (eval_v500) | Exact match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanso Satori 1.0 (4-bit DWQ) | 4,02B | no disponible | 4,7% | 67,2% | Apache 2.0 | Hugging Face, MLX |
| Kanso Satori 1.0 3-bit DWQ | 4,02B | no disponible | 4,7% | 64,2% | Apache 2.0 | Hugging Face, MLX |
| Kanso Koi 1.0 (v2.2 Lite) | 1,7B | no disponible | 5,5% | 65,8% | Apache 2.0 | Hugging Face, MLX |
| Kanso Satori 0.9 (v3.1) | 4B | no disponible | 13,3% | 49,8% | Apache 2.0 | Hugging Face, MLX |

No se dispone de comparación con modelos de limpieza de dictado de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está entrenado para limpiar dictados, no como asistente general; su uso fuera de esa tarea no está validado.
- Dependencia crítica de la plantilla: sin el bloque think vacío que incluye `chat_template.jinja`, el primer token es impredecible y las versiones de baja precisión pueden generar tokens de tool call.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento fuera del inglés, idioma de los ejemplos de la model card.
- Longitud de contexto no publicada; el entrenamiento usó secuencias de hasta 1.024 tokens y los benchmarks se limitaron a 200 y 400 tokens de salida, por lo que los dictados muy largos quedan fuera del régimen validado.
- Riesgo de alucinación y de reescritura semántica: aunque el objetivo es preservar el significado, un modelo generativo puede alterar el contenido; el exact match del 67,2% implica que un tercio de las salidas no coincide exactamente con la referencia.
- El WER sube al 10,3% en dictados de 50 a 99 palabras, frente al 4,7% en dictados cortos; la calidad decae con la longitud.
- Sobre el rendimiento en hardware: las cifras de velocidad son de un Apple M5 y no hay datos para otros chips ni para GPUs NVIDIA.
- Licencia Apache 2.0 permite uso comercial, pero la model card enlaza la licencia del modelo base Qwen3-4B-Instruct-2507, que conviene revisar para obligaciones adicionales.
- No se han documentado sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Modelo base bf16: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-bf16
- Perfil del autor: https://huggingface.co/BuilderHelm
- Página de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia del modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
