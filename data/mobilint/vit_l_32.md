# mobilint/ViT_L_32

## Resumen

ViT_L_32 (variante ViT_L_32_IMAGENET1K_V1) es un modelo de clasificacion de imagenes basado en la arquitectura Vision Transformer (ViT) de gran tamano con patch size de 32x32, originalmente publicado en torchvision y distribuido aqui por Mobilint como un artefacto cuantizado en formato MXQ para su acelerador NPU Aries-RB. El modelo se deriva del checkpoint clasico de ViT-L/32 entrenado sobre ImageNet-1k, con relacion de modelo base indicada como "quantized".

La ficha corresponde a un repositorio de 1,9 GB que contiene el paquete `aries-rb/` con el modelo MXQ generado por la herramienta de release check 1.5.1 de Mobilint. No es un modelo generativo ni multimodal conversacional: es un clasificador de imagenes de 1000 clases de ImageNet, pensado para despliegue en hardware especifico de Mobilint con modos de ejecucion `single`, `multi`, `global4` y `global8`.

Su relevancia radica en que permite ejecutar un ViT-L/32 cuantizado con una retencion de precision del 99,96 % respecto al modelo original, lo que lo hace interesante para pipelines de vision en produccion sobre NPUs Aries-RB, aunque su utilidad fuera de ese ecosistema es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/32, patch size 32) |
| Parametros totales | no disponible (el repo ocupa 1,9 GB; el MXQ pesa 328.048.836 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | variante `c0923-asym-qronos` (cuantizacion asimetrica propia de Mobilint); no se detallan bit-widths |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQ (MXQv7); tag secundario `onnx` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Vision Transformer en su configuracion Large con patch size 32, tal como se distribuye en torchvision (`ViT_L_32_IMAGENET1K_V1`). Un ViT divide la imagen en parches de 32x32, los proyecta linealmente y los procesa con un encoder de transformers con atencion completa. No se dispone de informacion detallada sobre el numero exacto de capas, dimensiones de embedding ni cabezas de atencion en la informacion proporcionada.

El checkpoint original fue entrenado sobre ImageNet-1k (1000 clases). El artefacto publicado por Mobilint es una version cuantizada en formato MXQv7 generada con su toolchain (hash `2ce0bc8a4676`) y validada mediante release check 1.5.1 (run `20261205T091501Z-bc3949c7`). La cuantizacion emplea un esquema asimetrico denominado `c0923-asym-qronos`, y el modelo soporta cuatro modos de ejecucion en el NPU: `single`, `multi`, `global4` y `global8`. No se menciona RLHF, DPO ni tecnicas de ajuste fino adicionales, lo cual es coherente con un modelo de clasificacion supervisada.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador NPU Aries-RB de Mobilint.
- Soporte de cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que permiten distintos esquemas de paralelismo o batching en el hardware.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingues ni modo de razonamiento (thinking).
- No se documentan capacidades de deteccion, segmentacion ni captioning; unicamente clasificacion de imagen completa.

## Casos de uso

- Clasificacion de imagenes en produccion sobre NPU Aries-RB: el modelo esta empaquetado en MXQv7 y validado para los modos `single`, `multi`, `global4` y `global8`, por lo que se puede desplegar directamente en el runtime de Mobilint para tareas de etiquetado de imagenes a escala con 1000 categorias de ImageNet.
- Filtrado y moderacion de contenido visual: al clasificar imagenes en categorias de ImageNet, puede usarse como primera etapa para descartar o enrutar contenido (por ejemplo, detectar categorias no deseadas) antes de modelos mas costosos.
- Etiquetado automatico de datasets de vision: con una precision top-1 del 76,94 % en ImageNet val (50.000 muestras), es adecuado para pre-etiquetar grandes volumenes de imagenes y reducir el trabajo manual de anotacion.
- Clasificacion en dispositivos edge con aceleracion NPU: el formato MXQ y los modos de ejecucion por bloques (`global4`, `global8`) permiten repartir la carga en el hardware Aries-RB, util en escenarios de borde con requisitos de eficiencia energetica.
- Benchmarking y validacion de toolchains de cuantizacion: el repositorio incluye metadatos de release check (hashes, protocolo, conjunto de evaluacion) que lo hacen util como caso de prueba reproducible para comparar versiones del toolchain de Mobilint.
- Pipeline de recuperacion o busqueda visual por categoria: combinado con un indice de embeddings o metadatos, el clasificador puede etiquetar imagenes de un catalogo para habilitar filtros por clase en un buscador interno.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,7694 (76,94 %) | ImageNet val | 50.000 |
| Retencion de top-1 accuracy | 99,961 % | ImageNet val | 50.000 |

Los datos provienen del release check 1.5.1 (run `20261205T091501Z-bc3949c7`, toolchain `2ce0bc8a4676`). El protocolo de evaluacion es `imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`. No se han publicado en la informacion disponible resultados de otros benchmarks ni comparativas con modelos adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El artefacto MXQ ocupa 328.048.836 bytes (aproximadamente 313 MiB) y el repositorio completo 1,9 GB, lo que sugiere un modelo cuantizado de baja huella, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta orientado a NPU Aries-RB de Mobilint; no se documentan GPU convencionales (A100, H100, RTX 4090) como destino de ejecucion.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es un formato estandar de inferencia en GPU.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`) sobre Aries-RB; el tag `onnx` sugiere posible exportacion a ONNX, pero no se detalla el flujo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT_L_32 (este, cuantizado MXQ) | no disponible (repo 1,9 GB) | imagen, patch 32x32 | top-1 76,94 % en ImageNet val | BSD-3-Clause | Hugging Face (mobilint/ViT_L_32) |
| ViT_L_32_IMAGENET1K_V1 (torchvision, original) | ~304 M (referencia de la arquitectura ViT-L) | imagen, patch 32x32 | no disponible en la informacion proporcionada | BSD-3-Clause | torchvision / PyTorch |
| ViT_L_16_IMAGENET1K_V1 (torchvision) | ~304 M (referencia de la arquitectura ViT-L) | imagen, patch 16x16 | no disponible en la informacion proporcionada | BSD-3-Clause | torchvision / PyTorch |

Nota: los datos de parametros de las variantes de torchvision son referencia general de la arquitectura ViT-L y no aparecen en la informacion proporcionada; el rendimiento de las alternativas no se ha publicado en dicha informacion.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en 1000 clases de ImageNet; no genera texto ni responde preguntas.
- La cuantizacion asimetrica `c0923-asym-qronos` introduce una perdida minima (retencion del 99,961 %), pero no se documentan efectos sobre clases concretas ni sobre imagenes fuera de distribucion.
- Dependencia fuerte del ecosistema Mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` requieren el runtime y el hardware Aries-RB; la portabilidad a GPU u otros aceleradores no esta garantizada.
- No se documentan sesgos especificos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de dicho dataset (desequilibrio de clases, sesgos geograficos y culturales en las anotaciones).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en imagenes ambiguas o fuera de las 1000 clases.
- No hay informacion sobre idiomas ni sobre capacidades multilingues porque el modelo no procesa texto.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; conviene revisar las condiciones del toolchain y del runtime de Mobilint, que pueden tener terminos propios no cubiertos por la licencia del modelo.
- El repositorio tiene muy pocas descargas y likes (1 descarga, 0 likes) y fue creado en 2026, por lo que la comunidad y el soporte son limitados.
- No se proporcionan datos de latencia, throughput ni consumo energetico, imprescindibles para dimensionar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ViT_L_32
- Repositorio de referencia del modelo original (torchvision): https://github.com/pytorch/vision
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ViT_L_32_IMAGENET1K_V1
