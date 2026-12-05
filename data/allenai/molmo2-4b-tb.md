# allenai/Molmo2-4B-tb

## Resumen

Molmo2-4B-tb es un modelo vision-lenguaje de aproximadamente 4.500 millones de parametros desarrollado por el Allen Institute for AI (Ai2) como el componente de alto nivel del proyecto ToyBlocks, un sistema robotico de apilamiento de bloques. El modelo parte de Molmo2-4B y se ha afinado para recibir un objetivo de apilamiento en texto y una imagen de la camara frontal del robot, y decidir el siguiente paso: declarar el progreso del objetivo, nombrar la accion y senalar con un punto la pieza o zona sobre la que actuar. Un modelo de bajo nivel, como un planificador de movimiento o una politica aprendida, ejecuta despues la accion concreta.

La relevancia de este modelo radica en su enfoque jerarquico: separa la planificacion simbolica de alto nivel (que bloque mover y a donde) del control motor de bajo nivel, lo que permite reutilizar un VLM generalista como cerebro de planificacion en tareas de manipulacion. El modelo opera a unos 6 Hz, acepta una imagen de 640x360 y un objetivo textual, y emite un plan corto seguido de la accion y su objetivo como punto en coordenadas normalizadas 0-1000.

Se distribuye bajo licencia Apache 2.0, esta pensado para investigacion y educacion en robotica, y su entrenamiento combina 6.000 pasos sobre episodios simulados de apilamiento de tres bloques con un 25% de datos de senalizacion de imagenes para conservar la capacidad general de pointing de Molmo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: encoder SigLIP 2 so400m/14 (ViT de 27 capas, 1152 de ancho) + conector MLP + LLM Qwen3-4B denso |
| Parametros totales | ~4,5 mil millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 en formato nativo; inferencia en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (formato nativo de Molmo2, no Transformers) y `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura vision-lenguaje estandar de tres componentes. El encoder visual es SigLIP 2 so400m/14 a 378 px, un ViT de 27 capas y 1152 de ancho. El conector extrae caracteristicas de dos capas del ViT (la tercera y la novena contando desde el final), las agrupa con pooling de atencion 2x2 (query media) y las proyecta mediante un MLP al espacio del modelo de lenguaje. El LLM es Qwen3-4B denso, con 36 capas, ancho 2560 y 32 cabezas de query con 8 cabezas key/value (GQA). El objetivo de entrenamiento es prediccion del siguiente token sobre el plan, la accion y el punto objetivo.

El ajuste fino se realizo durante 6.000 pasos con tamano de lote 256 sobre episodios simulados de apilamiento de tres bloques del entorno ToyBlocks. Para evitar el olvido catastrofico de la capacidad de pointing general, se mezclo un 25% de datos de senalizacion de imagenes procedentes de PixMo-Points, PixMo-Count y CoSyn-Point. Las acciones soportadas son pick, place (sobre un bloque o la mesa), flip (izquierda, derecha, adelante, atras), rotate (horario, antihorario) y done. El modelo predice puntos en coordenadas 0-1000 relativas al ancho y alto de la imagen, situados 5 px por debajo del centro del bloque en un fotograma de 640x360, de modo que apunta al centro de la cara frontal visible.

## Capacidades

- Planificacion de alto nivel para apilamiento de bloques: interpreta un objetivo de torre y decide el siguiente paso.
- Declaracion de progreso del objetivo en lenguaje natural (por ejemplo, "A not on 4, 4 on B").
- Senalizacion (pointing) de la pieza o zona objetivo mediante coordenadas normalizadas 0-1000.
- Prediccion de acciones discretas de manipulacion: pick, place, flip, rotate y done.
- Razonamiento multimodal sobre una unica imagen de camara frontal mas texto.
- Conservacion de la capacidad general de pointing de Molmo gracias al mezclado de datos (25%).
- Entrada opcional del paso anterior para planificacion condicionada a la historia reciente.
- No dispone de tool calling ni de soporte de agentes multi-paso generico; su "agencia" se limita al bucle cerrado de apilamiento.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en robotica de manipulacion: el modelo actua como cerebro de planificacion en un bucle cerrado con un planificador de movimiento o una politica aprendida, como se demuestra con ManiFlow en robot real.
- Apilamiento de bloques en simulacion: integrado en el entorno ToyBlocks para evaluar estrategias de planificacion jerarquica con conjuntos de test Easy, Medium y Hard.
- Generacion de datos de entrenamiento para politicas de bajo nivel: las decisiones y puntos del modelo pueden etiquetar trayectorias que alimenten el entrenamiento de politicas como ManiFlow.
- Estudio de separacion alto/bajo nivel: permite comparar el rendimiento de un mismo planificador VLM frente a distintos ejecutores (planificador de movimiento frente a politica aprendida).
- Prototipado de tareas de reorientacion y busqueda de piezas: los conjuntos Medium y Hard incluyen reorientar bloques y buscarlos, lo que sirve para validar percepcion y planificacion en escenarios no triviales.
- Base para ajuste fino en dominios propios: al estar bajo Apache 2.0 y con codigo disponible, se puede reentrenar sobre nuevos objetivos de apilamiento o variantes del entorno.
- Demostracion educativa de VLM aplicados a robotica: el formato de prompt simple y los pesos publicos facilitan su uso en cursos y talleres.

## Benchmarks y rendimiento

Tasa de exito en bucle cerrado (%) en simulacion ToyBlocks, con Molmo2-4B-tb como modelo de alto nivel y un planificador de movimiento o la politica ManiFlow como modelo de bajo nivel. Cada conjunto de evaluacion tiene exactamente 200 episodios. *Seen*: bloques vistos en entrenamiento en configuraciones nuevas. *Unseen*: bloques reservados.

| Nivel | Planificador de movimiento, seen | Planificador de movimiento, unseen | ManiFlow, seen | ManiFlow, unseen |
|---|---|---|---|---|
| Easy | 97,5 | 81,0 | 55,5 | 44,5 |
| Medium | 53,5 | 36,5 | 35,5 | 12,5 |
| Hard | 31,5 | 14,5 | 17,0 | 10,0 |

En robot real, con ManiFlow como modelo de bajo nivel, el exito es del 60% en 10 ensayos. La metrica principal es el exito de la tarea; el informe tecnico tambien mide la optimalidad (eficiencia de ejecucion).

## Requisitos de hardware

- VRAM estimada: unos 20 GB de memoria de GPU en bfloat16, segun la model card.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en tarjetas de 16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: el modelo usa pesos en formato nativo (`model.pt`) y no Transformers, por lo que no es directamente compatible con vLLM, TGI, llama.cpp u Ollama; la inferencia se realiza con el codigo del repositorio ToyBlocks (transformers, torch>=2.3.1, torchvision, omegaconf, tokenizers, sentencepiece, einops, huggingface_hub, cached_path, accelerate).
- Latencia y throughput: el modelo opera a unos 6 Hz en el bucle de control, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo2-4B-tb | ~4,5B | No disponible | VLM de planificacion robotica (apilamiento) | Apache 2.0 | Hugging Face |
| Molmo2-4B (base) | ~4,5B | No disponible | VLM generalista con pointing | Apache 2.0 | Hugging Face |
| ManiFlow-tb | No disponible | No disponible | Politica de bajo nivel aprendida para ToyBlocks | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros VLM de planificacion robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo solo esta disenado para mover bloques sobre una mesa; cualquier otro uso queda fuera del alcance previsto.
- Solo ingles: el objetivo y las salidas estan en ingles.
- Entrenado en simulacion: aunque se demuestra en robot real, el rendimiento real (60% en 10 ensayos) es inferior al de simulacion y la generalizacion a entornos reales diversos no esta garantizada.
- Dependencia del modelo de bajo nivel: el exito final depende en gran medida del ejecutor (planificador de movimiento frente a ManiFlow), con diferencias de hasta 40 puntos en el nivel Easy.
- Caida acusada en escenarios dificiles: la tasa de exito en Hard con bloques no vistos baja al 14,5% con planificador de movimiento y al 10,0% con ManiFlow.
- Riesgo de alucinacion en la descripcion del progreso y en los puntos senalados, especialmente con bloques no vistos.
- Licencia Apache 2.0, pero el modelo base Molmo2-4B se entrena con datasets de terceros sujetos a uso academico y no comercial; conviene revisar dichos terminos antes de un uso comercial.
- Pesos en formato nativo no Transformers: no es desplegable directamente con los servidores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama).
- Sin soporte documentado de cuantizacion ni de tool calling generico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/Molmo2-4B-tb
- Modelo base Molmo2-4B: https://huggingface.co/allenai/Molmo2-4B
- Blog de ToyBlocks: https://allenai.org/blog/toyblocks
- Codigo de ToyBlocks: https://github.com/allenai/toyblocks
- Datos de ToyBlocks: https://huggingface.co/datasets/allenai/toyblocks-data
- Politica de bajo nivel ManiFlow-tb: https://huggingface.co/allenai/maniflow-tb
- Directrices de uso responsable de Ai2: https://allenai.org/responsible-use
