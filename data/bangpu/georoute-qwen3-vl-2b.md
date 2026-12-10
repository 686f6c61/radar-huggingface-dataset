# bangpu/GeoRoute-Qwen3-VL-2B

## Resumen

GeoRoute-Qwen3-VL-2B es un ajuste fino de parámetros completos del modelo Qwen3-VL-2B-Instruct, desarrollado por el autor bangpu (chenbangpu) en el contexto de un trabajo de investigación aceptado en AAAI 2027. El modelo está especializado en razonamiento espacial sobre secuencias ordenadas de vistas RGB: responde preguntas sobre la geometría y la disposición física de escenas observadas desde múltiples imágenes, una tarea que los modelos visión-lenguaje genéricos resuelven con dificultad.

La innovación principal es la incorporación de un grafo dirigido disperso construido por el modelo VGGT (que rastrea puntos físicos entre imágenes) y ocho bloques de transporte disperso (Sparse Transport Blocks) que desplazan las características visuales nativas a lo largo de ese grafo en cuatro puntos de lectura del encoder visual de Qwen, antes de la fusión de tokens. Esto permite al modelo razonar sobre correspondencias entre vistas en lugar de tratar cada imagen de forma independiente.

El modelo tiene 2.131.734.528 parámetros (aproximadamente 2,1 mil millones), se distribuye bajo licencia Apache 2.0 y está pensado para evaluación e investigación en benchmarks de razonamiento espacial multi-imagen como VSI-Bench, ReVSI, VSTI, MMSI, MindCube, ViewSpatial y SPAR. Requiere descargar por separado el teacher VGGT-1B congelado y usar el cargador personalizado del repositorio de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (Qwen3-VL) con rama de transporte disperso sobre grafo (GeoRoute) |
| Parámetros totales | 2.131.734.528 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct y añade una rama de razonamiento espacial. VGGT-1B, congelado, rastrea puntos físicos a través de las imágenes de entrada y construye un grafo dirigido disperso. En cuatro puntos de lectura del encoder visual de Qwen se insertan pares de Sparse Transport Blocks que propagan las características visuales nativas a lo largo de las aristas del grafo antes de la fusión de tokens (token merging). El repositorio incluye el backbone Qwen ajustado a parámetros completos, los ocho bloques de transporte, tokenizer, processor y plantilla de chat; el teacher VGGT se descarga por separado y se instala mediante el cargador del repositorio de código.

El entrenamiento se inicializó desde Qwen3-VL-2B-Instruct y utilizó una mezcla de instrucciones espaciales proveniente de seis fuentes durante una época. Se optimizaron conjuntamente el encoder visual, los mergers, el modelo de lenguaje y los bloques de transporte, con un tamaño de lote efectivo de 64 y una tasa de aprendizaje máxima de 1e-5. El pipeline de evaluación redimensiona cada fotograma a 448 × 448 con letterboxing y pasa el grafo correspondiente a los puntos de lectura visuales.

## Capacidades

- Respuesta a preguntas espaciales sobre secuencias ordenadas de vistas RGB (posición relativa, distancia, orientación, trayectoria).
- Razonamiento multi-imagen con correspondencias explícitas entre píxeles de distintas vistas.
- Comprensión visión-lenguaje heredada del backbone Qwen3-VL-2B-Instruct.
- Generación de texto conversacional en formato image-text-to-text.
- Procesamiento de hasta 32 imágenes ordenadas independientes por muestra en la configuración de evaluación del paper.
- Integración con el cargador personalizado del repositorio GeoRoute para instalar las rutas entrenadas.
- No se documenta soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Evaluación en benchmarks de razonamiento espacial: el modelo está diseñado para ejecutarse sobre manifiestos tipo VSI-Bench con el comando `python run.py eval`, generando `predictions.jsonl` y `scores.json` con las métricas agregadas.
- Robótica de navegación basada en vistas: dado un conjunto ordenado de imágenes de un recorrido, el modelo puede responder preguntas sobre la disposición relativa de obstáculos y puntos de referencia, aprovechando el grafo de correspondencias entre vistas.
- Análisis de inspección industrial multi-cámara: con secuencias de fotografías de una misma pieza desde ángulos distintos, el modelo razona sobre la geometría de la escena y la posición relativa de componentes.
- Reconstrucción asistida de escenas: combinado con el grafo de VGGT, permite responder consultas sobre qué elementos son visibles desde qué vista y cómo se corresponden entre imágenes.
- Investigación en representaciones visuales: sirve como base para estudiar la propagación de características sobre grafos de correspondencia y el efecto de los Sparse Transport Blocks en el rendimiento espacial.
- Docencia y reproducción científica: el repositorio de código incluye la receta de entrenamiento y la pertenencia de muestras, lo que facilita reproducir el ajuste con la mezcla de seis fuentes espaciales.
- Evaluación comparativa de modelos visión-lenguaje: los resultados publicados en siete benchmarks permiten usar el modelo como referencia en estudios de razonamiento espacial.

## Benchmarks y rendimiento

| Benchmark | Puntuación |
|---|---:|
| VSI-Bench | 69,4 |
| ReVSI | 48,5 |
| VSTI | 70,0 |
| MMSI | 26,9 |
| MindCube | 70,3 |
| ViewSpatial | 41,1 |
| SPAR | 66,5 |

La ejecución original del modelo de rama obtuvo 69,431 sobre 5.130 preguntas de VSI-Bench usando 32 imágenes ordenadas independientes por vídeo. La media de los seis benchmarks complementarios es 53,9 con peso igual por benchmark. No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,3 GB en safetensors, lo que sugiere que en precisión nativa (probablemente bf16) podría requerir del orden de 5-6 GB solo para pesos, más el teacher VGGT-1B descargado aparte.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con suficiente VRAM, pero no se confirma en la documentación.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos es compatible con GPUs de 8-12 GB en teoría, pero la rama VGGT y el procesamiento de 32 imágenes a 448 × 448 añaden memoria adicional no cuantificada.
- Opciones de despliegue: el modelo requiere el cargador personalizado del repositorio GeoRoute (no es un pipeline estándar de transformers); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoRoute-Qwen3-VL-2B | 2,13 B | No disponible | Razonamiento espacial multi-imagen | Apache 2.0 | Hugging Face + repo de código |
| Qwen3-VL-2B-Instruct | ~2 B | No disponible | Visión-lenguaje general | Apache 2.0 | Hugging Face |
| VGGT-1B | ~1 B | No disponible | Rastreo de puntos y geometría 3D | No disponible | Hugging Face (teacher congelado) |

No se dispone de datos de benchmarks comparativos entre GeoRoute y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los errores de correspondencia pueden propagar evidencia entre parches no relacionados, según advierte la propia model card.
- El modelo requiere el cargador personalizado del repositorio GeoRoute; no funciona como un pipeline estándar de transformers sin ese código.
- Es necesario descargar por separado el teacher VGGT-1B congelado, lo que añade dependencias y consumo de memoria.
- La evaluación se realizó con 32 imágenes ordenadas por muestra y letterboxing a 448 × 448; el comportamiento fuera de esa configuración no está documentado.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación y su validación en producción no está documentada.
- El número de descargas (35) y likes (1) indica una adopción muy temprana; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bangpu/GeoRoute-Qwen3-VL-2B
- Paper: https://chenbangpu.github.io/GeoRoute/GeoRoute.pdf
- Página del proyecto: https://chenbangpu.github.io/GeoRoute/
- Repositorio de código y quickstart: https://github.com/chenbangpu/GeoRoute#quickstart
- Receta de entrenamiento: https://github.com/chenbangpu/GeoRoute#reproduce-training
- Predicciones publicadas: https://github.com/chenbangpu/GeoRoute/tree/main/results/branch
- Pertenencia de muestras: https://github.com/chenbangpu/GeoRoute/tree/main/data
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Teacher VGGT: https://huggingface.co/facebook/VGGT-1B
