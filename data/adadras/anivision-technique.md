# ADadras/anivision-technique

## Resumen

AniVision Technique Classifier es un adaptador de clasificacion de video desarrollado por ADadras en el marco del proyecto AniVision (USTP), orientado al analisis de tecnicas de animacion en cine efimero. El modelo asigna una de cinco etiquetas de tecnica de animacion (Computer Animation, Cutout, Drawn Animation, Stop-Motion, Time Manipulation) a un intervalo de video concreto.

Tecnicamente no es un modelo completo, sino un bundle de adaptadores LoRA (query y value), pooling de atencion temporal y una cabeza de clasificacion que se monta sobre el backbone DINOv3 ViT-H/16+ preentrenado en LVD-1689M de Meta. El repositorio no incluye los pesos base, que deben descargarse por separado desde el repositorio de DINOv3. El pipeline declarado es `video-classification` y la libreria es PyTorch.

Su relevancia radica en que aplica un backbone de vision de proposito general a una tarea muy especifica de patrimonio audiovisual, con un protocolo de evaluacion documentado (macro F1 de 0,8175 en intervalo completo sobre 819 intervalos de test). Es un caso de adaptacion parametrizada eficiente (LoRA) sobre un modelo fundacional de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (query y value) + pooling de atencion temporal + cabeza de clasificacion sobre DINOv3 ViT-H/16+ |
| Parametros totales | no disponible (solo se publican los pesos del adaptador, no del backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de 32 frames por clip en modo full) |
| Tipos de cuantizacion | no disponible (inferencia en BF16 en GPU, FP32 en CPU) |
| Idiomas soportados | no disponible (tarea de vision, sin componente textual) |
| Licencia | dinov3-license (licencia de Meta DINOv3, "other") |
| Formato de pesos | safetensors (bundle AniVision); el backbone base se distribuye como `.pth` |

## Arquitectura y entrenamiento

El modelo parte de DINOv3 ViT-H/16+ preentrenado en LVD-1689M, un ViT de vision auto-supervisado de Meta. Sobre ese backbone se entrenan adaptadores LoRA en las proyecciones query y value de la atencion, se anade un pooling de atencion temporal para agregar la informacion a lo largo del tiempo y una cabeza de clasificacion de cinco clases. El resultado es un clasificador de video a nivel de intervalo, no un modelo generativo.

El protocolo de inferencia evalua clips consecutivos de 32 frames en modo `full`, con un clip final alineado al final si es necesario, y decide la etiqueta del intervalo por voto mayoritario; los empates se rompen por probabilidad media de ventana y, si persiste, por orden de clase. El modo `central` clasifica solo el clip central. Los datos de entrenamiento y las anotaciones del corpus AniVision no se publican. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no aplica en una tarea de clasificacion).

## Capacidades

- Clasificacion de video a nivel de intervalo en cinco clases: Computer Animation, Cutout, Drawn Animation, Stop-Motion y Time Manipulation.
- Agregacion temporal mediante pooling de atencion sobre clips de 32 frames.
- Modo `full` (voto mayoritario sobre clips consecutivos) y modo `central` (clip central).
- Inferencia en GPU con BF16 y en CPU con FP32.
- Entrada de video con frame rate constante y un minimo de seis frames por intervalo; los videos cortos se rellenan repitiendo el ultimo frame.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision puro).
- No localiza donde aparece una tecnica dentro del video; devuelve una unica etiqueta por intervalo.

## Casos de uso

- Catalogacion de archivos cinematograficos: el modelo permite etiquetar automaticamente intervalos de peliculas efimeras por tecnica de animacion, acelerando la indexacion de fondos documentales que de otro modo requeririan revision manual.
- Investigacion en historia de la animacion: con una macro F1 de 0,8175 sobre intervalos de test, sirve para cuantificar la distribucion de tecnicas a lo largo de un corpus y estudiar su evolucion temporal.
- Deteccion de stop-motion en material mixto: el modo `full` con voto mayoritario sobre clips de 32 frames es adecuado para localizar segmentos dominados por una tecnica concreta en videos largos.
- Curaduria de colecciones para exhibicion: clasificar piezas por tecnica antes de agruparlas en muestras tematicas o itinerarios expositivos.
- Analisis de preservacion y restauracion: identificar tecnicas que requieren tratamientos especificos (por ejemplo, stop-motion frente a animacion dibujada) para priorizar flujos de conservacion.
- Clasificacion de clips cortos en pipelines de ingesta: el modo `central` permite etiquetar rapidamente un unico clip cuando no se necesita resolucion temporal fina.
- Generacion de metadatos para plataformas de video: anadir la tecnica de animacion como campo estructurado en bases de datos audiovisuales.

## Benchmarks y rendimiento

Resultados del checkpoint publicado (seed 2, no media de cinco semillas):

| Protocolo de test | Intervalos | Macro F1 | Accuracy |
|---|---:|---:|---:|
| Full interval | 819 | 0.8175 | 0.8242 |
| Central clip | 819 | 0.8045 | 0.8120 |

La evaluacion se realizo sobre peliculas reservadas del corpus de investigacion AniVision de cine efimero. No se han publicado resultados en otros conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El backbone DINOv3 ViT-H/16+ es un ViT grande; el adaptador anadido es ligero. Se recomienda una GPU con soporte BF16.
- GPU recomendadas: el autor indica una GPU CUDA con soporte BF16 para reproducir la precision evaluada; no especifica modelos concretos (A100, H100, RTX 4090, etc. no se mencionan).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del backbone ViT-H/16+ y del tamano de lote de frames.
- Opciones de despliegue: inferencia local mediante el script `infer.py` incluido en el repositorio, con Python 3.11 y `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. En CPU (`--device cpu`) la inferencia es en FP32 y mas lenta, segun el autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un adaptador especifico de dominio sobre DINOv3 ViT-H/16+; no se han facilitado alternativas de la misma categoria (clasificacion de tecnicas de animacion) ni sus metricas.

## Limitaciones y advertencias

- El entrenamiento y los resultados de test cubren intervalos anotados con exactamente una tecnica confirmada. El modelo devuelve una unica etiqueta aunque el intervalo contenga varias tecnicas o ninguna.
- No localiza donde aparece una tecnica dentro del intervalo; solo clasifica el intervalo completo.
- El rendimiento en colecciones distintas al corpus AniVision no esta establecido.
- Los videos de archivo y las anotaciones no se incluyen en el repositorio.
- Los pesos base de DINOv3 no se distribuyen aqui; deben solicitarse a Meta y descargarse en el formato `.pth` original (el export de Transformers en Hugging Face es un formato distinto y no sirve).
- Licencia `dinov3-license` (licencia de Meta DINOv3): es necesario revisar los terminos del acuerdo para uso comercial y atribucion; el modelo se distribuye bajo licencia "other".
- Riesgo de sesgo hacia las tecnicas y el tipo de material presentes en el corpus de entrenamiento (cine efimero); no se documentan sesgos especificos.
- Requiere frame rate constante y un minimo de seis frames por intervalo; los videos cortos se rellenan repitiendo el ultimo frame, lo que puede afectar a clips muy breves.
- No hay datos publicados sobre cuantizacion, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ADadras/anivision-technique
- Repositorio DINOv3 de Meta: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/91ffb6803c74aeb6927209b82560142743763dd7/LICENSE.md
- Proyecto AniVision (USTP): https://research.ustp.at/en/projects/anivision
- Modelo base: facebook/dinov3-vith16plus-pretrain-lvd1689m (referenciado en los metadatos del repositorio)
