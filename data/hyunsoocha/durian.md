# HyunsooCha/Durian

## Resumen

Durian es un modelo de generacion de video a partir de imagen (image-to-video) desarrollado por Hyunsoo Cha, Byungjun Kim y Hanbyul Joo (SNU VCL), publicado en ICLR 2026. Toma un retrato, una segunda imagen de referencia con atributos que se quieren transferir (pelo, sombrero, barba o gafas) y un video con el movimento deseado, y genera un video del retrato original con esos atributos y ese movimiento.

El modelo se construye sobre Fantasy-Studio/Paint-by-Example como base, con un UNet denoising aumentado con modulos de movimiento y una arquitectura de doble referencia (Dual ReferenceNet) para referenciar por separado el rostro y los atributos. El repositorio pesa 8,5 GB y todos los pesos se distribuyen en float16 en safetensors. Resuelve la animacion de retratos con transferencia de atributos sin reentrenar por sujeto, algo relevante para investigacion en animacion facial y generacion de video condicionada.

Es un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, con licencia solo para uso academico no comercial (Academic Research License 1.0) y con dependencias de pesos de terceros (Paint-by-Example, Champ, Sapiens) sujetas a sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet denoising con modulos de movimiento + Dual ReferenceNet (face_reference, attribute_reference) + pose_encoder + identity_encoder + face_parser |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: retrato + referencia de atributos + video de movimiento) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float16 |
| Idiomas soportados | no disponibles (modelo de imagen/video, no de texto) |
| Licencia | Academic Research License 1.0 (other); uso academico no comercial |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

Durian se compone de un UNet de denoising con modulos de movimiento (estilo Champ) y una Dual ReferenceNet que suministra dos fuentes de referencia separadas: una para la identidad y apariencia del rostro y otra para los atributos que se deben transferir. Adicionalmente usa un pose_encoder para codificar imagenes de keypoints, un identity_encoder que extrae tokens de identidad a partir de ArcFace y CLIP, y un face_parser basado en Sapiens-1B de Meta para segmentacion facial. Los pesos son safetensors en float16 repartidos en `denoiser.safetensors`, `face_reference.safetensors`, `attribute_reference.safetensors`, `pose_encoder.safetensors`, `identity_encoder.safetensors` y `face_parser.safetensors`.

El modelo se afina desde Fantasy-Studio/Paint-by-Example como modelo base. La informacion disponible no detalla el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO. La innovacion tecnica principal es la doble referencia de imagen guiada (dual reference image guidance), que permite transferir atributos de una segunda imagen manteniendo la identidad del retrato original y el movimiento del video de control. Se publica en ICLR 2026.

## Capacidades

- Animacion de retratos (portrait animation) a partir de una imagen fija y un video de movimiento.
- Transferencia de atributos faciales y de estilo (pelo, sombrero, barba, gafas) desde una segunda imagen de referencia.
- Generacion de video image-to-video condicionada por keypoints de pose.
- Preservacion de la identidad del retrato original mediante tokens de identidad (ArcFace + CLIP).
- Segmentacion facial integrada via Sapiens-1B face parser.
- Salida a 512x512 px; el codigo de instalacion reescala el video a 1024x1024.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en animacion facial: base para experimentos academicos sobre transferencia de atributos e identidad en video, con pesos reproducibles en safetensors y codigo publico.
- Pruebas de concepto de reestilizacion de retratos: aplicar peinados o accesorios de imagenes de referencia a un retrato y observar el resultado animado con un video de control.
- Experimentos de sincronizacion de movimiento: usar videos de keypoints para controlar el movimiento de un retrato y evaluar fidelidad de pose.
- Prototipado de posproduccion de video: generar borradores de cambios de atributos (por ejemplo, probar un sombrero o gafas) antes de una grabacion real, siempre con sujeto consentido.
- Benchmarking de modelos de video generativo: comparar frente a otros modelos image-to-video en tareas de transferencia de atributos e identidad.
- Docencia y formacion: demostraciones en asignaturas de vision por computador sobre arquitecturas con referencia dual y UNets condicionados.
- Evaluacion de identidad y sesgos: estudios academicos sobre conservacion de identidad y artefactos en generacion de video facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa aproximadamente 8,5 GB en float16, por lo que la VRAM necesaria para cargar el modelo completo es como minimo de ese orden, mas espacio para activaciones de video.
- GPU recomendadas: no disponibles. El modelo cita enfocar experimentos academicos; no se indican modelos concretos de GPU.
- No se indica si cabe en GPU de consumo; con 8,5 GB de pesos en float16 es plausible en GPUs de 16 GB o mas, pero no esta confirmado en la informacion.
- Opciones de despliegue: el autor indica seguir la guia de instalacion del repositorio (https://github.com/snuvclab/durian#installation); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Nota: la misma semilla produce un video ligeramente distinto en otra GPU, segun el autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni especificaciones detalladas de alternativas en la informacion proporcionada. A continuacion se comparan solo atributos verificables a partir de las dependencias citadas.

| Modelo | Rol respecto a Durian | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Durian | Modelo principal | no disponible | no disponible | no disponible | Academic Research License 1.0 | Hugging Face + GitHub |
| Paint-by-Example (Fantasy-Studio) | Modelo base del fine-tuning | no disponible | no disponible | no disponible | no disponible | no disponible |
| Champ | Fuente de pesos citada | no disponible | no disponible | no disponible | no disponible | no disponible |
| Sapiens-1B (Meta) | Face parser integrado | 1B (segmentation) | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia estrictamente academica y no comercial (Academic Research License 1.0); no se permite uso comercial.
- Restriccion etica explicita del autor: no alterar ni animar imagenes de personas reales sin su consentimiento, y declarar que el resultado es generado por IA al compartirlo.
- Partes de los pesos provienen de Paint-by-Example, Champ y Sapiens con sus propias licencias; hay que revisar NOTICE.
- Resolucion de trabajo de 512x512 px; la ampliacion a 1024x1024 la hace el codigo, no el modelo.
- Conflicto de atributos: pelo y sombrero compiten por el mismo espacio y uno puede desaparecer.
- No determinismo entre GPUs: la misma semilla da un video ligeramente distinto en otra GPU.
- Riesgo de alucinacion y artefactos visuales propio de modelos generativos de video; no hay datos cuantitativos publicados.
- No hay informacion sobre sesgos del dataset ni sobre idiomas (no aplica, es un modelo de imagen/video).
- Cero descargas y cero likes en la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyunsooCha/Durian
- Codigo: https://github.com/snuvclab/durian
- Guia de instalacion: https://github.com/snuvclab/durian#installation
- Demo: https://huggingface.co/spaces/HyunsooCha/Durian
- Pagina del proyecto: https://hyunsoocha.github.io/durian/
- Paper (arXiv): https://arxiv.org/abs/2509.04434
- Modelo base: https://huggingface.co/Fantasy-Studio/Paint-by-Example
- Sapiens (face parser): https://github.com/facebookresearch/sapiens
