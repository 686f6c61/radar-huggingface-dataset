# dronefreak/dehazeformer-s-reside-its

## Resumen

DehazeFormer-S es un modelo de vision transformer disenado para la eliminacion de niebla en imagenes individuales (single image dehazing). Lo desarrolla el autor IDKiro y se publico originalmente en el articulo "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Este repositorio concreto es un espejo no oficial creado por dronefreak que reproduce fielmente los pesos oficiales y anade un fichero safetensors, un config.json y una evaluacion independiente.

El modelo es una variante pequena (S) de la familia DehazeFormer, con 1,38 millones de parametros totales segun el fichero safetensors del repositorio (la model card indica 1,28M, diferencia atribuible al conteo de buffers o parametros no entrenables). Esta entrenado sobre el subconjunto ITS de RESIDE-Standard, con 13.990 pares de imagenes con y sin niebla procedentes de 1.399 escenas de interior, durante 300 epocas.

La relevancia de este checkpoint radica en que ofrece un modelo de restauracion de imagen muy ligero (compatible con GPU de consumo e incluso CPU) con un rendimiento medido de 36,79 dB PSNR y 0,992 SSIM en SOTS indoor, practicamente identico al reportado en el paper. Es util como referencia reproducible para tareas de dehazing y como base para comparar variantes de mayor tamano dentro de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer-S (Swin-style U-shaped Transformer adaptado para dehazing) |
| Parametros totales | 1.383.188 (segun safetensors); 1,28M segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; admite cualquier resolucion, con padding interno) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones oficiales; al ser un modelo de 1,38M parametros, FP32/FP16 son viables sin cuantizar) |
| Idiomas soportados | No aplica (modelo de vision, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch original (dehazeformer-s.pth) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con estructura en U al estilo Swin, adaptado especificamente para la eliminacion de niebla. Introduce varias modificaciones respecto a un Swin Transformer estandar: sustituye LayerNorm por RescaleNorm (RLN en el codigo), usa ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un mapa por pixel K y B y genera la salida como K * I - B + I, una forma aprendida del modelo de dispersion atmosferica.

El entrenamiento se realizo sobre el subconjunto ITS de RESIDE-Standard (13.990 pares con y sin niebla de 1.399 escenas de interior) durante 300 epocas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refuerzo, algo esperable en un modelo de restauracion de imagen. La innovacion principal es la adaptacion de los bloques transformer al dominio del dehazing con las modificaciones de normalizacion, activacion y fusion descritas.

## Capacidades

- Restauracion de imagen: elimina la niebla de una fotografia de entrada y devuelve una imagen limpia.
- Entrada y salida de imagen a resolucion arbitraria: la red aplica padding interno, por lo que admite cualquier tamano.
- Trabajo en rango [-1, 1] con salida clampeada a ese rango antes de reescalar a [0, 1].
- Inferencia determinista en modo eval, sin muestreo ni decodificacion especulativa.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente image-to-image.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Restauracion de fotografias de interior con niebla: el modelo esta entrenado especificamente en escenas de interior de RESIDE-ITS, por lo que es adecuado para limpiar imagenes de habitaciones, pasillos y espacios cerrados con dispersion atmosferica.
- Preprocesado en pipelines de vision por computador: aplicar dehazing antes de tareas de deteccion, segmentacion o reconocimiento para mejorar la relacion senal-ruido de las imagenes de entrada en condiciones de baja visibilidad.
- Prototipado rapido en CPU: con 1,38M parametros, se puede ejecutar en CPU para validar ideas de restauracion sin necesidad de GPU dedicada.
- Benchmark de referencia: sirve como baseline reproducible (36,79 dB PSNR en SOTS indoor) para comparar nuevas tecnicas de dehazing o variantes de mayor tamano de la misma familia.
- Investigacion academica: el checkpoint y el codigo oficial permiten reproducir experimentos del paper con un unico fichero safetensors y sin dependencias de framework pesadas.
- Educacion y demos: su tamano minimo y la simplicidad del codigo (un unico fichero de modelo) lo hacen idoneo para explicar arquitecturas transformer aplicadas a restauracion de imagen.
- Integracion en aplicaciones de fotografia: corregir imagenes capturadas con niebla o bruma en escenarios de interior antes de mostrarlas o almacenarlas.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), segun la model card:

| Metrica | Paper (Tabla IV) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 36,82 | 36,79 |
| SSIM | 0,992 | 0,992 |

Comparativa entre variantes de la familia DehazeFormer (medido por el autor del espejo):

| Repositorio | Variante | Entrenado en | Parametros | PSNR / SSIM |
|---|---|---|---|---|
| dehazeformer-t-reside-its | DehazeFormer-T | RESIDE-ITS | 0,69M | 35,15 / 0,989 |
| dehazeformer-s-reside-its (este) | DehazeFormer-S | RESIDE-ITS | 1,28M | 36,79 / 0,992 |
| dehazeformer-b-reside-its | DehazeFormer-B | RESIDE-ITS | 2,52M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | RESIDE-ITS | 4,64M | 38,46 / 0,994 |
| dehazeformer-w-reside-its | DehazeFormer-W | RESIDE-ITS | 9,69M | 39,19 / 0,995 |
| dehazeformer-l-reside-its | DehazeFormer-L | RESIDE-ITS | 25,45M | 40,05 / 0,996 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia a resoluciones tipicas; el modelo tiene 1,38M parametros, por lo que los pesos ocupan unos pocos megabytes.
- GPU recomendadas: cualquier GPU moderna sirve; se puede ejecutar en RTX 4090, A100, H100 sin aprovechar su capacidad, y tambien en GPUs de gama baja o integradas.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el codigo oficial de IDKiro/DehazeFormer; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: no se publican datos concretos en la informacion disponible; por el tamano del modelo se espera latencia muy baja en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-S (este) | 1,38M | Cualquier resolucion | 36,79 dB (medido) | MIT | Hugging Face (espejo) |
| DehazeFormer-B | 2,52M | Cualquier resolucion | 37,84 dB (medido) | MIT | Hugging Face (espejo) |
| DehazeFormer-L | 25,45M | Cualquier resolucion | 40,05 dB (medido) | MIT | Hugging Face (espejo) |

No se dispone en la informacion proporcionada de datos de otros modelos de dehazing (por ejemplo, AOD-Net, FFA-Net o MSBDN) para una comparativa cruzada; esos datos no estan disponibles en este repositorio.

## Limitaciones y advertencias

- Entrenado con niebla sintetica (ITS): los propios autores advierten que los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias reales con niebla.
- Dominio limitado a interiores: el entrenamiento se realizo sobre escenas de interior de RESIDE-ITS; el rendimiento en escenas de exterior o con otros tipos de degradacion no esta garantizado.
- Riesgo de artefactos: al ser un modelo de restauracion, puede introducir artefactos o sobrecorregir zonas de la imagen, especialmente fuera de la distribucion de entrenamiento.
- Sin datos de sesgo documentados: no se aporta informacion sobre sesgos en el dataset de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (RESIDE) para usos sensibles.
- Espejo no oficial: aunque los pesos son identicos a los oficiales, el mantenimiento depende de un tercero (dronefreak), no del autor original.
- Sin soporte de texto ni otras modalidades: no es un modelo de proposito general.
- Conteo de parametros ligeramente discrepante entre la model card (1,28M) y el fichero safetensors (1.383.188).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Repositorio oficial de codigo: https://github.com/IDKiro/DehazeFormer
- Paper (IEEE TIP 2023): https://doi.org/10.1109/TIP.2023.3256763
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Variante T: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Variante B: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Variante M: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Variante L: https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- Variante W: https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
