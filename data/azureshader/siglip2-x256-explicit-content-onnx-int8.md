# azureshader/siglip2-x256-explicit-content-onnx-int8

## Resumen

`azureshader/siglip2-x256-explicit-content-onnx-int8` es una version cuantizada en formato ONNX con precision int8 del clasificador de imagenes `prithivMLmods/siglip2-x256-explicit-content`, basado en la arquitectura SigLIP 2 con resolucion de entrada de 256x256 pixeles. Lo publica el usuario azureshader y resuelve el problema de desplegar un clasificador de contenido explicito (NSFW) en CPU o entornos de recursos limitados, reduciendo las dependencias al runtime de ONNX en lugar de PyTorch.

El modelo recibe un tensor `pixel_values` de forma `(batch, 3, 256, 256)` en float32 y devuelve `logits` de forma `(batch, 5)` en float32, correspondientes a las etiquetas `Anime Picture`, `Hentai`, `Normal`, `Pornography` y `Enticing or Sensual`. Segun la model card, la cuantizacion dinamica de pesos QInt8 logra una aceleracion de aproximadamente 1,5x en CPU (64 ms frente a 100 ms por imagen) con una similitud coseno de logits de 0,9999 respecto al modelo original.

Es relevante ahora porque ofrece un artefacto ligero (el repositorio ocupa 0,1 GB) con licencia Apache 2.0, listo para usarse en pipelines de moderacion de imagenes mediante `onnxruntime`, sin necesidad de GPU ni de la pila de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (modelo base: prithivMLmods/siglip2-x256-explicit-content), tarea de clasificacion de imagenes con 5 clases |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision para clasificacion de imagen; entrada de 256x256 px) |
| Tipos de cuantizacion | int8 dinamico de pesos (QInt8, mediante `onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, no genera texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2 aplicada a clasificacion de imagenes, con tamano de entrada fijo de 256x256 pixeles. El modelo produce cinco logits por imagen, uno por cada etiqueta definida en `labels.json`: `Anime Picture`, `Hentai`, `Normal`, `Pornography` y `Enticing or Sensual`. La grafica de entrada es `pixel_values` en float32 de forma `(batch, 3, 256, 256)` y la salida es `logits` en float32 de forma `(batch, 5)`.

Sobre el modelo original no se han publicado en la informacion disponible datos concretos de regimen de entrenamiento (numero de tokens o imagenes, composicion del dataset, ni uso de RLHF o DPO). La innovacion tecnica de este artefacto concreto es la cuantizacion dinamica de pesos a int8 mediante `onnxruntime.quantization.quantize_dynamic`, que mantiene una similitud coseno de logits de 0,9999 respecto al modelo original y reporta una aceleracion aproximada de 1,5x en CPU (64 ms frente a 100 ms por imagen).

## Capacidades

- Clasificacion de imagenes en cinco categorias relacionadas con contenido explicito: `Anime Picture`, `Hentai`, `Normal`, `Pornography` y `Enticing or Sensual`.
- Inferencia por lotes: acepta un tensor `(batch, 3, 256, 256)` y devuelve `(batch, 5)`, lo que permite procesar varias imagenes en una sola ejecucion.
- Ejecucion en CPU mediante ONNX Runtime, con cuantizacion int8 de pesos para reducir el coste computacional.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- Capacidades multilingues: no aplicables ni disponibles; el modelo no procesa texto.
- Capacidad especial: filtrado automatizado de contenido NSFW sobre imagenes de 256x256 px.

## Casos de uso

- Moderacion previa de subidas de imagen en una plataforma: el modelo clasifica cada imagen en cinco categorias y permite bloquear automaticamente las que se etiqueten como `Pornography` o `Hentai` antes de almacenarla, ejecutandose en CPU sin GPU.
- Revision de colecciones de arte o manga: permite separar `Anime Picture` de `Hentai` y `Enticing or Sensual`, facilitando el etiquetado y la curacion de bibliotecas grandes por lotes.
- Filtrado en pipelines de scraping o ingest de datasets: al aceptar batches de imagenes, se puede integrar en un flujo de preprocesado que descarte contenido explicito antes de entrenar o publicar un conjunto de datos.
- Moderacion en foros y comentarios: al ejecutarse con ONNX Runtime en CPU y con un coste aproximado de 64 ms por imagen, es adecuado para servicios que no disponen de GPU dedicada.
- Clasificacion de galerias de usuario en servicios de almacenamiento: el modelo puntua cada imagen en las cinco etiquetas y permite aplicar politicas de visibilidad o avisos de contenido sensible.
- Control de calidad en herramientas de gestion de activos digitales: permite auditar lotes existentes y detectar imagenes mal etiquetadas segun la categoria `Normal` frente al resto.
- Despliegue en entornos de borde o contenedores ligeros: el repositorio de 0,1 GB y la ausencia de dependencia de PyTorch facilitan la inclusion en imagenes Docker pequenas con solo `onnxruntime`.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de imagenes. Los unicos datos de rendimiento publicados por el autor son:

| Metrica | Valor |
|---|---|
| Latencia por imagen en CPU (int8 ONNX) | ~64 ms |
| Latencia por imagen en CPU (PyTorch fp32) | ~100 ms |
| Aceleracion en CPU frente a PyTorch fp32 | ~1,5x |
| Similitud coseno de logits frente al modelo original | 0,9999 |

No se han publicado metricas de precision, recall, F1 ni AUC por clase en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto esta orientado a ejecucion en CPU y el modelo completo no requiere GPU.
- GPU recomendadas: no disponibles; al tratarse de un modelo int8 de 0,1 GB de repositorio, cualquier GPU con soporte ONNX Runtime puede ejecutarlo, aunque no se especifican modelos concretos.
- Encaje en GPU de consumo: previsiblemente si en cualquier GPU de consumo actual, dado el tamano del artefacto, aunque no hay datos publicados de latencia en GPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`) mediante la libreria declarada `onnxruntime`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imagenes de este tipo.
- Latencia y throughput: aproximadamente 64 ms por imagen en CPU segun el autor; no se publica throughput por lote ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| azureshader/siglip2-x256-explicit-content-onnx-int8 | Clasificador de imagenes NSFW (SigLIP 2, 256x256) | ONNX | int8 dinamico de pesos | ~0,1 GB | apache-2.0 | ~64 ms/imagen en CPU, similitud coseno 0,9999 |
| prithivMLmods/siglip2-x256-explicit-content | Clasificador de imagenes NSFW (SigLIP 2, 256x256) | no disponible | no disponible (fp32/bf16 segun el repo original) | no disponible | no disponible | Modelo base del que deriva esta version; ~100 ms/imagen en CPU segun la model card |

No se han identificado en la informacion proporcionada otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- El repositorio esta marcado con la etiqueta `not-for-all-audiences`; el modelo clasifica contenido sexualmente explicito y su uso debe cumplir las politicas de la plataforma y la legislacion aplicable.
- Riesgo de falsos positivos y falsos negativos: no se publican metricas de precision ni recall por clase, por lo que el umbral de decision debe calibrarse con datos propios.
- La etiqueta `Enticing or Sensual` es subjetiva y puede generar clasificaciones discutibles en imagenes no explicitas.
- Entrada fija de 256x256 px: las imagenes deben redimensionarse, lo que puede degradar la deteccion en imagenes de alta resolucion con detalles pequenos.
- No procesa texto ni contexto: solo clasifica la imagen; no admite prompts ni instrucciones.
- No hay informacion sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento original.
- Licencia Apache 2.0 en el artefacto publicado, pero no se especifica la licencia ni las condiciones del modelo base `prithivMLmods/siglip2-x256-explicit-content` en la informacion disponible; conviene verificarla antes de un uso comercial.
- La cuantizacion int8 dinamica de pesos introduce una pequena deriva en los logits (similitud coseno 0,9999), aceptable en la mayoria de casos pero no identica al modelo original.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azureshader/siglip2-x256-explicit-content-onnx-int8
- Modelo base: https://huggingface.co/prithivMLmods/siglip2-x256-explicit-content
