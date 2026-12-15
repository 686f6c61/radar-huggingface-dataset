# mobilint/mobilenetv2_110d_ra_in1k

## Resumen

`mobilenetv2_110d_ra_in1k` es una conversión a formato MXQ de Mobilint del conocido clasificador de imágenes MobileNetV2 en su variante de ancho 1.1 con pesos entrenados con receta RandAugment sobre ImageNet-1k, tomando como origen el checkpoint de la librería `timm` de Hugging Face. No es un modelo nuevo: es un artefacto de despliegue empaquetado por Mobilint para su toolchain y su hardware/plataforma `aries-rb`.

El modelo original es una red convolucional ligera de la familia MobileNetV2, diseñada para clasificación de imágenes en entornos con recursos limitados. Esta versión concreta se publica en formato MXQv7 (6,14 MB), con modos de ejecución `single`, `multi`, `global4` y `global8`, y ha superado una comprobación de release (versión 1.5.1) que reporta una precisión top-1 de 0,75044 sobre las 50 000 muestras de validación de ImageNet.

Su relevancia es acotada pero práctica: permite desplegar un clasificador de imágenes compacto y con licencia Apache-2.0 en el ecosistema de Mobilint sin tener que reconvertir el checkpoint de `timm`. No hay pesos en safetensors ni GGUF en este repositorio, ni información sobre parámetros, contexto o idiomas, porque no es un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 (variante de ancho 1.1, `110d`), con receta de entrenamiento RandAugment (`ra_in1k`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible (el artefacto es MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7), 6 141 948 bytes; SHA-256 `3f2b99c9f92f76e4cf344d2e8d622fae4072494a9b3b7623cbd5adf308701274` |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2, una red convolucional con bloques residuales invertidos y convoluciones separables en profundidad, pensada para inferencia de bajo coste computacional. La variante `110d` escala el ancho de los canales (factor 1.1) respecto a la MobileNetV2 base, lo que incrementa ligeramente la capacidad a cambio de más operaciones. El sufijo `ra_in1k` indica que los pesos provienen del entrenamiento de `timm` con receta RandAugment sobre ImageNet-1k.

El repositorio no documenta el número de épocas, el tamaño exacto del dataset ni detalles de aumento de datos más allá de la referencia a RandAugment y a ImageNet-1k. Tampoco hay información sobre destilación, poda o cuantización específica aplicada en la conversión a MXQ. El artefacto se generó con la toolchain de Mobilint (hash `2ce0bc8a4676`) dentro de la release check 1.5.1 (run `20261205T111608Z-a4e0f0a9`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k.
- Inferencia de baja latencia y bajo consumo, adecuada para dispositivos con recursos limitados.
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo puede etiquetar fotografías en 1 000 categorías de ImageNet con un artefacto de 6,14 MB, lo que lo hace viable en dispositivos con memoria muy limitada.
- Filtrado previo en pipelines de visión: usar la salida top-1 como etapa de descarte rápido antes de un modelo más pesado, reduciendo el coste computacional en lotes grandes.
- Monitorización de cámaras en instalaciones: clasificación continua de fotogramas en el runtime `aries-rb` de Mobilint, con modos `global4`/`global8` para ajustar el compromiso entre latencia y precisión.
- Prototipado de aplicaciones de visión: validar rápidamente una tubería de clasificación usando un checkpoint de `timm` ya convertido, sin necesidad de reconvertir pesos.
- Benchmarking de hardware: emplear el modelo como carga de referencia para medir throughput y precisión del toolchain de Mobilint en distintas configuraciones de ejecución.
- Docencia y experimentación: estudiar el efecto de la variante de ancho 1.1 y de la receta RandAugment frente a MobileNetV2 base con un artefacto listo para usar.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet | top-1 accuracy | 0,75044 | 50 000 muestras de validación |
| ImageNet | retención de top-1 | 99,9707 % | respecto al checkpoint de referencia |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-a4e0f0a9`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa 6,14 MB, por lo que la huella de memoria es muy reducida, pero no se documenta el consumo exacto del runtime.
- GPU recomendadas: no disponible; el modelo está orientado al runtime `aries-rb` de Mobilint y no se especifican GPU compatibles.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no se confirma en la documentación.
- Opciones de despliegue: runtime de Mobilint (`mobilint`, modos `single`, `multi`, `global4`, `global8`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenetv2_110d_ra_in1k (este) | no disponible | no aplica | top-1 0,75044 en ImageNet | Apache-2.0 | MXQ en HF (mobilint) |
| MobileNetV2 base (timm) | no disponible | no aplica | no disponible | Apache-2.0 | safetensors en HF (timm) |
| MobileNetV3 (timm) | no disponible | no aplica | no disponible | Apache-2.0 | safetensors en HF (timm) |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1 000 clases; no generaliza a categorías fuera de ImageNet-1k sin reentrenamiento.
- No hay información sobre sesgos del dataset de entrenamiento (ImageNet-1k) ni sobre su comportamiento en dominios distintos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el aviso del autor indica que la licencia upstream de `timm` sigue siendo aplicable y que la publicación no concede derechos adicionales.
- No se registraron términos específicos del dataset de entrenamiento en el onboarding; conviene revisar las condiciones de ImageNet-1k si el uso es comercial.
- El artefacto está atado al runtime y toolchain de Mobilint; no se garantiza su portabilidad a otros frameworks sin reconversión.
- No hay información sobre cuantización, precisión numérica ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv2_110d_ra_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/mobilenetv2_110d.ra_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv2_110d_ra_in1k
