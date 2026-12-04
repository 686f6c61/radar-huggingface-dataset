# dronefreak/dehazeformer-t-rs-haze

## Resumen

DehazeFormer-T es un modelo de vision transformer disenado especificamente para la eliminacion de niebla (dehazing) en imagenes individuales. Lo desarrolla el equipo de IDKiro y se publico en el paper "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Este repositorio concreto, `dronefreak/dehazeformer-t-rs-haze`, es un espejo no oficial que reproduce los pesos originales sin modificaciones y anade un fichero `model.safetensors`, un `config.json` con procedencia verificable y una evaluacion independiente.

La variante T (tiny) es la mas pequena de la familia DehazeFormer, con tan solo 736.556 parametros (0,69 M). Pese a su reducido tamano, alcanza un PSNR de 39,11 dB y un SSIM de 0,968 en el conjunto de test de RS-Haze, un corpus de imagenes de teledeteccion (Landsat-8) con niebla ligera, moderada y densa. Esto lo hace especialmente atractivo para despliegues en entornos con recursos limitados, como procesamiento a bordo de drones o pipelines de satelite a gran escala.

El modelo es relevante ahora porque demuestra que una arquitectura transformer adaptada al dehazing puede igualar o superar a redes convolucionales mucho mas grandes en dominios especificos (teledeteccion), manteniendo un coste computacional minimo. Su licencia MIT y su naturaleza de pesos abiertos facilitan la integracion en productos comerciales sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer (Swin-style U-shaped Transformer con RescaleNorm, ReLU, convolucion en paralelo y fusion SK) |
| Parametros totales | 736.556 (0,69 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; al ser un modelo tan pequeno, la cuantizacion no es critica) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch original (`dehazeformer-t.pth`) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con forma de U al estilo Swin, adaptado al problema del dehazing. Introduce varias modificaciones respecto al transformer estandar: sustituye LayerNorm por RescaleNorm (RLN), usa ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un mapa por pixel de `K` y `B` y genera la salida como `K * I - B + I`, una forma aprendida del modelo de dispersion atmosferica.

El checkpoint de este repositorio se entreno sobre la particion de entrenamiento de RS-Haze: 51.300 imagenes con niebla procedentes de 5.700 escenas Landsat-8, cubriendo niebla ligera, moderada y densa. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La evaluacion del espejo reproduce exactamente las metricas del paper original, lo que confirma la fidelidad de los pesos.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) en color RGB.
- Restauracion de imagenes de teledeteccion (Landsat-8) con niebla ligera, moderada y densa.
- Procesamiento de imagenes de cualquier resolucion: la red aplica padding interno automaticamente.
- Inferencia en un solo paso (image-to-image), sin necesidad de etapas multiples ni refinamiento posterior.
- Funciona en el rango de valores [-1, 1] y devuelve la imagen restaurada en el mismo rango, facilitando su integracion en pipelines de preprocesamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Preprocesamiento de imagenes satelitales: el modelo puede limpiar imagenes Landsat-8 con niebla antes de pasarlas a algoritmos de segmentacion o deteccion de cambios, mejorando la calidad de los datos de entrada en pipelines de teledeteccion.
- Procesamiento a bordo de drones: con solo 0,69 M de parametros, el modelo cabe en sistemas embebidos y puede ejecutarse en tiempo real para mejorar la visibilidad en transmisiones de video aereo.
- Restauracion de imagenes para analisis agricola: las imagenes de cultivos capturadas con niebla pueden recuperarse antes de aplicar indices de vegetacion (NDVI), reduciendo falsos negativos en la monitorizacion de cosechas.
- Monitorizacion medioambiental: en escenarios de incendios o contaminacion atmosferica, el dehazing previo permite una mejor identificacion de penachos y particulas en imagenes aereas.
- Generacion de datasets sinteticos: el modelo puede usarse para crear pares imagen-con-niebla / imagen-limpia que sirvan para entrenar otros modelos de restauracion o para aumentar datos en dominios con escasez de imagenes claras.
- Integracion en sistemas de vigilancia: camaras de seguridad en exteriores con condiciones de niebla pueden beneficiarse de la restauracion en tiempo real para mejorar la deteccion de objetos y personas.
- Investigacion en vision por computador: como baseline ligero para experimentos de dehazing en dominios especificos (teledeteccion), gracias a su licencia MIT y su facilidad de carga con safetensors.

## Benchmarks y rendimiento

Resultados en el conjunto de test de RS-Haze (2.700 imagenes con niebla de 300 escenas):

| Metrica | Paper (Tabla IV) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 39,11 | 39,11 |
| SSIM | 0,968 | 0,968 |

La evaluacion se realizo con el codigo oficial (`test.py`), inferencia a resolucion completa, PSNR sobre la salida clampada y SSIM con `pytorch-msssim` sobre imagenes promediadas por `round(min(H, W) / 256)`, tal como hacen los autores. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imagenes de hasta 1024x1024 en FP32; el modelo es extremadamente ligero (0,69 M de parametros).
- GPU recomendadas: cualquier GPU moderna es suficiente; incluso una GTX 1050 o una iGPU puede ejecutarlo. Para maxima velocidad, una RTX 4090 o A100 no aportan ventaja significativa por el cuello de botella en memoria.
- Cabe en cualquier GPU consumer, incluidas las integradas y las de portatiles.
- Opciones de despliegue: PyTorch nativo (recomendado), exportacion a ONNX o TensorRT para optimizacion en produccion. No hay soporte directo en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera del orden de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | PSNR / SSIM (RS-Haze) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-T (este) | 0,69 M | Dehazing imagen | 39,11 / 0,968 | MIT | Hugging Face |
| DehazeFormer-S | 1,28 M | Dehazing imagen | no disponible en RS-Haze (36,79 / 0,992 en RESIDE-ITS) | MIT | Hugging Face |
| DehazeFormer-B | 2,52 M | Dehazing imagen | no disponible en RS-Haze (37,84 / 0,994 en RESIDE-ITS) | MIT | Hugging Face |
| DehazeFormer-L | 25,45 M | Dehazing imagen | no disponible en RS-Haze (40,05 / 0,996 en RESIDE-ITS) | MIT | Hugging Face |

Nota: los valores de PSNR/SSIM de las variantes S, B y L corresponden a RESIDE-ITS, no a RS-Haze, por lo que no son directamente comparables. No se dispone de datos de otras familias de modelos de dehazing en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias reales con niebla; los autores lo advierten en su README.
- El modelo esta especializado en imagenes de teledeteccion (Landsat-8); su rendimiento en otros dominios (fotografia urbana, retratos, interiores) no esta validado.
- Riesgo de alucinacion visual: como todo modelo generativo de restauracion, puede inventar texturas o detalles que no existen en la escena original, especialmente en zonas con niebla muy densa.
- No se han evaluado sesgos demograficos ni geograficos, pero al entrenarse solo con escenas Landsat-8, puede tener un sesgo hacia paisajes y condiciones atmosfericas presentes en ese corpus.
- La licencia MIT permite uso comercial sin restricciones, pero el espejo no oficial no ofrece garantias de soporte ni mantenimiento.
- El modelo no procesa texto ni soporta interaccion multimodal; es exclusivamente image-to-image.
- No se dispone de informacion sobre el comportamiento en imagenes con resoluciones extremas o relaciones de aspecto inusuales, aunque la red aplica padding interno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/dehazeformer-t-rs-haze
- Dataset RS-Haze (espejo): https://huggingface.co/datasets/dronefreak/RS-Haze
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Codigo oficial: https://github.com/IDKiro/DehazeFormer
- Repositorios de otras variantes DehazeFormer:
  - https://huggingface.co/dronefreak/dehazeformer-t-reside-its
  - https://huggingface.co/dronefreak/dehazeformer-s-reside-its
  - https://huggingface.co/dronefreak/dehazeformer-b-reside-its
  - https://huggingface.co/dronefreak/dehazeformer-m-reside-its
  - https://huggingface.co/dronefreak/dehazeformer-l-reside-its
  - https://huggingface.co/dronefreak/dehazeformer-w-reside-its
  - https://huggingface.co/dronefreak/dehazeformer-d-reside-its
- Libreria SSIM: https://github.com/VainF/pytorch-msssim
