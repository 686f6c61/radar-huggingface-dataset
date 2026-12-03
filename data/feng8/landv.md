# feng8/LandV

## Resumen

LandV es un modelo de mundo multimodal orientado a conducción autónoma, desarrollado por Jiasong Feng, Chen Liu, Zhanjie Zhang, Yimeng Li, Mofan Zhou, Kun Zhan y Qilong Wang. El modelo parte de Wan-AI/Wan2.1-T2V-1.3B y lo extiende mediante una arquitectura de doble flujo asimétrica alineada por modalidad, capaz de predecir conjuntamente vídeo de seis vistas y LiDAR de 360 grados a partir de una observación sincronizada.

La propuesta central es la generación conjunta de dos modalidades de sensor con coherencia temporal y espacial: dado un instante de observación, el modelo produce los siguientes 16 fotogramas de vídeo multicámara y las nubes de puntos LiDAR correspondientes a 12 Hz. Esto permite simular escenarios contrafactuales (cambio de clima, inserción de vehículos, modificación de la trayectoria del ego) y observar cómo responden ambos sensores de forma consistente.

El modelo tiene 2.269.866.738 parámetros (~2,27 mil millones), se distribuye bajo licencia Apache 2.0 y se publica en formato safetensors con un repositorio de 9,1 GB. Es relevante para investigación en world models aplicados a conducción autónoma, generación de datos sintéticos para entrenamiento y validación de percepción multimodal, un área donde la mayoría de los trabajos abordan vídeo y LiDAR por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble flujo asimétrica alineada por modalidad (dual-stream), construida sobre Wan2.1-T2V-1.3B (transformer de difusión para vídeo) |
| Parametros totales | 2.269.866.738 (~2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (genera 16 fotogramas por predicción a 12 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto se procesa vía el text encoder de Wan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

LandV se construye sobre Wan-AI/Wan2.1-T2V-1.3B, un transformer de difusión para generación de vídeo texto-a-vídeo. Sobre esa base, el trabajo introduce una arquitectura de doble flujo asimétrica alineada por modalidad que procesa de forma paralela pero coordinada la rama de vídeo multicámara y la rama de LiDAR, compartiendo representaciones para garantizar coherencia entre ambos sensores. La generación es autorregresiva a nivel de bloque de 16 fotogramas a 12 Hz.

El modelo consume una observación sincronizada (vídeo de seis vistas más LiDAR de 360 grados) y un prompt de texto que describe la escena o el cambio deseado, y predice la evolución conjunta de ambos sensores. El ejemplo de la model card emplea datos de nuScenes mini con su expansión de mapas, lo que sugiere entrenamiento y evaluación sobre nuScenes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla si se emplea decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación conjunta de vídeo multicámara (seis vistas) y LiDAR de 360 grados a partir de una observación sincronizada.
- Predicción de los siguientes 16 fotogramas a 12 Hz por paso de generación.
- Simulación contrafactual controlada por prompt de texto: cambio de clima, inserción de vehículos, modificación de la trayectoria del ego.
- Modelado de mundo multimodal con coherencia entre sensores (vídeo y LiDAR responden de forma consistente al mismo cambio).
- Procesamiento de entrada multimodal (vídeo, LiDAR y texto) y salida any-to-any según el pipeline declarado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el prompt de texto se procesa con el text encoder de Wan.

## Casos de uso

- Generación de datos sintéticos para percepción: producir pares vídeo-LiDAR etiquetados de forma consistente para aumentar datasets de entrenamiento de detectores y segmentadores en conducción autónoma, aprovechando la coherencia entre ambas modalidades.
- Aumento de datos con variaciones controladas: cambiar el clima o insertar vehículos mediante prompt para generar escenarios poco frecuentes (lluvia, niebla, tráfico denso) sin necesidad de capturas reales.
- Validación de planificadores y controladores: simular la evolución del entorno ante trayectorias alternativas del ego y comprobar cómo responden los sensores, útil para pruebas de robustez en bucle cerrado simulado.
- Pruebas de regresión de sistemas de percepción: alimentar los detectores con escenas sintéticas generadas por LandV para detectar fallos ante condiciones no vistas en el dataset original.
- Investigación en world models: servir de base para estudiar la alineación entre modalidades y la predicción conjunta de sensores en entornos de conducción.
- Prototipado de escenarios para nuScenes: usar la integración con nuScenes mini y su expansión de mapas para reproducir escenas concretas y explorar contrafactuales de forma rápida.
- Docencia y divulgación: demostrar cómo un modelo generativo puede predecir de forma coherente dos modalidades de sensor a partir de una sola observación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de LandV-Bench en el repositorio de código, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- El repositorio de pesos ocupa 9,1 GB; con 2,27 mil millones de parámetros, la inferencia en precisión completa requiere del orden de 9-10 GB solo para pesos, más el coste de activaciones y del VAE de vídeo y el text encoder de Wan.
- VRAM estimada: no disponible de forma oficial; en la práctica, con cuantización a 8 bits podría caber en GPUs de 24 GB, y en precisión completa se recomienda 40-80 GB para margen con el VAE y el encoder.
- GPU recomendadas: A100 (40/80 GB) o H100 para precisión completa; RTX 4090 (24 GB) viable con cuantización.
- Cabe en GPU consumer (RTX 4090, 3090) si se aplica cuantización; no se documentan recetas oficiales de cuantización.
- Opciones de despliegue: el repositorio de inferencia oficial (`inference/generate.py`) carga los pesos directamente desde `feng8/LandV`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LandV | ~2,27 B | 16 fotogramas a 12 Hz | Vídeo 6 vistas + LiDAR 360 + texto | Apache 2.0 | Hugging Face + repo de inferencia |
| Wan2.1-T2V-1.3B (base) | ~1,3 B | Vídeo texto-a-vídeo | Vídeo + texto | Apache 2.0 | Hugging Face |
| Alternativas de world models para conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros world models multimodales de conducción autónoma con los que comparar cifras de rendimiento de forma directa.

## Limitaciones y advertencias

- No se han publicado métricas de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no puede evaluarse con datos.
- El modelo está especializado en escenas de conducción similares a nuScenes; su generalización a otros dominios, sensores o ciudades no está documentada.
- La generación es de 16 fotogramas por paso a 12 Hz; para horizontes más largos se requiere generación autorregresiva, con posible acumulación de errores.
- Riesgo de alucinación visual y geométrica: las predicciones de LiDAR y vídeo pueden no ser físicamente consistentes en escenarios fuera de la distribución de entrenamiento.
- Sesgos: no documentados; al entrenarse sobre nuScenes, puede heredar sesgos geográficos y de composición de escena de ese dataset.
- Idiomas: no se especifican; el prompt de texto depende del text encoder de Wan y no hay evaluación multilingüe publicada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.1-T2V-1.3B también es Apache 2.0; conviene verificar los términos de los assets auxiliares (VAE, text encoder, tokenizer) descargados por separado.
- Para producción, la falta de recetas de cuantización y de datos de latencia/throughput obliga a realizar una evaluación propia antes de desplegar.
- El número de descargas (83) y de likes (0) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/feng8/LandV
- arXiv: https://arxiv.org/abs/2611.38945
- Página del proyecto: https://landv-wm.github.io/
- Código de inferencia: https://github.com/fjscfy/LandV/tree/main/inference
- LandV-Bench: https://github.com/fjscfy/LandV/tree/main/benchmark
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
