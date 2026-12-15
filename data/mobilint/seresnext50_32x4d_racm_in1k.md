# mobilint/seresnext50_32x4d_racm_in1k

## Resumen

`mobilint/seresnext50_32x4d_racm_in1k` es un paquete de inferencia en formato MXQv7 del clasificador de imagenes SE-ResNeXt-50 (32x4d) con atencion por canales (RACM) preentrenado en ImageNet-1k. Lo publica mobilint, empresa especializada en aceleradores de IA, y deriva del checkpoint original de la libreria `timm` (`seresnext50_32x4d.racm_in1k`). No es un modelo de lenguaje: es una red convolucional para clasificacion de imagenes en 1.000 clases.

La relevancia de esta ficha radica en que el artefacto no contiene pesos en safetensors ni GGUF, sino un binario MXQ de 73.809.857 bytes (unos 70,4 MiB) compilado para el runtime `mblt` y el acelerador ARIES-RB de mobilint, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`). El modelo card reporta una precision top-1 de 0,82 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,77 % respecto al checkpoint de referencia.

Se trata, por tanto, de un artefacto de despliegue orientado a produccion en hardware especifico, no de un modelo entrenable o portable a cualquier stack. Su licencia declarada es Apache-2.0 y el repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SE-ResNeXt-50 (32x4d) con atencion por canales RACM (tipo ResNeXt con Squeeze-and-Excitation) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos de ejecucion `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de las 1.000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (binario para runtime `mblt`), 73.809.857 bytes, SHA-256 `69dc833040db7b786de22fc2fb019437c6e4737b1afd8bf7eb97f790dd9f921f` |
| Entrada | imagen RGB, 224x224 (estandar de los checkpoints `_in1k` de timm; no se explicita en la informacion) |
| Salida | vector de 1.000 logits (clases ImageNet-1k) |
| Pipeline | `image-classification` |

## Arquitectura y entrenamiento

La red es una SE-ResNeXt-50 con factor de cardinalidad 32 y anchura 4d, es decir, un ResNeXt-50 con bloques de 32 grupos y 4 canales por grupo, al que se anaden modulos Squeeze-and-Excitation que recalibran los canales de forma adaptativa. La variante `racm` (ResNeXt-Attention Channel Module) incorpora un modulo de atencion por canales adicional en la arquitectura original de `timm`. El modelo opera sobre imagenes de 224x224 y produce 1.000 clases.

El entrenamiento se realizo sobre ImageNet-1k segun el model card. No se detallan en la informacion proporcionada el numero de epocas, el esquema de aumento de datos, la funcion de perdida, el optimizador ni si hubo tecnicas de destilacion o recorte. El paquete MXQv7 se genero con la toolchain `2ce0bc8a4676` y la release check 1.5.1 (run `20261205T111608Z-e572c634`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`, que corresponden a distintas estrategias de reparto de la carga computacional en el acelerador ARIES-RB.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (top-1 y top-5).
- Extraccion de caracteristicas visuales de nivel intermedio y alto, utilizable como backbone congelado para tareas descendentes.
- Inferencia optimizada para el acelerador ARIES-RB de mobilint mediante el runtime `mblt`, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes, modo pensamiento, vision generativa ni audio.
- No es multilingue en sentido estricto: las etiquetas de salida son las 1.000 clases de ImageNet en ingles.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware ARIES-RB: el modelo se carga como MXQv7 y se invoca a traves del runtime `mblt`; los modos `single` y `multi` permiten elegir entre latencia minima y mayor throughput segun la carga.
- Filtrado previo en pipelines de vision: usar la salida top-1/top-5 para descartar imagenes no relevantes antes de pasar a un modelo mayor (deteccion, segmentacion, OCR), reduciendo coste computacional.
- Moderacion de contenido basica: clasificar imagenes en categorias amplias de ImageNet para marcar contenido potencialmente sensible antes de una revision humana.
- Etiquetado automatico de conjuntos de datos: preanotar imagenes con las 1.000 clases para acelerar la curaccion de datasets internos, con revision posterior.
- Backbone congelado para tareas descendentes: extraer embeddings de la penultima capa y entrenar cabezas ligeras para clasificacion de dominio especifico (defectos industriales, especies, productos).
- Clasificacion en el borde (edge): el tamano de 70,4 MiB y la compilacion para ARIES-RB permiten desplegar el modelo en dispositivos con recursos limitados sin depender de la nube.
- Recuperacion de imagenes por similitud: usar los embeddings extraidos para construir indices vectoriales y busqueda por contenido visual.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| Top-1 accuracy | 0,82 | ImageNet-1k (50.000 muestras de validacion) | `imagenet/imagenet-top1@1` |
| Retencion top-1 | 99,77 % | respecto al checkpoint de referencia | release check 1.5.1 |

Datos de la release check 1.5.1 (run `20261205T111608Z-e572c634`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5, latencia ni throughput.

## Requisitos de hardware

- El artefacto esta compilado en MXQv7 para el runtime `mblt` y el acelerador ARIES-RB de mobilint; no se distribuyen pesos en safetensors ni GGUF, por lo que no es ejecutable directamente en GPUs convencionales con PyTorch, vLLM, llama.cpp, Ollama o TGI.
- VRAM estimada: no disponible. El binario ocupa 73.809.857 bytes (unos 70,4 MiB), lo que da una cota inferior del espacio de memoria necesario para los pesos.
- GPU recomendadas: no aplica; el destino es el acelerador ARIES-RB. No se documenta soporte para A100, H100, RTX 4090 ni otras GPUs consumer.
- Opciones de despliegue: runtime `mblt` con los modos `single`, `multi`, `global4` y `global8`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `mobilint/seresnext50_32x4d_racm_in1k` | no disponible | imagen 224x224, 1.000 clases | top-1 0,82 en ImageNet-1k | Apache-2.0 | MXQv7 (runtime `mblt`) |
| `timm/seresnext50_32x4d.racm_in1k` | no disponible | imagen 224x224, 1.000 clases | checkpoint de referencia (retencion 99,77 % respecto a el) | Apache-2.0 | safetensors / PyTorch |
| Otras variantes SE-ResNeXt-50 de `timm` | no disponible | imagen 224x224, 1.000 clases | no disponible en la informacion | Apache-2.0 | safetensors / PyTorch |

La comparativa se limita al checkpoint upstream de `timm`, del que deriva este paquete. No se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar con ResNet-50, EfficientNet u otras familias.

## Limitaciones y advertencias

- El artefacto solo es ejecutable con el runtime `mblt` y el acelerador ARIES-RB; no hay pesos en safetensors, GGUF ni ONNX en este repositorio, pese a que la etiqueta `onnx` aparece en los tags.
- La precision top-1 de 0,82 procede de una unica release check interna; no se ha contrastado con evaluaciones independientes.
- El modelo esta entrenado exclusivamente en ImageNet-1k: su vocabulario de salida se limita a 1.000 clases y no cubre dominios fuera de esa taxonomia.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de la arquitectura original de `timm`; no se documentan analisis de sesgo ni de robustez.
- La licencia Apache-2.0 se declara para el checkpoint, pero el model card advierte de que los terminos del dataset de entrenamiento (ImageNet-1k) no se verificaron en el onboarding; conviene revisar las condiciones de uso de ImageNet-1k para uso comercial.
- No se documentan requisitos de version del runtime `mblt`, ni compatibilidad con versiones futuras del acelerador ARIES-RB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext50_32x4d_racm_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/seresnext50_32x4d.racm_in1k/blob/bd177a1b5fae627fa96737365dc89f840a9bfa8c/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext50_32x4d_racm_in1k
