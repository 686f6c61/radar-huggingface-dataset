# DreamStarPaint/SharedDict-Loop

## Resumen

SharedDict-Loop es una modificación de arquitectura Transformer publicada por el usuario DreamStarPaint en Hugging Face y ModelScope. Propone un Transformer con pesos compartidos entre siete grupos funcionales (q, k, v, o, up, gate, down) y cuatro iteraciones de bucle, donde los pesos efectivos de cada grupo e iteración se reconstruyen de forma analítica mediante una respuesta de resonancia en forma cerrada calculada a partir de la entrada. La motivación declarada es eliminar la búsqueda en tablas y la materialización de matrices de pesos efectivas densas en tiempo de ejecución.

El repositorio se presenta como una comparación controlada de siete arquitecturas sobre generación de poesía china clásica bajo un protocolo idéntico. El autor reporta que el esquema analítico compartido es unas 6 veces más rápido y lee 64 veces menos memoria que un banco de pesos por lookup con el mismo presupuesto de parámetros, y que con CUDA Graphs un paso de generación con batch 1 tarda 4,95 ms.

Es relevante como propuesta de investigación sobre eficiencia de memoria y latencia en arquitecturas con pesos compartidos y modulación dependiente de la entrada. No obstante, el repositorio tiene 0 descargas, 0 likes, tamaño de 0,0 GB y no declara pipeline, licencia ni idiomas en los metadatos de Hugging Face, por lo que debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer modificado con diccionario global compartido de bajo rango y modulación analítica; bucle de 4 iteraciones y 7 grupos funcionales (q, k, v, o, up, gate, down) |
| Parametros totales | No disponible de forma agregada; el diccionario compartido se describe con K=16, rs=24 y d_max=768 (el texto de la model card queda truncado en ese punto) |
| Parametros activos | No aplica (no es MoE); todos los componentes del diccionario participan en cada reconstrucción |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en metadatos; la evaluación descrita se realiza sobre generación de poesía china clásica |
| Licencia | Apache 2.0 según la insignia de la model card; el campo de licencia de Hugging Face figura como no disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La arquitectura sustituye los pesos por grupo e iteración por un único diccionario global de bajo rango. Los pesos efectivos se calculan como W_g^eff(t) = Σ_k c_{g,k}^(t) · (U_k V_kᵀ) + E_g, donde U y V son las bases del diccionario (una sola copia compartida por los siete grupos y las cuatro iteraciones), c_{g,k}^(t) son coeficientes de mezcla calculados analíticamente a partir de la entrada, y E_g es un residual por grupo. No hay selección top-k, ni gather de prototipos, ni matriz efectiva densa materializada en tiempo de ejecución; la base compartida se lee una vez y se reutiliza en toda la secuencia.

El autor compara este esquema con un banco de pesos por lookup de M=16 prototipos y top-2 en una proyección con B=1, N=65 y d=384: el esquema analítico con K=16 y rs=24 reporta 0,85 ms frente a 5,14 ms, 2,4 MB de tráfico de memoria frente a 153 MB, 15 MB de VRAM pico frente a 412 MB, y un error de reconstrucción de 0,0001 frente a 0,9094. La model card menciona una receta de entrenamiento, un protocolo de evaluación y resultados, pero el contenido disponible se corta antes de detallarlos, por lo que no se dispone de número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Sí se describe una API de inferencia con CUDA Graphs de forma fija para reducir las 2.751 lanzamientos de kernel por forward del camino eager de PyTorch.

## Capacidades

- Generación de texto en el dominio evaluado de poesía china clásica, según el protocolo descrito en la model card.
- Reconstrucción analítica de pesos dependiente de la entrada mediante coeficientes de resonancia en forma cerrada.
- Ejecución en bucle de cuatro iteraciones con pesos compartidos entre iteraciones y grupos funcionales.
- Inferencia con CUDA Graphs de forma fija para reducir la sobrecarga de lanzamiento de kernels.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento, visión o audio: no disponible.

## Casos de uso

- Investigación en eficiencia de arquitecturas Transformer: sirve como implementación de referencia para estudiar la reconstrucción analítica de pesos frente a bancos de lookup, con métricas de latencia, tráfico de memoria y error de reconstrucción ya reportadas por el autor.
- Experimentos de pesos compartidos entre capas y grupos funcionales: el diseño de un diccionario único para siete grupos y cuatro iteraciones permite medir el impacto de la compartición en calidad y coste computacional bajo un protocolo controlado.
- Generación de poesía china clásica en entornos de investigación: es el dominio concreto sobre el que se define la comparación de siete arquitecturas, útil para replicar el protocolo de evaluación.
- Análisis de cuellos de botella de lanzamiento de kernels: el caso documenta cómo un modelo con 2.751 lanzamientos de kernel por forward pasa a 4,95 ms por paso de generación con batch 1 tras capturar el forward en un CUDA Graph, lo que lo hace útil como ejemplo de optimización de inferencia.
- Prototipado de mecanismos de modulación dependiente de la entrada: los coeficientes c_{g,k}^(t)(x) calculados de forma continua pueden reutilizarse en otras arquitecturas que necesiten adaptar pesos sin selección discreta.
- Evaluación comparativa de esquemas de compresión de pesos: la tabla de lookup frente a analítico (6 veces más rápido, 64 veces menos tráfico de memoria, error cuatro órdenes de magnitud menor) sirve como plantilla metodológica para comparar alternativas de parametrización.

## Benchmarks y rendimiento

La model card incluye una comparación directa entre esquemas de pesos, no benchmarks estándar de NLP:

| Esquema | Latencia | Trafico de memoria | VRAM pico | Error de reconstruccion |
|---|---:|---:|---:|---:|
| Lookup bank, M=16, top-2 | 5,14 ms | 153 MB | 412 MB | 0,9094 |
| Shared analytic, K=16, rs=24 | 0,85 ms | 2,4 MB | 15 MB | 0,0001 |

Condiciones medidas: B=1, N=65, d=384, un grupo de proyección. Además, el autor reporta 4,95 ms por paso de generación con batch 1 una vez capturado el forward en un CUDA Graph, y 2.751 lanzamientos de kernel por forward en el camino eager de PyTorch.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada. La medición puntual del esquema analítico con B=1, N=65, d=384 y un grupo de proyección reporta 15 MB de VRAM pico, frente a 412 MB del banco de lookup equivalente.
- GPU recomendadas: no disponibles. El uso de CUDA Graphs implica una GPU NVIDIA con soporte de CUDA; no se especifica modelo concreto.
- Cabe en GPU de consumo: no disponible; no se indica qué GPU se utilizó en las mediciones.
- Opciones de despliegue: la model card describe una API de inferencia con CUDA Graphs de forma fija; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 4,95 ms por paso de generación con batch 1 usando CUDA Graphs; 0,85 ms para la reconstrucción de una proyección en las condiciones medidas. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SharedDict-Loop | No disponible (diccionario K=16, rs=24, d_max=768) | No disponible | 4,95 ms/paso con CUDA Graphs; 0,85 ms en reconstrucción de una proyección | Apache 2.0 según la model card | Hugging Face y ModelScope; 0 descargas |
| QCL-Loop | No disponible | No disponible | No disponible | No disponible | Citado en la model card como comparación |
| Otros cinco modelos de la comparación | No disponible | No disponible | No disponible | No disponible | Citados en la model card |

La model card menciona una comparación de siete arquitecturas y una sección específica sobre las diferencias con QCL-Loop, pero el contenido disponible se interrumpe antes de detallarlas, por lo que no se pueden extraer cifras comparativas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que no contiene pesos publicados; no es un modelo desplegable tal cual.
- Los metadatos de Hugging Face no declaran licencia, idiomas ni pipeline; la licencia Apache 2.0 solo aparece como insignia en la model card y debe verificarse en el archivo LICENSE del repositorio.
- El dominio de evaluación declarado es la generación de poesía china clásica; no hay evidencia de capacidades generales de razonamiento, código o matemáticas.
- El error de reconstrucción del banco de lookup (0,9094 con M=16) indica que la comparación se realiza con un presupuesto de prototipos insuficiente para representar los siete grupos funcionales, por lo que la ventaja reportada depende de esa configuración concreta.
- El rendimiento en el camino eager de PyTorch es malo (2.751 lanzamientos de kernel por forward); la latencia de 4,95 ms solo se obtiene con CUDA Graphs de forma fija, lo que restringe el despliegue a entradas de forma constante y a GPU NVIDIA.
- La model card está truncada en la información disponible: faltan las secciones de receta de entrenamiento, protocolo de evaluación, resultados, comparación completa, limitaciones conocidas y reproducción.
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación de estos aspectos en la información proporcionada.
- No se especifica la longitud de contexto soportada, lo que impide valorar su uso en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/SharedDict-Loop
- ModelScope: https://www.modelscope.cn/models/DreamStarPaint/SharedDict-Loop
- Licencia Apache 2.0 (referenciada en la model card): https://www.apache.org/licenses/LICENSE-2.0
