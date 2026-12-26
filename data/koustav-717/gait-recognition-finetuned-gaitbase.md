# Koustav-717/gait-recognition-finetuned-gaitbase

## Resumen

GaitBase CASIA-B Fine-Tuned Checkpoint es un checkpoint experimental de visión por computador entrenado para reconocimiento de marcha (gait recognition) a partir de siluetas de personas. Lo publica el usuario Koustav-717 en Hugging Face y se deriva del checkpoint GaitBase_DA de OpenGait, afinado sobre las identidades de entrenamiento oficiales de CASIA-B con pérdida triplet batch-hard. El modelo produce embeddings de marcha que permiten comparar individuos por su forma de caminar, una modalidad biométrica útil cuando la cara no es visible.

El repositorio contiene un único archivo PyTorch (`gaitbase_best.pt`, epoch 12) de unos 0,1 GB, con estado del modelo, del optimizador y metadatos de validación; no es un checkpoint compatible con `AutoModel` de Transformers. La entrada son secuencias de siluetas procesadas con el pipeline de centrado y normalización del proyecto, y la salida son vectores de características para comparación en galería cerrada. Su relevancia es limitada: se trata de un artefacto de demostración asociado a un proyecto personal (demo en Streamlit y código en GitHub), sin licencia declarada ni resultados en benchmarks oficiales.

La evaluación publicada por el autor usa un protocolo propio sobre un split disjunto por sujeto de las identidades de test de CASIA-B, con Rank-1 global del 76,00 % en validación y del 70,67 % en test. El propio autor advierte de que el conjunto se usó para preentrenar y afinar el modelo y de que estas cifras no son resultados oficiales del benchmark CASIA-B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GaitBase sobre baseline ResNet9 de OpenGait (red convolucional para extraccion de caracteristicas de siluetas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada = secuencia de fotogramas de silueta, 16 en entrenamiento y 24 en inferencia) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor no declara licencia; remite a las condiciones de OpenGait, sus pesos preentrenados y CASIA-B) |
| Formato de pesos | PyTorch `.pt` (`gaitbase_best.pt`, con `model_state`, estado del optimizador y metadatos de validacion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GaitBase implementada en OpenGait, con un backbone ResNet9 que procesa secuencias de siluetas de persona y genera un embedding por secuencia. Se inicializa desde el checkpoint GaitBase_DA de CASIA-B de OpenGait y se afina con pérdida triplet batch-hard sobre las identidades de entrenamiento oficiales de CASIA-B, muestreando 16 fotogramas por secuencia durante el ajuste. El checkpoint publicado corresponde a la epoch 12 y en inferencia se usan 24 fotogramas muestreados.

No se documenta el número de identidades, secuencias ni épocas totales del ajuste, ni si hubo aumentos de datos adicionales más allá del muestreo de fotogramas. El preprocesado requerido (centrado y normalización de siluetas) vive en el código del proyecto en GitHub, no en el repositorio de Hugging Face. El checkpoint incluye estado del optimizador, por lo que su carga debe hacerse con `torch.load(..., weights_only=True)` y solo desde fuentes de confianza.

## Capacidades

- Extracción de embeddings de marcha a partir de secuencias de siluetas de persona (pipeline `image-feature-extraction`).
- Comparación en galería cerrada: dada una secuencia probe, devuelve la entrada registrada más cercana según similitud de embeddings.
- Evaluación en condiciones de marcha normal, con bolsa y con abrigo, y en vistas de 000, 090 y 180 grados según el protocolo del autor.
- Integración con segmentación YOLO26 en la demo del proyecto para generar siluetas a partir de vídeo.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de umbral validado de persona desconocida: la demo siempre devuelve la coincidencia más cercana de la galería.

## Casos de uso

- Demo interactiva de reconocimiento de marcha: la aplicación Streamlit del proyecto usa este checkpoint para comparar una secuencia de siluetas con una galería registrada y mostrar la coincidencia más cercana; es adecuada como prueba de concepto educativa.
- Investigación académica sobre biometría de marcha: sirve como punto de partida reproducible para experimentar con GaitBase sobre CASIA-B, comparando configuraciones de muestreo de fotogramas (16 frente a 24) y funciones de pérdida.
- Extracción de características para clustering no supervisado: los embeddings permiten agrupar secuencias de siluetas por similitud de estilo de caminar en conjuntos de vídeo controlados, siempre que no se tomen decisiones sensibles.
- Benchmarking de pipelines de segmentación: combinado con YOLO26 u otro segmentador, permite medir cómo los errores de silueta afectan al Rank-1 en un conjunto propio.
- Baseline para comparación de arquitecturas de reconocimiento de marcha: al derivar de OpenGait, facilita comparar variantes (ResNet9 frente a otras) en condiciones de laboratorio con vistas fijas.
- Validación de protocolos de evaluación: el código del proyecto y los splits disjuntos por sujeto sirven para reproducir protocolos de galería cerrada en cursos o talleres de visión por computador.

## Benchmarks y rendimiento

Resultados publicados por el autor con un protocolo propio (split disjunto por sujeto de las identidades de test de CASIA-B; galería con una secuencia de marcha normal a 090 grados; probes normales, con bolsa y con abrigo a 000, 090 y 180 grados). No son cifras oficiales del benchmark CASIA-B.

| Split | Rank-1 global | Normal | Bag | Coat |
|---|---:|---:|---:|---:|
| Validación | 76,00 % | 84,00 % | 81,33 % | 62,67 % |
| Test | 70,67 % | 78,67 % | 78,67 % | 54,67 % |

El checkpoint y el ajuste a 24 fotogramas se seleccionaron con la validación, por lo que la estimación de validación puede ser optimista. No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; el repositorio ocupa 0,1 GB e incluye estado del optimizador, por lo que el peso del modelo es inferior a esa cifra y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en CPU, aunque la latencia será mayor.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, con margen amplio.
- Opciones de despliegue: carga directa con PyTorch mediante el adaptador `gait.gaitbase.GaitBaseAdapter` del repositorio de GitHub; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles; dependen del número de fotogramas (24 en inferencia), del tamaño de la galería y del hardware.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto / entrada | Rank-1 CASIA-B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaitBase CASIA-B Fine-Tuned (este) | no disponible | secuencia de 24 siluetas | 70,67 % test (protocolo propio) | no disponible | Hugging Face, 0 descargas |
| GaitBase_DA de OpenGait | no disponible | secuencia de siluetas | no disponible en esta ficha | condiciones de OpenGait | Hugging Face (opengait/OpenGait) |
| Otras variantes de OpenGait | no disponible | secuencia de siluetas | no disponible en esta ficha | condiciones de OpenGait | GitHub de OpenGait |

## Limitaciones y advertencias

- El rendimiento cae de forma marcada en secuencias con abrigo (54,67 % Rank-1 en test frente a 78,67 % en normal y con bolsa).
- El protocolo de evaluación es propio y no oficial; el conjunto CASIA-B se usó para preentrenar y afinar, y la selección de checkpoint sobre validación puede inflar esa cifra.
- No hay evidencia de generalización a nuevos conjuntos de datos, poblaciones diversas ni vídeo real no controlado; vistas de cámara, oclusiones, errores de segmentación y cambios de ropa provocan coincidencias incorrectas.
- La similitud entre embeddings no es una probabilidad y no existe umbral validado de persona desconocida.
- El autor desaconseja explícitamente usar el modelo como única base para autenticación, vigilancia, control de acceso o decisiones con consecuencias; requiere consentimiento y protección de vídeos y embeddings biométricos.
- Licencia no declarada: deben revisarse las condiciones de OpenGait, los pesos preentrenados y CASIA-B antes de usar o redistribuir el modelo. YOLO26 tiene licencia propia de Ultralytics y no está incluido en el checkpoint.
- El checkpoint contiene estado del optimizador; cargarlo con `weights_only=True` y solo desde fuentes de confianza.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Koustav-717/gait-recognition-finetuned-gaitbase
- Demo en Streamlit: https://gait-recognition-koustav.streamlit.app/
- Código del proyecto en GitHub: https://github.com/Koustav-2003/Gait-Recognition-System
- OpenGait (arquitectura y código): https://github.com/ShiqiYu/OpenGait
- Repositorio de checkpoints de OpenGait: https://huggingface.co/opengait/OpenGait
