# LibreYOLO/LibreYOLO26s-cls

## Resumen

LibreYOLO26s-cls es el modelo de tamano "small" de la familia LibreYOLO26 para clasificacion de imagenes, desarrollado por LibreYOLO (autor: Ceccon, Xuban). Se trata de un clasificador convolucional de 3,21 millones de parametros entrenado para reconocer las 1.000 clases de ImageNet a una resolucion de entrada de 224 x 224 pixeles, con un coste de 1,0 GFLOPs por imagen.

Su relevancia radica en el compromiso entre precision y latencia: alcanza un 75,38 % de Top-1 en ImageNet-1K val con solo 0,39 ms por imagen en una NVIDIA T4, lo que lo hace apto para pipelines de vision en tiempo real. Pertenece a la coleccion LibreYOLO26, que cubre tareas de deteccion, segmentacion, pose, orientacion y clasificacion en cinco escalas (n, s, m, l, xl).

Los pesos se publican bajo licencia Apache 2.0 y se distribuyen en formato `.pt` (PyTorch) a traves de la libreria `libreyolo`, disponible desde la version 1.10.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone HGNetv2 (variante b1, pesos PaddleClas de timm) para clasificacion de imagenes |
| Parametros totales | 3,21 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen de 224 x 224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision; clasificacion en 1.000 clases de ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), fichero de 13,1 MB |

## Arquitectura y entrenamiento

LibreYOLO26s-cls es una red neuronal convolucional para clasificacion de imagenes construida sobre un backbone HGNetv2. Segun la model card, el backbone parte de los pesos `hgnetv2_b1.ssld_stage2_ft_in1k` publicados por timm (procedentes de PaddleClas) y se afinó (fine-tuning) sobre ImageNet-1K para producir este modelo. La entrada es de 224 x 224 pixeles y la salida cubre las 1.000 clases del dataset ILSVRC/imagenet-1k.

No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset de afinado, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un clasificador de imagenes). Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal; el modelo sigue un diseno convolucional clasico orientado a inferencia de baja latencia, con 1,0 GFLOPs por imagen.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K a resolucion 224 x 224.
- Inferencia de baja latencia (0,39 ms por imagen en T4), adecuada para flujos en tiempo real.
- Integracion con la libreria `libreyolo` mediante `LibreYOLO("LibreYOLO26s-cls.pt")` y descarga automatica de pesos en el primer uso.
- Salida con opcion de guardado (`save=True`) segun el quickstart de la model card.
- Soporte de tool calling / function calling: no disponible (tarea de vision).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision generativa, audio): no disponibles; el modelo es un clasificador discriminativo.

## Casos de uso

- Moderacion y triaje de imagenes subidas por usuarios: clasificar la imagen en una de las 1.000 categorias de ImageNet y derivarla al flujo correspondiente; la latencia de 0,39 ms en T4 permite procesar lotes grandes sin cuello de botella.
- Prefiltrado en pipelines de deteccion: usar el clasificador como etapa previa para descartar imagenes irrelevantes antes de ejecutar modelos de deteccion o segmentacion de la misma familia LibreYOLO26.
- Etiquetado automatico de catalogos de producto: asignar categorias gruesas a fotografias de inventario para acelerar la revision humana, aprovechando que las clases de ImageNet cubren objetos cotidianos.
- Clasificacion en dispositivos de borde: con 3,21 M de parametros y 13,1 MB de pesos, cabe en microcontroladores o SoC con aceleracion NPU para tareas de vigilancia o conteo por categoria.
- Clasificacion de escenas en aplicaciones de camara: procesar fotogramas a alta frecuencia (1,0 GFLOPs) para etiquetar el entorno en tiempo real en sistemas embebidos o moviles.
- Generacion de caracteristicas para busqueda visual: usar el modelo como extractor de clasificaciones para indexar y filtrar imagenes por categoria antes de una busqueda mas fina.
- Evaluacion comparativa de escalas: servir de referencia ligera frente a las variantes m, l y xl de la misma familia cuando el presupuesto de computo es limitado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por un tercero):

| Modelo | Top-1 (%) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| **LibreYOLO26s-cls** | **75,38** | **3,21** | **1,0** | **0,39** |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

Dataset: ImageNet-1K val. Metrica: accuracy Top-1. No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a un clasificador de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,21 M de parametros y pesos de 13,1 MB en `.pt`, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA T4 es la referencia medida por el autor (0,39 ms por imagen). Cualquier GPU moderna (RTX 4090, A100, H100) ejecutara el modelo con latencias muy inferiores.
- Cabe en GPU consumer: si, y tambien en CPU y dispositivos de borde; el tamano de pesos (13,1 MB) lo permite.
- Opciones de despliegue: la model card documenta el uso via la libreria `libreyolo` (`pip install -U libreyolo`). No se documentan en la informacion disponible exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador).
- Latencia y throughput estimados: 0,39 ms por imagen en T4 segun el autor. El throughput agregado no esta disponible.

## Comparativa con modelos similares

| Modelo | Top-1 (%) | Params (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 | Apache 2.0 |
| **LibreYOLO26s-cls** | **75,38** | **3,21** | **1,0** | **0,39** | **Apache 2.0** |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 | Apache 2.0 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 | Apache 2.0 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, clasificadores de timm o ResNet); no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar afinado sobre ImageNet-1K hereda la distribucion y los sesgos de dicho dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar una clase incorrecta con alta confianza; el Top-1 de 75,38 % implica un 24,6 % de errores en la validacion.
- Limitaciones de contexto o idioma: entrada fija de 224 x 224 px; no se documentan clases fuera de las 1.000 de ImageNet. No hay capacidades de texto ni multilingues.
- Restricciones de licencia: pesos bajo Apache 2.0, lo que permite uso comercial con atribucion; deben revisarse los creditos de trabajos previos recogidos en el fichero NOTICE (backbone HGNetv2 de PaddleClas/timm).
- Caveat de produccion: los resultados del model-index estan marcados como no verificados (`verified: false`) y las metricas de latencia provienen del autor; conviene reproducirlas en el hardware objetivo.
- La libreria `libreyolo` requiere version 1.10.0 o superior; los pesos se descargan en el primer uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-cls
- Repositorio GitHub LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (LibreYOLO26): https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Backbone de referencia en timm: https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- DOI del software: https://doi.org/10.5281/zenodo.25725781
