# JiaZL/STAMP-2B-uni

## Resumen

STAMP-2B-uni es un modelo de lenguaje multimodal (MLLM) de 2.208.564.737 parametros desarrollado por JiaZL y presentado en el paper de CVPR 2026 "STAMP: Simultaneous Textual All-Mask Prediction". Resuelve un problema concreto de los modelos de vision-lenguaje orientados a segmentacion: la generacion de texto y la prediccion de mascaras compiten entre si en el bucle autoregresivo, lo que penaliza la latencia. STAMP aborda ese conflicto permitiendo la prediccion simultanea de texto y mascara.

El modelo se construye sobre la arquitectura `qwen2_vl` (familia Qwen2-VL) y se distribuye en formato safetensors con licencia Apache 2.0. Su tarea principal es la segmentacion guiada por lenguaje natural: dado un prompt textual como "Please segment the white horse in the image", devuelve una mascara de segmentacion ademas de una respuesta textual. La variante `uni` corresponde a la version de clase unica (foreground/background para un objetivo), mientras que STAMPlus extiende el diseno a listas estructuradas con multiples clases de salida.

Es relevante ahora porque propone una alternativa practica al cuello de botella de latencia en pipelines de segmentacion conversacional, y porque el modelo se publica con codigo, notebook de evaluacion de latencia y demo interactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model multimodal basada en `qwen2_vl`, con prediccion simultanea de texto y mascara (All-Mask Prediction) |
| Parametros totales | 2.208.564.737 (aproximadamente 2,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `qwen2_vl`, un transformer multimodal que procesa imagenes y texto de forma conjunta. Sobre esa base, STAMP introduce un mecanismo de prediccion simultanea de texto y mascara: en lugar de generar la mascara como una secuencia de tokens posterior al texto, el modelo predice la informacion de mascara en paralelo a la generacion textual, lo que elimina la serializacion entre ambas tareas y reduce la latencia extremo a extremo. La model card menciona explicitamente que "text generation contributes to end-to-end latency" en el diseno base, y que STAMP resuelve ese conflicto.

La inferencia requiere el repositorio de codigo propio (`HKUST-LongGroup/STAMP`), que define la arquitectura personalizada y las utilidades de generacion. El pipeline recomendado combina STAMP con SAM (Segment Anything Model, checkpoint `sam_vit_h_4b8939.pth`): STAMP genera una mascara gruesa y SAM la refina mediante prompts derivados de esa mascara (logits y puntos muestreados), con una cascada iterativa estandar de dos pasadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Segmentacion de imagenes guiada por lenguaje natural: genera mascaras a partir de consultas textuales.
- Dialogo multimodal simultaneo a la segmentacion: produce respuesta textual y mascara en una misma pasada.
- Prediccion "all-mask": genera la mascara sin esperar a que termine la generacion de texto.
- Segmentacion de clase unica (foreground/background) en la variante `uni`.
- Refinamiento de mascaras mediante integracion con SAM (opcional pero recomendada).
- Soporte de multiples clases de salida en la extension STAMPlus (fuera de esta variante `uni`).
- Procesamiento de imagenes con control de resolucion mediante `min_pixels` y `max_pixels` (por defecto 1024*28*28 y 1280*28*28).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion: el usuario escribe "segmenta el caballo blanco" y el modelo devuelve la mascara junto con una respuesta textual, lo que permite integrarlo en interfaces de edicion de imagen con retroalimentacion conversacional.
- Anotacion automatica de datasets de vision: STAMP genera mascaras gruesas a partir de descripciones en lenguaje natural y SAM las refina, reduciendo el coste de etiquetado manual en pipelines de datos.
- Robotica y conduccion asistida: la capacidad de segmentar objetos descritos textualmente en una sola pasada es adecuada para sistemas que necesitan identificar objetos concretos con baja latencia.
- Analisis de imagen medica o industrial: la segmentacion guiada por texto permite aislar regiones descritas por el operador sin escribir codigo especifico de segmentacion.
- Pipelines de vision por computador en produccion: al integrarse con SAM mediante prompts derivados de la mascara gruesa, se puede desplegar como etapa de pre-segmentacion seguida de refinamiento.
- Investigacion en MLLM: el modelo sirve como referencia para estudiar el conflicto entre generacion textual y prediccion de mascaras, con notebook y harness de latencia incluidos.
- Evaluacion comparativa de latencia: el notebook de segmentacion incluye siete ejemplos publicados y cuatro configuraciones de latencia, util para medir el rendimiento en cargas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de segmentacion (mIoU, Dice) comparadas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,2 B de parametros en precision completa (fp32) se situaria en torno a 9 GB solo para pesos; en bf16 alrededor de 4,5 GB; en cuantizacion de 8 bits aproximadamente 2,2 GB. Estas cifras son estimaciones basadas en el tamano, no datos publicados.
- El pipeline completo con SAM ViT-H anade el coste del checkpoint `sam_vit_h_4b8939.pth`, que ocupa varios GB adicionales en GPU.
- GPU recomendadas: no disponible. El ejemplo de codigo usa `device_map="cuda"` sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8-12 GB o mas para el modelo solo; con SAM ViT-H se requiere mas memoria. No hay datos confirmados.
- Opciones de despliegue: la model card indica que la inferencia requiere clonar el repositorio `HKUST-LongGroup/STAMP` y usar `run_seg_ref.py` o el codigo Python directo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card menciona un harness de latencia y cuatro configuraciones comparadas en el notebook, pero no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural, la familia Qwen2-VL (sobre la que se construye) y modelos de segmentacion guiada por lenguaje como LISA o SAM son alternativas del mismo espacio, pero no hay numeros publicados en la model card para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STAMP-2B-uni | 2,2 B | no disponible | Apache 2.0 | Hugging Face, requiere repo de codigo |
| Qwen2-VL (base) | no disponible aqui | no disponible | no disponible aqui | Hugging Face |
| SAM ViT-H (refinamiento) | no disponible aqui | no aplica | no disponible aqui | checkpoint publico de Meta |

## Limitaciones y advertencias

- La inferencia no funciona con librerias estandar: es obligatorio clonar el repositorio `HKUST-LongGroup/STAMP` y usar su arquitectura personalizada.
- El pipeline recomendado depende de SAM ViT-H como refinador; sin SAM la mascara es gruesa y de menor calidad.
- La variante `uni` solo segmenta una clase (foreground/background); para multiples clases hay que usar STAMPlus.
- No se documentan idiomas soportados ni evaluacion multilingue.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el codigo y los checkpoints de SAM tienen sus propias condiciones que deben verificarse por separado.
- El modelo tiene pocas descargas (66) y likes (1) en el Hub, lo que sugiere una validacion comunitaria limitada.
- No hay benchmarks publicados que permitan verificar las afirmaciones de rendimiento y latencia de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/JiaZL/STAMP-2B-uni
- Paper (CVPR 2026): https://arxiv.org/abs/2512.00395
- Codigo: https://github.com/HKUST-LongGroup/STAMP
- Demo interactiva: https://huggingface.co/spaces/realzL/stamp-latency-lab
- Notebook: https://github.com/jiazhen-code/about.me/blob/main/notebooks/segmentation_latency.ipynb
- Colab: https://colab.research.google.com/github/jiazhen-code/about.me/blob/main/notebooks/segmentation_latency.ipynb
- Nota de investigacion: https://jiazhen-code.github.io/about.me/blog/mask-latency/
- Paper y BibTeX: https://jiazhen-code.github.io/about.me/papers/stamp/
- Checkpoint SAM ViT-H: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth
- SAM ViT-H en Hugging Face: https://huggingface.co/HCMUE-Research/SAM-vit-h
