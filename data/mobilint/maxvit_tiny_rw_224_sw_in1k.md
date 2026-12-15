# mobilint/maxvit_tiny_rw_224_sw_in1k

## Resumen

`mobilint/maxvit_tiny_rw_224_sw_in1k` es una conversión y validación del conocido modelo de clasificación de imágenes MaxViT-Tiny (variante `rw` con ventana desplazada, resolución 224) originalmente publicado por el proyecto `timm` de Hugging Face (`timm/maxvit_tiny_rw_224.sw_in1k`). El repositorio lo distribuye el usuario `mobilint` como un paquete compilado en su formato propietario MXQv7, orientado a la librería `mobilint` y a su toolchain de despliegue sobre aceleradores `aries-rb`.

El modelo resuelve la tarea de clasificación de imágenes sobre las 1.000 clases de ImageNet-1k. Su relevancia radica en que el paquete incluye una verificación de release reproducible (release check 1.5.1, run `20261205T111608Z-66f06e73`) con una precisión top-1 de 0,83494 sobre las 50.000 muestras de validación de ImageNet, lo que confirma que la conversión al formato MXQv7 conserva prácticamente intacta la precisión del checkpoint original (retención del 99,978 %).

Arquitectura MaxViT (Multi-Axis Vision Transformer), variante tiny, con pesos en formato MXQv7 de aproximadamente 49,6 MB. La licencia declarada es Apache-2.0, heredada del checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (Multi-Axis Vision Transformer), variante tiny, rw 224 sw (shifted window) |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; el autor no detalla niveles de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (tamano 49.606.695 bytes; SHA-256 `c461f3525d10c292ffb4aca7553dbaef46a8c7683b1bb4a8ff00979445c49c4b`) |

## Arquitectura y entrenamiento

MaxViT es un transformer de vision que combina atención de ventana local con atención de cuadrícula global en bloques multi-eje, lo que permite modelar dependencias locales y globales de forma eficiente. La variante `rw` corresponde a una configuración con pesos preentrenados de tipo "rw" (receptive-weight / random-init) de `timm`, con resolución de entrada 224 y ventana desplazada (`sw`). El checkpoint original está entrenado sobre ImageNet-1k, según indica la model card del autor.

El paquete aquí publicado no entrena el modelo de nuevo: es una compilación del checkpoint de `timm` al formato MXQv7 de `mobilint`, con modos de ejecución soportados `single`, `multi`, `global4` y `global8`. La verificación de release se ejecutó con el toolchain `2ce0bc8a4676` y el esquema de inferencia `all`, evaluando sobre las 50.000 muestras de validación de ImageNet.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales de alto nivel (embeddings de imagen) mediante la red troncal MaxViT-Tiny.
- Inferencia compilada y optimizada para el runtime `mobilint` y aceleradores `aries-rb`.
- Ejecución en varios modos de paralelismo/partición (`single`, `multi`, `global4`, `global8`) según el hardware objetivo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo se invoca desde la librería `mobilint` para etiquetar imágenes de entrada en las 1.000 clases de ImageNet, con una precisión top-1 verificada de 0,83494 sobre 50.000 muestras.
- Despliegue en hardware edge con aceleradores `aries-rb`: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` permiten ajustar la partición del modelo al acelerador disponible en dispositivos con recursos limitados.
- Filtrado y moderación de contenido visual: usar la salida de clasificación para detectar categorías sensibles (por ejemplo, armas, contenido violento o animales) en flujos de subida de imágenes.
- Etiquetado previo para búsqueda y organización de activos digitales: generar etiquetas ImageNet que alimenten índices de búsqueda o sistemas de gestión documental de imágenes.
- Extracción de embeddings para recuperación por similitud: emplear la red troncal MaxViT-Tiny como extractor de características y construir un índice vectorial para búsqueda de imágenes similares.
- Validación de pipelines de conversión de modelos: el paquete incluye un release check reproducible (run `20261205T111608Z-66f06e73`, toolchain `2ce0bc8a4676`) que sirve como referencia para verificar que una conversión a MXQv7 no degrada la precisión (retención del 99,978 %).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,83494 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-66f06e73` |
| ImageNet-1k | Retencion top-1 | 99,978 % | val, 50.000 muestras | Respecto al checkpoint original |

No se han publicado otros resultados de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 49,6 MB, por lo que el modelo es muy ligero y cabe en memoria de cualquier GPU consumer.
- GPU recomendadas: no disponible (el paquete está orientado a aceleradores `aries-rb` mediante la librería `mobilint`; no se documentan requisitos para GPU estándar).
- Cabe en GPU consumer: sí, por tamaño del artefacto (aproximadamente 50 MB), siempre que se disponga del runtime compatible con MXQv7.
- Opciones de despliegue: librería `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4`, `global8`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/maxvit_tiny_rw_224_sw_in1k | no disponible | imagen 224x224 | top-1 0,83494 en ImageNet val (50.000) | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/maxvit_tiny_rw_224.sw_in1k | no disponible | imagen 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (checkpoint original timm) |
| Otras variantes MaxViT de timm (small/base/large) | no disponible | imagen 224x224 | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otra familia (por ejemplo, ViT, ConvNeXt o Swin) con cifras verificadas.

## Limitaciones y advertencias

- Es un modelo de clasificación cerrado a las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de la distribución de sus anotaciones.
- No es un modelo generativo: no produce texto ni explicaciones, solo etiquetas y puntuaciones de clase.
- El formato MXQv7 es propietario de `mobilint`; su uso requiere la librería `mobilint` y, presumiblemente, hardware `aries-rb`, lo que limita la portabilidad frente al checkpoint original de `timm` en PyTorch/ONNX.
- La licencia Apache-2.0 se hereda del código de `timm` y de la model card del checkpoint; la publicación no otorga derechos adicionales. No se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- El repositorio no incluye información sobre cuantización, latencia ni requisitos de hardware estándar; para producción sobre GPU convencional conviene usar el checkpoint original de `timm` o una exportación ONNX.
- No se han documentado evaluaciones fuera de ImageNet-1k (robustez, dominios desplazados, datos adversarios).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_tiny_rw_224_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxvit_tiny_rw_224.sw_in1k/blob/3d2ab43e90681bf24f8fed72d944600d69612d9f/README.md
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_tiny_rw_224_sw_in1k
