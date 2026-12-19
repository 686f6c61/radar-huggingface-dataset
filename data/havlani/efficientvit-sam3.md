# havlani/efficientvit-sam3

## Resumen

EfficientViT-SAM3 es un modelo de segmentacion de imagenes de codigo abierto desarrollado por Nicole Lipschitz, Arjun Melwani y Harshil Avlani (MIT). Se trata de un proceso de destilacion sin etiquetas (label-free distillation) del modelo SAM 3 de 860 millones de parametros hacia una arquitectura EfficientViT unificada de 136,2 millones de parametros, con un checkpoint de 261 MB en BF16 y resolucion de entrada de 1024x1024.

El modelo destaca por soportar los cinco modos de prompt de SAM 3 en una unica red: clics, cajas delimitadoras (bounding boxes), texto de vocabulario abierto (open-vocabulary), ejemplares visuales de 1 caja (1-box visual exemplars) y 1-Click Find-All. Lo mas relevante tecnicamente es que el entrenamiento se realiza sin mascaras, cajas ni leyendas humanas, lo que reduce drasticamente el coste de anotacion frente a los enfoques supervisados tradicionales de segmentacion.

Esta ficha se redacta a partir de la informacion publicada en la model card y el repositorio del autor; no se dispone de datos adicionales de benchmarks, arquitectura interna detallada ni composicion del dataset de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (destilacion de SAM 3) |
| Parametros totales | 136,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (prompts de texto en vocabulario abierto, idiomas no especificados) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch, 261 MB, BF16) |
| Resolucion de entrada | 1024x1024 |
| Modos de prompt | clics, cajas, texto open-vocabulary, ejemplares visuales (1 caja), 1-Click Find-All |
| Repo en Hugging Face | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral EfficientViT, una familia de redes de vision eficientes disenadas para reducir coste computacional manteniendo calidad de representacion. El checkpoint publicado contiene 136,2 millones de parametros en BF16, lo que supone una reduccion de aproximadamente 6,3x respecto al SAM 3 original (860 M). La salida es un modelo unificado de segmentacion multi-prompt que cubre los cinco modos de prompt de SAM 3 en una sola red.

El entrenamiento se basa en destilacion de conocimiento sin etiquetas (label-free knowledge distillation): el modelo estudiante aprende del SAM 3 profesor sin necesidad de mascaras, cajas ni leyendas humanas. La model card no detalla el numero de tokens, el volumen de imagenes ni la composicion del dataset de destilacion; tampoco se especifica si se emplearon tecnicas de RLHF, DPO o refinamiento posterior. La innovacion principal es la combinacion de destilacion sin anotaciones con un modelo unificado que mantiene los cinco modos de prompt, lo que permite desplegar segmentacion open-vocabulary y basada en ejemplos visuales con una huella de parametros mucho menor.

## Capacidades

- Segmentacion de imagenes en cinco modos de prompt: clics, cajas delimitadoras, texto de vocabulario abierto, ejemplares visuales de una caja y 1-Click Find-All.
- Segmentacion open-vocabulary: permite describir el objeto a segmentar mediante texto, sin clases predefinidas.
- Segmentacion guiada por ejemplar visual: una unica caja de ejemplo permite localizar y segmentar objetos similares en la imagen.
- Modo 1-Click Find-All: a partir de un clic o prompt inicial, localiza todas las instancias del objeto en la imagen.
- Resolucion de trabajo de 1024x1024, adecuada para objetos de tamano medio y pequeno.
- Inferencia en BF16 con checkpoint de 261 MB, pensada para entornos con recursos limitados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, audio ni vision general (clasificacion, VQA). El modelo es exclusivamente de segmentacion.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion: el modelo acepta clics y cajas como prompt, por lo que puede integrarse en interfaces de anotacion o retoque donde el usuario senala el objeto y obtiene la mascara en una sola pasada a 1024x1024.
- Segmentacion open-vocabulary en pipelines de analisis de imagen: permite segmentar objetos descritos por texto sin reentrenar, util en catalogacion de producto, inventario o analisis de escenas donde las clases cambian con frecuencia.
- Localizacion de instancias multiples con 1-Click Find-All: adecuado para contar o delimitar todas las instancias de un objeto (por ejemplo, componentes en una imagen industrial o productos en una estanteria) partiendo de un unico prompt.
- Segmentacion por ejemplar visual: en escenarios donde no hay una descripcion textual fiable, una caja de ejemplo permite segmentar objetos similares, util en control de calidad o inspeccion visual con clases mal definidas.
- Destilacion y despliegue en dispositivos con recursos limitados: con 136,2 M de parametros y 261 MB en BF16, el modelo es candidato para entornos edge o servidores sin GPU de gran memoria, donde SAM 3 (860 M) no cabria con holgura.
- Generacion de mascaras para preentrenamiento de otros modelos: al no requerir anotaciones humanas, puede usarse para producir pseudoetiquetas de segmentacion a escala en datasets propios antes de entrenar modelos supervisados.
- Prototipado rapido en investigacion: el repositorio incluye un script de reproduccion (`reproduce.sh --demo`) que permite validar el pipeline de destilacion y la inferencia en pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (mIoU, AP, latencia ni throughput) ni comparaciones numericas frente a SAM 3 u otros modelos de segmentacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint pesa 261 MB en BF16 (136,2 M de parametros), por lo que los pesos ocupan aproximadamente 0,26 GB; a ello hay que sumar activaciones a 1024x1024, no cuantificadas en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano de pesos, el modelo es compatible con GPU consumer (por ejemplo, RTX 3090, RTX 4090) y con GPU de datacenter (A100, H100); no se especifica cual es el minimo verificado.
- Cabe en GPU consumer: si, por el tamano de pesos (261 MB en BF16); la VRAM total dependera de las activaciones a 1024x1024, que no se detallan.
- Opciones de despliegue: el repositorio del autor distribuye un checkpoint `.pt` de PyTorch y un script `reproduce.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a un segmentador de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Modos de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientViT-SAM3 (este modelo) | 136,2 M | clics, cajas, texto open-vocabulary, ejemplar visual, 1-Click Find-All | MIT | Hugging Face + repo GitHub |
| SAM 3 (profesor) | 860 M | los cinco modos de SAM 3 | no disponible en la informacion | no disponible en la informacion |
| SAM 2 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| EfficientViT-SAM (versiones previas) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a los datos disponibles en la model card: el modelo es una destilacion de SAM 3 (860 M) a 136,2 M, con soporte de los cinco modos de prompt y licencia MIT. No se dispone de datos de rendimiento ni de especificaciones de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo de segmentacion destilado sin etiquetas humanas, puede heredar sesgos del profesor SAM 3 y del dataset de destilacion, pero no se documentan en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en segmentacion, el riesgo equivalente es producir mascaras imprecisas o falsos positivos en objetos no presentes, especialmente en prompts open-vocabulary ambiguos. No se cuantifica.
- Limitaciones de contexto o idioma: el modelo no tiene ventana de contexto textual; los prompts de texto open-vocabulary no especifican idiomas soportados ni cobertura linguistica.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligacion de incluir el aviso de copyright y la licencia. No se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y el repositorio se creo en diciembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad. No hay benchmarks publicados, ni latencias, ni pruebas de robustez. La resolucion fija de 1024x1024 puede no ser optima para imagenes de resolucion muy superior o muy inferior. El formato de pesos es `.pt` (PyTorch), no safetensors ni GGUF, lo que limita su uso directo en algunos runners.

## Enlaces

- Hugging Face: https://huggingface.co/havlani/efficientvit-sam3
- Repositorio de codigo y reproduccion: https://github.com/HAvlani/sam3-efficientvit-distillation
- Checkpoint: `efficientvit_sam3_136m.pt` (261 MB, BF16, 1024x1024), distribuido en el repositorio del autor.
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
