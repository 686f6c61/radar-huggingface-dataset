# mobilint/regnetx_002_pycls_in1k

## Resumen

`mobilint/regnetx_002_pycls_in1k` es una conversión a formato MXQ del checkpoint `timm/regnetx_002.pycls_in1k`, un clasificador de imágenes de la familia RegNetX (arquitectura de redes neuronales convolucionales descubierta mediante búsqueda de diseño de espacios, publicada por Facebook AI Research en 2020). El modelo original fue entrenado con PyTorch Image Models (timm) sobre ImageNet-1k y aquí se redistribuye empaquetado por Mobilint para su toolchain de inferencia sobre aceleradores Aries-RB.

El interés de esta ficha es doble: por un lado, permite evaluar un clasificador de imágenes pequeño y eficiente (RegNetX-002) con precisión top-1 de 0,6861 sobre las 50.000 imágenes de validación de ImageNet; por otro, documenta el proceso de conversión y verificación de licencias de un artefacto derivado de timm, algo relevante para equipos que integran modelos preentrenados en pipelines de producción.

El modelo no es un modelo generativo ni multilingüe: es un clasificador de imágenes de 1000 clases (ImageNet-1k) pensado para despliegue en edge o en entornos con restricciones de cómputo. Su relevancia radica en que ofrece un punto de partida ligero y con licencia permisiva (MIT en la tarjeta del checkpoint, Apache-2.0 en el código de timm) para tareas de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (CNN, familia RegNet, diseño por búsqueda de espacio) |
| Parametros totales | no disponible (RegNetX-002 tiene del orden de 2,7 M según la literatura de RegNet; no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (tarjeta del checkpoint); código de timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (14.014.743 bytes; SHA-256 `4fa52ba1e716e58d13610fee932e9ab09d5e957a273bf4bc9330c5247a055380`) |

## Arquitectura y entrenamiento

RegNetX es una familia de redes convolucionales cuyo diseño se obtuvo mediante un procedimiento de búsqueda de espacios de diseño (design space exploration) publicado por Facebook AI Research. A diferencia de ResNet, RegNetX parametriza la red con un conjunto reducido de hiperparámetros (ancho, profundidad, factor de crecimiento y resolución) que definen la estructura de cada etapa. La variante `_002` es la más pequeña de la familia, con un coste computacional muy bajo.

El checkpoint original (`timm/regnetx_002.pycls_in1k`) fue entrenado sobre ImageNet-1k con el pipeline de timm (preprocesado estándar de ImageNet, aumento de datos y optimización con SGD/AdamW según la receta de timm). No se documenta en la información proporcionada el número exacto de épocas, el esquema de aumento de datos ni si hubo fases de ajuste fino adicionales. La conversión a MXQv7 la realiza Mobilint y se valida con su release check 1.5.1 (run `20261205T111608Z-f5b5e033`, toolchain `2ce0bc8a4676`), que reporta una retención de precisión top-1 del 99,79 % respecto al checkpoint original.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia en modo `single`, `multi`, `global4` y `global8` sobre el runtime de Mobilint para aceleradores Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: no procesa texto.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en edge: el modelo puede ejecutarse en dispositivos con recursos limitados (aceleradores Aries-RB o CPU) para etiquetar imágenes en 1000 categorías con una precisión top-1 de 0,6861, adecuada para tareas de filtrado grueso.
- Moderación de contenido visual: como primera etapa de un pipeline, el clasificador puede descartar o etiquetar imágenes antes de pasar a modelos más costosos, reduciendo el coste computacional total.
- Organización automática de bibliotecas de imágenes: indexación de fotos o assets por categoría ImageNet para búsqueda y archivado.
- Preetiquetado en anotación de datasets: generar etiquetas iniciales que un anotador humano revisa, acelerando la creación de conjuntos de datos propios.
- Detección de objetos por clasificación en ventanas: combinado con un detector de regiones propuesto (p. ej. selective search), puede usarse como clasificador de recortes en pipelines clásicos de detección.
- Benchmark de despliegue: validar el rendimiento de la toolchain de Mobilint (modos `single`, `multi`, `global4`, `global8`) frente al checkpoint original de timm antes de desplegar modelos mayores en la misma infraestructura.
- Filtrado en pipelines de datos: descartar imágenes que no pertenecen a las clases de interés en procesos de ingesta masiva.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,6861 | ImageNet (50.000 muestras de validación) | Release check 1.5.1, run `20261205T111608Z-f5b5e033` |
| Retención top-1 | 99,79 % | ImageNet | Respecto al checkpoint original |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | — |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto pesa 14.014.743 bytes (≈ 14 MB) en formato MXQv7, lo que sugiere un consumo de memoria muy reducido.
- GPU recomendadas: no disponible; el modelo está empaquetado para el runtime de Mobilint sobre aceleradores Aries-RB.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño (≈ 14 MB) es plausible que quepa en cualquier GPU consumer, pero no se documenta.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) con modos `single`, `multi`, `global4`, `global8`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetx_002_pycls_in1k | no disponible | no aplica | 0,6861 (MXQv7) | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face, formato MXQv7 |
| timm/regnetx_002.pycls_in1k | no disponible | no aplica | no disponible en la información | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face, PyTorch |
| Otras variantes RegNetX (p. ej. regnetx_004, regnetx_008) | no disponible | no aplica | no disponible | MIT / Apache-2.0 | Hugging Face, PyTorch |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1000 clases fijas de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o ajuste fino.
- Riesgo de alucinación no aplica (no es generativo), pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de dominio.
- Sesgos conocidos: los heredados del conjunto ImageNet-1k (sesgos de representación de clases, dominios y demografía); no se documentan análisis específicos en la información disponible.
- Restricciones de licencia: la tarjeta del checkpoint declara MIT, mientras que el código de timm es Apache-2.0; la publicación de Mobilint no otorga derechos adicionales. Conviene revisar ambas licencias antes de uso comercial.
- El formato MXQv7 está ligado al runtime de Mobilint; no es un formato estándar (safetensors, GGUF, ONNX) y requiere la toolchain del proveedor para su uso.
- No se documentan términos del dataset de entrenamiento (ImageNet-1k) en el onboarding; el uso comercial de modelos entrenados con ImageNet puede requerir revisión legal.
- El modelo no procesa texto ni audio; no debe usarse en tareas fuera de clasificación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetx_002_pycls_in1k
- Checkpoint original en timm: https://huggingface.co/timm/regnetx_002.pycls_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetx_002_pycls_in1k
