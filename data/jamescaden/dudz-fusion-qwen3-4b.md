# jamescaden/DudZ-Fusion-Qwen3-4B

## Resumen

DudZ-Fusion-Qwen3-4B (DudZ Fusion v3 · Qwen3-4B Compact) es un empaquetado alternativo de los pesos originales de Qwen/Qwen3-4B, publicado por el usuario jamescaden. No es un modelo nuevo ni un ajuste fino: el autor lo describe como un cambio en la forma de almacenar y ejecutar el modelo, sin entrenamiento, sin fusión de pesos y sin cuantización de menor precisión. Conserva todos los pesos BF16 originales bit a bit y reduce el tamaño del checkpoint de 8,061 GB a 5,310 GB, un ahorro de 2,751 GB (34,1 %).

La relevancia es de infraestructura: propone una imagen compacta con el tokenizador incluido y un runtime propio, lo que permite ejecutar el modelo en local sin descargar un segundo checkpoint. El coste es de portabilidad: los binarios incluidos requieren Windows x64, CPython 3.13 y GPU con compute capability 12.0 (probado en una RTX 5090 de 32 GB con CUDA 13.0), y no existe runtime para Linux, macOS, AMD ni CPU. Además, los cargadores genéricos de Transformers, los lectores GGUF y Kestrel no pueden leer esta imagen.

La librería declarada es `dudz-fusion`, la licencia es Apache 2.0 (heredada del modelo base) y el modelo está orientado a generación de texto con una ventana declarada de 8.192 tokens. El repositorio tiene 57 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-4B (detalle interno no disponible en la model card) |
| Parametros totales | No disponible de forma explícita; el nombre del modelo indica 4B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (incluye historial de chat, formateo del prompt y salida) |
| Tipos de cuantizacion | No disponible; el empaquetado conserva pesos BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Imagen propietaria de DudZ Fusion (no safetensors, no GGUF); requiere el runtime incluido |
| Tamano del repositorio | 5,3 GB (imagen compacta de 5,310 GB frente a 8,061 GB del original) |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | dudz-fusion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento de Qwen3-4B; la model card no aporta detalles sobre número de capas, dimensiones, datos de entrenamiento, número de tokens ni si hubo RLHF o DPO. Lo único relevante a nivel de arquitectura es el mecanismo de empaquetado: DudZ Fusion almacena los pesos BF16 originales en una imagen compacta, junto con el tokenizador, y el runtime incluido los reconstruye en tiempo de ejecución. El autor afirma que la verificación comparó la build descargada con el original en 398 tensores, 150 comparaciones de preguntas y siete comprobaciones de generación, y que un fallo en la comparación detiene el benchmark.

No hay innovaciones de decodificación especulativa, atención lineal ni técnicas de atención alternativas documentadas. El modo de chat usa decodificación greedy con el modo de razonamiento (etiquetas think) desactivado por defecto.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no listados en la ficha; hereda los del modelo base).
- Razonamiento de varios pasos y resolución de preguntas de opción múltiple: el autor reporta 91/120 aciertos en una selección de preguntas.
- Comprensión de prompts largos: el estudio de contexto completo midió 193,37 tokens/s de media en 22 ejecuciones con entradas de hasta 8.000 tokens.
- Conversación interactiva con historial dentro de la ventana de 8.192 tokens.
- Ejecución completamente offline tras el setup, gracias al tokenizador incluido en la imagen.
- Modo de razonamiento (etiquetas think) presente en el modelo base, aunque el chat lo desactiva por defecto.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo Windows con GPU NVIDIA de arquitectura Blackwell: el flujo `Setup.cmd` y `Chat.cmd` permite arrancar un chat offline sin descargar checkpoints adicionales, siempre que se cumplan los requisitos de CPython 3.13 y compute capability 12.0.
- Evaluación de la fidelidad del empaquetado: el script `Benchmark.cmd` compara tokens y puntuaciones BF16 contra el modelo original y detiene la ejecución si la comparación falla, lo que sirve para auditar que la compresión es realmente sin pérdida.
- Investigación sobre almacenamiento de checkpoints: el ahorro del 34,1 % con preservación bit a bit de los pesos BF16 es un caso de estudio para quienes trabajan en formatos de pesos y distribución de modelos.
- Pruebas de rendimiento de decodificación en contexto largo: el modo `--full-context` con `--rounds` permite medir throughput con longitudes fijas de entrada y salida, útil para caracterizar una GPU concreta.
- Desarrollo de aplicaciones de chat con límite de respuesta configurable: los comandos `/limit 384` y `/new` permiten acotar la longitud de salida y reiniciar el historial, adecuado para prototipos de asistentes con presupuesto de tokens fijo.
- Validación de respuestas en dominios sensibles: dado que el autor recomienda comprobar las respuestas importantes y que las puntuaciones en pruebas pequeñas no establecen una clasificación general de calidad, encaja como banco de pruebas para preguntas de opción múltiple y preguntas cortas antes de desplegar el modelo base en producción.

## Benchmarks y rendimiento

Datos publicados por el autor (una RTX 5090 de 32 GB, batch uno, excluyendo el tiempo de procesado del prompt):

| Prueba | Resultado |
|---|---|
| Precisión en selección de opción múltiple | 91/120 |
| Preguntas cortas | 7/10 |
| Preguntas largas con formato estricto | 12/20 |
| Decodificación a 8.000 tokens de entrada, 65 tokens de salida | 224,75 tokens/s (mediana) |
| Decodificación a 8.000 tokens de entrada, 192 tokens de salida | 221,64 tokens/s (mediana) |
| Chat rápido con 8.000 tokens de entrada, 110 tokens visibles | 223,0 tokens/s |
| Estudio de contexto completo (22 ejecuciones) | 193,37 tokens/s |
| Test de 8.000 tokens en el estudio de prelanzamiento | 222,28 tokens/s |
| Chat rápido en vivo con entrada larga (110 tokens visibles) | 191,4 tokens/s |

El autor advierte de que la actividad de otras aplicaciones en la GPU, el driver, la longitud de la respuesta, el streaming y la configuración de energía afectan a los resultados, y que no se garantizan 200 tokens/s. En la comparación con un GGUF de 4 bits local, el GGUF ocupó menos almacenamiento y decodificó más rápido; la ventaja de Fusion es conservar los valores BF16 originales.

## Requisitos de hardware

- VRAM: el autor recomienda al menos 14 GB libres en la GPU como margen inicial; el mínimo no se midió.
- Disco: al menos 20 GB libres, incluyendo el modelo y PyTorch con archivos temporales.
- GPU probada: NVIDIA RTX 5090 de 32 GB, driver 621.14, compute capability 12.0, CUDA 13.0, PyTorch y Transformers 5.13.1.
- Otras GPU NVIDIA: no probadas.
- GPU de consumo: el único caso validado es la RTX 5090; no hay datos para RTX 4090, 3090 u otras.
- Plataformas no soportadas: no hay runtime para Linux, macOS, DGX Spark, AMD ni CPU.
- Despliegue: runtime propio de DudZ Fusion mediante `Setup.cmd` y `Chat.cmd`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni con AutoModel de Transformers.
- Latencia y throughput: ver la tabla de benchmarks; el tiempo hasta el primer token se publica en el archivo BENCHMARKS.md del repositorio, no en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DudZ-Fusion-Qwen3-4B | 4B (según nombre) | 8.192 tokens | Apache 2.0 | Windows x64, CPython 3.13, GPU compute capability 12.0 | Pesos BF16 sin pérdida; imagen de 5,310 GB; 57 descargas |
| Qwen/Qwen3-4B (original) | 4B | No disponible en esta ficha | Apache 2.0 | Multiplataforma vía Transformers y formatos estándar | Carpeta de 8,061 GB; comportamiento idéntico según el autor |
| GGUF de 4 bits del Qwen3-4B | 4B | No disponible en esta ficha | Apache 2.0 | Amplia (llama.cpp y derivados) | Menos almacenamiento y decodificación más rápida, pero con pérdida de precisión |

## Limitaciones y advertencias

- El modelo conserva los errores del Qwen3-4B original: el autor indica explícitamente que retiene su comportamiento aprendido, incluidas sus equivocaciones.
- Riesgo de alucinación: el autor recomienda comprobar las respuestas importantes y señala que las puntuaciones de una prueba pequeña no establecen una clasificación general de calidad.
- Portabilidad muy limitada: solo Windows x64, CPython 3.13 y GPU con compute capability 12.0; sin soporte para Linux, macOS, AMD ni CPU.
- Incompatibilidad con el ecosistema estándar: AutoModel de Transformers, los cargadores GGUF y el reproductor Kestrel no leen esta imagen; hay que descargar el repositorio completo con su runtime.
- Ventana de contexto de 8.192 tokens compartida entre historial, formateo del prompt y salida; una entrada de 8.000 tokens deja solo 192 tokens para la respuesta.
- El chat usa decodificación greedy con el modo de razonamiento desactivado por defecto, lo que puede reducir la calidad en tareas que se benefician de razonamiento explícito.
- El rendimiento medido corresponde a una única configuración (RTX 5090, driver 621.14) y el propio autor advierte de que 200 tokens/s no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar PROVENANCE.md del repositorio para la verificación de archivos y la procedencia de los binarios incluidos.
- Los idiomas soportados no están documentados en la ficha; hay que remitirse al modelo base para conocerlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B
- Discusión para feedback: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/discussions/1
- Benchmarks y datos brutos: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/BENCHMARKS.md
- Procedencia, licencia y resolución de problemas: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/PROVENANCE.md
- Licencia Apache 2.0: https://huggingface.co/jamescaden/DudZ-Fusion-Qwen3-4B/blob/main/LICENSE
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Python 3.13 para Windows: https://www.python.org/downloads/windows/
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
