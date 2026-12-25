# Lucasgitguy-co/Xiaomi-OCR-0-CORD-MLX-LoRA

## Resumen

Xiaomi-OCR-0-CORD-MLX-LoRA es un adaptador LoRA cuantizado a 4 bits en formato MLX, desarrollado por Lucasgitguy-co sobre el modelo base xiaomi-research/Xiaomi-OCR-0. Está especializado en la extracción estructurada de recibos: mapea imágenes de tickets a JSON siguiendo el esquema de CORD (por ejemplo, campos como `menu` y sus elementos). No es un checkpoint independiente ni un adaptador PEFT estándar de Hugging Face: requiere cargar el modelo base con MLX-VLM y aplicar los pesos del adaptador.

El adaptador se entrena con el dataset CORD v2 (NAVER CLOVA, licencia CC BY 4.0) mediante aprendizaje supervisado con pérdida solo en el asistente, manteniendo congelados los pesos del modelo base y de la visión. Es relevante porque permite ejecutar extracción de recibos en hardware Apple con MLX por debajo de 1 GB adicionales respecto al modelo base, aunque los propios resultados publicados muestran un rendimiento todavía modesto (F1 micro por hoja de 0,294 frente a 0,040 del base).

El modelo está publicado con licencia Apache 2.0, tiene 28 descargas y 0 likes en el momento de redactar esta ficha, y su última actualización fue el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 8, alpha 16) sobre el modelo base Xiaomi-OCR-0; pipeline image-text-to-text con MLX-VLM |
| Parametros totales | No disponible (el adaptador LoRA es de rango 8; el tamaño exacto del adaptador no se indica) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (límite de procesado de 1.536 tokens por ejemplo; los ejemplos que lo superan se excluyen del entrenamiento) |
| Tipos de cuantizacion | Base cuantizado a 4 bits en formato MLX; el adaptador se aplica sobre la representación cuantizada del base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | weights.safetensors (formato MLX-VLM, con adapter_config.json asociado); no es formato PEFT ni GGUF (existe una versión GGUF aparte: CORD-LoRA-GGUF) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Xiaomi-OCR-0, un modelo multimodal de imagen-texto, y se aplica mediante MLX-VLM. El entrenamiento usó pérdida supervisada solo en el asistente, con los pesos del modelo base y del codificador visual congelados. La configuración de LoRA es rank 8 y alpha 16, con tasa de aprendizaje 5e-5, tamaño de lote 1 y acumulación de gradiente 8, durante hasta dos pasadas sobre el split de entrenamiento preparado. Las imágenes se redimensionan con un lado máximo de 640 píxeles y se descartan los ejemplos que superan 1.536 tokens procesados.

Los datos provienen de CORD v2 de NAVER CLOVA (CC BY 4.0): las imágenes se redimensionan y las anotaciones `gt_parse` se convierten en objetivos JSON para el asistente, manteniendo separados los splits oficiales de entrenamiento, validación y test. El repositorio incluye los ficheros de configuración y selección de checkpoint (`train.json`, `preparation.json`, `selected_checkpoint.txt`, `requirements-lock.txt`). No se incluye el conjunto de datos de entrenamiento. No se ha publicado ninguna innovación técnica adicional destacable.

## Capacidades

- Extracción de texto en imagen orientada a recibos y tickets, con salida en formato JSON estructurado según el esquema de CORD.
- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Capacidad experimental y limitada: es un adaptador LoRA, no un modelo generalista; sus funciones fuera de la extracción de recibos dependen del modelo base Xiaomi-OCR-0.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión avanzada, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Digitalización de tickets de compra: el adaptador convierte imágenes de recibos en JSON con campos como elementos de menú, precios y cantidades, directamente sobre Apple Silicon con MLX.
- Automatización de contabilidad de gastos: integrado en un pipeline que procesa recibos corporativos y valida los campos extraídos antes de importarlos al sistema de gastos.
- Apps locales de finanzas personales: ejecución en un Mac sin conexión, aplicando el LoRA sobre el base cuantizado a 4 bits y procesando lotes de recibos con la salida JSON.
- Prototipos de investigación en extracción de documentos: punto de partida reproducible para evaluar y afinar estrategias de LoRA sobre tareas de OCR estructurado.
- Pruebas de extracción de menús y tickets en castellano o inglés: el esquema CORD cubre tickets de comercios, aunque no hay evaluación publicada más allá del subconjunto del test.
- Validación comparativa frente al modelo base: útil para medir la mejora aportada por el LoRA frente a las variantes cuantizadas y sin adaptador, con los ficheros de evaluación incluidos.

## Benchmarks y rendimiento

Los resultados publicados proceden de los ficheros de evaluación incluidos (`baseline.json`, `quantized-baseline.json`, `finetuned.json`) y miden 100 ejemplos del test de CORD v2 redimensionados y filtrados por longitud; no es el benchmark oficial completo. F1 micro por hoja compara cada ruta y valor JSON exactamente, contando el orden del menú.

| Modelo | JSON valido | Coincidencia JSON exacta | F1 micro de hojas |
|---|---:|---:|---:|
| Xiaomi-OCR-0 | 66% | 0% | 0,040 |
| Xiaomi-OCR-0 cuantizado | 67% | 0% | 0,002 |
| Xiaomi-OCR-0 + este adaptador | 59% | 9% | 0,294 |

El adaptador acierta más campos, pero ligeramente menos respuestas se validan como JSON. Los datos se recogieron en la tarjeta el 8 de diciembre de 2026 y no se han vuelto a ejecutar.

## Requisitos de hardware

- VRAM adicional del adaptador: no disponible; el adaptador ocupa menos que el modelo base y el repositorio indica 0,0 GB de tamaño (probablemente pesos omitidos o no cuantificados en el cálculo).
- El modelo base está cuantizado a 4 bits en MLX, por lo que el requisito de memoria se acerca al del base en 4 bits; los datos específicos de VRAM no están disponibles.
- GPU recomendadas: Apple Silicon con MLX (entorno Apple), ya que el formato es MLX y la librería es mlx-vlm. No hay datos de despliegue en GPU NVIDIA.
- Opciones de despliegue: MLX-VLM con `mlx_vlm.load` y `prepare_model_for_training`; existe una versión GGUF para llama.cpp (`Xiaomi-OCR-0-CORD-LoRA-GGUF`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F1 micro de hojas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 (base) | no disponible | no disponible | 0,040 | Apache 2.0 | Hugging Face |
| Xiaomi-OCR-0 cuantizado | no disponible | no disponible | 0,002 | Apache 2.0 | Hugging Face |
| Este adaptador (CORD-MLX-LoRA) | LoRA rank 8 | no disponible | 0,294 | Apache 2.0 | Hugging Face |
| Xiaomi-OCR-0-Mirage-GGUF / MLX | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados comparativos con otros modelos de extracción de recibos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA experimental, no un checkpoint autónomo; requiere el modelo base Xiaomi-OCR-0 y MLX-VLM.
- No es un adaptador en formato PEFT: debe cargarse con el flujo de MLX-VLM y mantener `adapter_config.json` junto a `weights.safetensors`.
- Los resultados de evaluación cubren solo 100 ejemplos del test redimensionados y filtrados, no el benchmark CORD oficial; no se ha demostrado una mejora general de OCR.
- Se desconoce el solapamiento entre el preentrenamiento del modelo base y CORD, lo que puede sesgar los resultados.
- El texto pequeño puede volverse ilegible a la resolución máxima de 640 píxeles; pueden faltar campos JSON o generarse campos alucinados.
- El porcentaje de respuestas válidas como JSON baja del 67% al 59% con el adaptador.
- La calidad del JSON exacto es aún baja: coincidencia JSON exacta del 9%.
- Licencia Apache 2.0 para el adaptador y el base; los datos de entrenamiento CORD v2 son CC BY 4.0 de NAVER CLOVA y no se incluyen en el repositorio.
- Sesgos conocidos y capacidades multilingües: no disponibles.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-MLX-LoRA
- Modelo base Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Variante GGUF del LoRA: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-LoRA-GGUF
- Versión MLX del base: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Versión GGUF del base: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Colección de extracción OCR y documentos: https://huggingface.co/collections/Lucasgitguy-co/ocr-and-document-extraction-6aef2dccec54b8ce4d273468
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico (referencias de la tarjeta): `docs/paper.md`, `docs/paper.pdf`, `docs/citation.bib`
