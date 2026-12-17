# amazon/ivus_ddpm_generation

## Resumen

`amazon/ivus_ddpm_generation` es un modelo de difusion incondicional (DDPM) desarrollado por Amazon que genera imagenes sinteticas de ecografia intravascular (IVUS) en modo B, en escala de grises y de 256x256 pixeles. Se entrena desde cero, sin pesos preentrenados, sobre fotogramas in vivo de vasos porcinos capturados con un cateter rotacional de 30 MHz. Su proposito es servir como generador de datos sinteticos para investigacion en analisis de imagenes de ultrasonido, no como herramienta clinica.

La arquitectura es una U-Net en espacio de pixeles (`diffusers.UNet2DModel`) de 113,7 millones de parametros, con 6 niveles de resolucion y atencion propia a 16x16. El objetivo de entrenamiento es prediccion v sobre un calendario de ruido coseno reescalado a SNR terminal cero, y los pesos publicados son la media movil exponencial (decay 0,9999) de los pesos de entrenamiento. El muestreo debe hacerse con DDIM (eta 0), 100 pasos por defecto y timesteps "trailing"; estas condiciones forman parte del modelo y alterarlas produce imagenes incorrectas.

El modelo es relevante porque aborda la escasez de datos etiquetados en imagen medica mediante generacion sintetica reproducible, y lo hace con un bundle MONAI completo que incluye configuracion de inferencia y de entrenamiento. Su alcance es deliberadamente acotado: solo datos porcinos, un unico dispositivo y evaluacion limitada a 16 fotogramas generados sin FID ni KID calculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net en espacio de pixeles (`diffusers.UNet2DModel`), 6 niveles de resolucion, canales 128-128-256-256-512-512, self-attention a 16x16 |
| Parametros totales | 113,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Apache 2.0 (con restriccion de uso research-only en la model card) |
| Formato de pesos | Pesos MONAI bundle (repo de 0,5 GB); salida en PNG de 8 bits en escala de grises |
| Objetivo de difusion | v-prediction, calendario coseno reescalado a SNR terminal cero |
| Muestreo | DDIM (eta 0), 100 pasos por defecto, timesteps trailing, sin clipping |
| Resolucion de salida | 256x256, un canal, rango del modelo [-1, 1] |
| Libreria | MONAI (`monai`, `torch`, `diffusers`, `pillow`, `pyyaml`, `fire`) |
| Dataset de entrenamiento | `nvidia/Open-H-RF`, subconjunto `mosaic-nuevosono` (CC BY 4.0) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La red es una U-Net en espacio de pixeles con 6 niveles de resolucion y anchos de canal 128, 128, 256, 256, 512 y 512, con atencion propia en la resolucion 16x16. El objetivo de difusion es prediccion v sobre un calendario de ruido coseno reescalado a SNR terminal cero. Los pesos liberados corresponden a la media movil exponencial con decay 0,9999. El muestreo esta fijado a DDIM con eta 0, 100 pasos y timesteps trailing; el script `scripts/generate.py` aplica el reescalado de SNR terminal cero al scheduler DDIM de MONAI. Cambiar `prediction_type`, `zero_terminal_snr` o `timestep_spacing` produce imagenes erroneas.

El entrenamiento se realizo desde cero durante 40.000 pasos con tamano de lote 8 (aproximadamente 420 epocas), optimizador AdamW, tasa de aprendizaje 1e-4 con 500 pasos de calentamiento y decaimiento coseno posterior, recorte de gradiente 1,0, dropout 0,1 y autocast bf16, en una unica GPU NVIDIA A10G de 24 GB durante unas 7,3 horas. Los datos provienen del subconjunto `mosaic-nuevosono` de `nvidia/Open-H-RF`: 9 adquisiciones IVUS in vivo porcinas con 1.010 fotogramas en modo B, divididos por adquisicion (7 de entrenamiento, 1 de validacion, 1 de prueba; 760/100/150 fotogramas) para evitar la casi duplicidad entre fotogramas vecinos de un mismo pullback. Como aumento de datos se usaron las 8 transformaciones D4 sin perdida (rotaciones y espejo). No se emplearon datos humanos ni de otras fuentes.

Una innovacion tecnica destacable es el uso de prediccion v con SNR terminal cero para corregir el problema de brillo excesivo: un modelo anterior con prediccion epsilon y la misma arquitectura y datos producia imagenes aproximadamente 5 veces demasiado brillantes. El bundle incluye tambien `configs/train.yaml` para reentrenar desde cero con `SupervisedTrainer` de MONAI, aunque la model card advierte que los pesos liberados se entrenaron con un script equivalente de diffusers y que la configuracion solo se ha ejecutado de extremo a extremo con una red pequena.

## Capacidades

- Generacion incondicional de imagenes IVUS en modo B, 256x256, un canal, escala de grises.
- Generacion de datos sinteticos para investigacion en analisis de imagenes de ultrasonido.
- Salida en PNG de 8 bits; el espacio del modelo es [-1, 1].
- Control de muestreo mediante `num_samples`, `num_inference_steps` (debe dividir 1.000) y `seed`.
- Bundle MONAI con configuraciones de inferencia (`configs/inference.yaml`) y de entrenamiento (`configs/train.yaml`).
- Sin soporte de tool calling, function calling, agentes, razonamiento multietapa ni capacidades multilingues (no es un modelo de lenguaje).
- Sin modo de pensamiento, vision, audio ni condicionamiento por anatomia, patologia o segmentacion.

## Casos de uso

- Aumento de datos para segmentacion de lumen y pared vascular: el modelo genera fotogramas IVUS sinteticos que pueden anadirse al conjunto de entrenamiento de redes de segmentacion para mitigar la escasez de anotaciones, siempre que se documente su origen sintetico.
- Estudio de tecnicas de aumento basadas en difusion: investigadores que comparan generacion sintetica frente a aumentos clasicos (rotaciones D4, ruido, elasticos) pueden usar este modelo como referencia reproducible con pesos publicos.
- Validacion de pipelines de control de calidad de imagen: los fotogramas generados permiten probar detectores de artefactos, comprobaciones de rango dinamico o filtros de ruido sin exponer datos de pacientes.
- Desarrollo de metodos de deteccion de datos sinteticos: el modelo sirve como generador conocido para entrenar y evaluar clasificadores que distingan imagenes reales de sinteticas en entornos de investigacion.
- Pruebas de infraestructura de inferencia MONAI: el bundle permite validar despliegues de MONAI bundle, schedulers DDIM y reescalado de SNR terminal cero en entornos de desarrollo.
- Experimentos de destilacion o aceleracion de muestreo: con 100 pasos DDIM como linea base, se pueden evaluar tecnicas de muestreo rapido manteniendo fijas las condiciones del modelo.
- Docencia y formacion en modelos de difusion aplicados a imagen medica: el caso es acotado, con datos y receta de entrenamiento documentados, lo que facilita reproducir el flujo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, KID) para este checkpoint; la model card indica explicitamente que FID y KID frente a fotogramas reales no se han calculado. La unica evaluacion disponible es la media de valor de pixel (0-255) de 16 fotogramas generados con DDIM a 100 pasos y semilla 0:

| Medicion | Imagen completa | Dentro del campo de vision | Fuera del campo de vision |
|---|---|---|---|
| Generado (16 fotogramas) | 18,9 | 28,1 | 0,9 |
| Entrenamiento real | 17,6 | No disponible | No disponible |
| Prueba real | 25,8 | No disponible | No disponible |
| Prueba real (primeros 16) | No disponible | 37,6 | 0,8 |

El fondo generado es negro, como en los fotogramas reales, y el brillo global coincide con el de entrenamiento; dentro del campo de vision las muestras son algo mas oscuras que los fotogramas reales de prueba. Una comprobacion de memorizacion por vecino mas cercano sobre las 16 muestras de previsualizacion del entrenamiento dio una ratio de 0,90 (1,0 significa que las muestras estan tan lejos de los fotogramas de entrenamiento como lo estan los fotogramas reales no vistos), sin indicios de copia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 113,7 M de parametros en bf16 el peso del modelo ocupa del orden de 0,23 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento de referencia uso una NVIDIA A10G de 24 GB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores; no se han publicado mediciones especificas.
- Entrenamiento: la configuracion por defecto requiere aproximadamente 24 GB de VRAM.
- Opciones de despliegue: MONAI bundle (`python -m monai.bundle run --config_file configs/inference.yaml`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles; el muestreo por defecto es de 100 pasos DDIM, y el numero de pasos debe dividir 1.000.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (FID, KID) de este checkpoint ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Resolucion | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amazon/ivus_ddpm_generation` | 113,7 M | 256x256, 1 canal | Incondicional | Apache 2.0 (research-only en la model card) | Hugging Face, bundle MONAI |
| Modelo epsilon-prediction anterior (mismo autor, no liberado) | 113,7 M | 256x256, 1 canal | Incondicional | No disponible | No disponible |
| Otros generadores IVUS sinteticos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo 7 adquisiciones de entrenamiento de vasos porcinos y un unico dispositivo (cateter rotacional de 30 MHz); no se ha evaluado en IVUS humano, otros catetores ni otras frecuencias.
- Evaluacion limitada a 16 fotogramas generados y una unica adquisicion de prueba de 150 fotogramas; no se ha realizado estudio con lectores.
- Generacion exclusivamente incondicional: no se puede controlar por anatomia, patologia ni segmentacion.
- Solo se ha verificado el muestreo DDIM con los ajustes documentados; usar timesteps leading o no aplicar el reescalado de SNR terminal cero produce imagenes incorrectas.
- FID y KID no calculados para este checkpoint.
- Riesgo de memorizacion: la comprobacion por vecino mas cercano dio ratio 0,90, sin indicios de copia, pero la verificacion se hizo sobre 16 muestras.
- Uso exclusivamente de investigacion: las imagenes generadas son sinteticas, no son datos clinicos y no deben usarse para diagnostico ni decision clinica; el modelo no tiene validacion clinica ni aprobacion regulatoria.
- No debe presentarse ninguna imagen sintetica como dato de paciente real.
- La licencia del repositorio es Apache 2.0, pero la model card etiqueta el modelo como research-only; conviene revisar la compatibilidad antes de cualquier uso comercial.
- El dataset de entrenamiento (`nvidia/Open-H-RF`, CC BY 4.0) no se redistribuye en el repositorio; se requiere atribucion a Mosaic Intelligence Labs, NuevoSono y NVIDIA.
- La configuracion de entrenamiento incluida solo se ha ejecutado de extremo a extremo con una red pequena; reentrenar con ella produce un modelo del mismo tipo, no estos pesos exactos.
- En Python 3.11 o superior se recomienda Pillow 13.0.0 o posterior por vulnerabilidades conocidas en versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/ivus_ddpm_generation
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Open-H-RF
- Especificacion de MONAI bundle: https://docs.monai.io/en/stable/mb_specification.html
- Articulo DDPM (Ho et al., 2020): https://arxiv.org/abs/2006.11239
- Articulo sobre calendarios de ruido mejorados (Nichol y Dhariwal, 2021): https://arxiv.org/abs/2102.09672
- Articulo DDIM (Song et al., 2020): https://arxiv.org/abs/2010.02502
- Articulo sobre prediccion v (Salimans y Ho, 2022): https://arxiv.org/abs/2202.00512
- Articulo sobre SNR terminal cero (Lin et al., 2023): https://arxiv.org/abs/2305.08891
