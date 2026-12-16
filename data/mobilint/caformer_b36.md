# mobilint/CAFormer_B36

## Resumen

CAFormer_B36 es una versión cuantizada y empaquetada para el runtime de Mobilint del modelo de clasificación de imágenes CAFormer_B36 original de `timm` (PyTorch Image Models). El modelo base, `timm/caformer_b36.sail_in1k`, es un transformer híbrido de la familia CAFormer preentrenado en ImageNet-1k con el pipeline SAIL (Self-supervised pre-training followed by supervised fine-tuning). Mobilint ha convertido este modelo a su formato propietario MXQv7 y lo ha validado sobre el conjunto de validación completo de ImageNet (50.000 muestras), obteniendo un top-1 accuracy de 0,84892.

La relevancia de esta ficha es acotada: no se trata de un modelo fundacional de lenguaje, sino de un artefacto de despliegue para el hardware/acelerador Aries-RB de Mobilint. El repositorio contiene los pesos cuantizados (variante GPTQ, 145 MB) junto con metadatos de la release check 1.5.1 y del toolchain empleado. La información pública disponible se limita a los metadatos de Hugging Face y a la model card; no hay datos de arquitectura detallados, entrenamiento ni benchmarks comparativos más allá del top-1 en ImageNet.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAFormer (transformer híbrido con atención lineal en etapas iniciales), variante B36 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | GPTQ (variante declarada en metadatos); formato MXQv7 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (runtime Mobilint); modelo base en safetensors vía timm |

## Arquitectura y entrenamiento

CAFormer_B36 pertenece a la familia CAFormer (Cross-Attention Former), una arquitectura híbrida que combina atención lineal en las primeras etapas con atención estándar en las etapas finales. El modelo base `timm/caformer_b36.sail_in1k` fue preentrenado de forma auto-supervisada y posteriormente ajustado de forma supervisada sobre ImageNet-1k (el sufijo `sail_in1k` indica ese pipeline). El número exacto de parámetros, tokens de entrenamiento y composición del dataset no se detalla en la información disponible.

La versión publicada por Mobilint es una conversión cuantizada (GPTQ) empaquetada en formato MXQv7 para su runtime. La model card indica que el artefacto fue validado con la release check 1.5.1 (run `20261205T091501Z-845b5724`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet, con modos de ejecución soportados `single`, `multi`, `global4` y `global8`. El fichero MXQ ocupa 145.250.481 bytes (SHA-256 `f44884a16fbc3f1af1745732e7b37106c73e09455bb800da96bca0f9dea2860a`), y el repositorio completo pesa 1,5 GB.

## Capacidades

- Clasificación de imágenes (ImageNet-1k, 1.000 clases) con top-1 accuracy de 0,84892 sobre el conjunto de validación.
- Inferencia cuantizada con retención de precisión del 99,27 % respecto al modelo de referencia (campo `retention_percent` de la release check).
- Ejecución en el runtime Mobilint con cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No se documentan capacidades especiales adicionales (thinking mode, audio, etc.).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB de Mobilint: el modelo se despliega como artefacto MXQv7 listo para el runtime, sin necesidad de reconvertir pesos, lo que simplifica el pipeline de inferencia en dispositivos compatibles.
- Etiquetado automático de datasets de imagen: con un top-1 de ~84,9 % en ImageNet, es adecuado para preetiquetar grandes volúmenes de imágenes que luego se revisan manualmente, reduciendo el coste de anotación.
- Filtrado y moderación de contenido visual en pipelines de subida: clasificación rápida de categorías ImageNet para descartar o enrutar imágenes antes de etapas más costosas.
- Sistemas de búsqueda y organización de imágenes: generación de etiquetas de clase para indexar catálogos, archivos fotográficos o inventarios visuales.
- Prototipado de aplicaciones de visión en el ecosistema Mobilint: validación de pipelines de inferencia cuantizada antes de pasar a modelos mayores o tareas más específicas.
- Benchmark de referencia para comparar el impacto de la cuantización GPTQ/MXQ frente al modelo original de timm en el mismo hardware, usando el campo `retention_percent` como métrica de degradación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,84892 | ImageNet (val) | 50.000 |
| Retencion de top-1 vs. referencia | 99,27 % | ImageNet (val) | 50.000 |

No se han publicado otros resultados de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- El artefacto MXQv7 ocupa 145 MB, por lo que el peso en memoria es reducido; el repositorio completo (1,5 GB) incluye artefactos adicionales no detallados.
- Hardware objetivo declarado: acelerador Aries-RB de Mobilint (etiqueta `aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`.
- No se especifican GPU convencionales (A100, H100, RTX 4090) compatibles con el formato MXQv7; el modelo base de timm sí puede ejecutarse en GPU estándar mediante PyTorch.
- Opciones de despliegue: runtime Mobilint (`library_name: mobilint`); para el modelo base, timm/PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/CAFormer_B36 (MXQv7) | no disponible | no aplica | 0,84892 (val 50k) | Apache 2.0 | Hugging Face (runtime Mobilint) |
| timm/caformer_b36.sail_in1k | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | Hugging Face / timm |
| Otras variantes CAFormer de timm (p. ej. caformer_s36) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | Hugging Face / timm |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría (ConvNeXt, Swin, etc.); se indica "no disponible".

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes con las 1.000 clases de ImageNet; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clases y sesgos de representación).
- Riesgo de error de clasificación: ~15,1 % de top-1 error en validación; no es adecuado para tareas críticas sin verificación humana.
- El formato MXQv7 y el runtime Mobilint son específicos del fabricante; la portabilidad a otros stacks no está documentada.
- La cuantización GPTQ introduce una degradación del ~0,73 % en top-1 respecto a la referencia, según `retention_percent`.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del runtime y del hardware Mobilint asociados.
- No hay información sobre latencia, throughput ni requisitos de memoria en producción más allá del tamaño del fichero.
- El modelo fue creado en 2026-02-24 y actualizado en 2026-12-16; la información de la model card corresponde a la release check 1.5.1.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/CAFormer_B36
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/CAFormer_B36
