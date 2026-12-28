# bf0820/VQ-SAM

## Resumen

VQ-SAM es un checkpoint base para segmentacion por consulta visual (visual query segmentation, VQS), presentado en el articulo de NeurIPS 2026 *Towards Visual Query Segmentation in the Wild* (arXiv:2603.08898). El modelo recibe un video sin recortar y una consulta visual (una imagen con la mascara del objeto objetivo, capturada fuera de ese video) y segmenta el objeto en todos los fotogramas en los que aparece. Lo publica el autor bf0820 en Hugging Face con codigo de evaluacion y entrenamiento en el repositorio github.com/VAIL-Fan/VQS.

Tecnicamente extiende SAM 2 (SAM 2.1 con backbone Hiera-B+) incorporando un bloque transformer espacio-temporal y una memoria de objetivo y de distractores evolucionada mediante un marco multi-etapa con un modulo de generacion adaptativa de memoria (AMG). El entrenamiento se realiza a 768x768 con clips de 8 fotogramas (1 de consulta y 7 de video) sobre el conjunto VQS-4K.

Su relevancia radica en que establece el mejor resultado publicado en el benchmark VQS-4K (822 videos de test), con 26.0 mSTIoU frente a los 18.6 mSTIoU del mejor metodo previo (SAM2Long), a 29 FPS. La licencia de codigo y pesos es Apache 2.0, heredada de SAM 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera-B+ y bloque transformer espacio-temporal; memoria de objetivo y distractores con modulo AMG |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de 8 fotogramas: 1 de consulta + 7 de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (codigo y pesos, heredada de SAM 2); el dataset VQS-4K es CC BY-NC 4.0, solo uso de investigacion |
| Formato de pesos | PyTorch (.pt): `vqsam_hiera_bplus.pt` (1.0 GB) |

## Arquitectura y entrenamiento

VQ-SAM parte de la inicializacion de SAM 2.1 con backbone Hiera-B+ y le anade un bloque transformer espacio-temporal que modela la relacion entre la consulta visual y los fotogramas del video. La memoria se estructura en dos etapas, con memoria de objetivo y memoria de distractores, una memoria RAM ponderada por calidad y un mecanismo de compuerta adaptativa (adaptive gating). El modulo de generacion adaptativa de memoria (AMG) decide que informacion de memoria conservar a lo largo de la secuencia.

El entrenamiento se realizo a resolucion 768x768 con clips de 8 fotogramas (1 de consulta y 7 de video), batch size de 1 por GPU, sobre 4x RTX A6000. La configuracion empleada es `sam2.1_hiera_b+_DAM_AdaptiveGate_Jan28.yaml`, disponible en el repositorio. El checkpoint se entrena sobre la particion de entrenamiento del dataset VQS-4K (bf0820/VQS-4K). La longitud de segmento en inferencia debe coincidir con la longitud de clip de entrenamiento (8 fotogramas para este checkpoint).

## Capacidades

- Segmentacion de objetos en video guiada por una consulta visual (imagen + mascara del objetivo tomada fuera del video).
- Seguimiento del objeto a lo largo de todos los fotogramas en los que aparece, con manejo explicito de distractores mediante memoria dedicada.
- Generacion de mascaras por fotograma (pipeline `mask-generation`).
- Procesamiento de video sin recortar (untrimmed video).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente de vision.
- No se documentan capacidades multilingues ni de audio.

## Casos de uso

- Anotacion automatica de datasets de video: dado un objeto marcado en una imagen de referencia, VQ-SAM propaga la mascara a lo largo de un video completo, reduciendo el coste de etiquetado manual en pipelines de vision por computador.
- Edicion de video y efectos visuales (rotoscopia asistida): el modelo segmenta un objeto concreto en todos los fotogramas donde aparece, lo que permite aplicar mascaras para composicion, borrado o correccion de color.
- Analisis de material deportivo o de vigilancia: con una consulta visual de un jugador o vehiculo, se obtiene su mascara en cada fotograma para calcular trayectorias, posesion o conteo de apariciones.
- Seguimiento de objetos en videos de larga duracion: la memoria de objetivo y de distractores con AMG esta disenada para mantener la identidad del objeto pese a oclusiones y elementos similares en escena.
- Investigacion en segmentacion guiada por consulta visual: el checkpoint sirve como baseline reproducible para comparar nuevos metodos sobre VQS-4K con el codigo de evaluacion del repositorio.
- Extraccion de recortes de objetos para datasets de clasificacion o reidentificacion: las mascaras por fotograma permiten aislar el objeto de interes y generar recortes limpios de forma automatica.

## Benchmarks y rendimiento

Resultados publicados en el test de VQS-4K (822 videos):

| Metrica | VQ-SAM | Mejor metodo previo (SAM2Long) |
|---|---|---|
| mSTIoU | 26.0 | 18.6 |
| mSTIoU₅₀ | 23.8 | no disponible |
| mSTIoU₇₅ | 12.7 | no disponible |
| mTIoU | 29.6 | no disponible |
| mTIoU₅₀ | 26.8 | no disponible |
| mTIoU₇₅ | 14.4 | no disponible |
| Rec (recall) | 43.6 | no disponible |
| Succ (success) | 42.1 | no disponible |
| FPS | 29 | no disponible |

El autor indica que estos numeros son reproducibles desde este checkpoint con el codigo de evaluacion del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 1.0 GB en precision de entrenamiento y el modelo se entrena a 768x768 con clips de 8 fotogramas, por lo que la inferencia cabe con holgura en GPUs de consumo actuales.
- GPU de entrenamiento documentadas: 4x RTX A6000 (batch size 1 por GPU).
- GPU recomendadas para inferencia: cualquier GPU con al menos ~8 GB de VRAM es plausible dado el tamano del checkpoint, aunque el dato no esta publicado; GPUs de datacenter como A100 o H100 no son necesarias.
- Despliegue: el modelo se ejecuta mediante el repositorio github.com/VAIL-Fan/VQS con el script `tools/test_video_segmentation.py` y la configuracion SAM 2.1 indicada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Throughput: 29 FPS en el benchmark VQS-4K (hardware de evaluacion no especificado).

## Comparativa con modelos similares

| Modelo | Tipo | mSTIoU en VQS-4K | Licencia | Disponibilidad |
|---|---|---|---|---|
| VQ-SAM (Hiera-B+) | Segmentacion por consulta visual sobre SAM 2.1 | 26.0 | Apache 2.0 | Hugging Face + GitHub |
| SAM2Long | Extension de SAM 2 para video | 18.6 | no disponible en la informacion | no disponible en la informacion |
| SAM 2.1 (base) | Segmentacion de video con prompts | no disponible en la informacion | Apache 2.0 | github.com/facebookresearch/sam2 |

Los datos de SAM 2.1 base y de SAM2Long en esta comparativa no se detallan en la informacion proporcionada; solo se conoce el mSTIoU de SAM2Long citado por el autor (18.6).

## Limitaciones y advertencias

- El rendimiento absoluto es bajo en terminos de solapamiento temporal (mSTIoU de 26.0 y mSTIoU₇₅ de 12.7), lo que indica que la segmentacion precisa a lo largo de toda la secuencia sigue siendo un problema abierto.
- La consulta visual debe tomarse fuera del video; el modelo no esta disenado para consultas textuales ni para prompts dentro del propio video.
- La longitud de segmento en inferencia debe ser exactamente 8 fotogramas para este checkpoint; usar otra longitud puede degradar los resultados.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de dominio; es un modelo de investigacion con 365 descargas y 1 like en el momento de la consulta.
- Restriccion de licencia importante: aunque los pesos son Apache 2.0, el dataset VQS-4K asociado es CC BY-NC 4.0 (solo investigacion), por lo que el uso comercial de modelos derivados entrenados con el debe revisarse con cuidado.
- Riesgo de alucinacion de mascaras en escenas con objetos muy similares al objetivo; el modulo de memoria de distractores mitiga pero no elimina este problema.
- No se proporcionan datos de cuantizacion ni de despliegue en entornos de produccion; el codigo de inferencia es de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bf0820/VQ-SAM
- Paper (arXiv): https://arxiv.org/pdf/2603.08898
- Codigo: https://github.com/VAIL-Fan/VQS
- Dataset VQS-4K: https://huggingface.co/datasets/bf0820/VQS-4K
- Repositorio SAM 2: https://github.com/facebookresearch/sam2
