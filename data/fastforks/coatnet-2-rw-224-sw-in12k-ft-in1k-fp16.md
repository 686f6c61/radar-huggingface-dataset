# fastforks/coatnet-2-rw-224-sw-in12k-ft-in1k-fp16

## Resumen

`fastforks/coatnet-2-rw-224-sw-in12k-ft-in1k-fp16` es una conversion a float16 del checkpoint `timm/coatnet_2_rw_224.sw_in12k_ft_in1k`, un clasificador de imagenes basado en la arquitectura CoAtNet (convolution + attention) preentrenado en ImageNet-12k y afinado en ImageNet-1k. No es un modelo nuevo ni un reentrenamiento: es una cuantizacion de pesos float32 a float16 realizada por el proyecto fastforks, manteniendo nombres de claves, formas y tensores enteros intactos.

El modelo resuelve la tarea de clasificacion de imagenes a 224x224 pixeles sobre las 1000 clases de ImageNet-1k. Su relevancia practica es doble: por un lado, demuestra el flujo de conversion determinista de fastforks (que preserva en float32 los tensores sensibles a la precision, como estadisticas de normalizacion, embeddings y ciertas convoluciones de las etapas tempranas); por otro, reduce el peso del fichero de 295,6 MB a 151,7 MB, lo que facilita su despliegue en entornos con VRAM limitada.

La ficha se centra en lo que la model card documenta explicitamente. No hay informacion publicada sobre el numero exacto de parametros, el contexto (no aplica, es vision), los idiomas ni los benchmarks del checkpoint convertido mas alla de la verificacion numerica de equivalencia con el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (convolution + attention), variante `coatnet_2_rw_224` |
| Parametros totales | no disponible (la model card no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | float16 (93 de 375 tensores en fp16; el resto permanece en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`coatnet-2-rw-224-sw-in12k-ft-in1k-fp16.safetensors`, 151,7 MB) |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura hibrida que combina bloques convolucionales y bloques de atencion para aprovechar la inductividad de las convoluciones en etapas tempranas y la capacidad de modelado global de la atencion en etapas profundas. La variante `coatnet_2_rw_224` corresponde a un tamano intermedio de la familia CoAtNet, con preentrenamiento en ImageNet-12k (`sw_in12k`) y afinado posterior en ImageNet-1k (`ft_in1k`), segun la nomenclatura de timm.

El checkpoint aqui publicado no introduce cambios de arquitectura ni de entrenamiento: es una conversion de precision. fastforks aplica redondeo float16 a cada valor original, pero conserva en float32 las estadisticas de normalizacion, los embeddings de posicion y token, los tensores 0-d y 1-d, cualquier matriz que float16 alteraria de forma notable (|x| > 65504 o error relativo > 1e-3) y los tensores bajo los prefijos `stages.0.blocks.*.conv1_1x1.`, `stages.0.blocks.*.conv2_kxk.`, `stages.1.blocks.*.conv1_1x1.`, `stages.1.blocks.*.conv2_kxk.` y `stem.conv1.`. La razon documentada es que el runner de fastforks pliega y reempaqueta esas convoluciones para el kernel, y en float16 los pesos cargados diferirian. El script de conversion es `convert_fp16.py` (commit `ab4505eba` del repositorio fastforks) y es determinista.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k a resolucion 224x224.
- Extraccion de caracteristicas visuales (el checkpoint es compatible con `timm` como backbone).
- Inferencia en float16 sobre CUDA, con verificacion de equivalencia byte a byte frente al original en modo portable y en modo kernels.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente discriminativo de vision.
- No incluye modo thinking, vision adicional, audio ni ninguna capacidad multimodal mas alla de la entrada de imagen.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo etiqueta imagenes de 224x224 en una de las 1000 clases de ImageNet-1k, adecuado para pipelines de moderacion de contenido o etiquetado automatico de catalogos.
- Backbone para transfer learning: al ser compatible con `timm`, se puede cargar como extractor de caracteristicas y afinar la cabeza para tareas de vision especificas (deteccion, segmentacion, clasificacion fine-grained).
- Despliegue en GPUs de consumo: el fichero de 151,7 MB en float16 cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) y permite inferencia por lotes sin agotar VRAM.
- Servicios de inferencia de bajo coste: al ocupar la mitad que el checkpoint original, reduce el ancho de banda de descarga y el footprint en memoria en entornos serverless o contenedores.
- Validacion de pipelines de cuantizacion: util como caso de referencia para comprobar que una conversion float16 de fastforks reproduce las salidas del modelo float32 dentro de las cotas documentadas.
- Prototipado rapido en investigación: punto de partida para experimentos de vision que necesiten un clasificador preentrenado en ImageNet-12k y afinado en ImageNet-1k sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (top-1/top-5 en ImageNet, etc.) en la informacion disponible. La unica verificacion numerica documentada es la equivalencia del checkpoint convertido frente al original float32:

| Modo | Error medio / maximo en logits (este fichero) | Error medio / maximo en logits (original) | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | 0,001468 / 0,005433 (cota 0,0024 / 0,011) | 0,001468 / 0,005433 (cota 0,0024 / 0,011) | identica | PASS |
| kernels | 0,001547 / 0,005823 (cota 0,0024 / 0,011) | 0,001547 / 0,005823 (cota 0,0024 / 0,011) | identica | PASS |

La verificacion se realizo el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, y el test golden del modelo (`tests/test_golden.py`) pasa con este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 151,7 MB en float16; con activaciones y overhead de runtime, el consumo tipico se mantiene por debajo de 1 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 2 GB de VRAM; la verificacion se hizo en una RTX 5060 Ti.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas (RTX 30xx, 40xx, 50xx y equivalentes).
- Opciones de despliegue: el checkpoint esta pensado para cargarse con `fastforks` en float16 sobre CUDA; sin fastforks es un safetensors estandar que `load_state_dict` castea al dtype del modelo, por lo que tambien se puede usar con `timm` y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/coatnet-2-rw-224-sw-in12k-ft-in1k-fp16 | no disponible | 224x224 | Equivalente al original float32 (error maximo 0,0058 en logits) | Apache-2.0 | Hugging Face (fastforks) |
| timm/coatnet_2_rw_224.sw_in12k_ft_in1k | no disponible | 224x224 | Referencia float32 | Apache-2.0 | Hugging Face (timm) |
| Otras variantes CoAtNet de timm (nano, 0, 1, 3, 4) | no disponible | 224x224 | No disponible en esta informacion | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a variantes de la misma familia porque la model card no aporta datos de rendimiento frente a arquitecturas alternativas (ResNet, EfficientNet, ViT, etc.).

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: cualquier sesgo o limitacion del checkpoint original `timm/coatnet_2_rw_224.sw_in12k_ft_in1k` se hereda intacto.
- El modelo solo clasifica imagenes de 224x224 en las 1000 clases de ImageNet-1k; no generaliza a otras tareas sin afinado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir etiquetas erroneas con alta confianza en imagenes fuera de distribucion.
- 93 de 375 tensores se mantienen en float32 por diseno; no es un modelo completamente float16 y el ahorro de memoria es parcial respecto al original.
- La licencia Apache-2.0 se hereda del checkpoint timm; el `LICENSE` del repo es el texto upstream y el `NOTICE` describe el cambio. Los derechos de autor permanecen en los autores originales; la conversion float16 es de los mantenedores de fastforks.
- fastforks no esta afiliado a los autores del modelo base.
- No hay informacion publicada sobre sesgos demograficos, de genero o culturales del checkpoint.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-2-rw-224-sw-in12k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/coatnet_2_rw_224.sw_in12k_ft_in1k/tree/635559bfd187c0883a50ec4e76adeb8fbf8fe614
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia citada en la model card: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
