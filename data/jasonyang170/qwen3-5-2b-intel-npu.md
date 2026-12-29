# JasonYANG170/Qwen3.5-2B-Intel-NPU

## Resumen
Qwen3.5-2B-Intel-NPU es un paquete de inferencia híbrida para las unidades de procesamiento neuronal (NPU) de Intel y CPU, construido a partir del modelo base multimodal Qwen/Qwen3.5-2B y publicado por el usuario JasonYANG170 en Hugging Face. No es un modelo entrenado desde cero, sino una conversión del modelo original a OpenVINO IR con pesos FP16 y un script de entrada en Python que reparte las operaciones entre la NPU y la CPU.

El paquete incluye 248 capas de proyección convertidas a FP16, los pesos de host, el IR de OpenVINO y el punto de entrada de inferencia, de modo que no es necesario descargar el modelo base por separado. Su relevancia radica en que permite ejecutar un modelo de lenguaje y visión de código abierto en hardware Intel consumer sin GPU dedicada, usando la NPU mediante OpenVINO en lugar de CUDA.

El repositorio ocupa 4,4 GB y se distribuye bajo licencia Apache 2.0. La tarea declarada es image-text-to-text (visión-lenguaje), con etiquetas de multimodal, fp16, openvino e intel-npu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-2B; conversion a OpenVINO IR con gráficos FP16 para NPU y CPU |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo 4,4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos y graficos IR); no se declaran otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, OpenVINO IR (directorio `ir`) y pesos de host en shards |

## Arquitectura y entrenamiento
El paquete no incluye un entrenamiento propio: toma Qwen/Qwen3.5-2B como base y lo transforma para ejecutarse en Intel NPU y CPU. La model card describe un esquema en el que las operaciones de matriz de proyección y feed-forward del modelo visual y del modelo de lenguaje se delegan a la NPU, mientras que la CPU se encarga del preprocesamiento, los embeddings, el estado de atención, la normalización y la salida de vocabulario.

Las matrices FP16 del directorio `ir` se organizan reutilizando los gráficos de multiplicación de matrices por dimensiones de entrada y salida; el archivo `npu.json` mapea los pesos a las matrices de proyección de los shards. El modelo procesa bloques de 64 posiciones o una única posición de generación cada vez. No hay información proporcionada sobre tokens de entrenamiento, composición del dataset ni técnicas de entrenamiento por refuerzo.

## Capacidades
- Generación de texto y comprensión de imágenes mediante pipeline image-text-to-text (multimodal).
- Conversación multi-turno en formato conversacional.
- Ejecución de proyecciones en NPU de Intel, con fallback estricto: si el dispositivo NPU falla, el script da error y no cambia silenciosamente a CPU.
- Compilación y caché de OpenVINO IR en la primera carga para el hardware local.
- Capacidades de razonamiento o etiquetas think, tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso
- Descripción y etiquetado de imágenes en local: el modelo puede generar descripciones textuales de una imagen pasada como argumento al script (`python run.py input.png --prompt "..."`), lo que permite construir un pipeline de anotación automática sin GPU dedicada.
- Asistencia en equipos Intel integrados y portátiles: al repartir las proyecciones en la NPU y ejecutar el resto en CPU, permite ejecutar un modelo de 2B multimodal en portátiles o mini-PC con NPU Intel, donde no hay CUDA.
- Preguntas y respuestas visuales (VQA) para prototipos: se puede integrar el script de inferencia en un servicio local para consultas sobre imágenes con un prompt textual.
- Automatización de documentación: dada una captura o diagrama, el modelo genera texto descriptivo o resumen; útil en flujos internos con requisitos de confidencialidad porque no depende de servicios en la nube.
- Validación de modelos en entornos de borde: útil para medir el rendimiento real de la NPU Intel con un VLM de 2B antes de comprometerse con infraestructura.
- Laboratorios de investigación y evaluación: como referencia reproducible de conversión a OpenVINO IR y reparto NPU/CPU, para comparar esquemas de despliegue o estudiar el comportamiento de un VLM en aceleradores de baja potencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 4,4 GB y se ejecuta en NPU Intel y CPU, con uso de memoria de host, por lo que no requiere VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el paquete está diseñado para NPU Intel y CPU. No se citan modelos de GPU compatibles.
- Cabe en GPU consumer: no aplica con este formato; la ejecución está orientada a NPU/CPU Intel.
- Software requerido: controlador de NPU Intel, Python 3.11–3.13 de 64 bits, OpenVINO y las dependencias del `requirements.txt`.
- Opciones de despliegue: punto de entrada `run.py` del repositorio. La model card indica explícitamente que una carga estándar con Transformers no activa automáticamente la NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card advierte de que no se han realizado pruebas de inferencia extremo a extremo en hardware local.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato principal |
|---|---|---|---|---|---|
| Qwen3.5-2B-Intel-NPU (este paquete) | No disponible (base Qwen3.5-2B) | No disponible | Sí | Apache 2.0 | safetensors + OpenVINO IR |
| Qwen/Qwen3.5-2B (modelo base) | 2B por nombre del modelo | No disponible | Sí (base de este paquete) | Apache 2.0 | safetensors |

No se dispone de información sobre alternativas comparables específicas para NPU Intel en este reparto, por lo que la comparativa se limita al modelo base frente a su paquete convertido.

## Limitaciones y advertencias
- La inferencia solo funciona a través de `run.py`; cargar los pesos con Transformers no activa la NPU.
- Requiere controlador de NPU Intel y OpenVINO; en entornos sin NPU compatible el script fallará en lugar de ejecutar en CPU.
- No se han validado pruebas de inferencia extremo a extremo en hardware local según la model card.
- La primera carga compila y guarda en caché el IR de OpenVINO; los pesos y datos intermedios consumen memoria de host considerable.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no hay validación comunitaria.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No hay información sobre sesgos, alucinaciones, cobertura de idiomas ni contexto máximo en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero los términos de uso del modelo base Qwen deben verificarse por separado.

## Enlaces
- Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-2B-Intel-NPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
