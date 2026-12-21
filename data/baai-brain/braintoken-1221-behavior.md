# baai-brain/braintoken-1221-behavior

## Resumen

BrainToken Behavior es un tokenizador neural de 650 millones de parámetros para señales conductuales y fisiológicas continuas dentro del ecosistema BrainMU 1.0, desarrollado por BAAI-Brain-Inspired-Group. Su función no es generar texto, sino convertir series temporales como velocidad de carrera, área pupilar o saturación de oxígeno en sangre en representaciones discretas (tokens) mediante cuantización vectorial, y reconstruirlas a partir de esos tokens.

El modelo emplea la misma arquitectura y los mismos ocho libros de códigos para codificar señales de humanos, monos y ratones, lo que facilita el análisis comparativo entre especies. Cada token agrupa ocho índices, uno por libro de códigos, y el decoder reconstruye la señal original junto con su posición temporal. Es relevante porque propone una interfaz unificada de tipo "lenguaje" para datos neurocientíficos y fisiológicos, lo que permite aplicar técnicas de modelado secuencial (transformers, modelos autorregresivos o de difusión) sobre señales biológicas continuas.

La ficha se basa únicamente en los metadatos del Hub y en la model card pública; no se dispone de información sobre datos de entrenamiento, benchmarks ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con cuantizador vectorial (8 libros de códigos) |
| Parámetros totales | 650.268.161 (650,27 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la ventana de entrada admite hasta 7.680 muestras por variable en el ejemplo de la model card |
| Tipos de cuantización | No disponible (los pesos se distribuyen en FP32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | No aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (2,60 GB, EMA de los pesos en FP32) + PyTorch |
| Librería | braintoken |
| Pipeline | feature-extraction |
| Variables soportadas | 178 nombres de variables conductuales/fisiológicas (`bt.behavior_variables()`) |
| Tamaño de parche | 8 muestras consecutivas por parche |
| Libros de códigos | 8 × 4.096 vectores (262.144 parámetros en total) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder simétrico: tanto el encoder como el decoder tienen 24 capas, dimensión oculta de 1.024 y 16 cabezas de atención por capa. El desglose de parámetros es el siguiente: 309.799.168 en el encoder y capas de entrada, 10.862.528 en proyecciones pre y post-cuantización, 262.144 en los ocho libros de códigos y 329.344.321 en el decoder y capas de salida.

El flujo de procesamiento es el siguiente. El modelo procesa una variable cada vez y usa su nombre para seleccionar la regla de normalización correspondiente. Cada parche abarca ocho muestras consecutivas y requiere conocer la frecuencia de muestreo o las marcas de tiempo originales. El encoder contextualiza cada parche y una proyección aprendida reduce su representación a 64 valores. El cuantizador divide esos 64 valores en ocho grupos y empareja cada grupo con el vector más cercano de entre los 4.096 disponibles en su libro de códigos propio; los ocho índices resultantes forman un único token (forma `[N, 8]`). El decoder reconstruye la señal a partir de los tokens y de sus posiciones temporales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. La model card solo indica que el modelo cubre humanos, monos y ratones con los mismos libros de códigos.

## Capacidades

- Tokenización y reconstrucción de series temporales fisiológicas y conductuales continuas (velocidad de carrera, área pupilar, saturación de oxígeno en sangre, entre otras).
- Soporte de 178 variables distintas, seleccionables por nombre, con normalización específica por variable.
- Codificación en tokens discretos de ocho índices por parche de ocho muestras, apta para alimentar modelos secuenciales posteriores.
- Decodificación de tokens a valores físicos en las unidades originales (`window.to_physical(decoded)`).
- Manejo de ventanas de hasta 7.680 muestras en el ejemplo documentado, con decodificación en modo `tiled`.
- Procesamiento independiente de una variable cada vez (no multimodal simultáneo en una sola pasada).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Análisis de experimentos de neurociencia comparada: tokenizar velocidad de carrera, área pupilar y saturación de oxígeno de humanos, monos y ratones con los mismos ocho libros de códigos permite construir representaciones alineadas entre especies y comparar dinámicas conductuales en un espacio común.
- Preprocesamiento para modelos generativos de señales biológicas: los tokens discretos `[N, 8]` sirven como entrada a transformers autorregresivos o modelos de difusión que modelen la dinámica conductual, reduciendo la dimensionalidad de series continuas a un vocabulario manejable.
- Compresión y almacenamiento de registros fisiológicos: la codificación en tokens discretos permite almacenar señales de laboratorio con menor huella que las series en coma flotante, con reconstrucción posterior mediante el decoder.
- Detección de anomalías en registros conductuales: la diferencia entre la señal original y la reconstruida (`x_hat`) puede usarse como señal de error para localizar segmentos atípicos, artefactos de registro o eventos fisiológicos anómalos.
- Segmentación y etiquetado de estados conductuales: los tokens discretos facilitan agrupar segmentos temporales en clústeres o estados (reposo, locomoción, exploración) mediante modelos sobre la secuencia de tokens.
- Búsqueda y recuperación de segmentos similares: al disponer de representaciones discretas, se pueden indexar ventanas de registro y recuperar episodios conductualmente parecidos entre sujetos o sesiones.
- Integración en pipelines de análisis neurocientífico: la API de Python (`bt.load`, `model.prepare`, `model.encode`, `model.decode`) permite insertar el tokenizador como paso intermedio en flujos existentes de procesamiento de datos de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de reconstrucción (error cuadrático medio, correlación, etc.), comparativas con otros tokenizadores ni evaluaciones downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen en FP32 (2,60 GB), por lo que se necesitan aproximadamente 3 GB de VRAM solo para los pesos; con activaciones y buffers de la ventana de hasta 7.680 muestras, el requisito práctico se sitúa por encima de 4 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible en la documentación. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores, así como en A100, H100 o L40S para procesamiento por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM, dado el tamaño de 650 M de parámetros en FP32.
- Opciones de despliegue: la librería oficial `braintoken` (PyTorch) con `bt.load("behavior")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. BrainToken Behavior es un tokenizador específico de señales conductuales y fisiológicas dentro del ecosistema BrainMU 1.0, y la model card no menciona alternativas ni referencias a otros tokenizadores de series temporales.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BrainToken Behavior | 650,27 M | No disponible (ventana de hasta 7.680 muestras en el ejemplo) | Apache 2.0 | Hugging Face (`baai-brain/braintoken-1221-behavior`) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al entrenarse con datos de humanos, monos y ratones, el comportamiento fuera de esas especies o de las 178 variables soportadas no está garantizado.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero la reconstrucción es aproximada por construcción: la cuantización a 8 × 4.096 vectores introduce error de reconstrucción cuyo rango no se documenta.
- Limitaciones de contexto o idioma: el modelo procesa una variable cada vez y requiere conocer la frecuencia de muestreo o las marcas de tiempo; no soporta texto ni otros idiomas. La ventana máxima documentada en el ejemplo es de 7.680 muestras, y no se especifica si existe un límite arquitectónico estricto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: el modelo tiene 2 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopción muy incipiente; la librería `braintoken` es específica y no estándar; no hay benchmarks públicos ni métricas de reconstrucción que permitan estimar la calidad en un caso de uso concreto; el repositorio ocupa 2,6 GB en FP32 sin variantes cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baai-brain/braintoken-1221-behavior
- Colección BrainToken 1221: https://huggingface.co/collections/baai-brain/braintoken-1221-6b267adf9fb1ac3abf066658
- Repositorio GitHub: https://github.com/BAAI-Brain-Inspired-Group/braintoken
- Documentación de la API Python: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/usage.md
- Guía de entradas: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/inputs.md#behavior
- Arquitectura: https://github.com/BAAI-Brain-Inspired-Group/braintoken#architecture
- Notebooks de ejemplo: https://github.com/BAAI-Brain-Inspired-Group/braintoken#notebooks
- Citación: https://github.com/BAAI-Brain-Inspired-Group/braintoken#citation
