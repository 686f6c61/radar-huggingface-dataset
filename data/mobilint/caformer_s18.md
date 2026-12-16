# mobilint/CAFormer_S18

## Resumen

CAFormer_S18 es una versión cuantizada y compilada del modelo de clasificación de imágenes CAFormer-S18 de `timm` (PyTorch Image Models), publicada por Mobilint en formato MXQv7 para su despliegue en aceleradores de la compañía (referenciados como Aries-RB). El modelo original es una red neuronal híbrida que combina bloques de atención con bloques convolucionales en una arquitectura por etapas, preentrenada en ImageNet-1k con el esquema de entrenamiento SAIL (`timm/caformer_s18.sail_in1k`).

El paquete publicado no contiene pesos en safetensors ni GGUF, sino un artefacto MXQ de 38.766.704 bytes (unos 37 MB) verificado mediante un release check de la versión 1.5.1 del toolchain de Mobilint. Sobre el conjunto de validación completo de ImageNet (50.000 muestras) alcanza un top-1 de 0,83034, con una retención del 99,24 % respecto al modelo de referencia sin cuantizar.

Su relevancia es acotada pero clara: sirve como referencia reproducible de cuantización y compilación para el ecosistema Mobilint, con hashes y protocolo de evaluación documentados, y permite a desarrolladores que trabajen con esos aceleradores disponer de un backbone de visión ya validado en lugar de compilar el modelo por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAFormer (híbrido convolucional + atención, por etapas); variante S18 del backbone de `timm` |
| Parametros totales | No disponible en la información proporcionada (el artefacto MXQ ocupa 38.766.704 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización incluida en el formato MXQv7; niveles concretos no disponibles |
| Idiomas soportados | No disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto de Mobilint); el modelo base está en el formato de `timm` |
| Tamano del repositorio | 0,4 GB |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Libreria | `mobilint` |

## Arquitectura y entrenamiento

CAFormer-S18 pertenece a la familia CAFormer de MetaFormer, en la que cada etapa del backbone combina atención y convolución dentro de un bloque MetaFormer estándar: las dos primeras etapas usan bloques convolucionales y las dos últimas usan atención, lo que reduce el coste cuadrático de la atención sobre resoluciones altas manteniendo capacidad de modelado global. La variante S18 corresponde a la configuración pequeña de la familia (profundidades y anchuras reducidas respecto a S36 y B36), pensada para clasificación de imágenes en ImageNet-1k.

El modelo base `timm/caformer_s18.sail_in1k` fue entrenado con el procedimiento SAIL de `timm` sobre ImageNet-1k. La información disponible no detalla el número de tokens, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO, algo que en cualquier caso no aplica a un clasificador de imágenes. La contribución de Mobilint es la conversión a MXQv7 con cuantización y compilación para sus aceleradores, verificada con el release check 1.5.1 (run `20261205T091500Z-85c65b2a`, toolchain `2ce0bc8a4676`), que reporta una retención del 99,24 % en top-1 frente al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,83034 sobre las 50.000 muestras de validación).
- Extracción de características visuales como backbone, al ser un modelo de la familia CAFormer de `timm`.
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Inferencia cuantizada y compilada en formato MXQv7 con integridad verificable mediante SHA-256.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un clasificador de imágenes.
- No se documentan modos de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Mobilint: el artefacto MXQv7 está compilado y verificado para el runtime `mobilint`, por lo que puede desplegarse directamente sin pasar por el proceso de conversión y validación.
- Etiquetado automático de catálogos de producto: con un top-1 de 0,83034 en ImageNet, el modelo asigna categorías a imágenes de inventario en lotes, usando los modos `multi`, `global4` o `global8` para procesar varias imágenes por pasada según el acelerador disponible.
- Filtrado y moderación de contenido en el borde: al ocupar 38,7 MB el artefacto compilado, cabe en dispositivos con memoria limitada y permite descartar o priorizar imágenes antes de enviarlas a un modelo mayor.
- Backbone para tareas visuales derivadas: al proceder de `timm/caformer_s18.sail_in1k`, sus características pueden reutilizarse como base para clasificación fine-tuned en dominios específicos, aunque en ese caso conviene partir de los pesos originales de `timm` y no del artefacto MXQ.
- Verificación de pipelines de cuantización: el repositorio incluye hashes, run_id, toolchain_hash y protocolo de evaluación, lo que lo convierte en una referencia reproducible para comparar el impacto de la cuantización en precisión (retención del 99,24 %).
- Control de calidad en líneas de inspección visual: clasificación rápida de imágenes de cámara para detectar categorías esperadas o anomalías, siempre que las clases de interés estén cubiertas por ImageNet-1k o se haya hecho fine-tuning previo.
- Benchmark de rendimiento de aceleradores: útil para medir latencia y throughput de los modos `single`, `multi`, `global4` y `global8` sobre un modelo de tamaño moderado y precisión conocida.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,83034 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T091500Z-85c65b2a`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención de top-1 | 99,2446 % | 50.000 muestras de validación | Respecto al modelo de referencia sin cuantizar |

No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos en este repositorio.

## Requisitos de hardware

- El artefacto MXQv7 ocupa 38.766.704 bytes (aproximadamente 37 MB), por lo que el peso en memoria es muy reducido.
- La ejecución está pensada para aceleradores Mobilint (etiqueta `aries-rb`); no se documenta soporte para GPU convencionales en la información disponible.
- No se dispone de datos sobre VRAM necesaria en GPU NVIDIA (A100, H100, RTX 4090) ni sobre si el modelo cabe en GPU de consumo, porque el formato MXQv7 no es directamente ejecutable con runtimes estándar.
- Opciones de despliegue: runtime `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/CAFormer_S18 (MXQv7) | No disponible | Imagen; 1.000 clases ImageNet | Top-1 0,83034 (ImageNet val, 50.000 muestras) | Apache 2.0 | Hugging Face, runtime `mobilint` |
| timm/caformer_s18.sail_in1k (base) | No disponible en la información | Imagen; 1.000 clases ImageNet | No disponible en la información | Apache 2.0 | `timm` / Hugging Face |
| Otras variantes CAFormer de `timm` (S36, B36) | No disponibles en la información | Imagen | No disponibles en la información | Apache 2.0 | `timm` |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes (por ejemplo, ResNet o ConvNeXt) en términos de precisión, ya que no se han incluido sus resultados.

## Limitaciones y advertencias

- El artefacto está compilado en MXQv7 para el runtime de Mobilint; no es un checkpoint portable y no puede cargarse con `timm`, PyTorch, ONNX Runtime ni llama.cpp sin el toolchain correspondiente.
- La precisión reportada (0,83034 top-1) corresponde a la versión cuantizada; la información no detalla el esquema de cuantización ni los errores por clase.
- Solo clasifica las 1.000 clases de ImageNet-1k; cualquier uso fuera de ese vocabulario requiere fine-tuning sobre los pesos originales de `timm`, no sobre el MXQ.
- No se documentan sesgos, comportamiento en dominios fuera de distribución ni riesgos de alucinación (no aplica, al no generar texto), pero un clasificador de ImageNet hereda los sesgos de etiquetado del dataset y puede fallar en imágenes atípicas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime y del toolchain de Mobilint, que no se detallan en la model card.
- El repositorio tiene 7 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad y la validación externa son mínimos.
- La información de evaluación proviene de un release check interno del autor (run y toolchain identificados por hash); no se han publicado resultados de terceros que la confirmen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/CAFormer_S18
- Modelo base en `timm`: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/CAFormer_S18
- Repositorio del archivo de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv
