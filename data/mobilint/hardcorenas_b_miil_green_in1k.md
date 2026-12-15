# mobilint/hardcorenas_b_miil_green_in1k

## Resumen

`mobilint/hardcorenas_b_miil_green_in1k` es una conversión a formato MXQ (ONNX-like propietario de Mobilint) del clasificador de imágenes `hardcorenas_b.miil_green_in1k` publicado originalmente en la librería `timm` de Hugging Face. El modelo original pertenece a la familia HardCoRe-NAS, una arquitectura de búsqueda neuronal (NAS) orientada a redes convolucionales compactas y eficientes para clasificación de imágenes sobre ImageNet-1k (1.000 clases).

La relevancia de esta ficha radica en que Mobilint publica el checkpoint ya compilado para su toolchain (`aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`, y con una verificación de precisión reproducible: top-1 de 0,75764 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 98,996 % respecto al modelo de referencia. El artefacto pesa aproximadamente 6,4 MB (6.401.835 bytes), lo que lo sitúa en la categoría de modelos muy ligeros para despliegue en dispositivos con recursos limitados.

No se trata de un modelo de lenguaje, sino de un clasificador de imágenes puro: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su utilidad está en pipelines de visión por computador donde se requiere baja latencia y huella mínima de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de la familia HardCoRe-NAS (hardcorenas_b), originalmente en `timm` |
| Parametros totales | No disponible de forma explícita; el artefacto MXQ pesa 6.401.835 bytes (aproximadamente 6,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | No disponible; el formato publicado es MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (timm código; el checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint compatible con su toolchain `aries-rb`); el upstream en `timm` se distribuye en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo original `hardcorenas_b.miil_green_in1k` proviene de la familia HardCoRe-NAS, un método de búsqueda de arquitecturas neuronales que optimiza redes convolucionales bajo restricciones de recursos (FLOPs, latencia o memoria). La variante `b` es una de las configuraciones intermedias de la familia (junto con `a`, `c`, `d`, `e`, `f`), y el sufijo `miil_green` indica que fue entrenada con el esquema de aumento de datos y receta de entrenamiento de `timm` sobre ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento y 50.000 de validación). La model card no detalla el número exacto de tokens (no aplica), la composición del dataset más allá de ImageNet-1k, ni si hubo fases de ajuste fino con RLHF/DPO (no aplica a clasificación). La innovación técnica destacable en esta publicación concreta es la compilación a MXQv7 mediante el toolchain de Mobilint (`2ce0bc8a4676`), que permite ejecutar el modelo en su runtime `aries-rb` con distintos modos de paralelismo o agregación (`single`, `multi`, `global4`, `global8`) y verifica la retención de precisión tras la conversión.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,75764 sobre 50.000 muestras de validación).
- Inferencia optimizada para el runtime `aries-rb` de Mobilint con modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- Capacidad especial: verificación reproducible de retención de precisión (98,996 % de top-1 respecto al modelo de referencia) tras la conversión a MXQv7.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: el artefacto de 6,4 MB y los modos de ejecución de `aries-rb` permiten desplegar el clasificador en hardware con memoria muy limitada, etiquetando imágenes en una de las 1.000 clases de ImageNet con baja huella.
- Filtrado y moderación de contenido visual: como etapa previa en pipelines de moderación, el modelo puede etiquetar rápidamente imágenes entrantes y derivar a revisión humana o a modelos más pesados solo los casos ambiguos.
- Organización automática de galerías y catálogos: clasificación de fotografías en categorías genéricas (animales, vehículos, objetos, escenas) para indexación y búsqueda en bibliotecas de imágenes.
- Preetiquetado en pipelines de anotación: generación de etiquetas iniciales sobre grandes volúmenes de imágenes para acelerar el etiquetado humano en proyectos de visión por computador.
- Validación de calidad en cadenas de producción industrial: detección de categorías de producto o defectos genéricos cuando las clases de interés coinciden con las de ImageNet-1k o se ha hecho un ajuste fino posterior.
- Benchmark de referencia en evaluación de toolchains: el modelo sirve como caso de prueba reproducible (run `20261205T111608Z-70fa235f`, toolchain `2ce0bc8a4676`) para validar que una conversión a MXQv7 no degrada la precisión más allá del umbral de retención del 98,996 %.
- Módulo de visión en sistemas de robótica o IoT: clasificación de escenas y objetos en tiempo real en dispositivos con presupuesto de memoria reducido, integrado con el runtime `aries-rb`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,75764 | Release check 1.5.1, run `20261205T111608Z-70fa235f` |
| Retencion tras conversion | Top-1 retention | 98,996 % | Respecto al modelo de referencia en `timm` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el artefacto MXQv7 ocupa 6.401.835 bytes (aproximadamente 6,4 MB), por lo que la huella de pesos es inferior a 10 MB en cualquier precisión.
- GPU recomendadas: no disponible de forma específica; el modelo está compilado para el runtime `aries-rb` de Mobilint, por lo que el hardware objetivo son los aceleradores soportados por dicho runtime.
- Cabe en GPU consumer: sí, con enorme margen, dado el tamaño del artefacto; también es apto para CPU y dispositivos embebidos.
- Opciones de despliegue: runtime `aries-rb` de Mobilint (formato MXQv7); el modelo upstream en `timm` puede ejecutarse con PyTorch.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hardcorenas_b_miil_green_in1k | No disponible (artefacto de 6,4 MB) | No aplica | 0,75764 | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/hardcorenas_a.miil_green_in1k | Aproximadamente 5,3 M (según openmodelstats) | No aplica | No disponible | Apache-2.0 | Hugging Face (timm) |
| timm/hardcorenas_c.miil_green_in1k | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face (timm) |
| timm/hardcorenas_f.miil_green_in1k | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a variantes de la misma familia HardCoRe-NAS; no se dispone de datos de benchmarks de las variantes `a`, `c` y `f` en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse sobre ImageNet-1k hereda los sesgos de dicho dataset (sesgo de representación geográfica y de clases).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje); las etiquetas de salida son las 1.000 clases de ImageNet-1k en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; la model card advierte de que la publicación no otorga derechos adicionales sobre el modelo upstream de `timm`.
- Caveats para producción: el formato MXQv7 es propietario de Mobilint y requiere su toolchain `aries-rb`; no es directamente ejecutable con vLLM, llama.cpp, Ollama ni TGI. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su madurez en producción no está contrastada. No se registraron términos de dataset en el onboarding, lo que puede afectar a la trazabilidad legal del uso de ImageNet-1k.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/hardcorenas_b_miil_green_in1k
- Modelo upstream en timm: https://huggingface.co/timm/hardcorenas_b.miil_green_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hardcorenas_b_miil_green_in1k
- Variante hardcorenas_a en Hugging Face: https://huggingface.co/timm/hardcorenas_a.miil_green_in1k
- Variante hardcorenas_f (Embedl): https://embedl.com/timm/hardcorenas_f.miil_green_in1k
- Variante hardcorenas_c (Embedl): https://embedl.com/timm/hardcorenas_c.miil_green_in1k
- Estadísticas de hardcorenas_a: https://openmodelstats.com/models/timm/hardcorenas_a.miil_green_in1k
