# fastforks/coatnet-0-rw-224-sw-in1k-fp16

## Resumen

coatnet-0-rw-224-sw-in1k-fp16 es una conversion a float16 del checkpoint CoAtNet-0 publicado por timm, concretamente la variante `coatnet_0_rw_224.sw_in1k` entrenada con pesos preentrenados en ImageNet-1k. Lo publica el proyecto fastforks, que no tiene relacion con los autores originales del modelo, y su unico proposito es ofrecer una version de los pesos con la mitad de tamano (56 MB frente a 109,8 MB del original en float32) sin reentrenar ni alterar la arquitectura. El modelo base es un clasificador de imagenes de tipo CoAtNet (convolution + attention), una familia que combina bloques convolucionales y de atencion en una misma red.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un avance en capacidades, sino un artefacto de infraestructura pensado para el runner de fastforks. La model card documenta de forma exhaustiva el proceso de conversion, que tensores se mantienen en float32 y una verificacion numerica contra el modelo original. Para quien despliegue CoAtNet-0 con fastforks en CUDA en float16, este repositorio evita tener que hacer la conversion en tiempo de carga.

No se dispone de informacion sobre el numero exacto de parametros, la longitud de contexto (no aplica: es un clasificador de imagenes con entrada fija de 224x224) ni los idiomas soportados, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (convolution + attention), variante `coatnet_0_rw_224` de timm |
| Parametros totales | no disponible (el checkpoint fp16 ocupa 56,0 MB; el original fp32, 109,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes, entrada 224x224) |
| Tipos de cuantizacion | float16 (con 62 de 226 tensores flotantes mantenidos en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`coatnet-0-rw-224-sw-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es CoAtNet-0, una arquitectura hibrida que intercala bloques convolucionales y bloques de atencion para combinar la eficiencia de las convoluciones en las primeras etapas con la capacidad de modelado global de la atencion en las etapas profundas. La variante `rw_224` indica resolucion de entrada de 224x224 y pesos preentrenados (prefijo `rw`), y `sw_in1k` senala que el entrenamiento se hizo sobre ImageNet-1k. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO, ya que no es un modelo generativo.

La innovacion de este repositorio concreto no esta en la arquitectura, sino en el proceso de conversion a float16. fastforks redondea cada valor float32 a float16, pero mantiene en float32 62 de los 226 tensores flotantes: estadisticas de normalizacion, embeddings de posicion y token, tensores 0-d y 1-d, matrices cuyo rango o error relativo se degradaria con float16, y los tensores bajo `stages.0.blocks.0.conv1_1x1.`, `stages.0.blocks.1.conv1_1x1.`, `stages.1.blocks.0.conv1_1x1.`, `stages.1.blocks.1.conv1_1x1.`, `stages.1.blocks.2.conv1_1x1.` y `stem.conv1.`, que el runner de fastforks calcula en float32. Los nombres de clave, las formas y los tensores enteros se mantienen sin cambios. La conversion es determinista y se realizo con el script `convert_fp16.py` (commit `858bf2383` del repositorio fastforks).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales mediante el backbone CoAtNet.
- Inferencia en float16 sobre CUDA con el runner de fastforks, con verificacion de que los tensores cargados son byte a byte identicos a los del original convertido.
- Carga como safetensors estandar con `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo asigna una de las 1.000 clases de ImageNet a una imagen de 224x224, adecuado para tareas de etiquetado generico o como linea base en pipelines de vision.
- Extraccion de embeddings visuales: el backbone CoAtNet puede usarse como extractor de caracteristicas para tareas posteriores (deteccion, segmentacion o recuperacion de imagenes) tras eliminar la cabeza de clasificacion.
- Despliegue con fastforks en CUDA: si el pipeline ya usa el runner de fastforks en float16, este archivo evita la conversion en tiempo de carga y garantiza que los tensores cargados coinciden con el original.
- Prototipado rapido en investigacion: el checkpoint de 56 MB se carga rapidamente y permite experimentar con la arquitectura CoAtNet-0 sin descargar el original en float32.
- Verificacion de pipelines de cuantizacion: sirve como referencia para validar que una conversion a float16 no degrada la salida mas alla de las cotas documentadas (error medio de logits de 0,001558 en modo portable y 0,001876 en modo kernels).
- Clasificacion en entornos con VRAM limitada: al ocupar la mitad que el original, encaja en GPUs de gama baja o en despliegues con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1, top-5) en la informacion disponible. La unica verificacion numerica documentada es la comparacion de logits contra la salida de referencia del modelo original:

| Modo | Este archivo: error medio / maximo | Original: error medio / maximo | Salida de este archivo vs original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,001558 / 0,006805 (cota 0,0024 / 0,011) | logits: 0,001558 / 0,006805 (cota 0,0024 / 0,011) | identica | PASS |
| kernels | logits: 0,001876 / 0,007905 (cota 0,0024 / 0,011) | logits: 0,001876 / 0,007905 (cota 0,0024 / 0,011) | identica | PASS |

La verificacion se realizo el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que cada tensor que maneja el runner (parametros, buffers, copias de kernels plegadas y reempaquetadas) es byte a byte identico en modo portable y en modo kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 56,0 MB en float16; con activaciones y overhead de runtime, el consumo es muy bajo, del orden de cientos de MB en funcion del batch.
- GPU recomendadas: cualquier GPU CUDA con soporte de float16; la verificacion se hizo en una RTX 5060 Ti. Tambien cabe en GPUs de gama baja y en modo CPU (aunque la conversion esta pensada para CUDA).
- Cabe en cualquier GPU consumer: si, incluida la gama de entrada, dado el tamano reducido del modelo.
- Opciones de despliegue: runner de fastforks (modo portable o kernels) en float16 sobre CUDA; como safetensors estandar con `load_state_dict` en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| coatnet-0-rw-224-sw-in1k-fp16 (este) | no disponible (56,0 MB fp16) | 224x224 | Apache-2.0 | safetensors fp16 | Conversion de fastforks, verificada numericamente |
| timm/coatnet_0_rw_224.sw_in1k (original) | no disponible (109,8 MB fp32) | 224x224 | Apache-2.0 | safetensors fp32 | Modelo base sin cuantizar |
| Otras variantes CoAtNet de timm (nano, 1, 2, 3, 4) | no disponible | 224x224 | Apache-2.0 | safetensors | Distintos tamanos de la misma familia; no se dispone de datos comparativos de rendimiento |

No se dispone de informacion sobre benchmarks que permita comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso en ese sentido es inadecuado.
- La clasificacion se limita a las 1.000 clases de ImageNet-1k; no cubre categorias fuera de ese vocabulario.
- Riesgo de sesgo heredado del dataset ImageNet-1k, con posibles desequilibrios por clase y sesgos visuales; no se documentan analisis de sesgo en la informacion disponible.
- La conversion a float16 introduce un error numerico acotado (error maximo de logits de 0,006805 en modo portable y 0,007905 en modo kernels) que puede afectar a decisiones de clasificacion en casos limite.
- fastforks no esta afiliado a los autores originales; la responsabilidad de la conversion recae en los mantenedores de fastforks.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; el repositorio incluye el texto de la licencia y un NOTICE que describe el cambio.
- No se dispone de informacion sobre latencia, throughput ni comportamiento en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/coatnet-0-rw-224-sw-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/coatnet_0_rw_224.sw_in1k/tree/6686c5427a459d5591f4c3bc72c22b2037cad39d
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio fastforks (commit `858bf2383`)
- Evidencia de licencia en timm: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
