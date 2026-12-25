# kornia/hardnet

## Resumen

`kornia/hardnet` es un repositorio de pesos preentrenados para HardNet y HardNet++, descriptores de parches de imagen de 128 dimensiones propuestos en NeurIPS 2017 por Mishchuk, Mishkin, Radenovic y Matas. El modelo no es un modelo de lenguaje, sino una red convolucional de descripcion de caracteristicas locales pensada para tareas de vision por computador como la correspondencia de puntos clave entre imagenes.

Su relevancia practica radica en que resuelve un problema clasico de fotogrametria y vision: obtener representaciones de parches de 32x32 en escala de grises que permitan emparejar puntos homólogos de forma robusta frente a cambios de iluminacion, angulo de vision o escala. El repositorio lo distribuye el proyecto Kornia y se consume directamente desde `kornia.feature.HardNet`, lo que facilita su integracion en pipelines de vision basados en PyTorch sin dependencias adicionales de terceros.

El repositorio incluye tres ficheros de pesos: `HardNetPP.pth` (HardNet++ entrenado con todos los datasets de Brown), `checkpoint_liberty_with_aug.pth` (Liberty con aumentacion fotometrica) y `hardnet8v2.pt` (HardNet8 v2, entrenado sobre HPatches). La licencia es MIT y el tamano del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (descriptor de parches, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre parches de 32x32 en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth` y `.pt`) |

## Arquitectura y entrenamiento

HardNet es una red convolucional que transforma un parche de 32x32 pixeles en escala de grises en un vector descriptor de 128 dimensiones. Su innovacion principal, publicada en NeurIPS 2017, es la funcion de perdida triangular con *hard-negative mining*: dentro de un batch, el modelo selecciona el negativo mas dificil para cada positivo y optimiza la direccion de los descriptores para maximizar el margen entre el vecino positivo y el negativo. Ademas, los autores impusieron uniformidad en la distribucion del descriptor dentro de un batch, lo que favorece descriptores mas discriminativos y mejor separados.

El repositorio aloja tres variantes con distintos datos de entrenamiento: `HardNetPP.pth` corresponde a HardNet++ y se entrena con la union de todos los datasets de Brown; `checkpoint_liberty_with_aug.pth` se entrena sobre el conjunto Liberty con aumentacion fotometrica; y `hardnet8v2.pt` corresponde a HardNet8 v2, una mejora no oficial posterior (Pultar, arXiv 2007.09699) entrenada sobre HPatches. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO, ya que no son aplicables a este tipo de modelo.

## Capacidades

- Calculo de descriptores locales de 128 dimensiones sobre parches de 32x32 en escala de grises.
- Emparejamiento de puntos clave entre pares de imagenes mediante similitud entre descriptores.
- Robustez frente a cambios de iluminacion y aumentacion fotometrica (variante `checkpoint_liberty_with_aug.pth`).
- Integracion nativa con Kornia: `kornia.feature.HardNet`.
- Uso como modulo dentro de pipelines de vision en PyTorch (extraccion de caracteristicas, matching, homografias, SLAM, reconstruccion 3D).
- No dispone de tool calling, capacidades de agente, modo thinking, vision de alto nivel, audio ni generacion de texto.

## Casos de uso

- Correspondencia de puntos clave para reconstruccion 3D: como descriptor de parches en pipelines de Structure-from-Motion y fotogrametria, sustituyendo a SIFT/ORB cuando se busca una representacion mas compacta (128 dimensiones) y entrenada con hard-negative mining.
- SLAM visual: uso dentro de un estimador de odometria visual para asociar landmarks entre fotogramas consecutivos, gracias a su robustez a cambios de iluminacion.
- Registro de imagenes medicas o de satelite: el descriptor permite alinear pares de imagenes de la misma escena tomadas en condiciones distintas.
- Deteccion de copias y near-duplicate matching: el repositorio incluye HardNet8 v2 entrenado sobre HPatches, util en tareas de recuperacion de imagenes por contenido.
- Vision industrial para inspeccion: emparejamiento de patrones entre la imagen de referencia y la imagen de la linea de produccion en presencia de iluminacion variable.
- Fine-tuning sobre dominios especificos: los tres checkpoints permiten partir de distintos regimenes de entrenamiento (HardNet++, Liberty con aumentacion, HardNet8 v2) segun el dataset objetivo.
- Docencia e investigacion en vision: referencia reproducible y ligera (0,1 GB) para estudiar perdidas de aprendizaje de descriptores locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo es una red convolucional ligera; el repositorio ocupa 0,1 GB, por lo que cabe con holgura en cualquier GPU moderna, incluso en memoria compartida).
- GPU recomendadas: no disponible en la model card; distintos modelos convolucionales de este tamano se ejecutan sin problemas en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos cientos de MB libres de VRAM (no hay cifra oficial publicada).
- Opciones de despliegue: inferencia via PyTorch y la libreria Kornia (`kornia.feature.HardNet`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama, porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Descriptor | Licencia | Disponibilidad |
|---|---|---|---|---|
| HardNet | Descriptor CNN de parches | 128 dimensiones | MIT | `kornia/hardnet` y repo original `DagnyT/hardnet` |
| HardNet++ | Variante con mas datos de Brown | 128 dimensiones | MIT (en este repo) | Incluido en `kornia/hardnet` (`HardNetPP.pth`) |
| HardNet8 v2 | Variante entrenada sobre HPatches | 128 dimensiones | MIT (en este repo) | Incluido en `kornia/hardnet` (`hardnet8v2.pt`) |
| SIFT | Descriptor clasico no aprendido | 128 dimensiones | Patente historica expirada en parte | OpenCV, VLFeat |
| SuperPoint | Descriptor CNN self-supervised | 256 dimensiones | No comercial en versiones originales | Repo `magicleap/SuperPointPretrainedNetwork` |

No se dispone de datos comparativos de benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica (no es un modelo generativo).
- Limitaciones de contexto o idioma: opera exclusivamente sobre parches de 32x32 en escala de grises; no procesa texto ni imagenes en color sin preprocesado.
- Restricciones de licencia: MIT en este repositorio, lo que permite uso comercial, pero conviene verificar la licencia del repositorio original `DagnyT/hardnet` y de los datasets de Brown utilizados para el entrenamiento.
- El repo no tiene pipeline declarado, descargas ni likes registrados en Hugging Face en el momento de la consulta; la documentacion depende de la libreria Kornia.
- HardNet8 v2 proviene de una mejora posterior (Pultar, 2020) y su entrenamiento sobre HPatches puede diferir en dominio respecto a HardNet++.
- No hay informacion sobre requisitos de hardware, latencia ni cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/hardnet
- Repositorio original: https://github.com/DagnyT/hardnet
- Documentacion de Kornia para `HardNet`: https://kornia.readthedocs.io/en/latest/feature.html
- Paper NeurIPS 2017: https://arxiv.org/abs/1705.10872 (Working hard to know your neighbor's margins: Local descriptor learning loss)
- Paper HardNet8 (Pultar, 2020): https://arxiv.org/abs/2007.09699 (Improving the HardNet Descriptor)
