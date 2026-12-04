# abdurad/TSAM

## Resumen

TSAM (Temporal SAM Augmented with Multimodal Prompts) es un modelo de segmentacion audio-visual referida (Referring Audio-Visual Segmentation, Ref-AVS) desarrollado por Abduljalil Radman y Jorma Laaksonen en la Universidad de Aalto, presentado en CVPR 2025. El modelo parte del checkpoint de Segment Anything Model (SAM) en su variante ViT-B y lo aumenta con prompts multimodales (texto y audio) para segmentar objetos en secuencias de video a partir de una descripcion textual y de la pista sonora asociada.

El repositorio de Hugging Face contiene exclusivamente un checkpoint de inferencia (fichero `tsam_vit_b.pt`) pensado para cargarse con la implementacion Python que acompana al paper (paquete `tsam.runtime`). No es un modelo de lenguaje ni un modelo generativo de proposito general: su tarea es la segmentacion densa de pixeles en video, condicionada por referencias linguisticas y acusticas. Esto lo hace relevante para investigadores en vision por computador multimodal y para pipelines de analisis de video que requieran localizar fuentes sonoras descritas en lenguaje natural.

La arquitectura se apoya en el encoder de imagenes de SAM ViT-B (aproximadamente 89 millones de parametros en el backbone ViT) y anade modulos temporales y de fusion multimodal para incorporar informacion de audio y texto. El contexto de idioma declarado es unicamente ingles. El tamano del repositorio es de 0,5 GB, coherente con un ViT-B mas cabezas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM ViT-B aumentado con prompts multimodales (texto y audio) y modulo temporal para video |
| Parametros totales | no disponible (backbone SAM ViT-B: ~89 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de video; no aplica contexto textual tipo LLM) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`tsam_vit_b.pt`) |

## Arquitectura y entrenamiento

TSAM se construye sobre el encoder de imagenes de SAM ViT-B y anade un modulo temporal que agrega informacion entre fotogramas, junto con un mecanismo de fusion de prompts multimodales que combina caracteristicas de texto y de audio para condicionar la segmentacion. La model card no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens o muestras, ni si se emplearon tecnicas de ajuste fino supervisado o preferencias; unicamente indica que el checkpoint se inicializa con SAM ViT-B y que se evalua sobre las particiones oficiales de Ref-AVS (vistas, no vistas y nulas).

El modelo requiere caracteristicas de texto y de audio preextraidas como entradas auxiliares, segun se deduce del script de evaluacion (`--text-features-dir`, `--audio-features-dir`). No se documentan en la informacion disponible innovaciones como decodificacion especulativa o atencion lineal; la contribucion principal es la incorporacion del prompt multimodal y la dimension temporal sobre SAM.

## Capacidades

- Segmentacion densa de pixeles en video condicionada por una referencia textual y por la pista de audio.
- Localizacion de objetos que emiten sonido y que coinciden con una descripcion en lenguaje natural (Referring Audio-Visual Segmentation).
- Manejo de la particion "null" (ausencia del objeto referido) mediante una puntuacion S reportada.
- Procesamiento de secuencias de video con informacion temporal agregada.
- Entrada multimodal: imagen/video, texto y audio.
- No soporta generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No esta disenado como agente multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en segmentacion audio-visual: reproduccion de los resultados del paper sobre Ref-AVS para comparar variantes de SAM aumentadas con prompts.
- Analisis de video con descripcion natural: localizar en un video el objeto descrito por el usuario (por ejemplo, "el hombre que habla") ayudandose del audio para desambiguar.
- Indexacion semantica de archivos audiovisuales: extraer mascaras de las fuentes sonoras descritas para construir metadatos de busqueda.
- Edicion y postproduccion asistida: aislar objetos que producen sonido en un clip para tareas de rotoscopia o doblaje.
- Vigilancia y monitorizacion: identificar fuentes sonoras concretas en grabaciones descritas mediante texto.
- Benchmarking de modelos multimodales: usar el checkpoint como linea base en evaluaciones de Ref-AVS con las particiones vistas, no vistas y nulas.
- Docencia y prototipado: integrar el modelo en cuadernos de investigacion para demostrar fusion audio-texto-imagen sobre SAM.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comentada (bloque HTML comentado) con las metricas del checkpoint en las particiones de Ref-AVS. Se reproduce tal cual aparece en la informacion, sin verificar:

| Split | J (%) | F | S |
|---|---:|---:|---:|
| Seen | 62,93 | 0,7474 | — |
| Unseen | 54,65 | 0,7051 | — |
| Null | — | — | 0,01414 |

La model card senala ademas que el paper reporta para las mismas particiones: seen J/F de 43,43/0,568, unseen J/F de 54,58/0,664 y null S de 0,017. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,5 GB) y el backbone ViT-B, es plausible ejecutar en GPU consumer, pero no se confirma en la documentacion.
- GPU recomendadas: no especificadas; el codigo de carga admite `cuda` o `cpu`.
- Compatibilidad con GPU consumer: probable por el tamano del checkpoint, aunque no verificado en la informacion.
- Opciones de despliegue: carga mediante `tsam.runtime.load_checkpoint` y ejecucion con `evaluate_tsam.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSAM (este) | no disponible (backbone ViT-B ~89 M) | no aplica | Ref-AVS (segmentacion audio-visual referida) | Apache-2.0 | Hugging Face (checkpoint de inferencia) |
| SAM ViT-B (base) | ~89 M | no aplica | Segmentacion de imagenes con prompts | Apache-2.0 | Meta / Hugging Face |
| SAM 2 | no disponible | no aplica | Segmentacion de video con prompts | Apache-2.0 (variantes) | Meta / Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de Ref-AVS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye un checkpoint de inferencia; no se incluye codigo de entrenamiento en el repositorio de Hugging Face (el codigo esta en GitHub).
- Requiere caracteristicas de texto y audio preextraidas, lo que anade pasos de preprocesamiento no triviales.
- Idioma limitado al ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de fallo en la particion "null" (objeto referido ausente), con una puntuacion S reportada de 0,01414.
- No es un modelo de lenguaje: no genera texto ni responde a instrucciones conversacionales.
- La licencia Apache-2.0 exige conservar la atribucion y los avisos de licencia de SAM incluidos.
- Las licencias del dataset Ref-AVS y de activos de terceros son independientes y deben respetarse por separado.
- No se documentan sesgos especificos; al depender de SAM y de Ref-AVS, hereda las limitaciones de ambos.

## Enlaces

- Hugging Face: https://huggingface.co/abdurad/TSAM
- Paper (CVPR 2025): https://openaccess.thecvf.com/content/CVPR2025/html/Radman_TSAM_Temporal_SAM_Augmented_with_Multimodal_Prompts_for_Referring_Audio-Visual_CVPR_2025_paper.html
- Proyecto: https://abdurad.github.io/TSAM/
- Codigo: https://github.com/abdurad/TSAM
- Modelo base: https://huggingface.co/facebook/sam-vit-base
