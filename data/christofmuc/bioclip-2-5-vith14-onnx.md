# christofmuc/bioclip-2.5-vith14-onnx

## Resumen

christofmuc/bioclip-2.5-vith14-onnx es una conversion comunitaria a formato ONNX del modelo BioCLIP 2.5 Huge (ViT-H/14) de Imageomics, disenado para extraccion de caracteristicas de imagen y clasificacion de especies. El modelo original combina un encoder de vision ViT-H/14 con embeddings de texto alineados, orientado a tareas de imagen y biodiversidad, y esta version ONNX facilita su despliegue en ONNX Runtime con latencias menores que la implementacion en PyTorch.

La relevancia de esta publicacion radica en la optimizacion de inferencia: segun la model card, ONNX Runtime FP32 reduce la latencia a 33,0 ms frente a 59,4-60,0 ms en PyTorch FP32, y la variante FP16 llega a 21,0 ms en una RTX 5090 con lotes de siete imagenes. El repositorio ocupa 3,8 GB e incluye unicamente el encoder de imagen y la configuracion de preprocesado, por lo que la clasificacion de especies requiere embeddings de etiquetas compatibles y la escala logit del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H/14 (Vision Transformer, capa 14) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, entrada fija de 224 x 224) |
| Tipos de cuantizacion | FP32 y FP16 (opset 17) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder.weights` en FP32; `encoder.onnx` en FP16) |

Especificaciones adicionales del conversion package:

| Parametro | Valor |
|---|---|
| Entrada | `image`, RGB NCHW `[N, 3, 224, 224]`, batch dinamico |
| Salida | `embedding`, vector L2-normalizado `[N, 1024]` |
| Preprocesado | Resize del lado corto a 224 (bicubica), center crop 224 x 224, escala [0,1], normalizacion segun `open_clip_config.json` |
| Revision upstream | `6e3d04e3d6522012c88181085c5ae666e14c45cd` |

## Arquitectura y entrenamiento

La arquitectura subyacente es ViT-H/14, un Vision Transformer con parches de 14 x 14 pixeles, correspondiente al modelo base imageomics/bioclip-2.5-vith14. Esta release no entrena ni ajusta el modelo: es una conversion comunitaria que exporta el encoder de imagen a ONNX con opset 17, dimension de batch dinamica y dos variantes de precision (FP32 y FP16). El modelo original esta orientado a representaciones conjuntas imagen-texto para clasificacion de especies; la salida del encoder es un vector de 1024 dimensiones por imagen.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas) no estan recogidos en la informacion disponible de esta conversion; la model card remite a la model card original de Imageomics para las citas y los detalles completos de entrenamiento. La innovacion principal de esta release es de despliegue: la exportacion mantiene dimension de batch dinamica y reduce la latencia de inferencia frente a PyTorch, segun las mediciones de la propia model card.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings L2-normalizados de 1024 dimensiones a partir de imagenes RGB de 224 x 224.
- Clasificacion de especies y biodiversidad, siempre que se disponga de los embeddings de etiquetas compatibles y de la escala logit del modelo original.
- Procesamiento por lotes con dimension de batch dinamica.
- Inferencia optimizada en ONNX Runtime con variantes FP32 y FP16.
- No incluye capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, audio ni vision generativa.
- El paquete no incorpora el encoder de texto: solo el encoder de imagen y la configuracion de preprocesado.

## Casos de uso

- Clasificacion de fauna salvaje por imagen: extraer el embedding de una fotografia con el encoder ONNX y compararlo contra embeddings de etiquetas de especies previamente generados con el modelo original; la salida de 1024 dimensiones permite recuperar la especie mas proxima por similitud coseno.
- Sistemas de monitorizacion de camaras trampa: el procesamiento por lotes con batch dinamico permite procesar en tiempo casi real secuencias de imagenes de camaras de campo y filtrar detecciones para revision.
- Busqueda visual en catalogos biologicos: indexar millones de imagenes mediante embeddings y recuperar imagenes similares por vecino mas cercano en bases vectoriales, sin necesidad de reentrenar el modelo.
- Agrupamiento no supervisado de imagenes de campo: usar los vectores de 1024 dimensiones como entrada para tecnicas de clustering que ayuden a descubrir especies o sesiones de captura no etiquetadas.
- Despliegue en entornos con ONNX Runtime: la reduccion de latencia (33,0 ms FP32 y 21,0 ms FP16 en RTX 5090 segun la model card) es adecuada para pipelines que ya utilizan ONNX Runtime y quieren evitar la dependencia de PyTorch en produccion.
- Validacion de pipelines de datos: usar el encoder para comprobar la consistencia de preprocesados y embeddings entre versiones del modelo o entre backends PyTorch y ONNX.

## Benchmarks y rendimiento

La model card publica una medicion de acuerdo de conversion, no de precision de clasificacion de especies: siete fotografias de fauna, lote de siete, RTX 5090, CUDA, PyTorch 2.11.0+cu128 y ONNX Runtime 1.22.0, diez iteraciones cronometradas tras tres calentamientos, sin contar carga del modelo ni preprocesado. En todas las imagenes el top cinco ordenado coincidio entre PyTorch y ambas variantes ONNX usando los mismos embeddings de etiquetas de aves en cache.

| Backend | Latencia por lote |
|---|---|
| PyTorch FP32 | 59,4-60,0 ms |
| ONNX Runtime FP32 | 33,0 ms |
| ONNX Runtime FP16 | 21,0 ms |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La propia model card advierte de que esta medicion no mide la precision en la clasificacion de especies y que se basa en una muestra pequena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,8 GB e incluye ambas variantes FP32 y FP16. Una ViT-H/14 completa en FP32 ronda varios gigabytes, por lo que se recomienda consultar el tamano de `fp32/encoder.onnx` + `fp32/encoder.weights` o usar la variante FP16.
- GPU recomendadas: RTX 5090 (probada en la model card); no se documentan pruebas con A100, H100 u otras GPU.
- Consumer GPU: no se indica compatibilidad explicita con GPU de consumo inferiores; la variante FP16 reduce a la mitad el peso de los parametros frente a FP32 y puede facilitar el despliegue en tarjetas con menos VRAM.
- Opciones de despliegue: ONNX Runtime (CUDA en la medicion de la model card); el repo no documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este encoder de vision.
- Latencia y throughput: 33,0 ms por lote de siete imagenes en FP32 y 21,0 ms en FP16 sobre RTX 5090; no se reporta throughput por segundo ni latencia en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| christofmuc/bioclip-2.5-vith14-onnx | ViT-H/14 en ONNX | Entrada 224 x 224, batch dinamico | 33,0 ms FP32 / 21,0 ms FP16 (RTX 5090, lote 7) | MIT | Hugging Face |
| imageomics/bioclip-2.5-vith14 (original) | ViT-H/14 en PyTorch | Entrada 224 x 224 | 59,4-60,0 ms FP32 (RTX 5090, lote 7) | MIT | Hugging Face |

No se dispone de informacion sobre otros modelos comparables en la misma categoria dentro de la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Esta release contiene solo el encoder de imagen y la configuracion de preprocesado: no incluye encoder de texto, embeddings de etiquetas ni escala logit, de modo que no es autocontenida para clasificacion de especies.
- La medicion de rendimiento de la model card mide acuerdo de conversion, no precision; no debe interpretarse como una evaluacion de calidad clasificatoria.
- La muestra del benchmark es muy pequena (siete imagenes) y los datos de prueba (fotografias y embeddings de etiquetas) no se incluyen en el repositorio, por lo que los resultados no son reproducibles con los archivos publicados.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; al tratarse de un encoder de vision, no aplican las advertencias habituales de modelos generativos de texto.
- Licencia MIT con los avisos de MIT del modelo original incluidos en `LICENSE`; se recomienda revisar la model card original de Imageomics para condiciones y citas de atribucion.
- Repositorio sin descargas ni likes en el momento de la consulta y creado el 2026-12-24; es una conversion reciente y no validada por la comunidad.
- La normalizacion depende de los valores RGB de `open_clip_config.json`; alterar el preprocesado invalida la comparabilidad de los embeddings.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/christofmuc/bioclip-2.5-vith14-onnx
- Modelo original: https://huggingface.co/imageomics/bioclip-2.5-vith14
- Carpeta de benchmarks (referenciada en la model card): `benchmarks/` dentro del repositorio
- Configuracion de preprocesado: `open_clip_config.json` dentro del repositorio
