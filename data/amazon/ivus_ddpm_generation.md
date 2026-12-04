# amazon/ivus_ddpm_generation

## Resumen

`amazon/ivus_ddpm_generation` es un modelo de difusión denoising (DDPM) incondicional desarrollado por Amazon que genera imágenes sintéticas de ecografía intravascular (IVUS) en modo B de 256x256 píxeles y un solo canal. El modelo se entrena desde cero, sin pesos preentrenados, sobre fotogramas in-vivo porcinos capturados con un catéter rotacional de 30 MHz. Su propósito es servir como herramienta de investigación para estudiar la generación de datos sintéticos en el análisis de imágenes de ultrasonido intravascular.

La arquitectura es una U-Net en espacio de píxeles implementada con `diffusers.UNet2DModel`, con 113,7 millones de parámetros, 6 niveles de resolución y atención propia a 16x16. El objetivo de entrenamiento es predicción v sobre un calendario de ruido coseno reescalado a SNR terminal cero, y los pesos publicados corresponden a la media móvil exponencial (decay 0,9999) de los pesos de entrenamiento.

El modelo es relevante en el contexto actual de escasez de datos médicos anotados: demuestra una receta reproducible (v-predicción con SNR terminal cero) para generar imágenes de ultrasonido realistas a partir de un conjunto de datos pequeño (1.010 fotogramas de 9 adquisiciones). No obstante, se distribuye explícitamente para uso de investigación, sin validación clínica ni autorización regulatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net en espacio de píxeles (`diffusers.UNet2DModel`), 6 niveles de resolución, canales 128-128-256-256-512-512, atención propia a 16x16 |
| Parametros totales | 113,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible de forma explícita; repositorio en formato MONAI bundle (0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un DDPM incondicional con una U-Net en espacio de píxeles de 113,7 M de parámetros. La red tiene 6 niveles de resolución con canales 128-128-256-256-512-512 y atención propia a resolución 16x16. La entrada y la salida operan en el rango [-1, 1] y la salida final se convierte en PNG en escala de grises de 8 bits a 256x256.

El entrenamiento utiliza predicción v sobre un calendario de ruido coseno reescalado a SNR terminal cero, con los pesos publicados correspondiendo a la EMA (decay 0,9999) de los pesos de entrenamiento. La receta concreta: 40.000 pasos con batch de 8 (unas 420 épocas), AdamW, tasa de aprendizaje 1e-4 con 500 pasos de calentamiento y decaimiento coseno, recorte de gradiente 1,0, dropout 0,1 y autocast bf16, sobre una NVIDIA A10G de 24 GB durante aproximadamente 7,3 horas. Los datos de entrenamiento son el subconjunto mosaic-nuevosono de NVIDIA Open-H-RF: 9 adquisiciones in-vivo porcinas con 1.010 fotogramas en modo B (CC BY 4.0), divididos por adquisición en 760/100/150 fotogramas (entrenamiento/validación/prueba) y aumentados con las 8 transformaciones D4 sin pérdida (rotaciones y espejado). No se usaron datos humanos ni de otras fuentes.

La innovación técnica destacable es la combinación de predicción v con reescalado a SNR terminal cero: un modelo anterior con la misma arquitectura y datos, basado en predicción épsilon (no publicado), generaba imágenes unas 5 veces demasiado brillantes, problema que esta configuración corrige. El muestreo debe realizarse con DDIM (eta 0), 100 pasos por defecto, pasos de tiempo *trailing* y sin recorte de muestras; usar pasos *leading* o prescindir del reescalado de SNR produce imágenes incorrectas. El número de pasos debe dividir 1.000.

## Capacidades

- Generación incondicional de imágenes IVUS en modo B de 256x256, un solo canal, en escala de grises de 8 bits.
- Generación de datos sintéticos de ultrasonido intravascular para investigación y desarrollo de métodos.
- Muestreo controlado mediante DDIM con número de pasos configurable (siempre divisor de 1.000) y semilla reproducible.
- Entrenamiento reproducible desde cero mediante el bundle MONAI incluido (`configs/train.yaml`), con la receta de v-predicción, calendario de tasa de aprendizaje, recorte de gradiente y EMA en `scripts/training.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente generativo de imágenes, sin entrada de texto ni condicionamiento.
- No admite condicionamiento por anatomía, patología o segmentación (generación incondicional).

## Casos de uso

- Aumento de datos para entrenamiento de segmentadores IVUS: generar fotogramas sintéticos adicionales para equilibrar clases poco representadas (por ejemplo, placas o tipos de tejido infrecuentes) en pipelines de segmentación de imágenes intravasculares, siempre en fase de investigación.
- Validación de robustez de modelos de análisis de ultrasonido: usar las muestras sintéticas como conjunto de estrés para medir cómo se degrada un detector o segmentador ante variaciones morfológicas no presentes en el conjunto real.
- Estudio metodológico de difusión en imagen médica: reproducir la receta v-predicción con SNR terminal cero y comparar con alternativas de predicción épsilon, evaluando el efecto sobre el brillo y la fidelidad de las muestras.
- Desarrollo de técnicas de detección de imágenes sintéticas: emplear las muestras generadas como clase positiva en clasificadores forenses que distingan datos sintéticos de datos reales de IVUS.
- Docencia y divulgación en procesamiento de imagen médica: ilustrar el funcionamiento de un DDPM incondicional con un caso real de ultrasonido intravascular, sin exponer datos de pacientes.
- Pruebas de pipelines de despliegue MONAI: validar flujos de inferencia y empaquetado de bundles MONAI con un modelo pequeño (0,5 GB) antes de escalar a modelos mayores.
- Investigación sobre privacidad y datos sintéticos: analizar si las muestras generadas preservan o no información identificable de las adquisiciones de entrenamiento (el chequeo de memorización por vecino más cercano del autor dio un ratio de 0,90).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, KID, MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que FID y KID frente a fotogramas reales no se han calculado para este checkpoint.

La única evaluación publicada es un análisis de valor de píxel medio (escala 0-255) sobre 16 fotogramas generados con DDIM a 100 pasos y semilla 0, comparado con fotogramas reales:

| Conjunto | Imagen completa | Dentro del campo de visión | Fuera del campo de visión |
|---|---|---|---|
| Generado (16 fotogramas) | 18,9 | 28,1 | 0,9 |
| Fotogramas reales de entrenamiento | 17,6 | no disponible | no disponible |
| Fotogramas reales de prueba | 25,8 | no disponible | no disponible |
| Fotogramas reales de prueba (primeros 16) | no disponible | 37,6 | 0,8 |

El fondo generado es negro, como en los fotogramas reales, y el brillo global se aproxima al de los fotogramas de entrenamiento. Dentro del campo de visión, las muestras son algo más oscuras que los fotogramas reales de prueba. El chequeo de memorización por vecino más cercano sobre las 16 muestras de previsualización dio un ratio de 0,90 (1,0 significa que las muestras están tan lejos de los fotogramas de entrenamiento como lo están los fotogramas reales no vistos), sin indicios de copia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (113,7 M de parámetros) y el muestreo DDIM a 256x256, es previsible que quepa en GPU de consumo con holgura, pero el dato no está publicado.
- VRAM para entrenamiento: aproximadamente 24 GB según los valores por defecto de `configs/train.yaml`.
- GPU recomendadas: el autor entrenó en una NVIDIA A10G de 24 GB; para inferencia se puede usar cualquier GPU con memoria suficiente para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y modelos con 8-12 GB o más, aunque no se especifica el mínimo exacto.
- Opciones de despliegue: MONAI Bundle (`python -m monai.bundle run --config_file configs/inference.yaml`), con dependencias `monai`, `torch`, `diffusers`, `pillow`, `pyyaml` y `fire`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El muestreo por defecto es DDIM con 100 pasos; se puede aumentar a 250 pasos o más (siempre divisor de 1.000) a costa de mayor tiempo de generación.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas de la misma categoría (DDPM incondicional para IVUS) ni ofrece comparaciones con otros modelos de generación de imágenes médicas. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Solo 7 adquisiciones de entrenamiento de vasos porcinos y un único dispositivo; el modelo no se ha evaluado en IVUS humano, otros catéteres ni otras frecuencias.
- Evaluación limitada a 16 fotogramas generados y una única adquisición de prueba de 150 fotogramas; no se ha realizado ningún estudio con lectores clínicos.
- Generación exclusivamente incondicional: no se puede controlar por anatomía, patología ni segmentación.
- Solo se ha verificado el muestreo DDIM con los ajustes indicados (eta 0, pasos *trailing*, reescalado a SNR terminal cero, sin recorte); otras configuraciones producen imágenes incorrectas.
- FID y KID no calculados para este checkpoint; la evaluación cuantitativa disponible es mínima.
- Riesgo de alucinación morfológica: al ser un modelo generativo incondicional, puede producir estructuras vasculares plausibles pero anatómicamente incorrectas; no debe interpretarse ninguna muestra como dato real.
- Uso clínico prohibido: las imágenes son sintéticas, no son datos clínicos y no deben usarse para diagnóstico ni toma de decisiones clínicas. El modelo no tiene validación clínica ni autorización regulatoria.
- Prohibido presentar las imágenes sintéticas como datos reales de pacientes.
- Licencia Apache 2.0 para el modelo, pero los datos de entrenamiento (NVIDIA Open-H-RF, subconjunto mosaic-nuevosono) están bajo CC BY 4.0 y no se redistribuyen en el repositorio; se debe respetar la atribución a Mosaic Intelligence Labs en colaboración con NuevoSono, publicada por NVIDIA.
- Los pesos publicados se entrenaron con un script equivalente de diffusers, no con el `configs/train.yaml` incluido; este último solo se ha ejecutado de extremo a extremo en una red pequeña, por lo que reproducir el entrenamiento con él da un modelo del mismo tipo, no estos pesos exactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/ivus_ddpm_generation
- Dataset de entrenamiento (NVIDIA Open-H-RF): https://huggingface.co/datasets/nvidia/Open-H-RF
- Especificación de MONAI Bundle: https://docs.monai.io/en/stable/mb_specification.html
- Paper DDPM (Ho et al., 2020): https://arxiv.org/abs/2006.11239
- Paper Improved DDPM (Nichol y Dhariwal, 2021): https://arxiv.org/abs/2102.09672
- Paper DDIM (Song et al., 2020): https://arxiv.org/abs/2010.02502
- Paper Progressive Distillation (Salimans y Ho, 2022): https://arxiv.org/abs/2202.00512
- Paper sobre muestreo en difusión (2023): https://arxiv.org/abs/2305.08891
