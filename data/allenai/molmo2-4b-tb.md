# allenai/Molmo2-4B-tb

## Resumen

Molmo2-4B-tb es un modelo de vision-lenguaje (VLM) de aproximadamente 4,5B de parámetros desarrollado por Ai2 (Allen Institute for AI) como el componente de alto nivel del proyecto ToyBlocks, un sistema robótico de apilamiento de bloques. Se trata de un fine-tuning de Molmo2-4B entrenado para leer un objetivo de apilamiento, observar la cámara frontal del robot y decidir el siguiente paso: enunciar el progreso del objetivo, nombrar la acción y señalar con un punto (formato Molmo2) el bloque o posición sobre el que actuar. Un modelo de bajo nivel, como un planificador de movimiento o una política aprendida, ejecuta después la acción.

El modelo emplea una arquitectura estándar de VLM que combina un encoder visual SigLIP 2 so400m/14 (ViT de 27 capas y 1152 de ancho) con un conector MLP y un backbone de lenguaje Qwen3-4B denso (36 capas, 2560 de ancho, GQA con 32 cabezas de consulta y 8 de clave/valor). Opera a unos 6 Hz sobre entradas de imagen 640x360 y texto, y su relevancia actual radica en ser un ejemplo abierto (Apache 2.0) de integración de VLM en planificación jerárquica robótica con grounding espacial explícito mediante puntos.

Las acciones soportadas son pick, place (sobre bloque o mesa), flip (izquierda, derecha, adelante, atrás), rotate (horario, antihorario) y done. El modelo está pensado exclusivamente para investigación robótica y educativa, con un alcance acotado a mover bloques sobre una mesa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP 2 so400m/14 (ViT 27 capas, 1152) + conector MLP + Qwen3-4B denso (36 capas, 2560, GQA 32Q/8KV, RoPE, RMSNorm con QK-norm, SwiGLU) |
| Parámetros totales | ~4,5B |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en float32 en formato nativo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (float32, formato nativo Molmo2, no Transformers) + `config.yaml` |
| Entrada | imagen 640x360 de cámara frontal + texto de objetivo |
| Salida | plan breve, acción y punto objetivo (coordenadas 0-1000) |
| Frecuencia de ejecución | ~6 Hz |
| Memoria GPU | ~20 GB en bfloat16 |
| Fecha del modelo | noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Molmo2: un encoder visual SigLIP 2 so400m/14 a 378 px cuyas características se extraen de dos capas del ViT (la tercera y la novena desde el final), se agrupan mediante attention pooling 2x2 con query media y se proyectan con un MLP al espacio del modelo de lenguaje. El backbone lingüístico es Qwen3-4B denso con atención de consultas agrupadas (GQA), RoPE, RMSNorm con QK-norm y MLP SwiGLU. El objetivo de entrenamiento es predicción del siguiente token sobre el plan, la acción y el punto objetivo.

El fine-tuning se realizó durante 6.000 pasos con batch size 256 sobre episodios simulados de apilamiento de tres bloques del entorno ToyBlocks. Para preservar la capacidad general de pointing de Molmo, se mezcló un 25% de datos de image-pointing (PixMo-Points, PixMo-Count y CoSyn-Point). Los puntos de salida se expresan en coordenadas 0-1000 del ancho y alto de la imagen, con cada objetivo situado 5 px (en un fotograma 640x360) por debajo del centro del bloque para apuntar a la cara frontal visible. El entrenamiento se ejecutó en un nodo con 8 GPU NVIDIA H100 de 80 GB.

## Capacidades

- Planificación de alto nivel para apilamiento de bloques: enuncia el progreso del objetivo y el siguiente paso.
- Grounding espacial mediante puntos Molmo2 en coordenadas normalizadas 0-1000.
- Selección de acciones discretas: pick, place (sobre bloque o mesa), flip (izquierda, derecha, adelante, atrás), rotate (horario, antihorario) y done.
- Comprensión de imágenes de cámara frontal a 640x360.
- Razonamiento multi-paso encadenado: acepta la acción anterior como contexto en el prompt para continuar la secuencia.
- Capacidad general de pointing retenida gracias a la mezcla del 25% de datos PixMo-Points, PixMo-Count y CoSyn-Point.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes autónomos generales: no disponibles; el uso agéntico se limita al bucle de planificación robótica ToyBlocks.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión general, audio: no disponible (solo visión para la tarea de apilamiento).

## Casos de uso

- Investigación en manipulación robótica jerárquica: el modelo actúa como planificador de alto nivel que, a partir de la imagen de cámara frontal y un objetivo textual, decide la siguiente acción y señala el bloque objetivo; un controlador de bajo nivel (por ejemplo ManiFlow-tb) ejecuta el movimiento. Es adecuado porque separa planificación semántica y control motor.
- Evaluación de políticas de bajo nivel: sirve como referencia para comparar controladores (oráculo frente a ManiFlow) en entornos simulados de apilamiento, midiendo tasas de éxito final y parcial.
- Apilamiento de bloques en simulación: integrado en el entorno ToyBlocks para experimentos reproducibles de tres bloques con dificultad Easy, Medium y Hard.
- Apilamiento en robot real: el modelo se ha combinado con ManiFlow-tb en un robot físico en bucle cerrado, demostrando la transferencia del planificador a hardware real.
- Fine-tuning sobre datos propios de robótica: al estar bajo Apache 2.0 y publicarse el repositorio ToyBlocks con instrucciones, se puede reentrenar para nuevas tareas de manipulación con objetivos y acciones personalizadas.
- Generación de datos de pointing para entrenamiento: su capacidad retenida de pointing (gracias a la mezcla con PixMo) permite usarlo como anotador de puntos en imágenes para construir datasets propios.
- Educación e investigación en VLMs aplicados a robótica: sirve como caso de estudio abierto de cómo un VLM de 4,5B con grounding espacial explícito resuelve una tarea de planificación concreta.

## Benchmarks y rendimiento

Resultados de evaluación en simulación con VLA jerárquico, usando controlador de bajo nivel oráculo o ManiFlow. SR = tasa de éxito final (%), PS = tasa de éxito parcial (%).

| Nivel | Bajo nivel | SR visto | PS visto | SR no visto | PS no visto |
|---|---|---|---|---|---|
| Easy | Oracle | 97,5 | 98,1 | 83,0 | 82,8 |
| Easy | ManiFlow | 72,0 | 70,6 | 57,0 | 58,3 |
| Medium | Oracle | 62,0 | 84,2 | 42,5 | 63,8 |
| Medium | ManiFlow | 46,5 | 74,9 | 32,5 | 53,5 |
| Hard | Oracle | 46,5 | 71,8 | 26,0 | 43,7 |
| Hard | ManiFlow | 37,5 | 59,8 | 17,5 | 35,2 |

El controlador oráculo supera a ManiFlow en todos los niveles de dificultad, tanto en SR como en PS. El rendimiento sobre bloques no vistos es inferior al de bloques vistos en todos los ajustes. El SR cae de forma sostenida de Easy a Hard, y la brecha de SR entre ambos controladores sobre bloques vistos se reduce de 25,5 puntos en Easy a 9,0 puntos en Hard.

## Requisitos de hardware

- VRAM estimada: ~20 GB de memoria GPU en bfloat16 según la model card; en float32 los pesos nativos requieren más memoria (el repo ocupa 35,7 GB).
- GPU recomendadas: NVIDIA H100 de 80 GB para entrenamiento (nodo de 8 GPU); para inferencia, una GPU con al menos ~20 GB en bfloat16 (por ejemplo A100 40/80 GB, H100, RTX 4090 de 24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB en bfloat16 (20 GB de VRAM); no se garantiza en GPUs de 16 GB o menos sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: el modelo usa formato nativo `model.pt` y no Transformers; la inferencia se realiza con el código del repositorio ToyBlocks (transformers, torch>=2.3.1, torchvision, omegaconf, tokenizers, sentencepiece, einops, huggingface_hub, cached_path, accelerate). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo opera a aproximadamente 6 Hz en el bucle de control robótico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo2-4B-tb | ~4,5B | no disponible | Planificación robótica de apilamiento con pointing | Apache 2.0 | Hugging Face (allenai) |
| Molmo2-4B | ~4,5B | no disponible | VLM general base | no disponible en la información proporcionada | Hugging Face (allenai) |
| ManiFlow-tb | no disponible | no disponible | Política de bajo nivel (controlador) | no disponible en la información proporcionada | Hugging Face (allenai) |

Molmo2-4B-tb es un fine-tuning especializado de Molmo2-4B; la diferencia principal es la tarea (planificación de apilamiento con acciones discretas y puntos) y no la arquitectura. ManiFlow-tb no es un VLM comparable, sino el controlador de bajo nivel complementario que ejecuta las acciones del planificador.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado en inglés y en un entorno simulado concreto, su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no se documenta; no obstante, al ser un VLM generativo que produce planes y puntos, puede emitir acciones o coordenadas incorrectas si la escena difiere del dominio de entrenamiento.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está disponible. El alcance es mover bloques sobre una mesa.
- Rendimiento inferior en bloques no vistos: el SR y el PS caen de forma consistente respecto a bloques vistos en todos los niveles y controladores.
- Restricciones de licencia: el modelo es Apache 2.0, pero su modelo base Molmo2-4B se entrenó con datasets de terceros sujetos a uso académico y de investigación no comercial; hay que revisar esos términos antes de uso comercial.
- Uso fuera de alcance: cualquier uso distinto de la investigación robótica está fuera de alcance; el modelo está destinado a investigación y educación conforme a las Responsible Use Guidelines de Ai2.
- Formato de pesos no estándar: `model.pt` en formato nativo Molmo2 no es compatible con Transformers, lo que complica su integración en pipelines estándar de despliegue.
- Requiere un controlador de bajo nivel: el modelo solo decide el siguiente paso; sin un planificador de movimiento o política aprendida no ejecuta acciones físicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/Molmo2-4B-tb
- Modelo base Molmo2-4B: https://huggingface.co/allenai/Molmo2-4B
- Controlador de bajo nivel ManiFlow-tb: https://huggingface.co/allenai/maniflow-tb
- Blog de ToyBlocks: https://allenai.org/blog/toyblocks
- Repositorio de código ToyBlocks: https://github.com/allenai/toyblocks
- Dataset ToyBlocks: https://huggingface.co/datasets/allenai/toyblocks-data
- Datasets de pointing: https://huggingface.co/datasets/allenai/pixmo-points, https://huggingface.co/datasets/allenai/pixmo-count, https://huggingface.co/datasets/allenai/CoSyn-point
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
