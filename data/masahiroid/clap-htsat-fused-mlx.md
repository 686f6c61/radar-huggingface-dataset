# masahiroid/clap-htsat-fused-mlx

## Resumen

CLAP (Contrastive Language-Audio Pretraining) es un modelo de representación conjunta audio-texto que proyecta ambas modalidades a un espacio compartido de embeddings de 512 dimensiones, permitiendo tareas de recuperación y comparación cruzada entre sonido y lenguaje natural. El checkpoint original `laion/clap-htsat-fused` fue desarrollado por LAION y se basa en la arquitectura HTSAT (Hierarchical Token-Semantic Audio Transformer) para la torre de audio, combinada con una torre de texto transformer. Esta versión concreta es una conversión de formato realizada por el usuario masahiroid para ejecutar el modelo de forma nativa en Apple Silicon mediante MLX.

El repositorio no introduce ningún reentrenamiento ni ajuste fino: es una conversión directa del checkpoint original en revisión `365dea6ef167def6676140ed93bbc43f84dabb28`, en precisión F32 (no cuantizado a 4 bits). Incluye tanto la torre de texto como la de audio, ambas cabezas de proyección, las rutas de audio corta (sin fusión) y larga (con fusión), y las escalas logit entrenadas. El tamaño del repositorio es de 1,9 GB.

La relevancia de esta ficha es práctica: permite a desarrolladores que trabajan en macOS con chips Apple Silicon ejecutar CLAP sin depender de PyTorch, con un runtime MLX de formas fijas y batch 1. No es un checkpoint para `mlx-lm` ni `mlx-embeddings`, sino un ejecutor de grafo personalizado incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTSAT (torre de audio) + transformer de texto, con cabezas de proyección a espacio compartido de 512 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | texto fijado a 77 tokens; audio en ventanas de 10 segundos con fusión para clips largos |
| Tipos de cuantizacion | F32 (baseline, sin cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos originales); MIT para el código de runtime y conversión |
| Formato de pesos | MLX (formas fijas, batch 1); también disponible en CoreML y Core AI en repos separados |

## Arquitectura y entrenamiento

El modelo es una arquitectura de doble torre: una torre de audio basada en HTSAT que procesa características log-mel y una torre de texto transformer que procesa tokens. Ambas torres producen embeddings que se proyectan a un espacio compartido de 512 dimensiones y se normalizan en L2, de modo que la similitud coseno entre un embedding de audio y uno de texto mide su correspondencia semántica. La variante "fused" del checkpoint original incorpora rutas de audio corta y larga, con fusión de ventanas para clips de audio largos y escalas logit entrenadas que se aplican a la matriz de similitud coseno.

Esta conversión no aporta entrenamiento nuevo. El autor indica explícitamente que se trata de una conversión de formato del checkpoint original, sin fine-tuning ni reemplazo de pesos. Las adaptaciones técnicas documentadas incluyen la precomputación de la selección de ruta de fusión y las máscaras de ventana desplazada para la exportación estática batch 1, y la reexpresión de la interpolación temporal bicúbica mediante gathers con el mismo kernel (a=-0.75, align_corners=True) para evitar un operador bicúbico no soportado. La paridad numérica con el modelo original en PyTorch se verificó tras estas adaptaciones.

## Capacidades

- Generación de embeddings de audio y de texto en un espacio compartido de 512 dimensiones, aptos para comparación por similitud coseno.
- Recuperación audio-texto y texto-audio (por ejemplo, buscar el clip que corresponde a una descripción).
- Clasificación zero-shot de audio mediante comparación con etiquetas textuales.
- Procesamiento de audio corto (ruta sin fusión) y de audio largo (ruta con fusión de ventanas).
- Cálculo de logits CLAP con las escalas logit entrenadas del checkpoint original (`clap_logits`).
- Compatibilidad con las convenciones `get_text_features` y `get_audio_features` del modelo original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representación, no generativo conversacional.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Búsqueda semántica de audio en bibliotecas de sonido: indexar los embeddings de audio de un catálogo y consultar con descripciones en lenguaje natural para recuperar los clips más similares por similitud coseno.
- Etiquetado automático de clips: comparar el embedding de un fragmento de audio con embeddings de un conjunto de etiquetas textuales para asignar categorías sin entrenamiento supervisado adicional.
- Detección y clasificación de eventos sonoros en entornos Apple Silicon: usar el runtime MLX para procesar ventanas de 10 segundos en local, sin GPU dedicada, en flujos de monitorización o análisis.
- Prototipado de aplicaciones de música y podcasts en macOS: generar embeddings de fragmentos y construir funciones de recomendación o búsqueda por descripción dentro de una app nativa.
- Evaluación de pipelines de audio en investigación: disponer de una implementación MLX con paridad numérica verificada (diferencia máxima absoluta de 1,989305e-06) para comparar resultados frente a la implementación PyTorch de referencia.
- Filtrado de datasets de audio: calcular similitudes entre clips y descripciones para depurar o seleccionar muestras en la preparación de datos de entrenamiento.
- Integración en apps iOS/macOS mediante las conversiones CoreML y Core AI del mismo autor, para despliegue en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la validación de paridad numérica frente al checkpoint original en PyTorch: diferencia absoluta máxima de 1,989305e-06 y similitud coseno mínima de 0,999999999934, sobre seis entradas de texto y tres señales de audio para cada ruta (con y sin fusión). El autor declara explícitamente que no se reclama mejora de calidad, robustez ni velocidad de dispositivo, y que la validación con señales sinusoidales y de ruido no constituye un benchmark de calidad de recuperación con audio natural.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX (probado con MLX 0.32.4). No está pensado para GPU NVIDIA.
- VRAM/unified memory estimada: el repositorio ocupa 1,9 GB en F32; la memoria en ejecución será del orden de esa cifra más los buffers intermedios del grafo, aunque el autor no publica mediciones.
- GPU recomendadas: no aplica en el sentido convencional; requiere chips Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No se especifican modelos concretos probados.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se indica el mínimo exacto.
- Opciones de despliegue: runtime MLX propio incluido en el repositorio (`graph_mlx.py`, `inference.py`); no es compatible con vLLM, llama.cpp, Ollama ni TGI. Existen conversiones CoreML y Core AI en repositorios separados.
- Dependencias: `mlx`, `numpy`, `huggingface_hub` y `transformers==4.57.3`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Runtime |
|---|---|---|---|---|---|
| masahiroid/clap-htsat-fused-mlx | no disponible | texto 77 tokens; audio 10 s | audio-texto (embeddings) | Apache-2.0 (pesos) / MIT (código) | MLX en Apple Silicon |
| laion/clap-htsat-fused (original) | no disponible | texto 77 tokens; audio 10 s | audio-texto (embeddings) | Apache-2.0 | PyTorch |
| masahiroid/clap-htsat-fused-coreml | no disponible | mismas formas fijas | audio-texto (embeddings) | Apache-2.0 / MIT | CoreML |
| masahiroid/clap-htsat-fused-coreai | no disponible | mismas formas fijas | audio-texto (embeddings) | Apache-2.0 / MIT | Core AI |

La comparación relevante es entre formatos del mismo checkpoint: la versión MLX ofrece ejecución nativa en Apple Silicon, mientras que el original requiere PyTorch y las variantes CoreML/Core AI apuntan a otros runtimes de Apple. No se dispone de datos de benchmarks para comparar calidad frente a otros modelos de audio-texto como CLAP de otros checkpoints o modelos de la familia AudioCLIP.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni audio, solo embeddings; no admite tool calling ni razonamiento multi-paso.
- Formas fijas y batch 1: el texto se rellena o trunca a 77 tokens y el audio se procesa en ventanas de 10 segundos; no hay soporte para lotes mayores en esta exportación.
- El audio debe ser mono, en formato float y ya remuestreado a 48.000 Hz; el modelo no acepta formas de onda en bruto, solo características del procesador.
- La selección de ruta corta/larga debe hacerse según el flag `is_longer` devuelto por el procesador, no según la duración; el procesador original puede marcar un clip corto como `is_longer=True` en lotes sin clips largos.
- Los recortes de fusión son aleatorios en el procesador original; para reproducibilidad hay que fijar la semilla de NumPy.
- La validación se hizo con señales sintéticas (sinusoidales y ruido), no con audio natural; no hay evidencia publicada de calidad de recuperación en tareas reales.
- No se documentan sesgos conocidos, cobertura idiomática ni tasas de alucinación; al no ser generativo, el riesgo de alucinación no aplica en el sentido habitual, pero sí el de similitudes engañosas fuera de dominio.
- Licencia: los pesos son Apache-2.0 y el código de runtime MIT; conviene revisar los términos de la model card original antes de uso comercial.
- El autor advierte de revisar el código Python incluido antes de ejecutarlo; los datos del modelo se guardan sin checkpoints pickle.
- Repositorio con 76 descargas y 0 likes: poca validación comunitaria, lo que aumenta el riesgo de problemas no documentados en producción.

## Enlaces

- Repositorio MLX: https://huggingface.co/masahiroid/clap-htsat-fused-mlx
- Modelo base original: https://huggingface.co/laion/clap-htsat-fused
- Revisión concreta del checkpoint fuente: https://huggingface.co/laion/clap-htsat-fused/tree/365dea6ef167def6676140ed93bbc43f84dabb28
- Conversión CoreML: https://huggingface.co/masahiroid/clap-htsat-fused-coreml
- Conversión Core AI: https://huggingface.co/masahiroid/clap-htsat-fused-coreai
