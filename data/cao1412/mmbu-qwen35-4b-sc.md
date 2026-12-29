# Cao1412/mmbu-qwen35-4b-sc

## Resumen

Cao1412/mmbu-qwen35-4b-sc es un punto de control de investigación publicado por el usuario Cao1412 para la pista 2 (Track 2) del reto MMBU, orientado a la comprensión de imágenes biomédicas. Parte del modelo base Qwen/Qwen3.5-4B (4.539.265.536 parámetros) y añade un ajuste fino supervisado mediante un adaptador LoRA de rango 64, fusionado en el checkpoint final con un factor de escala de 0,75. No se realizó preentrenamiento continuado adicional sobre el modelo original.

El modelo resuelve una tarea de tipo imagen-texto-a-texto (pipeline image-text-to-text): recibe una imagen y un prompt de tarea y devuelve texto descriptivo, etiquetas o cajas delimitadoras. Es relevante porque documenta de forma transparente el proceso de ajuste (237.903 registros supervisados de una sola imagen, procedentes de 74 fuentes, una época y 14.869 actualizaciones) y porque su licencia restringe el uso a la evaluación del envío al reto, sin validación clínica.

El repositorio ocupa 9,1 GB, usa la librería transformers, formato safetensors y no registra descargas ni valoraciones en el momento de la consulta. No hay datos de idiomas declarados ni resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo qwen3_5, imagen-texto-a-texto); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | aio-vishc-ncu-mmbu-evaluation-1.0 (modelo base bajo Apache 2.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, del equipo Qwen, y hereda su preentrenamiento original. Sobre esa base, el autor entrenó un adaptador LoRA de rango 64 durante una época (14.869 actualizaciones) con 237.903 registros supervisados de una sola imagen procedentes de 74 fuentes. El muestreo se realizó dentro de cada fuente y tarea, con un límite de 250 elementos por grupo anotado de una sola clase. Los prompts y textos objetivo se generaron a partir de anotaciones y metadatos mediante plantillas, y el adaptador se fusionó con la base con escala 0,75.

No se emplearon logits, características ni respuestas generadas por modelos maestros (teacher) en este punto de control. Tampoco hubo preentrenamiento continuado, y el checkpoint final excluye los experimentos posteriores de repetición selectiva (*replay*) y ajuste de conteo de cajas probados después de la selección del modelo. El checkpoint se presenta como un modelo de investigación para el reto MMBU, sin validación clínica.

## Capacidades

- Comprensión de una imagen junto con un prompt de tarea y generación de texto asociado (descripciones, etiquetas y, aparentemente, cajas delimitadoras en tareas de detección).
- Tareas de imagen médica o biomédica derivadas de un conjunto supervisado con 74 fuentes: clasificación de hallazgos, conteo de objetos y localización de regiones.
- Generación conversacional en modalidad imagen-texto, según la etiqueta conversacional del Hub.
- Manejado de distintos tipos de tarea mediante plantillas y prompts derivados de anotaciones.
- No se documentan en la model card capacidades de tool calling, uso de agentes, razonamiento multi-paso, modo de razonamiento especial ni modalidades adicionales de audio o vídeo.

## Casos de uso

- Evaluación comparativa en el reto MMBU: el modelo está pensado para ejecutar el conductor de evaluación del reto y verificar los resultados presentados por el equipo; su licencia cubre explícitamente esa finalidad.
- Investigación en comprensión de imagen biomédica con un modelo de ~4,5B: permite estudiar dinámicas de ajuste con LoRA rango 64 sobre un conjunto supervisado de 237.903 registros sin entrenar desde cero y con coste de cómputo reducido.
- Experimentos de etiquetado asistido de imágenes médicas: puede usarse para generar descripciones o etiquetas preliminares sobre lotes de imágenes y comparar con las anotaciones de referencia en un contexto de laboratorio.
- Análisis de estrategias de fusión de adaptadores: al publicarse el detalle del escalado (0,75) y el número de actualizaciones, sirve como caso de estudio reproducible para investigar el compromiso entre adaptador y modelo base.
- Detección y conteo de regiones en imágenes de microscopía o radiología en un entorno de prueba: el modelo puede intentar devolver cajas o recuentos, pero requerirá validación manual exhaustiva por sus fallos documentados.
- Docencia y formación sobre ajuste fino multimodal: el repositorio incluye instrucciones de carga, divulgación de entrenamiento y referencias de datos que permiten usarlo como ejemplo realista de fine-tuning supervisado atop de Qwen.
- Pruebas de presión sobre la ventana de contexto y los límites de generación: el autor advierte que el modelo puede seguir generando cajas hasta el límite de tokens, lo que lo hace útil para estudiar comportamiento en generación extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (aproximadamente 4,54 mil millones de parámetros): alrededor de 9-10 GB solo en pesos; con el procesador de imágenes y los buffers de activación, el total previsto está en el rango de 12-16 GB en función de la longitud de la secuencia y del tamaño de la imagen.
- GPU recomendadas: ningún modelo concreto indicado por el autor; por tamaño, encajan A100 40/80 GB, H100, L40S, y una RTX 4090 (24 GB) probablemente suficiente en BF16 con imágenes pequeñas. GPUs de 16 GB (RTX 4080, A4000) pueden requerir cuantización o reducir el tamaño de imagen.
- Cuantización: el repositorio no ofrece versiones GGUF ni cuantizadas; la cuantización a 8 bits (bitsandbytes) o 4 bits podría reducir la huella a aproximadamente 5-8 GB, pero no está verificada por el autor.
- Opciones de despliegue: transformers (librería declarada), además de servidores compatibles con endpoints; la model card remite a instrucciones de carga en MMBU_EVAL.md. vLLM, TGI, llama.cpp y Ollama no están documentados como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cao1412/mmbu-qwen35-4b-sc | 4.539.265.536 | No disponible | Imagen-texto a texto | aio-vishc-ncu-mmbu-evaluation-1.0 (base Apache 2.0) | Hugging Face (sin descargas registradas) |
| Qwen/Qwen3.5-4B | No disponible en la informacion | No disponible | Texto (y multimodal según el pipeline del modelo base) | Apache 2.0 | Hugging Face |
| Otros modelos MMBU Track 2 | No disponible | No disponible | Imagen médica-texto | Variable | No disponible |

No se han identificado en la información disponible otros modelos comparables del reto MMBU ni puntos de control de la misma categoría con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sin validación clínica: el autor indica explícitamente que el modelo no es apto para atención de pacientes ni para decisiones clínicas.
- Riesgo alto de error en tareas concretas: puede confundir etiquetas similares, predecir demasiado pocas regiones, contar mal los objetos o devolver cajas delimitadoras imprecisas.
- Generación sin parada natural: el modelo puede seguir generando cajas hasta alcanzar el límite de tokens, lo que exige controles externos de longitud y validación de la salida.
- Licencia restrictiva: la licencia aio-vishc-ncu-mmbu-evaluation-1.0 cubre la contribución de ajuste y permite descargar el checkpoint para evaluar el envío o verificar resultados MMBU; no está redactada como licencia permisiva de uso comercial general. El modelo base mantiene Apache 2.0.
- Ejecución experimental excluida: el checkpoint final no incorpora las mejoras probadas después de la selección del modelo (repetición selectiva y actualizaciones de conteo de cajas), por lo que puede ser peor que versiones experimentales no publicadas.
- Idiomas y contexto sin documentar: no hay información sobre lenguas cubiertas ni sobre la ventana de contexto máxima.
- Cero formación de comunidad: sin descargas ni valoraciones, no existe evidencia externa de uso ni de estabilidad en producción.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Cao1412/mmbu-qwen35-4b-sc
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Instrucciones de carga y ejemplos de salida: MMBU_EVAL.md (en el repositorio)
- Divulgación de entrenamiento: disclosure.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Licencia del modelo base (Apache 2.0): LICENSE.base (en el repositorio)
- Registro de cambios: CHANGES.md (en el repositorio)
- Créditos de conjuntos de datos: ATTRIBUTIONS.md (en el repositorio)
- Aclaraciones sobre las fuentes: DISCLOSURE_ADDENDUM.md (en el repositorio)
