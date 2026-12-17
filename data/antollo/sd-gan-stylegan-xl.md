# Antollo/sd-gan-stylegan-xl

## Resumen

SD-GAN StyleGAN-XL es un conjunto de checkpoints preentrenados de StyleGAN-XL, una arquitectura GAN de generacion de imagenes incondicional (aunque condicional por clase) desarrollada por Antoni Nowinowski y Krzysztof Krawiec. El repositorio contiene tres variantes entrenadas sobre ImageNet a resolucion 64x64: una baseline de StyleGAN-XL y dos variantes con Self-Distilled GAN (SD y SD-ramp), una tecnica propuesta en el paper "Self-Distilling Generative Adversarial Networks" (arXiv:2605.08577).

El modelo resuelve el problema de la generacion de imagenes sinteticas de alta fidelidad a partir de ruido, condicionada por clase, sin necesidad de un prompt de texto. Su relevancia radica en que las variantes SD logran mejorar el FID respecto a la baseline (2.02 frente a 2.24) mediante auto-destilacion, un mecanismo que regulariza el discriminador durante el entrenamiento. El repositorio ocupa 5.1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleGAN-XL (GAN, configuracion `stylegan3-t`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | `.pkl` (checkpoints de StyleGAN-XL) |

## Arquitectura y entrenamiento

StyleGAN-XL es una GAN basada en el generador StyleGAN3 con configuracion `stylegan3-t`, disenada para generacion condicional por clase a resolucion 64x64. Todos los checkpoints se inicializaron desde el stem oficial de ImageNet 32x32 y se entrenaron a 64x64 durante 10.000 kimgs con `batch=256`, `cond=True` y `cls_weight=8`.

Las variantes SD incorporan Self-Distillation con `alpha=100.0`; la variante `sd-ramp` retrasa y aumenta progresivamente `alpha` a medida que se desvanece el desenfoque del discriminador. La evaluacion se realizo con el generador EMA sobre 50.000 muestras, promediando rFID sobre 5 ejecuciones. El dataset de entrenamiento es ILSVRC/imagenet-1k.

## Capacidades

- Generacion de imagenes sinteticas incondicionales a 64x64 píxeles, condicionada por clase de ImageNet.
- Generacion de muestras diversas mediante el mapeo de ruido latente a imagenes.
- Evaluacion cuantitativa mediante FID, rFID, Precision y Recall.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision por prompt ni audio.

## Casos de uso

- Aumento de datos para clasificacion en ImageNet: generar muestras sinteticas etiquetadas por clase a 64x64 para equilibrar clases minoritarias o ampliar el conjunto de entrenamiento de clasificadores.
- Investigacion en GANs: servir como baseline reproducible de StyleGAN-XL a 64x64 para comparar tecnicas de regularizacion como la auto-destilacion.
- Estudio de metricas generativas: evaluar FID, rFID, Precision y Recall sobre un modelo con resultados publicados y comparables.
- Prototipado de pipelines de generacion de imagenes: integrar el checkpoint en scripts de evaluacion del repositorio `sd-gan` para validar entornos y dependencias.
- Experimentos de destilacion: utilizar la variante `sd-ramp` como referencia para estudiar el efecto del ramp-up de `alpha` en el discriminador.
- Docencia y formacion: ilustrar el funcionamiento de StyleGAN-XL y de la auto-destilacion en GANs con un caso practico de 64x64 y licencia MIT.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper (generador EMA, 50k muestras; rFID promediado sobre 5 ejecuciones):

| Checkpoint | Dataset | Variante | FID ↓ | rFID ↓ | Precision ↑ | Recall ↑ |
|---|---|---|---|---|---|---|
| `imagenet64-baseline.pkl` | ImageNet 64² | StyleGAN-XL | 2.24 | 1.114 ± 0.284 | 0.690 | 0.507 |
| `imagenet64-sd.pkl` | ImageNet 64² | StyleGAN-XL + SD (LPIPS) | 2.02 | 1.782 ± 0.945 | 0.689 | 0.510 |
| `imagenet64-sd-ramp.pkl` | ImageNet 64² | StyleGAN-XL + SD_ramp | 2.02 | 1.543 ± 0.620 | 0.697 | 0.508 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 5.1 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos.
- GPU recomendadas: no disponible; StyleGAN-XL a 64x64 suele ejecutarse en GPU con al menos 8-12 GB de VRAM, aunque no se especifica en la ficha.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: scripts de evaluacion del repositorio GitHub `Antollo/sd-gan` (carpeta `scripts/eval`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a GANs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Las unicas referencias internas son las tres variantes del propio repositorio (baseline, SD y SD-ramp), cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Resolucion limitada a 64x64; no se proporcionan checkpoints de mayor resolucion en este repositorio.
- Generacion condicional por clase de ImageNet, no por prompt de texto.
- El FID mejora en las variantes SD, pero el rFID empeora (1.114 en baseline frente a 1.543 y 1.782 en las variantes SD), con mayor varianza.
- Riesgo de artefactos y sesgos heredados del dataset ImageNet-1k.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantias sobre el contenido generado.
- No se especifican requisitos de hardware ni scripts de inferencia fuera del repositorio GitHub.
- El modelo no es adecuado para tareas de texto, codigo, razonamiento ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Antollo/sd-gan-stylegan-xl
- Paper: https://arxiv.org/abs/2605.08577
- Project page: https://antollo.github.io/sd-gan
- GitHub: https://github.com/Antollo/sd-gan
- Scripts de evaluacion: https://github.com/Antollo/sd-gan/blob/master/scripts/eval/README.md
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
