# Antollo/sd-gan-stylegan-xl

## Resumen

SD-GAN StyleGAN-XL es una coleccion de checkpoints preentrenados de StyleGAN-XL condicionados por clase sobre ImageNet a 64x64 pixeles, publicada por Antollo (Antoni Nowinowski y Krzysztof Krawiec) junto al paper "Self-Distilling Generative Adversarial Networks". El repositorio incluye tres variantes: una linea base de StyleGAN-XL y dos variantes con auto-destilacion (SD y SD-ramp) que aplican una perdida de destilacion basada en LPIPS durante el entrenamiento del discriminador.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una GAN convolucional de sintesis de imagenes. Su relevancia radica en que demuestra que la auto-destilacion en GANs reduce la FID frente a la linea base (de 2,24 a 2,02) manteniendo precision y recall practicamente identicos, lo que sugiere una mejora en la fidelidad de la distribucion generada sin sacrificar diversidad.

Los checkpoints estan pensados para investigacion en generacion de imagenes condicionada por clase y para reproducir los resultados del paper. El entrenamiento parte del stem oficial de ImageNet a 32x32 y se entrena a 64x64 durante 10.000 kimgs con configuracion stylegan3-t, batch de 256 y peso de condicionamiento de clase de 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleGAN-XL (GAN convolucional, configuracion stylegan3-t) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion de imagenes, sin texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints .pkl (pickle de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es StyleGAN-XL en su variante stylegan3-t, una GAN condicionada por clase con generador y discriminador convolucionales. El generador parte del stem oficial de ImageNet a 32x32 y se entrena a 64x64 durante 10.000 kimgs con batch de 256, condicionamiento de clase activado y peso de condicionamiento cls_weight=8. Las variantes SD incorporan una perdida de auto-destilacion con alpha=100,0; la variante SD-ramp retrasa y aumenta progresivamente alpha a medida que se desvanece el blur del discriminador.

Los datos de entrenamiento son ImageNet a 64x64. No se especifica en la informacion disponible el numero exacto de imagenes usado ni si hubo etapas de RLHF o ajuste fino adicional. La innovacion tecnica destacable es la auto-destilacion (self-distillation) aplicada al entrenamiento GAN, que en los resultados del paper reduce la FID de 2,24 a 2,02 sin degradar precision ni recall.

## Capacidades

- Generacion de imagenes condicionada por clase sobre las 1.000 clases de ImageNet a resolucion 64x64.
- Tres variantes de checkpoint: linea base StyleGAN-XL, SD con destilacion LPIPS y SD-ramp con programacion de alpha.
- Generacion de muestras diversas (recall ~0,51) con alta precision (~0,69).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto: es exclusivamente un modelo de imagen.
- No dispone de modo thinking, vision por comprension ni audio.

## Casos de uso

- Investigacion en GANs: reproducir los resultados del paper y comparar la linea base con las variantes SD y SD-ramp usando los scripts de evaluacion del repositorio.
- Generacion de datasets sinteticos a 64x64: producir imagenes etiquetadas por clase de ImageNet para aumento de datos o preentrenamiento de clasificadores pequenos.
- Estudio de auto-destilacion: analizar el efecto de la perdida LPIPS y de la programacion sd-ramp sobre la FID y el recall en un entorno controlado.
- Benchmarking de metricas generativas: usar los checkpoints como referencia para calcular FID, rFID, precision y recall con 50k muestras y generador EMA.
- Prototipado de pipelines de sintesis condicionada: integrar el generador en flujos de aumento de datos para tareas de vision a baja resolucion.
- Docencia y divulgacion: ilustrar el funcionamiento de StyleGAN-XL y de las tecnicas de destilacion en GANs con pesos preentrenados y reproducibles.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper (generador EMA, 50k muestras; rFID promediado sobre 5 ejecuciones):

| Checkpoint | Dataset | Variante | FID ↓ | rFID ↓ | Precision ↑ | Recall ↑ |
|---|---|---|---|---|---|---|
| imagenet64-baseline.pkl | ImageNet 64² | StyleGAN-XL | 2,24 | 1,114 ± 0,284 | 0,690 | 0,507 |
| imagenet64-sd.pkl | ImageNet 64² | StyleGAN-XL + SD (LPIPS) | 2,02 | 1,782 ± 0,945 | 0,689 | 0,510 |
| imagenet64-sd-ramp.pkl | ImageNet 64² | StyleGAN-XL + SD_ramp | 2,02 | 1,543 ± 0,620 | 0,697 | 0,508 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una GAN a 64x64, la huella es considerablemente menor que la de modelos generativos de alta resolucion, pero no se especifica cifra.
- GPU recomendadas: no disponible; se sugiere una GPU con soporte CUDA para PyTorch, sin modelo concreto indicado.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: scripts de evaluacion del repositorio GitHub (scripts/eval/README.md); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-GAN StyleGAN-XL (este) | no disponible | no aplica | FID 2,02-2,24 en ImageNet 64² | MIT | Hugging Face + GitHub |
| StyleGAN-XL original | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |
| Otras GAN condicionadas a ImageNet 64² | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de generacion de imagenes a 64x64; no procesa texto ni otros idiomas.
- Entrenado solo sobre ImageNet, por lo que hereda los sesgos de clase y de representacion de ese dataset.
- Riesgo de artefactos y de colapso de modo inherente a las GAN, aunque el recall reportado (~0,51) sugiere diversidad limitada.
- La rFID de la variante SD (1,782 ± 0,945) es mas alta y con mayor varianza que la de la linea base (1,114 ± 0,284), lo que indica menor estabilidad en esa metrica pese a la mejora en FID.
- Licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento subyacentes.
- No se documentan requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Antollo/sd-gan-stylegan-xl
- Paper: https://arxiv.org/abs/2605.08577
- Project page: https://antollo.github.io/sd-gan
- GitHub: https://github.com/Antollo/sd-gan
- Scripts de evaluacion: https://github.com/Antollo/sd-gan/blob/master/scripts/eval/README.md
