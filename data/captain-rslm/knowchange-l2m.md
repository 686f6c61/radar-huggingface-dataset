# CAPTAIN-RSLM/KnowChange-L2M

## Resumen

KnowChange-L2M es un adaptador LoRA para el transformer de FLUX.1-Fill-dev, desarrollado por CAPTAIN-RSLM (grupo vinculado a la Universidad de Wuhan y autores del paper). Forma parte del framework KnowChange, presentado en el articulo "Real-World Knowledge-Guided Change Data Synthesis for Remote Sensing" (AAAI 2027), cuyo objetivo es sintetizar pares de imagenes de teledeteccion antes y despues de un cambio (por ejemplo, nueva urbanizacion, deforestacion o inundacion) para aumentar datos de entrenamiento en tareas de deteccion de cambios.

El adaptador cubre exclusivamente la etapa layout-to-mask (L2M): dado un layout semantico y una descripcion del cambio deseado, genera la mascara de cambio correspondiente. La segunda etapa (mask-to-image) se publica por separado como KnowChange-M2I. El repositorio contiene unicamente los pesos LoRA (unos 359 MB), no el modelo base ni los text encoders ni el VAE, que deben obtenerse aparte.

Es relevante porque ataca un problema clasico en teledeteccion: la escasez de pares antes/despues anotados y la dificultad de generar cambios realistas y geograficamente coherentes. El uso de un modelo de difusion de gran escala (FLUX) con un LoRA ligero permite reutilizar infraestructura existente y entrenar con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion FLUX.1-Fill-dev (flow matching) |
| Parametros totales | no disponible (pesos LoRA de aproximadamente 359 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del text encoder de FLUX) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors de precision original) |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT (el modelo base FLUX.1-Fill-dev mantiene su propia licencia) |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) + metadata.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado al transformer de FLUX.1-Fill-dev, un modelo de difusion basado en flow matching con arquitectura transformer multimodal (texto e imagen). El pipeline de inferencia construye la pipeline de FLUX Fill y carga los pesos mediante `load_lora_weights` sobre el directorio del checkpoint; el modelo base, los text encoders, el VAE y el resto de componentes no se incluyen en este repositorio. El codigo de entrenamiento esta disponible en la carpeta `Train_L2M` del repositorio de GitHub.

KnowChange es un framework en dos etapas: primero razona con conocimiento vision-lenguaje sobre que cambios son plausibles dado un contexto geografico, despues la etapa L2M (este adaptador) genera la mascara de cambio y finalmente la etapa M2I (KnowChange-M2I) sintetiza la imagen post-cambio. Los datos de entrenamiento no estan detallados en la informacion disponible; el repositorio asociado incluye el dataset Know-BCD-SEC-HR. No se especifica el numero de tokens ni si hubo RLHF/DPO (no aplica en un modelo de difusion). El repositorio requiere aplicar un parche personalizado a Diffusers (`diffusers_patch/apply_patch.py`) y documenta Python 3.10.20, PyTorch 2.4.0 y CUDA 12.1.

## Capacidades

- Generacion de mascaras de cambio en teledeteccion a partir de un layout semantico y tipos de cambio deseados (layout-to-mask).
- Condicionamiento por texto en ingles para describir el tipo de cambio (por ejemplo, conversion de suelo agricola a urbano).
- Integracion en un pipeline de sintesis de datos en dos etapas junto con KnowChange-M2I.
- Generacion condicionada por imagen (inpainting/fill) heredada de FLUX.1-Fill-dev.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues limitadas al ingles segun la model card.
- No procesa audio ni video.

## Casos de uso

- Aumento de datos para deteccion de cambios: generar pares sinteticos antes/despues con mascaras etiquetadas para entrenar modelos de segmentacion binaria de cambios en zonas con pocas anotaciones reales.
- Simulacion de escenarios urbanos: producir mascaras de expansion urbana plausible sobre imagenes existentes para estudiar el comportamiento de modelos bajo distintos ritmos de crecimiento.
- Evaluacion de robustez: crear cambios sinteticos controlados (deforestacion, inundacion, nueva infraestructura) y medir la sensibilidad de detectores de cambio entrenados con datos reales.
- Investigacion en sintesis guiada por conocimiento: reproducir el pipeline completo KnowChange (razonamiento vision-lenguaje + L2M + M2I) para estudiar la fidelidad de los datos generados.
- Preentrenamiento de modelos de teledeteccion: usar las mascaras generadas como supervision debil en etapas de preentrenamiento autosupervisado.
- Prototipado en planificacion territorial: generar escenarios contrafactuales de ocupacion del suelo para comunicacion o analisis preliminar, siempre con revision humana.
- Docencia y divulgacion: ilustrar como cambia el territorio bajo distintas hipotesis sin depender de imagenes reales escasas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al requerir FLUX.1-Fill-dev completo, se necesita capacidad para el transformer base (tipicamente 12-24 GB en funcion de la precision y de si se usa offloading).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia comoda; GPU consumer de gama alta (24 GB) como minimo practico.
- Cabe en GPU consumer: previsiblemente si con cuantizacion del modelo base y offloading, aunque no se documenta en la model card.
- Opciones de despliegue: codigo propio del repositorio KnowChange sobre Diffusers con parche personalizado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion, salvo ComfyUI no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowChange-L2M | LoRA sobre FLUX.1-Fill-dev para layout-to-mask | no disponible (LoRA de 359 MB) | no disponible | MIT (base con licencia propia) | Hugging Face |
| KnowChange-M2I | LoRA sobre FLUX para mask-to-image (misma familia) | no disponible | no disponible | MIT (base con licencia propia) | Hugging Face |
| FLUX.1-Fill-dev (base) | Difusion de inpainting/fill | no disponible en la informacion | no disponible | licencia FLUX (no MIT) | ModelScope / BFL |
| Adaptadores LoRA genericos para teledeteccion | LoRA sobre SDXL o FLUX | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere FLUX.1-Fill-dev y el codigo del repositorio con un parche de Diffusers; no funciona como pipeline estandar.
- Solo genera mascaras de cambio (etapa L2M); la imagen post-cambio requiere KnowChange-M2I.
- El nombre del directorio legacy `M2I_Flux_lora` puede inducir a confusion sobre su funcion real.
- Idioma limitado al ingles en las indicaciones textuales.
- Riesgo de generar cambios poco realistas o inconsistentes con la geografia local, especialmente en regiones poco representadas en los datos de entrenamiento.
- Sesgos potenciales derivados de la distribucion del dataset Know-BCD-SEC-HR y del modelo base FLUX.
- La licencia MIT del checkpoint no exime de cumplir la licencia del modelo base FLUX.1-Fill-dev ni los terminos de los datos de origen.
- No incluye estado de optimizador ni de scheduler; no es un checkpoint reanudable de entrenamiento.
- No validado para uso operativo en produccion; requiere revision humana de las mascaras generadas.
- Fecha de creacion del repositorio (2026-12-03) y numero de descargas muy bajo (58), lo que indica escasa validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CAPTAIN-RSLM/KnowChange-L2M
- Modelo complementario M2I: https://huggingface.co/CAPTAIN-RSLM/KnowChange-M2I
- Codigo: https://github.com/LINGQI711/KnowChange
- Paper: https://arxiv.org/abs/2608.24263
- Pagina del proyecto: https://knowchange.vercel.app/
- Dataset: https://huggingface.co/datasets/CAPTAIN-RSLM/Know-BCD-SEC-HR
- Codigo de inferencia L2M: https://github.com/LINGQI711/KnowChange/blob/main/Inference/models/t2l_inference.py
- Codigo de entrenamiento: https://github.com/LINGQI711/KnowChange/tree/main/Train_L2M
- Modelo base referenciado: https://www.modelscope.cn/models/AI-ModelScope/FLUX.1-Fill-dev
