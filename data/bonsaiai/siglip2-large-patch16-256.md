# bonsaiai/siglip2-large-patch16-256

## Resumen

`bonsaiai/siglip2-large-patch16-256` es una conversion cuantizada del modelo `google/siglip2-large-patch16-256` de Google, empaquetada por el proyecto bonsaiai para ejecutarse directamente sobre aceleradores NPU (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon) sin necesidad de compilar ni convertir los pesos en la maquina del usuario. SigLIP 2 es una familia de modelos de vision-lenguaje de tipo contrastivo (dual encoder), orientada a tareas de clasificacion de imagenes zero-shot, retrieval imagen-texto y generacion de embeddings multimodales.

El modelo base tiene 880 millones de parametros y procesa imagenes a resolucion 256 x 256 con parches de 16 x 16. Esta version no es un modelo de transformers ni un GGUF generico de llama.cpp: los archivos solo funcionan con el runtime bonsaiai y el `config.json` del repositorio es la lista de artefactos que contiene, no una configuracion de transformers. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia practica radica en que permite desplegar un clasificador zero-shot de calidad en portatiles con NPU integrada (Ryzen AI, Mac con Neural Engine, Snapdragon X) con un consumo de memoria de entre 1 y 1,7 GB y descargas de entre 0,97 y 1,85 GB segun la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder contrastivo (SigLIP 2), vision transformer ViT-L con patch 16 y encoder de texto |
| Parametros totales | 880.477.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion/embedding, no generativo) |
| Tipos de cuantizacion | Exportaciones cuantizadas especificas por NPU (IRON para AMD XDNA2, Core AI para Apple, QNN v73/v81 y ggml-hexagon para Qualcomm); no se detalla el esquema numerico exacto |
| Idiomas soportados | No disponible (el encoder de texto de SigLIP 2 es multilingue en el modelo base, pero no se especifica en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas propietarias del runtime bonsaiai: `amd-xdna2`, `coreai`, `coreai-<chip>`, `qnn-v73`, `qnn-v81`, `ggml-hexagon` (GGUF) |
| Resolucion de imagen | 256 x 256, patch 16 |
| Tamano del repositorio | 7.1 GB |
| Libreria / runtime | bonsaiai |

## Arquitectura y entrenamiento

SigLIP 2 es un modelo de doble torre (imagen y texto) entrenado con una funcion de perdida sigmoide sobre pares imagen-texto, en lugar de la softmax contrastiva clasica de CLIP. El encoder visual es un ViT-Large con parches de 16 x 16 y entrada de 256 x 256; el encoder de texto procesa las etiquetas o descripciones. La salida son embeddings normalizados en un espacio comun que permite calcular similitudes coseno para clasificacion zero-shot y retrieval.

Esta ficha no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO, ya que la model card remite al repositorio de Google para esos detalles. La innovacion tecnica de esta version concreta es el empaquetado: cada carpeta contiene los contextos ya compilados para el driver de la NPU correspondiente (por ejemplo, `qnn-v73` y `qnn-v81` para Hexagon), de modo que la maquina no descarga el checkpoint original ni compila nada en tiempo de ejecucion. En Apple, la carpeta `coreai` se compila la primera vez en el Mac, mientras que `coreai-<chip>` ofrece compilacion anticipada por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).

## Capacidades

- Clasificacion de imagenes zero-shot: asigna una imagen a un conjunto arbitrario de etiquetas textuales sin entrenamiento adicional.
- Generacion de embeddings de imagen y de texto en un espacio compartido para busqueda y recuperacion.
- Retrieval imagen-texto y texto-imagen mediante similitud coseno.
- Procesamiento de imagenes a 256 x 256 con parches de 16 x 16.
- Ejecucion en NPU sin conversion previa por parte del usuario, con descarga selectiva del artefacto que corresponde al hardware.
- Soporte de multiples backends de aceleracion: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (macOS 27 o superior), Qualcomm Hexagon (Snapdragon X y X2) y ggml-hexagon.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en aplicaciones de escritorio: un usuario define sus propias etiquetas y el modelo asigna cada imagen a la mas probable, ejecutandose en la NPU del portatil con 1-1,7 GB de memoria.
- Organizacion y etiquetado de bibliotecas fotograficas locales: se generan embeddings de las imagenes y se buscan por descripcion textual sin enviar datos a la nube.
- Moderacion de contenido visual en el dispositivo: comparacion de imagenes contra un conjunto de etiquetas de politica (por ejemplo, categorias de riesgo) con latencia baja al correr en NPU.
- Filtrado previo en pipelines de datos de entrenamiento: clasificacion rapida de imagenes para descartar o agrupar segun criterios textuales antes de un procesamiento mas costoso.
- Busqueda visual en catalogos de producto: indexacion de imagenes de inventario con embeddings y recuperacion por consulta en lenguaje natural.
- Accesibilidad en aplicaciones moviles o de escritorio: descripcion de escenas mediante etiquetas predefinidas generadas en local, sin conexion.
- Verificacion de similitud entre imagenes: comparacion de embeddings para deteccion de duplicados o imagenes casi identicas en un archivo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de `google/siglip2-large-patch16-256` para los datos de rendimiento del modelo base.

## Requisitos de hardware

- Memoria en ejecucion segun plataforma: 1,7 GB en AMD Ryzen AI NPU (XDNA2), 1,1 GB en Apple Neural Engine, 1 GB en Qualcomm Hexagon (tanto via QNN como via ggml-hexagon).
- Descarga por plataforma: 1,85 GB en AMD XDNA2, 1,78 GB en Apple Core AI, 0,97 GB en Qualcomm Hexagon.
- Memoria minima de la maquina que el runtime contempla: 16 GB en todas las plataformas listadas.
- GPUs compatibles: no se indica soporte de GPU dedicada (A100, H100, RTX 4090); el modelo esta empaquetado exclusivamente para NPU.
- Plataformas y sistemas operativos: AMD XDNA2 en Linux (verificado) y Windows mediante XRT (no verificado aun); Apple Neural Engine en macOS 27 o superior; Qualcomm Hexagon en Windows on Arm.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-image label -m siglip2-large-patch16-256`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato y despliegue |
|---|---|---|---|---|
| bonsaiai/siglip2-large-patch16-256 | 880 M | Imagen 256 x 256, patch 16 | Apache 2.0 | Artefactos NPU propietarios, solo runtime bonsaiai |
| google/siglip2-large-patch16-256 | 880 M | Imagen 256 x 256, patch 16 | Apache 2.0 | Pesos originales para transformers |
| SigLIP 2 Base (google/siglip2-base-patch16-256) | No disponible en esta ficha | Imagen 256 x 256 | Apache 2.0 | Pesos originales para transformers |

La diferencia principal frente al modelo original de Google no esta en la arquitectura ni en los parametros, sino en el formato de despliegue: esta version prioriza la ejecucion en NPU con descargas reducidas, a cambio de perder compatibilidad con el ecosistema transformers y con GPUs dedicadas. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el runtime bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, y el `config.json` incluido no es una configuracion de transformers.
- No es un modelo generativo: no puede responder preguntas en texto libre ni generar descripciones; solo produce etiquetas, puntuaciones de similitud y embeddings.
- Requiere hardware NPU especifico (AMD XDNA2, Apple Neural Engine con macOS 27 o superior, Qualcomm Hexagon en Windows on Arm); no hay soporte documentado para GPU dedicada.
- El soporte en Windows para AMD XDNA2 mediante XRT no estaba verificado en el momento de publicar la model card.
- La resolucion de entrada esta fija en 256 x 256 con parches de 16 x 16; imagenes de mayor resolucion deben redimensionarse.
- No se detallan sesgos conocidos ni tasas de error en la informacion disponible; al ser un modelo contrastivo, puede fallar en etiquetas ambiguas o muy cercanas semanticamente.
- La licencia Apache 2.0 permite uso comercial, pero los artefactos derivados deben mantener la misma licencia.
- El repositorio ocupa 7.1 GB en total, aunque cada maquina descarga solo la carpeta correspondiente a su NPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/siglip2-large-patch16-256
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-256
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
