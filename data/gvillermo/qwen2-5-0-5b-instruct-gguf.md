# Gvillermo/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario Gvillermo como trabajo de clase de 2º DAM (Fundamentos de IA Generativa). Se ofrecen dos ficheros: Q8_0 (531 MB) y Q4_K_M (398 MB), generados con llama.cpp a partir del modelo base en BF16. El modelo base es un transformer decoder-only de 0,5 B de parámetros (~494 millones según metadatos del Hub) desarrollado por Alibaba Qwen, con ventana de contexto de 32.768 tokens en su versión original.

La relevancia de este repo es práctica: permite ejecutar un modelo de chat en CPU, con menos de 700 MB de RAM ocupada, sin GPU y con velocidades de 48-55 tokens/s en un Intel Core i5-1135G7. Es un caso de uso de despliegue en local para entornos con recursos muy limitados, prototipado educativo y pruebas de pipelines llama.cpp.

Conviene señalar que el repo tiene 0 descargas y 0 likes en el momento de la consulta, y que la validación realizada por el autor se limita a 8 preguntas con comprobación por palabras clave, por lo que no constituye una evaluación de calidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), embeddings compartidos con la capa de salida (290 tensores) |
| Parametros totales | 494.032.768 (~0,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; validado por el autor a 4.096 tokens |
| Tipos de cuantizacion | Q8_0 (8,50 bits/peso reales) y Q4_K_M (6,35 bits/peso reales) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de la familia Qwen2, con dimensión oculta de 896 y embeddings atados (compartidos entre entrada y capa de salida). Esta característica explica que los GGUF de este repo sean más pequeños que los GGUF oficiales de Qwen: el autor empaqueta 290 tensores en lugar de duplicar la matriz de embeddings.

El proceso de conversión y cuantización fue: descarga del modelo base en safetensors BF16, conversión a F16 con `convert_hf_to_gguf.py` (llama.cpp commit `ee46715`), y cuantización con `llama-quantize` (build 12919, commit `92f76e5c5`) a Q8_0 y Q4_K_M desde el F16. Un detalle técnico relevante: como la dimensión oculta 896 no es múltiplo de 256, en Q4_K_M 144 de los 290 tensores no admiten K-quants y caen a Q5_0/Q8_0, lo que eleva el fichero a 6,35 bits/peso en lugar de los ~4,9 esperados. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en espanol e inglés, con plantilla de chat incluida en el GGUF.
- Razonamiento básico y respuesta a preguntas cerradas; el autor reporta 5/8 aciertos en su batería de 8 preguntas.
- Generación de código y comandos: el autor documenta fallos concretos en un comando de Git para crear y cambiar de rama.
- No se documenta soporte de tool calling o function calling en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No hay capacidades de visión, audio ni multimodalidad.
- Soporte multilingüe limitado a es y en según los metadatos del Hub.

## Casos de uso

- Despliegue en local sin GPU: el modelo cabe en 537 MB de RAM en Q4_K_M y alcanza 54,6 tokens/s en un i5-1135G7, lo que lo hace adecuado para portátiles modestos y entornos de aula o demostración.
- Servidor HTTP ligero con llama-server: el autor documenta el arranque con `llama-server -m qwen05-Q4_K_M.gguf --port 8080 --api-key "$LLM_API_KEY"`, útil para exponer un endpoint compatible con OpenAI en una máquina pequeña.
- Prototipado de pipelines de cuantización: sirve como ejemplo reproducible de conversión HF a GGUF y de cuantización con llama.cpp, incluyendo el caso de dimensión oculta no múltiplo de 256.
- Pruebas de integración en LM Studio: el autor lo validó en LM Studio 0.4.25 (motor llama.cpp 2.89.0), por lo que es un candidato para verificar flujos de importación de GGUF.
- Clasificación o extracción simple de texto en espanol e inglés: con 0,5 B de parámetros, es viable para tareas de etiquetado o resumen de una frase siempre que se supervise la salida.
- Generación de texto de relleno o borradores en aplicaciones donde la latencia importa más que la precisión, dado el throughput de 48-55 tokens/s en CPU.
- Evaluación comparativa de cuantizaciones: el repo incluye datos de disco, RAM y tokens/s para F16, Q8_0 y Q4_K_M, útil para estudiar el compromiso entre tamaño y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona únicamente una validación propia con 8 preguntas, ejecutada en LM Studio 0.4.25 con contexto de 4.096 tokens y temperatura 0, sobre un Intel Core i5-1135G7 con 16 GB de RAM y Windows 11:

| Versión | Disco | RAM ocupada | tokens/s | Aciertos (8 preguntas) |
|---|---|---|---|---|
| F16 (no publicada) | 994 MB | 1.212 MB | 27,3 | 5/8 |
| Q8_0 | 531 MB | 667 MB | 48,2 | 5/8 |
| Q4_K_M | 398 MB | 537 MB | 54,6 | 5/8 |

El autor advierte de que las tres versiones fallan las mismas preguntas (17 + 25, comando de Git para crear y cambiar de rama, código HTTP 404) y atribuye esos fallos al tamaño del modelo base, no a la cuantización. También documenta una divergencia: en la pregunta abierta sobre el año de llegada a la Luna, Q4_K_M respondió 1965 mientras Q8_0 y F16 acertaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la validación del autor, que se ejecutó solo en CPU. Como referencia de memoria, Q8_0 ocupa 667 MB de RAM y Q4_K_M 537 MB.
- GPU recomendadas: no disponible. No se documenta ejecución en GPU en la información proporcionada.
- Cabe en GPU consumer: no se aportan datos de VRAM en GPU, pero por tamaño (398-531 MB de fichero) es compatible con cualquier GPU con más de 1 GB de VRAM libre si se compila llama.cpp con soporte CUDA/Metal; esto no está verificado en la información disponible.
- Opciones de despliegue: llama.cpp (llama-server, llama-quantize), LM Studio 0.4.25 con motor llama.cpp 2.89.0, y cualquier runtime compatible con GGUF. El repo está marcado como `endpoints_compatible`.
- Latencia y throughput: 48,2 tokens/s en Q8_0 y 54,6 tokens/s en Q4_K_M sobre Intel Core i5-1135G7, solo CPU, contexto 4.096 tokens, temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gvillermo/Qwen2.5-0.5B-Instruct-GGUF | ~0,5 B | 32.768 (base); validado a 4.096 | GGUF (Q8_0, Q4_K_M) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5 B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face (oficial) |
| GGUF oficiales de Qwen2.5-0.5B-Instruct | ~0,5 B | 32.768 | GGUF | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia principal frente a los GGUF oficiales es el empaquetado con embeddings compartidos (290 tensores), que produce ficheros más pequeños.

## Limitaciones y advertencias

- Modelo muy pequeño (0,5 B): el autor documenta fallos en cálculos sencillos e invención de datos como fechas y nombres.
- Divergencia entre cuantizaciones: Q4_K_M respondió 1965 al año de la llegada a la Luna mientras Q8_0 y F16 acertaron, lo que indica que la cuantización agresiva puede degradar respuestas factuales.
- Validación insuficiente: solo 8 preguntas con comprobación por palabras clave; según el propio autor, detecta si el modelo "se ha roto", no mide su calidad con precisión.
- No apto para decisiones críticas sin revisión humana, según el autor.
- Contexto validado de 4.096 tokens, muy por debajo de los 32.768 del modelo base; no hay datos de comportamiento a contextos largos.
- Idiomas limitados a es y en según los metadatos; no hay evaluación de calidad por idioma.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene conservar los avisos de atribución del modelo base.
- El trabajo se declara como ejercicio de clase, sin garantías de soporte ni actualizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gvillermo/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (conversión y cuantización): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
