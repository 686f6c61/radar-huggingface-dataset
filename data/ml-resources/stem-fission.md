# ml-resources/stem-fission

## Resumen

Stem Fission es un modelo de separación de fuentes musicales desarrollado por el equipo de facebookresearch (el repositorio de pesos aparece alojado bajo el espacio ml-resources). Su tarea es tomar una canción mezclada y descomponerla en cuatro pistas o stems: voz, batería, bajo y otros instrumentos. El repositorio distribuye tres modelos: `v1-Large` (1034M parámetros, el predeterminado), `v1-Small` (444M) y `dereverb-v1-Large` (909M), este último orientado a eliminar la reverberación de voces aisladas. La arquitectura se describe en el artículo técnico como una aproximación que reutiliza embeddings preaprendidos (PupuM2D) para la separación, y el autor afirma que, en el momento del lanzamiento, el modelo es estado del arte y que los oyentes humanos puntúan la calidad de las pistas generadas al nivel de las pistas de referencia reales. Es relevante ahora porque combina calidad de referencia con licencia MIT, pesos abiertos y un coste de VRAM moderado (7 GB en bf16 para `v1-Large`), lo que permite integrarlo en producción o en investigación sin restricciones de licencia. El tamaño del repositorio es de 9,5 GB, y la modalidad de entrada y salida es audio-a-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la información disponible (el artículo indica uso de embeddings preaprendidos; no se detalla si es transformer, U-Net o híbrida) |
| Parametros totales | 1034M (`v1-Large`), 444M (`v1-Small`), 909M (`dereverb-v1-Large`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de audio; no se especifica ventana de muestras) |
| Tipos de cuantizacion | No disponible (se indica bf16 como precisión de referencia; no se documentan cuantizaciones compatibles) |
| Idiomas soportados | No disponible (el modelo opera sobre audio musical, no sobre texto) |
| Licencia | MIT (código y pesos); los encoders de audio (`stem-fission-*-encoder-*.pt`) derivan de PupuM2D y se cubren también por su licencia MIT |
| Formato de pesos | `.pt` (PyTorch); según la model card, los encoders se distribuyen como `stem-fission-*-encoder-*.pt` |
| Capacidad de salida | 4 stems (`vocals`, `drums`, `bass`, `other`) en `v1-Large` y `v1-Small`; 2 salidas (`vocals`, `reverb`) en `dereverb-v1-Large` |
| Entrada | Canción mezclada (estéreo/mono) para `v1-*`; voz aislada para `dereverb-v1-Large` |
| Almacenamiento necesario | 4,1 GB (`v1-Large`), 1,8 GB (`v1-Small`), 3,6 GB (`dereverb-v1-Large`) |

## Arquitectura y entrenamiento

La model card no detalla la topología interna del modelo ni la composición del conjunto de entrenamiento: no se indica número de tokens, duración total de audio, fuente de los datos ni si se aplicó algún tipo de ajuste fino con feedback humano, DPO o refuerzo. El único dato arquitectónico explícito es que los encoders de audio proceden de PupuM2D, un repositorio con licencia MIT, y que el artículo se titula "Stem Fission: Source Separation Using Pre-learned Embeddings", lo que sugiere que el sistema reutiliza representaciones preaprendidas en lugar de entrenar codificadores desde cero.

En cuanto a innovaciones técnicas, la model card destaca únicamente el resultado: la calidad de las pistas separadas es tan alta que, en promedio, los oyentes humanos la valoran igual que las pistas de referencia (ground truth). No se describen mecanismos de decodificación especulativa, atención lineal ni técnicas de streaming. La inferencia se realiza mediante el paquete de código en el repositorio `facebookresearch/stem-fission`, que se instala con `pip` y descarga los pesos en el primer uso.

## Capacidades

- Separación de fuentes musicales en cuatro stems: `vocals`, `drums`, `bass` y `other`.
- Modelo complementario de eliminación de reverberación (`dereverb-v1-Large`) que, sobre una pista de voz aislada, separa `vocals` y `reverb`.
- Calidad declarada de estado del arte en el momento del lanzamiento, con valoración humana equivalente a las pistas de referencia.
- Inferencia audio-a-audio sobre canciones completas (no se especifica si requiere segmentación previa).
- Dos tamaños para equilibrar calidad y recursos: `v1-Large` (1034M) y `v1-Small` (444M).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision, audio-a-texto ni capacidades multilingües de texto.

## Casos de uso

- Remasterización y edición de archivos musicales: usar `v1-Large` para extraer la voz o la batería de una mezcla histórica y reconstruir después una versión limpia o un remix sin contaminación entre pistas. La licencia MIT permite hacerlo sobre material propio en cualquier contexto comercial.
- Producción de karaokes y pistas instrumentales: `v1-Large` separa `vocals` del resto; eliminando el stem de voz se obtiene una base instrumental en una sola pasada, con 7 GB de VRAM en bf16.
- Aplicaciones de DJ y mashup: separar y recombinar stems en tiempo de producción para generar versiones alternativas; el modelo `v1-Small` (4 GB de VRAM, 444M parámetros) permite explorar resultados en máquinas con GPUs modestas.
- Limpieza de voces para transcripción o doblaje: usar `dereverb-v1-Large` sobre una pista de voz extraída para eliminar la reverberación antes de pasar la voz a un sistema de reconocimiento automático o de clonación.
- Investigación en separación de fuentes: el artículo asociado (arXiv:2612.27694) y los pesos abiertos bajo MIT permiten reproducir resultados y comparar contra modelos previos sin acuerdos de licencia restrictivos.
- Dataset engineering para entrenamiento de modelos de audio: separar un catálogo musical para construir datasets etiquetados por instrumento, o para generar datos aumentados que alimenten modelos de género, tempo o detección de instrumentos.
- Postproducción de podcast y grabación casera: extraer voces de una mezcla grabada con equipos no aislantes y eliminar reverbe­ración ambiental, tareas donde `dereverb-v1-Large` actúa sobre la voz ya aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con oyentes humanos que valora la calidad de las pistas generadas al nivel de las pistas de referencia, pero no se proporcionan métricas numéricas (SDR, SI-SDR, BSS Eval, MOS) ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada a bf16: 7 GB para `v1-Large` y `dereverb-v1-Large`, 4 GB para `v1-Small`.
- GPU recomendadas: el requisito de 7 GB entra en GPUs consumer con 8 GB o más (por ejemplo, una RTX 3060 Ti, RTX 3070, RTX 4060 de 8 GB) y en GPUs de gama alta como RTX 4080, RTX 4090, A100 o H100; `v1-Small` cabe en 4 GB, por lo que es viable en GPUs de 4-6 GB (por ejemplo, RTX 3050 4 GB, GTX 1660 6 GB).
- Uso en CPU: no se documenta. No hay datos de rendimiento en CPU ni de cuantización para reducir el requisito de VRAM.
- Opciones de despliegue: la model card solo documenta la CLI `stem-fission` del repositorio `facebookresearch/stem-fission`, instalable con `pip`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a modelos de texto y no aplican a este formato de pesos).
- Latencia y throughput: no disponibles. Tampoco se indica la duración máxima de audio procesable por invocación ni si la inferencia es en streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Stems | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Stem Fission `v1-Large` | 1034M | 4 (`vocals`, `drums`, `bass`, `other`) | Canción completa | MIT | 7 GB VRAM en bf16; estado del arte según el autor en el momento del lanzamiento |
| Stem Fission `v1-Small` | 444M | 4 | Canción completa | MIT | 4 GB VRAM en bf16 |
| Stem Fission `dereverb-v1-Large` | 909M | 2 (`vocals`, `reverb`) | Voz aislada | MIT | 7 GB VRAM en bf16 |
| Otros modelos de separación de fuentes | No disponible | No disponible | No disponible | No disponible | No se incluye información sobre alternativas en la documentación proporcionada |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; sin embargo, al ser un modelo entrenado con datos musicales, su comportamiento puede variar según géneros, idiomas o instrumentos poco representados en el conjunto de entrenamiento, que no se ha detallado.
- Riesgo de alucinación en el sentido en que un modelo de separación puede introducir artefactos, filtración entre stems o perder contenido en pasajes complejos; la model card no aporta tasas de error por tipo de material.
- No se especifican idiomas ni coberturas geográficas de los datos de entrenamiento, por lo que el rendimiento en música vocal no occidental es desconocido.
- No se indica el máximo de duración de audio soportado ni si el modelo requiere segmentación manual para piezas largas; este dato es relevante para producción.
- No hay documentación sobre cuantización, inferencia en CPU ni optimizaciones de latencia, lo que limita su despliegue en entornos sin GPU de al menos 4 GB de VRAM.
- Licencia MIT en código, pesos y encoders (PupuM2D), por lo que no hay restricciones declaradas para uso comercial; aun así, conviene verificar la licencia de PupuM2D y conservar las atribuciones al redistribuir los encoders.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad temprana y poca validación independiente por parte de la comunidad.
- Los pesos se descargan en el primer uso de la CLI, lo que implica conectividad a internet en el arranque y un consumo de almacenamiento de hasta 9,5 GB para el repositorio completo.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/ml-resources/stem-fission
- Repositorio de inferencia (GitHub): https://github.com/facebookresearch/stem-fission
- Artículo técnico (arXiv): https://arxiv.org/abs/2612.27694
- Repositorio PupuM2D (origen de los encoders): https://github.com/sizigi/PupuM2D
