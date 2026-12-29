# heyanzhuo/kandinsky-sr-025b-k20-100k

## Resumen

kandinsky-sr-025b-k20-100k es un modelo de super-resolucion de imagenes destilado a partir de Kandinsky-ImageSR-2.0 (4B), publicado por el usuario heyanzhuo en Hugging Face. Se trata de un estudiante de 255,3 millones de parametros y 18 bloques con atencion Global-SDPA, disenado para una inferencia de un solo paso (1-step) sobre latentes FLUX de 16 canales.

El modelo resuelve el problema del coste computacional de la super-resolucion de alta calidad: reduce un modelo profesor de 4B a 0,25B manteniendo un Huber val_k20 de 0,030428 frente al profesor. Genera imagenes de 1024x1024 a partir de latentes de ese tamano y se exporta en formato ONNX con soporte para QNN (Qualcomm Neural Network), lo que lo orienta a despliegue en dispositivos con aceleracion de IA.

Es relevante porque combina distilacion, poda del espacio de atencion a patillaje global-SDPA y replay anti-olvido (29.998 pares de replay del Flash-2B), lo que permite ejecutar super-resolucion en hardware modesto sin sacrificar fidelidad perceptual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado (student), 18 bloques, dim=1536, atencion Global-SDPA 88x72, latentes FLUX 16ch |
| Parametros totales | 255,3M (0,25B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto textual) |
| Tipos de cuantizacion | no disponible (formato ONNX; soporte QNN) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | ONNX (tamano del repo 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un estudiante de 18 bloques con dimension 1536 y un mecanismo de atencion Global-SDPA de 88x72, destilado en un unico paso a partir de Kandinsky-ImageSR-2.0 (4B). El punto de partida es un fine-tuning previo (`heyanzhuo/kandinsky-sr-034b-vtcm-finishing`). Se ha entrenado con DDP sobre 2x A100 80GB durante 269,9 minutos, con 10 epocas y 20.310 pasos de optimizacion (effective batch size 64, lr 0,0001).

El dataset de entrenamiento combina 100.000 pares nativos de 1024x1024 (128x128) del profesor de 4B —40% LSDIR DSLR, 25% FFHQ-1024, 15% t2i-1024 y 20% SDXL mas pares nativos Qwen-Image 544x960 (0,5MP)— con 29.998 pares de replay del Flash-2B a 88x72 (23,1% de repeticion anti-olvido, con peso de perdida 0,9). Las metricas de validacion son Huber val_k20 de 0,030428 (L1 0,063417, Grad 0,167361) sobre 32 tiles del 4B y Huber val_old de 0,017260 (L1 0,045239, Grad 0,113782) sobre 48 tiles del Flash 2B.

## Capacidades

- Super-resolucion de imagenes a partir de latentes de 16 canales (formato FLUX).
- Inferencia de un solo paso (1-step), sin proceso iterativo de difusion.
- Generacion de imagenes de 1024x1024 (latentes 128x128) y trabajo en tiles.
- Exportacion a ONNX y soporte para QNN de Qualcomm.
- Entrenamiento con destilacion desde profesor 4B y replay del Flash 2B para retencion de capacidades.
- No se documenta soporte de texto, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Restauracion de fotografia domestica: el modelo permite reescalar imagenes 1024x1024 a partir de latentes comprimidos en un solo paso, adecuado para lotes grandes sin GPUs de datacenter.
- Despliegue en dispositivos moviles y edge: la exportacion ONNX + QNN y los 255M de parametros facilitan la ejecucion en SoCs con NPU de Qualcomm.
- Pipelines de upscaling en servidores modestos: el peso del repo (3,1 GB) y la inferencia 1-step reducen coste frente a modelos de difusion multi-paso.
- Generacion de tiles de alta resolucion: el algoritmo trabaja en tiles de 88x72 y 128x128, util para mosaicos de escenas grandes.
- Preservacion de calidad perceptual en restauracion facial: el entrenamiento incluye un 25% de FFHQ-1024, lo que apoya la reconstruccion de rostros.
- Integracion en flujos de t2i y SDXL: el modelo acepta latentes FLUX de 16 canales procedentes de SDXL y Qwen-Image (0,5MP), util como etapa de refinado final.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Huber val_k20 (Full 4B, 32 tiles) | 0,030428 |
| L1 val_k20 | 0,063417 |
| Grad val_k20 | 0,167361 |
| Huber val_old (Flash 2B, 48 tiles) | 0,017260 |
| L1 val_old | 0,045239 |
| Grad val_old | 0,113782 |
| Tiempo de entrenamiento | 269,9 min (2x A100 80GB DDP) |
| Pasos de optimizacion | 20.310 (10 epocas, eff_bs=64, lr=0,0001) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni metricas perceptuales como LPIPS/PSNR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano (255,3M de parametros y repo de 3,1 GB), el modelo se puede ejecutar en GPUs consumer y en NPU QNN.
- GPU recomendadas: no existe recomendacion explicita; el entrenamiento se hizo en 2x A100 80GB, pero la inferencia 1-step es mucho mas ligera.
- Cabe en consumer GPU: si, por tamano de parametros (no hay medicion oficial).
- Opciones de despliegue: ONNX Runtime y QNN (por los tags y formato); el soporte via vLLM, llama.cpp, Ollama o TGI no esta documentado y no aplica a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kandinsky-sr-025b-k20-100k | 255,3M | no aplica | other | ONNX (HF) | Student destilado 1-step |
| Kandinsky-ImageSR-2.0 (profesor) | 4B | no aplica | no disponible | no disponible | Profesor usado para destilacion |
| Flash-2B | ~2B | no aplica | no disponible | no disponible | Usado como replay anti-olvido |

Para otros modelos de super-resolucion de la misma categoria no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan las condiciones de uso comercial; hay que consultar el documento de licencia del espacio de Hugging Face antes de uso en produccion.
- Modelo especifico de super-resolucion sobre latentes FLUX 16ch: no acepta texto ni imagenes directamente, solo latentes.
- Entrenado con un 25% de FFHQ y un 20% de SDXL/Qwen-Image: puede presentar sesgos en datos faciales y de generacion t2i.
- Riesgo de alucinacion visual (artefactos en texturas, texto pequeno y patrones finos), habitual en modelos destilados 1-step.
- El modelo es un student de 18 bloques: no se han publicado evaluaciones de fidelidad perceptual estandar (LPIPS, PSNR, SSIM).
- Uso de tiles (88x72, 128x128) con alineacion par: es necesario respetar el preprocesado exacto.
- El autor no documenta limitaciones de idioma ni de contexto; no aplica en super-resolucion.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-025b-k20-100k
- Modelo base (referenciado): heyanzhuo/kandinsky-sr-034b-vtcm-finishing (URL no disponible)
- Profesor referenciado: Kandinsky-ImageSR-2.0 (URL no disponible)
- Dataset de replay: Flash-2B (URL no disponible)
- Paper, blog o demo: no disponible
