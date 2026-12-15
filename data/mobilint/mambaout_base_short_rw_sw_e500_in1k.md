# mobilint/mambaout_base_short_rw_sw_e500_in1k

## Resumen

`mobilint/mambaout_base_short_rw_sw_e500_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura MambaOut, publicado por Mobilint como un checkpoint compilado para su toolchain de despliegue en hardware propietario (formato MXQv7, dispositivo `aries-rb`). El modelo procede del checkpoint original de `timm` (`mambaout_base_short_rw.sw_e500_in1k`), entrenado sobre ImageNet-1k durante 500 epocas, y ha sido empaquetado y verificado por Mobilint para inferencia en sus aceleradores.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino una version compilada y validada de un clasificador de imagen de tamano base (~44 millones de parametros, segun la arquitectura MambaOut-Base de la familia timm) que alcanza un 84,77 % de top-1 en ImageNet con 50.000 muestras de validacion. El checkpoint se distribuye bajo licencia Apache-2.0 y ocupa aproximadamente 95,5 MB (95.559.648 bytes), lo que lo hace adecuado para despliegue en dispositivos con recursos limitados.

El modelo no es un modelo generativo ni multimodal: es un clasificador de imagenes puro (pipeline `image-classification`) que devuelve probabilidades sobre las 1.000 clases de ImageNet. Su interes practico esta en la integracion con el runtime de Mobilint y en la posibilidad de usarlo como componente de vision en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (familia de clasificadores de imagen de timm, variante base con atencion global en las ultimas etapas) |
| Parametros totales | no disponible en la informacion proporcionada (la variante MambaOut-Base de timm tiene ~44,3 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | Apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el checkpoint upstream de timm esta en safetensors/PyTorch |

## Arquitectura y entrenamiento

MambaOut es una familia de modelos de vision propuesta en el articulo "MambaOut: Do We Really Need Mamba for Vision?" (Yu y Wang, 2024), que investiga si los bloques de espacio de estado (SSM) tipo Mamba aportan ventajas reales frente a bloques de atencion o convolucion en tareas de clasificacion de imagen. La conclusion del trabajo es que, para clasificacion, una arquitectura basada en bloques de atencion con un diseno hibrido sencillo iguala o supera a los modelos Mamba de vision. La variante `base_short_rw_sw` corresponde a un MambaOut-Base con atencion global en las etapas finales, entrenado con recetas de aumento de datos y regularizacion de timm (`rw` = random erasing/weight decay config, `sw` = schedule de pesos) durante 500 epocas sobre ImageNet-1k.

El checkpoint distribuido por Mobilint no incluye informacion sobre el proceso de entrenamiento mas alla de la fuente timm y el dataset ImageNet-1k. No se documenta en la informacion disponible si hubo destilacion, recorte de canales, calibracion de cuantizacion ni ajuste fino posterior. El proceso de publicacion de Mobilint consiste en compilar el checkpoint original al formato MXQv7, ejecutar una verificacion de release (release 1.5.1, run `20261205T111608Z-2c4f148d`, toolchain `2ce0bc8a4676`) y medir la precision resultante frente a la del modelo original, con una retencion de top-1 del 99,92 %.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k, con salida de probabilidades por clase.
- Inferencia en hardware Mobilint `aries-rb` mediante el runtime `mobilint` y el formato MXQv7.
- Soporte de cuatro modos de ejecucion del core: `single`, `multi`, `global4` y `global8`, que permiten distintos esquemas de paralelismo o agrupacion de operaciones segun el dispositivo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modo thinking: es un clasificador de vision puro.
- No incluye cabecera de deteccion, segmentacion ni vision-lenguaje; solo la cabeza de clasificacion de 1.000 clases.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con acelerador Mobilint: el checkpoint en MXQv7 esta compilado para `aries-rb` y permite ejecutar inferencia de clasificacion a baja latencia en hardware dedicado, sin necesidad de GPU de servidor.
- Filtrado y moderacion de contenido visual: como clasificador ImageNet puede usarse como primera etapa para etiquetar imagenes subidas por usuarios y derivar a revision humana las categorias sensibles, aprovechando su tamano reducido (~95 MB).
- Etiquetado automatico de catalogos de producto: clasificacion de imagenes de inventario en las 1.000 categorias de ImageNet como preetiquetado para revision posterior o para entrenar un clasificador especifico por transferencia de aprendizaje.
- Componente de vision en pipelines de robotica o vision industrial: clasificacion de piezas, estados o escenas en tiempo real sobre hardware embebido, donde el modelo actua como extractor de caracteristicas o clasificador de bajo coste.
- Benchmark de referencia para validar el toolchain de Mobilint: el modelo sirve como caso de prueba reproducible (top-1 0,8477 sobre 50.000 muestras) para verificar que una nueva version del runtime o del compilador no degrada la precision.
- Base para transferencia de aprendizaje en dominios especificos: al ser un checkpoint Apache-2.0 de timm, puede descargarse el original y ajustarse con datos propios para tareas de clasificacion mas alla de ImageNet.
- Investigacion comparativa sobre arquitecturas de vision: util para reproducir resultados de MambaOut frente a ViT, ConvNeXt o Mamba de vision en condiciones controladas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,8477 (84,77 %) | Medido en release check 1.5.1, run `20261205T111608Z-2c4f148d` |
| ImageNet-1k (retencion) | Retencion de top-1 | 99,92 % | Precision respecto al checkpoint original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 95.559.648 bytes (~91 MiB) en formato MXQv7; el consumo en memoria del acelerador depende del modo (`single`, `multi`, `global4`, `global8`) y no se documenta.
- GPU recomendadas: no disponible. El modelo esta compilado para el dispositivo `aries-rb` de Mobilint, no para GPU generica.
- Cabe en consumer GPU: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA. Para GPU convencional habria que usar el checkpoint original de timm en PyTorch/safetensors.
- Opciones de despliegue: runtime `mobilint` con el formato MXQv7 sobre `aries-rb`; para el checkpoint upstream de timm, inferencia estandar con PyTorch o exportacion a ONNX (el tag `onnx` aparece en el repositorio, aunque no se detalla el artefacto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mambaout_base_short_rw_sw_e500_in1k (Mobilint) | no disponible (~44 M en timm, no confirmado) | Clasificacion de imagen | 0,8477 (medido por Mobilint) | Apache-2.0 | Hugging Face, formato MXQv7 |
| mambaout_base_short_rw.sw_e500_in1k (timm) | ~44 M (segun arquitectura timm, no confirmado en la ficha) | Clasificacion de imagen | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt-Base (timm) | ~89 M | Clasificacion de imagen | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| ViT-Base/16 (timm) | ~86 M | Clasificacion de imagen | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos comparativos de rendimiento de los modelos alternativos en la informacion proporcionada; la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Es un clasificador de ImageNet-1k: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural. Cualquier uso fuera de clasificacion de imagen en las 1.000 clases requiere reentrenamiento o transferencia.
- Sesgos conocidos: los derivados de ImageNet-1k (sesgo hacia categorias sobrerrepresentadas, etiquetas ruidosas y sesgos geograficos y culturales del dataset). No se documenta ningun analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de confianza excesiva: el modelo siempre asigna una de las 1.000 clases, incluso ante imagenes fuera de distribucion, por lo que conviene aplicar umbrales de confianza o deteccion de OOD.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia. El codigo de timm es Apache-2.0. Los terminos del dataset ImageNet-1k no se registraron en el onboarding, por lo que el uso comercial del modelo entrenado con ese dataset debe evaluarse por separado.
- Caveat de produccion: el formato MXQv7 solo es ejecutable con el runtime de Mobilint sobre hardware `aries-rb`; no hay soporte documentado para GPU generica ni para CPU. La retencion de precision del 99,92 % indica una perdida minima, pero no se documenta el impacto en latencia ni en consumo energetico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/mambaout_base_short_rw_sw_e500_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/mambaout_base_short_rw.sw_e500_in1k
- Repositorio de timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_base_short_rw_sw_e500_in1k
