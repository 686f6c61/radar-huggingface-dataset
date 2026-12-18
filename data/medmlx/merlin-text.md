# MedMLX/merlin-text

## Resumen

Merlin text encoder es el codificador de texto del modelo multimodal Merlin, desarrollado por Louis Blankemeier, Ashwin Kumar y colegas en la Universidad de Stanford. Su funcion es proyectar informes radiologicos en un espacio vectorial compartido de 512 dimensiones junto con las caracteristicas de imagen de tomografia computarizada (CT) extraidas por el modelo Merlin, de modo que texto e imagen sean comparables mediante similitud coseno. Este repositorio contiene la conversion a MLX del codificador de texto original, optimizada para Apple Silicon.

El modelo resuelve el problema de alinear semanticamente descripciones clinicas en lenguaje natural con estudios de imagen medica, permitiendo tareas como recuperacion de informes, clasificacion zero-shot de hallazgos o verificacion de coherencia entre un CT y su reporte. La relevancia actual radica en que facilita la investigacion reproducible en imagen medica sobre hardware de consumo Apple, sin necesidad de GPU dedicadas, manteniendo la licencia MIT del checkpoint original de Stanford.

La arquitectura subyacente es un Longformer base (transformer con atencion de ventana deslizante) con un limite de contexto de 1.024 tokens, acompanado de proyecciones contrastivas de imagen y texto hacia el espacio comun de 512 valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer base (transformer con atencion de ventana deslizante) |
| Parametros totales | no disponible (pesos FP32 de 507 MB en `text.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos originales de Stanford); tokenizer bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX), `text.safetensors` y `projection.safetensors` |

## Arquitectura y entrenamiento

El codificador de texto es un Longformer base con atencion de ventana deslizante, capaz de procesar hasta 1.024 tokens por informe. El repositorio incluye tanto el encoder (`encode_text`) como las proyecciones contrastivas de imagen y texto que mapean ambas modalidades a un espacio compartido de 512 dimensiones. El tokenizer es un BPE a nivel de byte proveniente de `allenai/longformer-base-4096`, con vocabulario y merges identicos a los del tokenizer Clinical-Longformer que carga el modelo original de Merlin.

El entrenamiento original (Blankemeier et al., Nature 2026) se basa en aprendizaje contrastivo entre cada CT y su informe radiologico asociado. La conversion a MLX selecciona el encoder de texto y ambas proyecciones del checkpoint `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt` de Stanford MIMI y reorganiza los tensores para el formato de MLX. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto clinico en un espacio de 512 dimensiones alineado con caracteristicas de imagen CT.
- Comparacion texto-imagen mediante similitud coseno (puntuaciones mas altas indican mayor acuerdo en el espacio aprendido).
- Extraccion de caracteristicas de texto independiente cuando no se proporciona `features_path`.
- Procesamiento de informes radiologicos de hasta 1.024 tokens.
- Integracion con el pipeline `merlin-mlx` y el paquete `medmlx` para flujos completos de CT a texto.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo de feature extraction.

## Casos de uso

- Recuperacion de informes radiologicos: dado un CT, calcular embeddings de imagen y comparar con embeddings de candidatos textuales para localizar el informe mas coherente; la ventana de 1.024 tokens cubre informes clinicos tipicos.
- Clasificacion zero-shot de hallazgos: puntuar terminos como "cirrhosis", "normal liver" o "ascites" contra un estudio concreto y ordenar por similitud coseno para priorizar hallazgos candidatos.
- Verificacion de coherencia informe-imagen: en control de calidad de datos, detectar discrepancias entre el CT y su reporte asociado comparando similitudes frente a un umbral calibrado.
- Investigacion en imagen medica sobre Apple Silicon: ejecutar experimentos de alineacion texto-imagen en portatiles con chip M-series sin depender de GPUs dedicadas, gracias a la conversion MLX.
- Construccion de indices vectoriales de informes: generar embeddings de un corpus de reportes para busqueda semantica y agrupamiento por similitud clinica.
- Anotacion asistida de datasets: usar las proyecciones contrastivas para sugerir etiquetas textuales a partir de caracteristicas de imagen en pipelines de curacion de datos (por ejemplo, sobre HCC-TACE-Seg de TCIA).
- Validacion de pipelines multimodales: servir como componente de referencia en pruebas de integracion del pipeline `merlin-mlx` antes de desplegar el modelo de imagen completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente un ejemplo cualitativo de similitud coseno con un CT de HCC-TACE-Seg (HCC_063):

| Texto | Similitud coseno con el escaneo |
|---|---:|
| cirrhosis | 0,49 |
| normal liver | 0,33 |
| ascites | 0,32 |

## Requisitos de hardware

- VRAM estimada: los pesos del encoder ocupan 507 MB en FP32 (`text.safetensors`); las proyecciones anaden un archivo adicional de menor tamano. El repositorio completo ocupa 0,5 GB.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; el modelo esta disenado para ejecutarse en memoria unificada de estos chips.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; no esta pensado para GPU NVIDIA/AMD en este formato, aunque el checkpoint original de Stanford es portable a PyTorch.
- Opciones de despliegue: paquete `merlin-mlx>=0.2.0` (instalable con `uv tool install --python 3.13 --with "merlin-mlx>=0.2.0" "medmlx[mcp]>=0.13.1"`), CLI `medmlx run merlin-text`, y API Python `from merlin_mlx.text import run as embed_text`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Espacio de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/merlin-text | Longformer base (encoder de texto) | 1.024 tokens | 512 dimensiones, alineado con imagen CT | MIT | Hugging Face, MLX |
| Stanford MIMI Merlin (original) | Multimodal CT + texto (Longformer + ResNet) | 1.024 tokens (texto) | 512 dimensiones | MIT | Hugging Face (`stanfordmimi/Merlin`) |
| MedMLX/merlin | Encoder de imagen CT | no aplica | 512 dimensiones | MIT | Hugging Face, MLX |
| Clinical-Longformer | Longformer base clinico | 4.096 tokens | no disponible | Apache 2.0 (tokenizer base) | Hugging Face (`allenai/longformer-base-4096` como base) |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse con informes radiologicos reales puede heredar sesgos de los datasets clinicos de origen.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un encoder), pero las similitudes coseno no son probabilidades y una puntuacion aislada carece de interpretacion absoluta; deben compararse textos contra un mismo escaneo.
- Limitaciones de contexto: maximo de 1.024 tokens por informe; informes mas largos requieren truncado o segmentacion.
- Limitaciones de idioma: no se especifican idiomas soportados; el tokenizer y el entrenamiento original estan orientados a informes clinicos en ingles.
- Restricciones de licencia: MIT para codigo y pesos originales; el tokenizer proviene de `allenai/longformer-base-4096` bajo Apache 2.0. Se debe citar Blankemeier et al., Nature (2026) al usar Merlin.
- Caveats para produccion: el modelo es de investigacion (`research` en los tags), no un dispositivo medico validado; no debe usarse para diagnostico clinico sin validacion regulatoria. Requiere CT en unidades Hounsfield y metadatos correctos (`Modality`, `IntensityUnits`, `SpatialUnits`) para el pipeline completo. La conversion MLX solo cubre Apple Silicon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/merlin-text
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-text/tree/main
- Modelo de imagen Merlin: https://huggingface.co/MedMLX/merlin
- Guia del modelo: https://medmlx.org/models/merlin-mlx/
- Repositorio GitHub merlin-mlx: https://github.com/MedMLX/merlin-mlx
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper original Merlin (Nature): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Codigo original Stanford MIMI: https://github.com/StanfordMIMI/Merlin
- Tokenizer base: https://huggingface.co/allenai/longformer-base-4096/tree/301e6a42cb0d9976a6d6a26a079fef81c18aa895
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
- Licencia MIT: https://huggingface.co/MedMLX/merlin-text/blob/main/LICENSE
- Licencia Apache 2.0 del tokenizer: https://huggingface.co/MedMLX/merlin-text/blob/main/LICENSE-APACHE
