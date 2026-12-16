# mobilint/tresnet_xl_miil_in1k

## Resumen

`tresnet_xl_miil_in1k` es un modelo de clasificación de imágenes de la familia TResNet-XL, originalmente publicado por el equipo de `timm` (huggingface/pytorch-image-models) y empaquetado por Mobilint en formato MXQv7 para su plataforma de aceleración `aries-rb`. El checkpoint deriva del modelo `timm/tresnet_xl.miil_in1k`, entrenado sobre ImageNet-1k, y se distribuye como artefacto ONNX/MXQ listo para despliegue en hardware de Mobilint.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases (ImageNet-1k) con una precisión top-1 de 0,81862 sobre las 50.000 muestras de validación. Su relevancia radica en que Mobilint publica un artefacto verificado (release check 1.5.1) con hash SHA-256 y métricas reproducibles, lo que facilita la integración en pipelines de inferencia sobre aceleradores `aries-rb` con modos de ejecución `single`, `multi`, `global4` y `global8`.

No se trata de un modelo generativo ni multimodal: es un clasificador de imágenes puro, sin capacidades de texto, tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TResNet-XL (CNN con atención en canales, familia TResNet de timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (artefacto empaquetado en MXQv7) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto ONNX empaquetado); repo de 0,1 GB |
| Tamano del artefacto | 100.719.953 bytes (~96 MiB) |
| SHA-256 | `30a2c2e1aa82214a696a0400dad7de6d3ad906a9fc1c94053a0da4f0ff4d1c9d` |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

TResNet-XL es una red convolucional de la familia TResNet (variante de ResNet con mejoras en el bloque residual, atención en canales y ajustes de diseño para eficiencia). El checkpoint original proviene de `timm/tresnet_xl.miil_in1k`, entrenado sobre ImageNet-1k con el pipeline de entrenamiento de `pytorch-image-models`. No se dispone de detalles sobre número de tokens, épocas, aumentos de datos ni si hubo fases de ajuste fino adicionales.

La versión publicada por Mobilint no modifica la arquitectura: reempaqueta el modelo en formato MXQv7 (artefacto ONNX con metadatos de compilación) para su ejecución sobre la plataforma `aries-rb`. El artefacto incluye información de release check (versión 1.5.1, run `20261205T111608Z-4f7b9ac8`, toolchain `2ce0bc8a4676`) y soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que probablemente corresponden a distintos esquemas de paralelismo o agregación de inferencia en el acelerador.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre acelerador `aries-rb` mediante el runtime `mobilint`.
- Ejecución en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo de visión sin componente textual).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores `aries-rb`: el modelo se integra mediante el runtime `mobilint` y devuelve la clase ImageNet predicha para cada imagen de entrada, con una precisión top-1 de 0,81862 en validación.
- Etiquetado automático de datasets de imágenes: se puede usar para preanotar grandes volúmenes de imágenes con las 1.000 clases de ImageNet antes de una revisión humana, reduciendo el coste de anotación manual.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en un pipeline de subida para detectar categorías sensibles o no permitidas según las clases de ImageNet.
- Sistemas de búsqueda visual por categoría: indexación de imágenes por clase predicha para habilitar búsquedas por categoría en catálogos, archivos fotográficos o bases de datos de medios.
- Benchmarking de hardware de inferencia: al ser un artefacto con métricas y hash verificados (release check 1.5.1), sirve como referencia reproducible para medir throughput y latencia de la plataforma `aries-rb` en los modos `single`, `multi`, `global4` y `global8`.
- Validación de pipelines de compilación ONNX/MXQ: el modelo permite comprobar que el toolchain de Mobilint (hash `2ce0bc8a4676`) produce artefactos correctos y con retención de precisión del 99,74 % respecto al checkpoint original.
- Clasificación en dispositivos edge con acelerador dedicado: al tratarse de un artefacto de ~96 MiB, es adecuado para despliegues en hardware con memoria limitada donde no cabe un modelo de visión de mayor tamaño.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,81862 | ImageNet-1k (val) | 50.000 |
| Retención top-1 respecto al original | 99,7417 % | ImageNet-1k (val) | 50.000 |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ocupa ~96 MiB en disco, por lo que la huella en memoria es reducida (del orden de cientos de MiB incluyendo buffers de activación, aunque no se especifica).
- GPU recomendadas: el artefacto está orientado a la plataforma `aries-rb` de Mobilint; no se indican GPU convencionales (A100, H100, RTX 4090) como objetivo.
- Compatibilidad con GPU consumer: no disponible; el formato MXQv7 y el runtime `mobilint` apuntan a hardware específico, no a CUDA genérico.
- Opciones de despliegue: runtime `mobilint` sobre `aries-rb` en los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tresnet_xl_miil_in1k` | no disponible | no aplica | 0,81862 | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/tresnet_xl.miil_in1k` | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (checkpoint timm) |
| Otras variantes TResNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint original de `timm`, del que deriva este artefacto. No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo restringido a clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto.
- Riesgo de alucinación en el sentido de clasificaciones erróneas o confiadas en imágenes fuera de distribución; no se han publicado métricas de calibración ni de robustez.
- No se dispone de información sobre sesgos del dataset ImageNet-1k ni sobre el comportamiento del modelo en clases poco representadas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo card advierte de que la licencia del código de `timm` (Apache-2.0) sigue siendo aplicable y la publicación no otorga derechos adicionales.
- No se registraron términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene revisar las condiciones de ImageNet para usos comerciales.
- El artefacto está empaquetado en formato MXQv7 y depende del runtime `mobilint` y del hardware `aries-rb`; no es directamente ejecutable en entornos CUDA estándar sin conversión.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se especifican requisitos de memoria, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tresnet_xl_miil_in1k
- Checkpoint original de timm: https://huggingface.co/timm/tresnet_xl.miil_in1k/blob/1ed242a0172871dff2dca1c2d093114af006f3e5/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tresnet_xl_miil_in1k
