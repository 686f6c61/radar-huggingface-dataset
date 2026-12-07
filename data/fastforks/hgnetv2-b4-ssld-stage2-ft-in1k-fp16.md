# fastforks/hgnetv2-b4-ssld-stage2-ft-in1k-fp16

## Resumen

hgnetv2-b4-ssld-stage2-ft-in1k-fp16 es una conversión a float16 del checkpoint `timm/hgnetv2_b4.ssld_stage2_ft_in1k`, un modelo de clasificación de imágenes basado en la arquitectura HGNetV2 (variante B4) entrenado con el esquema SSLD (Self-Supervised Learning Distillation) y ajustado fino sobre ImageNet-1k. Lo publica el proyecto fastforks, que se dedica a generar versiones cuantizadas de pesos existentes sin reentrenar, y no está afiliado a los autores originales del modelo.

El modelo original procede del ecosistema timm (PyTorch Image Models) y HGNetV2 es la familia de backbones convolucionales empleada en la serie de detectores RT-DETR de Baidu. Esta variante B4 es un clasificador de imágenes puro, no un modelo de lenguaje: no genera texto, no razona y no tiene ventana de contexto en el sentido de los transformers generativos.

La relevancia de esta ficha es acotada: se trata de una conversión de precisión (float32 a float16) que reduce el tamaño del fichero de 79,4 MB a 66,9 MB manteniendo la salida idéntica a la del original según la verificación del autor. Resulta útil para despliegues de clasificación de imágenes en GPU con requisitos de memoria ajustados, pero no aporta capacidades nuevas respecto al checkpoint de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (variante B4), red neuronal convolucional |
| Parametros totales | no disponible (repo de 0,1 GB; fichero de pesos de 66,9 MB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no generativo) |
| Tipos de cuantizacion | float16 (conversion desde float32; 2 de 403 tensores flotantes permanecen en float32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1000 clases) |
| Modelo base | timm/hgnetv2_b4.ssld_stage2_ft_in1k |
| Tamano del fichero | 66.939.664 bytes (66,9 MB) |
| SHA-256 | ddc5b0c82eae4c0dff0b343ebdf292d8765016fca6261c75ce93ef02a0530c8e |

## Arquitectura y entrenamiento

La arquitectura subyacente es HGNetV2 en su variante B4, una CNN diseñada por Baidu como backbone para la familia de detectores RT-DETR. Emplea bloques convolucionales con normalización por lotes y conexiones residuales, organizados en etapas (`stem.` y `stages.`). El checkpoint original de timm se entrenó con el esquema SSLD (Self-Supervised Learning Distillation), una técnica de destilación que combina aprendizaje autosupervisado con destilación desde un profesor, y posteriormente se ajustó fino sobre ImageNet-1k.

Esta publicación concreta no introduce ningún entrenamiento nuevo: es una conversión determinista de float32 a float16 realizada con la herramienta `convert_fp16.py` del proyecto fastforks. La conversión aplica redondeo a cada valor float32 y preserva en float32 un subconjunto de tensores: estadísticas de normalización, embeddings de posición y token, tensores de dimensión 0 o 1, matrices que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo superior a 1e-3) y todos los tensores bajo `stages.` y `stem.`, que el runner de fastforks computa en float32. Los nombres de claves, las formas y los tensores enteros se mantienen sin cambios.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales como backbone convolucional (uso típico en detección de objetos y pipelines de visión).
- Inferencia en float16 sobre CUDA con el runner de fastforks, o carga estándar con `load_state_dict` en PyTorch (que convierte los tensores float16 al dtype del modelo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes a gran escala en producción: el modelo asigna una de las 1000 clases de ImageNet a cada imagen; el formato float16 reduce el peso en memoria y acelera la inferencia en GPU con tensor cores, manteniendo la salida idéntica al original según la verificación del autor.
- Backbone para detección de objetos: HGNetV2 es el backbone de referencia de RT-DETR, por lo que sus características pueden reutilizarse en pipelines de detección que necesiten un extractor convolucional ligero.
- Etiquetado automático de datasets visuales: útil para preclasificar grandes volúmenes de imágenes antes de una revisión humana, dado el bajo coste computacional del modelo (66,9 MB).
- Moderación de contenido visual: clasificación rápida de imágenes en categorías amplias como paso previo a filtros más específicos.
- Despliegue en GPU de gama consumer: el reducido tamaño permite ejecutar el modelo junto a otros componentes en una sola GPU (por ejemplo, una RTX 5060 Ti, hardware usado en la verificación del autor).
- Prototipado e investigación en visión por computador: punto de partida reproducible con licencia Apache-2.0 para experimentos de clasificación y fine-tuning posterior.
- Verificación de pipelines de cuantización: sirve como caso de referencia para validar que una conversión float16 no altera la salida respecto al checkpoint float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (accuracy en ImageNet-1k, latencia, throughput) en la información disponible. La model card solo documenta la verificación de equivalencia numérica entre esta conversión y el original:

| Modo | Error medio / máximo en logits (este fichero) | Error medio / máximo en logits (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,001533 / 0,008068 (cota 0,008 / 0,033) | 0,001533 / 0,008068 (cota 0,008 / 0,033) | idéntica | PASS |
| kernels | 0,00152 / 0,007821 (cota 0,008 / 0,033) | 0,00152 / 0,007821 (cota 0,008 / 0,033) | idéntica | PASS |

La verificación se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130; todos los tensores que maneja el runner (parámetros, buffers y copias de kernels plegadas y reempaquetadas) son idénticos byte a byte en modo portable y kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 66,9 MB en float16 y el pico de memoria depende del tamaño de lote y de las activaciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de float16 (tensor cores); el autor verificó en una RTX 5060 Ti. Para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe holgadamente en GPU consumer: RTX 4090, RTX 5060 Ti, RTX 3060 y similares; también puede ejecutarse en CPU, aunque sin las ventajas de float16 en CUDA.
- Opciones de despliegue: runner de fastforks (que usa este fichero directamente en float16 sobre CUDA) o PyTorch estándar mediante `load_state_dict`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hgnetv2-b4-ssld-stage2-ft-in1k-fp16 (este) | no disponible (66,9 MB en fp16) | Imagen 224x224 (estandar ImageNet) | Apache-2.0 | safetensors fp16 | Conversion de precision, salida identica al original |
| timm/hgnetv2_b4.ssld_stage2_ft_in1k | no disponible (79,4 MB en fp32) | Imagen | Apache-2.0 | safetensors fp32 | Checkpoint original del que deriva este |
| Otras variantes HGNetV2 de timm (por ejemplo b2) | no disponible | Imagen | Apache-2.0 | safetensors | Distinto tamano de backbone; no se dispone de datos comparativos de accuracy en la informacion disponible |

No se dispone de datos de rendimiento (accuracy, latencia) que permitan una comparación cuantitativa con alternativas como ResNet, EfficientNet o ConvNeXt.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no admite instrucciones; cualquier expectativa de uso como LLM es incorrecta.
- Solo clasifica en las 1000 clases de ImageNet-1k; fuera de ese vocabulario visual su utilidad es la de un extractor de características.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-1k) en cuanto a representación de categorías, culturas y contextos visuales.
- Riesgo de error en imágenes ambiguas, de baja resolución o fuera de distribución; no se documentan métricas de calibración.
- La conversión float16 preserva la salida según la verificación del autor, pero esa verificación se realizó en un único entorno (RTX 5060 Ti, torch 2.14.1+cu130); otros entornos no están validados explícitamente.
- El proyecto fastforks no está afiliado a los autores originales; la responsabilidad de la conversión recae en sus mantenedores.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; los derechos de autor del modelo original permanecen con sus autores y el aviso NOTICE describe el cambio.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo día (2026-12-07), por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/hgnetv2-b4-ssld-stage2-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k
- Repositorio del proyecto fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia citada en la model card: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
