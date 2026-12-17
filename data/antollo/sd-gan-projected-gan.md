# Antollo/sd-gan-projected-gan

## Resumen

SD-GAN (Projected GAN) es un conjunto de checkpoints preentrenados de GANs del tipo Projected GAN con generador FastGAN, publicados por Antollo (Antoni Nowinowski y Krzysztof Krawiec) como material complementario del articulo "Self-Distilling Generative Adversarial Networks" (arXiv:2605.08577). El modelo resuelve el problema de la generacion de imagenes incondicional a resolucion 256x256, ofreciendo variantes baseline y variantes con Self-Distillation (SD) que mejoran la fidelidad y la cobertura de la distribucion generada.

La relevancia actual del modelo radica en que demuestra que la auto-destilacion aplicada a GANs Projected reduce de forma sustancial la metrica rFID (de 79.344 a 14.103 en FFHQ) manteniendo o mejorando FID, precision y recall. El repositorio ocupa 10.7 GB e incluye seis checkpoints entrenados sobre FFHQ y LSUN Church a 256x256 durante 10.000 kimgs con configuracion FastGAN, batch 64 y Ghost Batch Normalization.

No es un modelo de lenguaje ni un modelo multimodal: es un generador de imagenes incondicional, por lo que las secciones de esta ficha se adaptan a esa naturaleza (no hay parametros en el sentido de un LLM, ni contexto, ni soporte de tool calling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Projected GAN con generador FastGAN (red generativa convolucional, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en formato pickle, sin cuantizacion publicada) |
| Idiomas soportados | no aplica (generacion de imagenes incondicional) |
| Licencia | MIT |
| Formato de pesos | archivos `.pkl` (pickle), seis checkpoints en el repositorio |
| Resolucion de entrenamiento | 256x256 |
| Datasets de entrenamiento | FFHQ (256²) y LSUN Church (256²) |
| Duracion de entrenamiento | 10.000 kimgs, `cfg=fastgan`, `batch=64`, `mirror=1`, Ghost Batch Normalization (8 GPU) |
| Variantes | baseline, SD (LPIPS) y SD (L1); `alpha = 1.0` en variantes SD |
| Tamano del repositorio | 10.7 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia Projected GAN, en la que el discriminador proyecta caracteristicas extraidas de redes preentrenadas (en lugar de operar solo sobre pixeles), lo que estabiliza y acelera el entrenamiento adversarial. El generador es de tipo FastGAN, una arquitectura convolucional ligera disenada para entrenamiento rapido con pocos recursos. Los checkpoints se entrenaron a 256x256 durante 10.000 kimgs con configuracion `cfg=fastgan`, batch de 64, aumento por espejo (`mirror=1`) y Ghost Batch Normalization que emula estadisticas de batch de 8 GPUs.

La innovacion principal es la Self-Distillation (SD): el propio modelo se usa como profesor para una version estudiante, con una perdida de destilacion basada en LPIPS o en L1 (variantes `-sd` y `-sd-l1`), y un coeficiente `alpha = 1.0`. Segun la Tabla 1 del articulo, esto reduce drasticamente la metrica rFID (que mide la cobertura de la distribucion real) sin degradar FID ni precision/recall. No se especifica en la informacion disponible el numero total de parametros del generador ni del discriminador, ni la composicion exacta del dataset mas alla de los nombres FFHQ y LSUN Church.

## Capacidades

- Generacion de imagenes incondicional a 256x256 pixeles (rostros humanos con FFHQ; iglesias con LSUN Church).
- Seis checkpoints diferenciados por dataset (FFHQ, LSUN Church) y variante (baseline, SD con LPIPS, SD con L1).
- Mejora de cobertura de la distribucion generada gracias a Self-Distillation (rFID mucho menor en variantes SD).
- No soporta generacion condicionada por texto, imagen o etiqueta (pipeline `unconditional-image-generation`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo "thinking", vision de entrada ni audio.

## Casos de uso

- Generacion de caras sinteticas para aumento de datos: usando `ffhq256-sd.pkl` se pueden muestrear rostros 256x256 realistas para entrenar o aumentar datasets de reconocimiento facial, con mejor cobertura (rFID 14.103) que el baseline.
- Investigacion en GANs y destilacion: los seis checkpoints permiten reproducir la Tabla 1 del articulo y comparar baseline frente a SD (LPIPS y L1) en FFHQ y LSUN Church.
- Generacion de imagenes de arquitectura religiosa para prototipado: `church256-sd.pkl` (FID 1.91, rFID 1.917) sirve para generar variaciones de iglesias en pipelines de diseno conceptual o sintesis de datos.
- Benchmarking de metricas generativas: el repositorio incluye scripts de evaluacion (`scripts/eval/README.md`) para calcular FID, rFID, precision y recall con 50k muestras y EMA del generador, util como referencia reproducible.
- Estudio de tecnicas de auto-destilacion adversarial: las variantes SD con LPIPS y L1 permiten analizar el compromiso entre fidelidad (FID) y cobertura (rFID) en un mismo marco experimental.
- Base para fine-tuning o extension a otras resoluciones: al ser checkpoints FastGAN con licencia MIT, se pueden reutilizar como inicializacion para nuevos datasets o resoluciones en proyectos de investigacion.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del articulo (generador EMA, 50k muestras, rFID promediado sobre 5 ejecuciones):

| Checkpoint | Dataset | Variante | FID ↓ | rFID ↓ | Precision ↑ | Recall ↑ |
|---|---|---|---|---|---|---|
| `ffhq256-baseline.pkl` | FFHQ (256²) | ProjectedGAN | 3.90 | 79.344 ± 7.644 | 0.662 | 0.439 |
| `ffhq256-sd.pkl` | FFHQ (256²) | ProjectedGAN + SD (LPIPS) | 3.15 | 14.103 ± 2.091 | 0.666 | 0.452 |
| `ffhq256-sd-l1.pkl` | FFHQ (256²) | ProjectedGAN + SD (L1) | 3.35 | 34.394 ± 3.555 | 0.669 | 0.446 |
| `church256-baseline.pkl` | LSUN Church (256²) | ProjectedGAN | 2.11 | 5.725 ± 1.256 | 0.561 | 0.474 |
| `church256-sd.pkl` | LSUN Church (256²) | ProjectedGAN + SD (LPIPS) | 1.91 | 1.917 ± 0.279 | 0.605 | 0.446 |
| `church256-sd-l1.pkl` | LSUN Church (256²) | ProjectedGAN + SD (L1) | 2.18 | 2.950 ± 0.462 | 0.607 | 0.429 |

No se han publicado en la informacion disponible resultados frente a otros modelos externos (StyleGAN2, etc.); la comparacion interna es baseline frente a variantes SD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 10.7 GB y contiene seis checkpoints, por lo que cada checkpoint individual ocupa del orden de 1-2 GB. Un generador FastGAN a 256x256 es ligero y cabe con holgura en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia a 256x256 (RTX 3060, RTX 4090, A100, H100). El entrenamiento original uso 8 GPUs con Ghost Batch Normalization.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de gama media (RTX 3060 o superior), aunque no se publican requisitos minimos exactos.
- Opciones de despliegue: no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no es un LLM). El uso previsto es mediante el repositorio GitHub `Antollo/sd-gan` y sus scripts de evaluacion, cargando los `.pkl` en `checkpoints/projected-gan`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con modelos externos. Como referencia interna, dentro del propio repositorio se comparan las tres variantes por dataset:

| Modelo | Dataset | FID ↓ | rFID ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProjectedGAN baseline | FFHQ 256² | 3.90 | 79.344 | MIT | Hugging Face (`Antollo/sd-gan-projected-gan`) |
| ProjectedGAN + SD (LPIPS) | FFHQ 256² | 3.15 | 14.103 | MIT | Hugging Face |
| ProjectedGAN + SD (L1) | FFHQ 256² | 3.35 | 34.394 | MIT | Hugging Face |
| ProjectedGAN baseline | LSUN Church 256² | 2.11 | 5.725 | MIT | Hugging Face |
| ProjectedGAN + SD (LPIPS) | LSUN Church 256² | 1.91 | 1.917 | MIT | Hugging Face |
| ProjectedGAN + SD (L1) | LSUN Church 256² | 2.18 | 2.950 | MIT | Hugging Face |

Comparativa con alternativas externas (StyleGAN2, FastGAN original, etc.): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de generacion incondicional: no acepta prompts de texto ni imagenes de entrada; solo produce muestras aleatorias del dataset de entrenamiento.
- Dominio muy acotado: los checkpoints solo generan rostros (FFHQ) o iglesias (LSUN Church) a 256x256; no generalizan a otras categorias.
- Sesgos conocidos: los sesgos de FFHQ y LSUN Church (demografia, estilo fotografico, iluminacion) se heredan en las muestras generadas; no se documenta un analisis de sesgos en la informacion disponible.
- Riesgo de artefactos: como todo GAN, puede producir artefactos locales y mode collapse parcial, aunque las variantes SD mejoran la cobertura (rFID menor).
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el usuario debe verificar las condiciones de los datasets originales (FFHQ y LSUN) si reutiliza las muestras generadas.
- Formato de pesos en pickle (`.pkl`): requiere cargar con el codigo del repositorio; no hay versiones safetensors ni GGUF, lo que limita la integracion con herramientas estandar de inferencia.
- Sin soporte de cuantizacion ni de despliegue en servidores de inferencia habituales (vLLM, TGI, Ollama).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- El articulo asociado (arXiv:2605.08577) y el repositorio GitHub son la unica documentacion; no hay model card ampliada ni guia de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Antollo/sd-gan-projected-gan
- Articulo (arXiv): https://arxiv.org/abs/2605.08577
- Project page: https://antollo.github.io/sd-gan
- GitHub: https://github.com/Antollo/sd-gan
- Scripts de evaluacion: https://github.com/Antollo/sd-gan/blob/master/scripts/eval/README.md
