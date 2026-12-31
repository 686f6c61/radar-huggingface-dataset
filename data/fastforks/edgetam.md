# fastforks/edgetam

## Resumen
EdgeTAM (fastforks) es una distribucion del modelo EdgeTAM publicado por Meta AI (Zhou et al., 2025), un segmentador promptable derivado de SAM 2 en el que el codificador de imagen Hiera se sustituye por un RepViT-M1, una CNN movil re-parametrizada que alimenta el cuello FPN, el codificador de prompts y el decodificador de mascaras de SAM 2. El resultado conserva la interfaz de SAM 2.1 (puntos, cajas y logits de mascara) con un coste computacional sensiblemente menor.

Este repositorio de fastforks no aloja pesos: es una model card que descarga los checkpoints originales del autor y los valida contra su SHA-256. Incluye tres backends (`portable`, `kernels` y el codigo original de referencia) y soporta modo imagen y modo video con seguimiento semi-supervisado. Segun las mediciones del autor del empaquetado, `edgetam` tarda 9,35 ms por prompt a 1024x1024 en el backend `portable` (fp16, RTX 5060 Ti), frente a 24,7 ms del codigo original en la misma precision, con 123 MiB de memoria pico asignada.

Su relevancia actual radica en que reduce el coste de la segmentacion promptable a un nivel compatible con GPU de consumo y con requisitos de latencia de aplicaciones interactivas, manteniendo una paridad numerica con la implementacion original (error medio <= 3 % en fp16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador de imagen RepViT-M1 (CNN movil re-parametrizada) + cuello FPN, codificador de prompts y decodificador de mascaras de SAM 2; memoria de video con perceiver y atencion de 2 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija a 1024x1024 tras redimensionado interno; admite cualquier H x W >= 1) |
| Tipos de cuantizacion | fp32 y fp16 (backend `portable`); no se documentan formatos de cuantizacion de pesos |
| Idiomas soportados | no disponible (modelo de vision, no linguistico; la model card no lista idiomas) |
| Licencia | Apache-2.0 (codigo y checkpoints segun el README del proyecto original) |
| Formato de pesos | `edgetam.pt` (checkpoint PyTorch), descargado desde el repositorio oficial de facebookresearch; el repo de fastforks no contiene pesos |

## Arquitectura y entrenamiento
EdgeTAM sustituye el codificador de imagen Hiera de SAM 2 por un RepViT-M1, una CNN movil con re-parametrizacion de bloques que entrega caracteristicas de alta resolucion al cuello FPN, al codificador de prompts y al decodificador de mascaras de SAM 2. Las salidas son las mismas que en SAM 2.1: `pred_masks` e `iou_scores` a partir de prompts de punto, caja o logits de mascara.

En modo video, el modelo sigue objetos promptados en el primer fotograma usando el tracker de SAM 2 con una memoria reducida: un perceiver convierte cada fotograma de memoria en 512 tokens (frente a 4096 en SAM 2.1) y la atencion de memoria tiene 2 capas en lugar de 4. El modulo `module()` exportado corresponde unicamente al codificador de imagen.

Segun la model card, el modelo se destila a partir de SAM 2 sobre SA-1B y el conjunto de video SA-V. No se detallan en la informacion disponible el numero exacto de tokens, la composicion completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentacion). SA-V esta bajo CC BY 4.0 y SA-1B bajo su licencia de investigacion, lo que condiciona el uso derivado de los datos de entrenamiento.

## Capacidades
- Segmentacion promptable de imagen a partir de puntos, cajas o logits de mascara, con tres mascaras candidatas y puntuaciones de calidad (`iou_scores`).
- Generacion de mascaras de alta resolucion mediante caracteristicas skip del cuello FPN.
- Seguimiento de objetos en video en modo semi-supervisado: se prompta la mascara en el primer fotograma y el tracker propaga la identidad; en solapamientos gana el identificador de objeto menor.
- Entrada de resolucion arbitraria (H x W >= 1) redimensionada internamente a 1024x1024; probado hasta 1080x1920 con 0,1 GiB de pico asignado en `portable` fp16.
- Aceleracion por `torch.compile` (6,16 ms) y exportacion a TensorRT fp16 (2,27 ms solo para el codificador de imagen), ademas de ONNX.
- Backend `kernels` con kernels personalizados (3,29 ms por prompt, 6,7x frente al codigo original fp32 y 2,8x frente a `portable`).
- No se documentan capacidades de texto, razonamiento, generacion de codigo, tool calling ni agentes: el modelo es exclusivamente de vision y segmentacion.

## Casos de uso
- Anotacion asistida de datasets: dado un punto interior por instancia, el modelo devuelve la mascara y su IoU estimada; con 50,37 % de mIoU sobre COCO val2017 (mejor de 3 mascaras) sirve para pre-anotar y revisar despues, reduciendo el coste manual de etiquetado.
- Edicion interactiva de imagen: con prompt de punto o caja y 9,35 ms por inferencia en `portable`, la seleccion de objetos puede responder dentro de un bucle de interfaz a velocidad interactiva.
- Rotoscopia y seguimiento en video: el modo `video` propaga mascaras desde el primer fotograma con 83,91 de J&F en DAVIS 2017 val, adecuado para pipelines de postproduccion o generacion de datasets de video.
- Segmentacion en dispositivos de borde y GPU de consumo: el respaldo RepViT-M1 y el pico de 123 MiB asignados permiten desplegar en tarjetas de 16 GB e incluso inferiores, con margen para procesar lotes o resoluciones altas.
- Automatizacion de recuento y medicion de objetos: la combinacion de mascaras y puntuaciones de calidad facilita filtrar segmentaciones dudosas en tareas de inspeccion industrial o analisis de imagenes medicas no sensibles.
- Integracion en pipelines de produccion con TensorRT u ONNX: la exportacion documentada (2,27 ms para el codificador de imagen en fp16) permite incrustar la segmentacion como etapa de un grafo de inferencia mayor.
- Aplicaciones de realidad aumentada: la latencia de milisegundos por prompt y la entrada de resolucion arbitraria encajan con la deteccion de superficies y objetos en tiempo real.

## Benchmarks y rendimiento

Precision en datasets publicos (un punto interior por instancia; mIoU sobre COCO y J/F sobre DAVIS segun davis2017-evaluation):

| Variante | Dataset | Original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `edgetam` | COCO val2017 (cada 10 imagen), mIoU mejor de 3 / mascara unica (%) | no disponible | 50,37 / 50,21 | 50,38 / 50,24 | 50,35 / 50,17 |
| `edgetam` | DAVIS 2017 val (cada 3 secuencia), J&F / J / F (%) | 83,91 / 79,83 / 87,98 | 83,84 / 79,75 / 87,93 | no disponible | 83,92 / 79,83 / 88,00 |

Latencia y memoria, segmentacion promptable sintetica a 1024x1024:

| Metrica | Original fp32 | Original (fp16) | portable | kernels |
|---|---|---|---|---|
| Tiempo (ms) | 22,0 | 24,7 | 9,35 | 3,29 |
| Memoria pico asignada / reservada (MiB) | 351 / 470 | no disponible | 123 / 162 | 163 / 270 |
| Carga (s) | 0,26 | no disponible | 1,51 | 1,61 |
| Primera llamada (s) | 0,03 | no disponible | 0,54 | 0,10 |

Optimizaciones adicionales (1024x1024): `torch.compile` 6,16 ms con 16,9 s de preparacion y 139 / 162 MiB pico; TensorRT fp16 2,27 ms solo para el codificador de imagen con 43,6 s de construccion de ONNX + engine y 165 / 190 MiB pico.

Paridad con el codigo original: en CPU y fp32, max |diff| <= 0,002; en GPU y fp16, error medio <= 3 % y p99 <= 15 % respecto a la mediana del valor de referencia en `pred_masks`.

## Requisitos de hardware
- Memoria: 123 / 162 MiB pico asignada / reservada en `portable` fp16 e `kernels` 163 / 270 MiB durante la inferencia a 1024x1024; probado hasta 1080x1920 con 0,1 GiB asignados.
- GPU medidas: NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120) con torch 2.14.1+cu130; el modelo cabe ampliamente en cualquier GPU de consumo de 8 GB o mas, y los requisitos de memoria permiten tambien tarjetas de gama baja.
- GPU de centro de datos (A100, H100, L40S): no se han publicado mediciones en la informacion disponible, aunque el consumo de memoria observado no las exige.
- Despliegue: libreria `fastforks` con backends `portable` y `kernels`; exportacion a ONNX y TensorRT; el codigo original de facebookresearch/EdgeTAM sirve como referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo).
- Latencia: 3,29 ms (`kernels`), 6,16 ms (`torch.compile`), 9,35 ms (`portable`) y 24,7 ms (original fp16) por prompt a 1024x1024; 2,27 ms para el codificador de imagen en TensorRT fp16. No se documenta throughput en imagenes por segundo.
- Coste de arranque: 1,51 s de carga en `portable` y 0,54 s de primera llamada, muy superiores a los 0,26 s y 0,03 s del codigo original; a considerar en despliegues serverless con arranque en frio.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| EdgeTAM (fastforks, esta ficha) | RepViT-M1 + FPN/decodificador de SAM 2 | Cualquier H x W, redimensionado a 1024x1024; video con memoria de 512 tokens | Apache-2.0 | Codigo en GitHub y pesos en facebookresearch/EdgeTAM | 50,37 % mIoU en COCO val2017; 83,91 J&F en DAVIS 2017 val |
| SAM 2.1 | Hiera + memoria de video de 4096 tokens y 4 capas de atencion | 1024x1024 | Apache-2.0 | Codigo y checkpoints publicos de Meta | Usado como referencia de destilacion en EdgeTAM; la model card de fastforks no publica cifras de SAM 2.1 |
| SAM (v1) | ViT + decodificador de mascaras | 1024x1024 | Apache-2.0 | Publico | No segmenta video; no se han publicado resultados comparativos en la informacion disponible |
| Otros derivados de SAM 2 con RepViT | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias
- El repositorio de fastforks no contiene pesos: la ejecucion requiere descargar `edgetam.pt` desde el repositorio de facebookresearch y verificar su SHA-256 (`ed2d4850b879` en los 12 primeros digitos). Sin ese paso no hay modelo funcional.
- La tarjeta original registra el paquete de codigo como de uso de investigacion; aunque la seccion de licencia del proyecto original declara Apache-2.0 para codigo y checkpoints, conviene revisar las cadenas de licencia antes de uso comercial, especialmente por la procedencia de los datos de entrenamiento (SA-1B bajo licencia de investigacion y SA-V bajo CC BY 4.0).
- En Apple MLX solo esta disponible el modo imagen; el modo `video` no existe en ese backend.
- La primera llamada en `portable` tarda 0,54 s y la carga 1,51 s, un orden de magnitud mas que el codigo original; puede penalizar despliegues con arranque frecuente.
- La viabilidad del modo video en entornos no documentados (por ejemplo, entrenamiento o despliegue con memoria muy limitada) no esta detallada en la informacion disponible.
- La precision en COCO val2017 es modesta (50,37 % de mIoU con un solo punto de prompt): no es comparable a un modelo especializado por categoria ni sustituye a un etiquetado revisado.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo es de vision; los sesgos del dominio dependen de las imagenes de entrada y no se han medido en la informacion disponible.
- No hay datos publicados de rendimiento en resoluciones superiores a 1080x1920 ni en lotes mayores que uno.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/fastforks/edgetam
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de EdgeTAM (Meta AI): https://github.com/facebookresearch/EdgeTAM
- Commit fijado del codigo original: https://github.com/facebookresearch/EdgeTAM/tree/7711e012a30a2402c4eaab637bdb00a521302c91
- Checkpoint de pesos: https://github.com/facebookresearch/EdgeTAM/raw/7711e012a30a2402c4eaab637bdb00a521302c91/checkpoints/edgetam.pt
- Licencia declarada en el codigo original: https://github.com/facebookresearch/EdgeTAM/blob/7711e012a30a2402c4eaab637bdb00a521302c91/README.md
- Ficha del modelo en fastforks (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/edgetam/card.toml
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
