# DipanBartaula/SurgWorld-checkpoints

## Resumen

SurgWorld-checkpoints es un repositorio de checkpoints de investigación del estudio de world models quirúrgicos de DipanBartaula, alojado en Hugging Face bajo el identificador `DipanBartaula/SurgWorld-checkpoints`. No es un modelo único, sino una colección de pesos de múltiples familias de modelos (LAM, LeWorldModel, V-JEPA 2.1, GeoWorld y ProWorld) entrenados sobre los datasets quirúrgicos SurgToolLoc y PitVis_g24. El objetivo del estudio es construir modelos del mundo para vídeo quirúrgico, es decir, modelos capaces de predecir la evolución de una escena de cirugía a partir de acciones latentes aprendidas.

Los checkpoints abarcan desde modelos ligeros (ProWorld tiny, 18,0 M de parámetros) hasta modelos de 400 M de parámetros basados en ViT-L con predictor AdaLN, pasando por codificadores de acción latente (LAM) con cuantización vectorial de 16 códigos y predictores H-JEPA con geometría hiperbólica (Lorentz) o euclídea. El repositorio ocupa 90,2 GB y contiene estados completos de entrenamiento reanudables (`.pt`, `.pth.tar`) junto con pesos en `safetensors`.

Es relevante ahora para investigadores en visión por computador aplicada a cirugía y en world models, pero el propio autor advierte de forma explícita de que se trata de checkpoints de investigación, no de modelos validados: los resultados de planificación de GeoWorld están cerca del azar y ProWorld tiny no muestra organización en cono. No hay datos de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: LAM (VQ, 16 códigos), LeWorldModel (ViT-B, ViT-L/12, ViT-L + AdaLN), V-JEPA 2.1-style (150 M y 400 M), GeoWorld H-JEPA (hiperbólica Lorentz o euclídea), ProWorld (Lorentz o euclídea) |
| Parametros totales | Desde 18,0 M (ProWorld tiny) hasta 400 M (LeWorldModel 400m, V-JEPA 2.1 400m) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelos de vídeo, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelos de vídeo quirúrgico, sin capacidades de texto) |
| Licencia | other |
| Formato de pesos | pytorch, safetensors (`.pt`, `.pth.tar`, `model.safetensors`) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco familias de arquitecturas. La familia `lam` implementa modelos de acción latente con cuantización vectorial (16 códigos) entrenados 200 épocas sobre SurgToolLoc en 2 A100 (Slurm 66862077), con variantes base euclídea (`lam-surg-base`, VAE-32 sin restricción geométrica) y con restricciones Lorentz al estilo ProWorld (`lam-surg-hyp`). La familia `lewm` (LeWorldModel) parte de ViT-B (150 M), ViT-L/12 (250 M) y ViT-L con predictor AdaLN (400 M), entrenados desde cero sobre SurgToolLoc (5 épocas) y PitVis_g24 (30 épocas) en 2 L40S, usando latentes de SurgTransfer-LAM como acciones.

La familia `vjepa21` entrena modelos estilo V-JEPA 2.1 de 150 M y 400 M desde cero sobre SurgToolLoc-train + PitVis 01-20 durante 200 épocas en 2 L40S. La familia `geoworld` implementa predictores H-JEPA para planificación de procedimientos en PitVis, con features de V-JEPA 2 o V-JEPA 2.1 quirúrgicas y geometría hiperbólica (Lorentz) o euclídea, con dos etapas: supervisada (`sft/`) y RL geométrico (`grl/`), entrenados en 1 A100. La familia `proworld` incluye modelos de 18,0 M, 151,5 M y 259,1 M con variantes Lorentz (full) y euclídea (control), entrenados en 1 A100 sobre SurgToolLoc y PitVis_g24 con acciones LAM.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni el uso de RLHF o DPO. La innovación técnica destacable es el uso de geometría hiperbólica (Lorentz) en el espacio latente frente a controles euclídeos, junto con la planificación mediante RL geométrico en GeoWorld.

## Capacidades

- Modelado del mundo en vídeo quirúrgico: predicción de la evolución de escenas de cirugía a partir de acciones latentes.
- Aprendizaje de acciones latentes discretas (VQ, 16 códigos) mediante la familia LAM.
- Representación de features visuales quirúrgicas con V-JEPA 2.1-style entrenado desde cero.
- Planificación de procedimientos quirúrgicos con GeoWorld (H-JEPA predictor) sobre PitVis.
- Geometría hiperbólica (Lorentz) para estructurar el espacio latente, con controles euclídeos.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en world models quirúrgicos: usar los checkpoints de LeWorldModel y V-JEPA 2.1 como punto de partida para estudiar la dinámica de vídeo quirúrgico y comparar representaciones ViT-B, ViT-L/12 y ViT-L + AdaLN.
- Estudio de geometría latente: comparar las variantes Lorentz (`full`) y euclídea (`euclid`) de ProWorld y GeoWorld para evaluar si la geometría hiperbólica mejora la organización del espacio latente en tareas quirúrgicas.
- Aprendizaje de acciones latentes: emplear los modelos LAM (`lam-surg-base`, `lam-surg-hyp`) para extraer representaciones de acción discreta (16 códigos) a partir de vídeo de SurgToolLoc y alimentar predictores aguas abajo.
- Planificación de procedimientos en PitVis: usar los checkpoints GeoWorld (`sft/` y `grl/`) como referencia para experimentos de planificación, teniendo en cuenta que los resultados están cerca del azar.
- Reproducción de experimentos: los estados completos de entrenamiento (`.pt`, `.pth.tar`, `optimizer.bin`) permiten reanudar entrenamientos y verificar los resultados descritos en el repositorio privado `SurgworldAction`.
- Benchmarking de features quirúrgicas: comparar features de V-JEPA 2 frente a V-JEPA 2.1 quirúrgicas en tareas de planificación y predicción sobre PitVis_g24 y SurgToolLoc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los resultados de planificación de GeoWorld están cerca del azar y que ProWorld tiny no muestra organización en cono, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos varía entre 0,22 GB (ProWorld tiny) y 7,32 GB (GeoWorld), lo que orienta el rango de memoria necesaria.
- GPU recomendadas: el entrenamiento se realizó en A100 (LAM, GeoWorld, ProWorld) y L40S (LeWorldModel, V-JEPA 2.1).
- Cabe en GPU consumer: los checkpoints más pequeños (ProWorld tiny, 0,22 GB; LeWorldModel 150m, 0,61 GB) son compatibles con GPUs consumer de gama alta; los de mayor tamaño (GeoWorld, 7,32 GB; V-JEPA 2.1 400m, 6,18 GB) requieren GPUs de datacenter o consumer de gama muy alta.
- Opciones de despliegue: no disponible; el repositorio usa PyTorch y no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurgWorld-checkpoints (este repo) | 18 M – 400 M | No disponible | No disponible (planificación GeoWorld cerca del azar) | other | Hugging Face, 90,2 GB |
| V-JEPA 2 (Meta) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| I-JEPA (Meta) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Checkpoints de investigación, no modelos validados: el autor lo advierte explícitamente.
- Los resultados de planificación de GeoWorld están cerca del azar.
- ProWorld tiny no muestra organización en cono.
- Entrenados sobre SurgToolLoc y PitVis; se aplican las licencias de los datasets y no se incluyen datos.
- Licencia `other`: es necesario revisar los términos exactos antes de cualquier uso comercial.
- No hay información sobre sesgos, alucinación, idiomas ni contexto, al no ser modelos de texto.
- El código de referencia está en un repositorio privado (`SurgworldAction`), lo que limita la reproducibilidad externa.
- El repositorio ocupa 90,2 GB, con estados completos de entrenamiento que pueden no ser necesarios para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/DipanBartaula/SurgWorld-checkpoints
- Repositorio de código (privado, mencionado en la model card): `SurgworldAction` (GitHub, acceso restringido)
- Proyecto wandb (mencionado en la model card): `Surgical_World_Model`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
