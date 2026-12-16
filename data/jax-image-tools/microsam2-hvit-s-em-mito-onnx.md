# jax-image-tools/microsam2-hvit-s-em-mito-onnx

## Resumen

`jax-image-tools/microsam2-hvit-s-em-mito-onnx` es una exportacion a ONNX del modelo µSAM2 `hvit_s_em_mito`, procedente de micro-sam 2.0.2, que a su vez es un finetune de SAM 2.1 Hiera Small (`facebook/sam2.1-hiera-small`) especializado en segmentacion de mitocondrias en microscopia electronica (EM). El modelo esta pensado para ejecutarse en navegador mediante `onnxruntime-web` con WebGPU, cubriendo segmentacion interactiva 2-D, propagacion de prompts a traves de z-stacks y series temporales, y segmentacion automatica de instancias con el decodificador UniSAM2 de micro-sam.

El repositorio no contiene un unico grafo, sino un conjunto de grafos ONNX separados (codificador de vision, decodificadores de mascaras, memoria de atencion y codificador de memoria, y decodificador UniSAM2), cada uno en tres variantes de precision (`fp32`, `fp16` y `fp16w`). El tamano total del repo es de 0,5 GB. La relevancia actual reside en que permite ejecutar un pipeline de segmentacion de microscopia completo en el cliente, sin servidor GPU, manteniendo una fidelidad numerica practicamente identica a la implementacion PyTorch original (IoU de 1,0000 en la mayoria de comprobaciones en fp32 y fp16w).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera Small (`hvit_s`) y decodificador UniSAM2 de micro-sam; exportado como grafo ONNX |
| Parametros totales | No disponible (el repo pesa 0,5 GB en conjunto; el codificador de vision en fp32 ocupa 131,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 1024x1024, ventana de memoria de 7 fotogramas `num_maskmem`) |
| Tipos de cuantizacion | fp32, fp16 y fp16w (almacenamiento de pesos en fp16 con aritmetica fp32) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados por componente) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SAM 2.1: un codificador de vision basado en Hiera Small que procesa la imagen de entrada (1, 3, 1024, 1024) y produce tres mapas de caracteristicas multiescala (`feats0` de 32x256x256, `feats1` de 64x128x128 y `feats2` de 256x64x64) junto con embeddings posicionales. Sobre esas caracteristicas operan un decodificador de mascaras (con variante `mask_decoder_single` para salida de mascara unica en 2-D), un codificador de memoria y un modulo de atencion de memoria que permiten la propagacion de prompts a lo largo de secuencias (z-stacks o series temporales). Adicionalmente, el decodificador UniSAM2 genera predicciones de cinco canales (foreground, distancias dirigidas dz, dy, dx y boundary) para segmentacion automatica de instancias en 3-D.

El modelo base es un finetune especifico de micro-sam 2.0.2 para mitocondrias en microscopia electronica; no se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens o imagenes, ni sobre si se empleo RLHF/DPO (no aplica en un modelo de segmentacion). La innovacion tecnica destacable es la exportacion a ONNX con tres modos de precision y la inclusion de todos los pasos auxiliares del pipeline (normalizacion por percentiles 2/98, redimensionado a 1024, padding inferior/derecho, normalizacion ImageNet, bloques z con halo de 2 y postprocesado basado en flujo en modo "sparse") documentados en `constants.json` y `bank_constants.json` para su reimplementacion en JavaScript.

## Capacidades

- Segmentacion interactiva 2-D a partir de prompts de punto o caja, con etiquetas 1 (positivo), 0 (negativo) y 2/3 (esquinas de caja).
- Propagacion de prompts a traves de z-stacks y series temporales mediante banco de memoria y atencion de memoria.
- Segmentacion automatica de instancias (AIS) con el decodificador UniSAM2, en 2-D y 3-D.
- Prediccion de mapas auxiliares: foreground, distancias dirigidas (dz, dy, dx) y contorno.
- Ejecucion en navegador con `onnxruntime-web` y WebGPU, sin dependencia de servidor.
- Exportacion en tres precisiones (fp32, fp16, fp16w) con grafos independientes por componente.
- No soporta generacion de texto, codigo, matematicas, tool calling ni capacidades linguisticas.

## Casos de uso

- Segmentacion interactiva de mitocondrias en imagenes de microscopia electronica desde una aplicacion web: el usuario dibuja puntos o cajas sobre la imagen y el grafo `mask_decoder` devuelve la mascara a 1024x1024 junto con la puntuacion IoU, todo ejecutado en el cliente con WebGPU.
- Propagacion de una segmentacion semilla a lo largo de un z-stack de volumen EM: usando `memory_encoder` y `memory_attention` con una ventana de memoria de 7 fotogramas, el modelo mantiene la identidad de la mitocondria en cortes consecutivos sin reanotacion manual.
- Segmentacion automatica de instancias en volumenes 3-D: el decodificador UniSAM2 procesa bloques de 4 cortes con halo de 2 y el postprocesado basado en flujo (parametros por defecto en `constants.json`) separa instancias individuales sin intervencion del usuario.
- Herramienta de analisis morfometrico en laboratorio: al obtener mascaras de instancia y mapas de contorno, se pueden calcular areas, volumenes y densidades de mitocondrias directamente en el navegador para estudios de biologia celular.
- Integracion en cuadernos o pipelines de investigacion con Python: los grafos ONNX pueden ejecutarse con `onnxruntime` en CPU o GPU, sustituyendo a PyTorch cuando se requiere un despliegue ligero o reproducible.
- Anotacion asistida para generar datasets de entrenamiento: la segmentacion automatica 2-D y 3-D acelera el etiquetado de volumenes EM, y la propagacion permite corregir manualmente solo los fotogramas clave.
- Aplicaciones educativas o de demostracion en navegador: al no requerir infraestructura de servidor, el modelo puede incrustarse en paginas web para mostrar segmentacion de microscopia en tiempo real.

## Benchmarks y rendimiento

Los datos disponibles son comprobaciones de fidelidad frente a PyTorch (micro-sam 2.0.2) sobre datos de muestra (volumen EM de hipocampo EPFL para los modelos EM), no benchmarks publicos de segmentacion. Se presentan tal cual:

| Variante | Comprobacion | Resultado |
|---|---|---|
| fp16 | 4 grafos de video encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 0,998785; peor error absoluto maximo de logit 4,04e-01 |
| fp16w | 4 grafos de video encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 1,000000; peor error absoluto maximo de logit 2,84e-02 |
| fp32 | 4 grafos de video encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 1,000000; peor error absoluto maximo de logit 1,48e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 (feats0 y feats1 a 1,000000) |
| fp32 | mascaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja media 1,0000 (min 1,0000); punto media 1,0000 (min 1,0000) |
| fp32 | automatico 2-D (UniSAM2 + postprocesado equivalente en JS) vs micro-sam AIS | 8 vs 8 objetos, IoU emparejado 1,0000, F1@0,5 1,0000; acuerdo de foreground 0,999989 |
| fp32 | automatico 3-D (UniSAM2 + postprocesado equivalente en JS) vs micro-sam AIS | 9 vs 9 objetos, IoU emparejado 0,9998, F1@0,5 1,0000; acuerdo de foreground 0,999982 |
| fp32 | propagacion 3-D de una caja (3 objetos, 8 cortes) vs micro-sam | IoU media 1,0000, min 1,0000 |
| fp16w | mascaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja media 0,9998 (min 0,9993); punto media 0,9999 (min 0,9996) |
| fp16w | automatico 2-D vs micro-sam AIS | 8 vs 8 objetos, IoU emparejado 1,0000, F1@0,5 1,0000; acuerdo de foreground 0,999973 |
| fp16w | propagacion 3-D de una caja (3 objetos, 8 cortes) vs micro-sam | IoU media 1,0000, min 0,9997 |

Nota del autor: el backend CPU de `onnxruntime` calcula los grafos fp16 en fp32, por lo que las filas fp16 certifican la conversion y no los kernels de WebGPU; `fp16w` no tiene esa brecha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamanos de grafo, el codificador de vision en fp32 ocupa 131,7 MB y en fp16w 66,3 MB, y el resto de grafos suman menos de 100 MB en fp32, por lo que el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecucion en navegador; en servidor, GPU consumer o profesional con `onnxruntime` (CUDA o CPU).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con WebGPU o con al menos unos cientos de MB de VRAM libre.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal), `onnxruntime` en Python (CPU/GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-s-em-mito-onnx (este) | No disponible (repo 0,5 GB) | Imagen 1024x1024; memoria de 7 fotogramas | Fidelidad frente a PyTorch: IoU 1,0000 en fp32/fp16w en la mayoria de pruebas | MIT | Hugging Face, ONNX |
| `facebook/sam2.1-hiera-small` (modelo base) | No disponible | Imagen 1024x1024; memoria de video | Segmentacion general, no especializada en EM | No disponible en la informacion | Hugging Face |
| micro-sam 2.0.2 `hvit_s_em_mito` (original PyTorch) | No disponible | Imagen 1024x1024; memoria de 7 fotogramas | Referencia de fidelidad (mismos pesos) | No disponible en la informacion | Registro de micro-sam |

No se dispone de datos de benchmarks publicos ni de comparativas con otros modelos de segmentacion de microscopia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en mitocondrias en microscopia electronica; su rendimiento fuera de ese dominio (otras organelas, otras modalidades) no esta documentado.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- El pipeline en navegador requiere reimplementar en JavaScript el banco de memoria, el bloqueo z y el postprocesado; los parametros por defecto estan en `constants.json` y `bank_constants.json`, y desviarse de ellos puede degradar los resultados.
- Los grafos fp16 en el backend CPU de `onnxruntime` se ejecutan en fp32, por lo que su validacion no cubre los kernels de WebGPU; se recomienda `fp16w` en WebGPU.
- Para propagacion hacia atras desde la semilla hay que descartar las memorias rastreadas dentro de `num_maskmem` (7) fotogramas de la semilla, y pasar `is_mask_from_pts = false` en todos los fotogramas, tal como hace micro-sam.
- Licencia MIT: permite uso comercial, pero el modelo base y el finetune de micro-sam pueden tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar las licencias de los modelos originales.
- Riesgo de alucinacion en el sentido de mascaras espurias en imagenes fuera de distribucion; no hay datos publicados sobre este comportamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-s-em-mito-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Repositorio micro-sam (referenciado en la model card, sin URL explicita): no disponible
- Paper de SAM 2 (referenciado implicitamente): no disponible
- Demo o blog: no disponible
