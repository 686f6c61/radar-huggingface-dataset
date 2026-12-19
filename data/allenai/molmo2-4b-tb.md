# allenai/Molmo2-4B-tb

## Resumen

Molmo2-4B-tb es un modelo de vision-lenguaje (VLM) de unos 4,5B de parametros desarrollado por Ai2 (Allen Institute for AI) como el componente de alto nivel del proyecto ToyBlocks, un sistema de robotica para apilar bloques. Se trata de un ajuste fino de Molmo2-4B que, dado un objetivo de apilamiento en texto y una imagen de la camara frontal del robot (640x360), emite un plan breve, nombra el siguiente paso y senala con un punto (formato de pointing de Molmo2) el bloque o posicion sobre el que actuar. Un modelo de bajo nivel (planificador de movimiento o politica aprendida como ManiFlow-tb) ejecuta la accion.

El modelo funciona a unos 6 Hz y esta especializado en un dominio estrecho: manipular bloques sobre una mesa. Su interes practico reside en que demuestra una arquitectura jerarquica VLA (vision-language-action) donde el VLM actua como planificador simbolico con grounding espacial explicito, en lugar de generar comandos motores directamente. La relevancia actual viene de que Ai2 publica codigo, datos y un modelo de bajo nivel complementario, lo que permite reproducir el pipeline completo en simulacion y en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP 2 so400m/14 (ViT, 27 capas, 1152 de ancho) + conector con pooling de atencion 2x2 y proyector MLP + LLM Qwen3-4B denso |
| Parametros totales | ~4,5B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32 en el repo; inferencia en bfloat16) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 (con restricciones heredadas del modelo base) |
| Formato de pesos | `model.pt` en formato nativo de Molmo2 (no Transformers) + `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Molmo2-4B: un codificador visual SigLIP 2 so400m/14 a 378 px (ViT de 27 capas y 1152 dimensiones), un conector que toma caracteristicas de dos capas del ViT (la tercera y la novena contando desde el final), las agrupa con pooling de atencion 2x2 de query media y las proyecta mediante un MLP al modelo de lenguaje. El LLM es Qwen3-4B denso: 36 capas, ancho 2560, 32 cabezas de query y 8 de key/value (atencion grouped-query, head dim 128), RoPE, RMSNorm con QK-norm y MLP SwiGLU.

El ajuste fino se realizo durante 6.000 pasos con batch size 256 sobre episodios simulados de apilamiento de tres bloques de ToyBlocks. Se mezclo un 25% de datos de pointing de imagenes (PixMo-Points, PixMo-Count y CoSyn-Point) para conservar la capacidad general de pointing de Molmo. El objetivo de entrenamiento es prediccion de siguiente token sobre el plan, la accion y el punto objetivo. Las acciones soportadas son pick, place (sobre bloque o mesa), flip (izquierda, derecha, delante, detras), rotate (cw, ccw) y done. Los puntos se expresan en coordenadas 0-1000 del ancho y alto de la imagen, desplazados 5 px por debajo del centro del bloque en un fotograma de 640x360.

## Capacidades

- Planificacion de alto nivel para apilamiento de bloques: interpreta un objetivo en texto (por ejemplo "stack A 4 B") y emite el siguiente paso.
- Grounding espacial mediante pointing: devuelve coordenadas normalizadas (0-1000) del bloque o posicion objetivo, en el formato de etiquetas points de Molmo2.
- Salida estructurada de plan y accion: estado de progreso, siguiente paso y accion discreta (pick, place, flip, rotate, done).
- Razonamiento multi-paso dentro de un episodio: acepta la accion previa como contexto para continuar la secuencia.
- Capacidad general de pointing en imagenes, preservada por la mezcla del 25% de datos PixMo y CoSyn.
- Procesamiento de entrada multimodal: una imagen de camara frontal 640x360 mas un prompt de texto en ingles.
- No soporta tool calling, function calling generico ni modo de razonamiento extendido (etiquetas think) en esta variante.

## Casos de uso

- Planificacion en robot real de apilamiento de bloques: el modelo lee la camara frontal y el objetivo, y pasa la accion y el punto al modelo de bajo nivel ManiFlow-tb para ejecutar el movimiento. Es su caso de uso previsto y esta validado en bucle cerrado sobre un robot fisico.
- Investigacion en simulacion de manipulacion: evaluar politicas jerarquicas VLA con controlador oracle o ManiFlow en los niveles de dificultad Easy, Medium y Hard del benchmark ToyBlocks.
- Generacion de datos de entrenamiento para politicas de bajo nivel: usar las acciones y puntos del modelo como etiquetas para entrenar o validar planificadores de movimiento.
- Evaluacion de grounding espacial: medir la precision de pointing en bloques vistos y no vistos, aprovechando la mezcla de datos de PixMo-Points y CoSyn-Point.
- Ajuste fino en dominios de robotica propios: reentrenar el modelo sobre nuevos episodios de apilamiento o tareas de mesa similares partiendo de los pesos publicados.
- Prototipado de pipelines VLM mas planificador: integrar el modelo como capa de decision en arquitecturas donde un LLM de alto nivel selecciona habilidades y un controlador clasico las ejecuta.
- Docencia en robotica y vision-lenguaje: el proyecto publica codigo, datos y configuracion completa, lo que permite reproducir el pipeline de extremo a extremo.

## Benchmarks y rendimiento

Resultados de evaluacion del VLA jerarquico en simulacion, con controlador de bajo nivel oracle o ManiFlow. SR = tasa de exito final, PS = tasa de exito parcial, ambas en porcentaje.

| Nivel | Bajo nivel | SR visto | PS visto | SR no visto | PS no visto |
|---|---|---|---|---|---|
| Easy | Oracle | 97,5 | 98,1 | 83,0 | 82,8 |
| Easy | ManiFlow | 72,0 | 70,6 | 57,0 | 58,3 |
| Medium | Oracle | 62,0 | 84,2 | 42,5 | 63,8 |
| Medium | ManiFlow | 46,5 | 74,9 | 32,5 | 53,5 |
| Hard | Oracle | 46,5 | 71,8 | 26,0 | 43,7 |
| Hard | ManiFlow | 37,5 | 59,8 | 17,5 | 35,2 |

El controlador oracle supera a ManiFlow en todos los niveles y en ambas metricas. El rendimiento sobre bloques no vistos es inferior al de bloques vistos en todas las configuraciones. La diferencia de SR entre oracle y ManiFlow en bloques vistos se reduce de 25,5 puntos en Easy a 9,0 puntos en Hard.

## Requisitos de hardware

- VRAM estimada: unos 20 GB de memoria de GPU en bfloat16, segun la model card.
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM para inferencia en bfloat16; el entrenamiento se realizo en un nodo con 8 NVIDIA H100 de 80 GB.
- GPU de consumo: cabe en una RTX 4090 (24 GB) o similar en bfloat16; no se documentan cuantizaciones para reducir requisitos.
- Opciones de despliegue: el modelo usa formato nativo Molmo2 (`model.pt`), no Transformers, y la inferencia se realiza con el codigo del repositorio ToyBlocks. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Software necesario: transformers, torch>=2.3.1, torchvision, omegaconf, tokenizers, sentencepiece, einops, huggingface_hub, cached_path y accelerate.
- Latencia y throughput: el modelo opera a unos 6 Hz en el bucle de control del robot; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El modelo esta especializado en una tarea de robotica muy concreta (apilamiento de bloques con pointing) y no se ofrecen resultados frente a otros VLM genericos o VLA.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo2-4B-tb | ~4,5B | no disponible | Planificacion de apilamiento con pointing | Apache 2.0 | Hugging Face |
| Molmo2-4B (base) | ~4,5B | no disponible | VLM general con pointing | Apache 2.0 | Hugging Face |
| ManiFlow-tb | no disponible | no disponible | Control de bajo nivel para ToyBlocks | no disponible | Hugging Face |
| Otros VLA de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el alcance del modelo es mover bloques sobre una mesa; cualquier uso fuera de robotica de investigacion queda fuera de alcance segun el autor.
- Solo ingles: el prompt y las salidas estan en ingles.
- Rendimiento dependiente del controlador de bajo nivel: la tasa de exito cae notablemente con ManiFlow frente al oracle, especialmente en Easy (72,0 frente a 97,5 en bloques vistos).
- Generalizacion limitada a bloques no vistos: el SR baja de forma consistente respecto a los bloques vistos en todos los niveles.
- Licencia con restricciones heredadas: aunque el modelo es Apache 2.0, su base Molmo2-4B se entreno con datasets de terceros sujetos a uso academico y no comercial; hay que revisar esos terminos antes de un uso comercial.
- Formato de pesos no estandar: `model.pt` en formato nativo Molmo2, no compatible directamente con Transformers, lo que complica el despliegue con servidores de inferencia habituales.
- Requisitos de memoria: unos 20 GB de VRAM en bfloat16, sin cuantizaciones documentadas.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de historiales largos de episodios.
- Riesgo de alucinacion en la identificacion de bloques o posiciones no presente en la informacion disponible; el modelo depende de la calidad de la imagen de camara frontal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/Molmo2-4B-tb
- Modelo base Molmo2-4B: https://huggingface.co/allenai/Molmo2-4B
- Modelo de bajo nivel ManiFlow-tb: https://huggingface.co/allenai/maniflow-tb
- Blog de ToyBlocks: https://allenai.org/blog/toyblocks
- Codigo de ToyBlocks: https://github.com/allenai/toyblocks
- Datos de ToyBlocks: https://huggingface.co/datasets/allenai/toyblocks-data
- Guia de uso responsable de Ai2: https://allenai.org/responsible-use
- Dataset PixMo-Points: https://huggingface.co/datasets/allenai/pixmo-points
- Dataset PixMo-Count: https://huggingface.co/datasets/allenai/pixmo-count
- Dataset CoSyn-Point: https://huggingface.co/datasets/allenai/CoSyn-point
