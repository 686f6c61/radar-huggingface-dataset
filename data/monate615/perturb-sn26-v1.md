# monate615/perturb-sn26-v1

## Resumen

monate615/perturb-sn26-v1 es un clasificador de imagenes basado en EfficientNetV2-L (`efficientnet_v2_l` de torchvision) con 1000 clases de ImageNet, publicado como contribucion al track de modelos de la subred Perturb (netuid 26) de Bittensor. No es un modelo de lenguaje: es una red convolucional de vision entrenada con tecnicas de entrenamiento adversarial y un esquema de perturbacion espectral identificado en la model card como `binom3@0.4` en modo `spectral`.

El modelo resuelve clasificacion de imagenes a resolucion de entrada de 480x480 pixeles, con el pipeline de preprocesado estandar de torchvision para EfficientNetV2-L (redimensionado bicubico a 480, recorte central a 480 y normalizacion con media y desviacion tipica de 0,5). Su relevancia es acotada: se trata de un checkpoint de minero de una subred descentralizada, con 10 descargas y ningun "like" en el momento de la consulta, orientado a participantes del ecosistema Bittensor mas que a un uso generalista.

La publicacion incluye trazabilidad on-chain: la clave publica del minero y un hash SHA-256 calculado sobre la concatenacion de los pesos (`model.safetensors`) y la hotkey, lo que permite verificar la integridad del artefacto frente a lo registrado en la cadena. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-L (CNN, torchvision `efficientnet_v2_l`) |
| Parametros totales | 119.027.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 480x480) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es EfficientNetV2-L, una red convolucional con bloques MBConv y Fused-MBConv, escalado compuesto y entrenamiento con regularizacion progresiva en su version original. En este checkpoint se mantiene la cabeza de 1000 clases de ImageNet. El preprocesado declarado corresponde a `EfficientNet_V2_L_Weights.IMAGENET1K_V1.transforms()`, es decir, redimensionado bicubico a 480 pixeles, recorte central de 480x480 y normalizacion con media y desviacion tipica de 0,5 en los tres canales.

La model card indica entrenamiento adversarial y un esquema de perturbacion con los parametros `kernel: binom3@0.4`, `mode: spectral`, `passband_error: 0.08653179401180555`, `stopband_gain: 0.6205477971207856` y `weight_delta: 0.29572316277009486`. No se especifican el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino adicionales. Tampoco se documenta el procedimiento exacto de la perturbacion espectral ni su impacto medido en accuracy.

## Capacidades

- Clasificacion de imagenes en 1000 categorias de ImageNet.
- Entrada fija de 480x480 pixeles tras el pipeline de preprocesado indicado.
- Entrenamiento adversarial declarado, orientado a robustez frente a perturbaciones.
- Integracion directa con torchvision: carga mediante `load_file` y `load_state_dict` sobre `efficientnet_v2_l(weights=None)`.
- Verificacion de integridad mediante hash SHA-256 sobre pesos y hotkey.
- No soporta generacion de texto, tool calling, agentes, vision-lenguaje, audio ni capacidades multilingues.

## Casos de uso

- Clasificacion por lotes en pipelines de vision: cargar el checkpoint en PyTorch y procesar imagenes redimensionadas a 480x480 para etiquetar datasets o catalogos con las 1000 clases de ImageNet.
- Evaluacion de robustez adversarial: usar el modelo como sujeto de pruebas con ataques FGSM o PGD para medir la degradacion de accuracy frente al EfficientNetV2-L original de torchvision.
- Participacion en la subred Perturb (netuid 26): el checkpoint sirve como referencia de minero, con hotkey y hash on-chain para auditoria de la contribucion.
- Filtrado previo en pipelines multimodales: emplear las etiquetas ImageNet como senal auxiliar para enrutar imagenes antes de un modelo mayor.
- Deteccion de regresiones en despliegue: comparar predicciones contra el baseline `IMAGENET1K_V1` para validar que el entrenamiento adversarial no degrada clases mayoritarias.
- Prototipado de investigacion en vision: base de 119 millones de parametros para experimentos de fine-tuning sobre subconjuntos de ImageNet con requisitos de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye accuracy top-1 ni top-5, ni metricas de robustez adversarial, ni comparaciones con el baseline de torchvision.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB solo para pesos (119 M de parametros), mas activaciones; un lote pequeno a 480x480 requiere del orden de 2 a 4 GB en total.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia por lotes; A100 o H100 para evaluacion a gran escala o ataques adversariales iterativos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime tras exportacion, Triton Inference Server. No hay pesos GGUF ni soporte declarado para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Notas |
|---|---|---|---|---|---|
| monate615/perturb-sn26-v1 | 119,0 M | 480x480 | 1000 | Apache 2.0 | Entrenamiento adversarial declarado, hash on-chain |
| torchvision efficientnet_v2_l (IMAGENET1K_V1) | 119,0 M | 480x480 | 1000 | BSD-3-Clause | Baseline oficial, accuracy top-1 publicada por torchvision |
| ConvNeXt-L (ImageNet-1K) | 197,8 M | 224x224 | 1000 | CC BY-NC 4.0 en algunos pesos | Alternativa CNN moderna, mayor coste computacional |

La comparacion de rendimiento con el baseline de torchvision no es posible con los datos disponibles, ya que este checkpoint no publica metricas propias.

## Limitaciones y advertencias

- No se publican metricas de accuracy ni de robustez, por lo que no es posible validar que el entrenamiento adversarial mejore al baseline.
- El pipeline de preprocesado es estricto: usar otra resolucion o normalizacion distinta de media y desviacion tipica de 0,5 degradara las predicciones.
- Limitado a las 1000 clases de ImageNet; no cubre categorias fuera de ese vocabulario.
- Sin capacidades de texto, dialogo, tool calling ni agentes.
- Riesgo de sesgos heredados del dataset ImageNet en la representacion de personas, culturas y objetos.
- El hash on-chain solo garantiza integridad del artefacto, no calidad del modelo.
- Uso comercial permitido por Apache 2.0, pero conviene revisar las condiciones del ecosistema Bittensor y de la subred Perturb antes de desplegarlo en produccion.
- Repositorio con 10 descargas y sin validacion externa: tratar como checkpoint de investigacion, no como modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/monate615/perturb-sn26-v1
- Perturb (subred): https://perturbai.io
- torchvision EfficientNetV2: https://pytorch.org/vision/stable/models/efficientnetv2.html
- Paper EfficientNetV2: https://arxiv.org/abs/2104.00298
