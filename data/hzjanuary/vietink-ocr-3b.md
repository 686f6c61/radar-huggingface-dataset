# hzjanuary/VietInk-OCR-3B

## Resumen

VietInk-OCR-3B es un adaptador LoRA experimental para OCR en vietnamita, desarrollado por el usuario hzjanuary y publicado en Hugging Face. No se trata de un modelo independiente de 3B parámetros, sino de un adaptador PEFT que debe cargarse sobre el checkpoint base fijado `unsloth/DeepSeek-OCR-2` (revisión 5a79b7d84e82a025160ee8d4ebf200c251fcd85c). El adaptador tiene un tamaño de repositorio de 0,3 GB y se distribuye en formato safetensors bajo licencia Apache-2.0.

El modelo resuelve la extracción de texto de documentos en vietnamita mediante un ajuste fino con LoRA (rango y alpha 16) sobre 192 páginas sintéticas originales, con un entrenamiento de 48 pasos. Es relevante como ejemplo de adaptación ligera de un modelo OCR multimodal a un idioma concreto, aunque su carácter experimental y la ausencia de validación en documentos reales limitan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre DeepSeek-OCR-2 (modelo base multimodal de OCR) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA (rango y alpha 16) sobre el modelo base `unsloth/DeepSeek-OCR-2`, un modelo multimodal de OCR. El entrenamiento se realizó con 192 páginas sintéticas originales durante 48 pasos, con una pérdida final de 0,075809, un tiempo de ejecución de 521,2 segundos y un pico de VRAM CUDA reservada de 9.399.435.264 bytes (aproximadamente 9,4 GB). El notebook de entrenamiento y el collator OCR upstream provienen del notebook de DeepSeek OCR 2 de Unsloth (commit 721738b629b5d21611784e593df3d7350a33a536).

Los splits de desarrollo y test sintéticos separan frases fuente y fuentes tipográficas, pero reutilizan familias de maquetación. El checkpoint publicado corresponde a una ejecución de reentrenamiento del mismo corpus sintético y receta de 48 pasos; las mediciones previas del repositorio de investigación describen la ejecución inicial, no este checkpoint exacto. El SHA-256 del checkpoint es 2a37ea9ddc5898398434ae1818f2c08c6d6f2b481c974069d784a64c76e89d39 y su tamaño es de 345.908.528 bytes.

## Capacidades

- Extracción de texto (OCR) en vietnamita sobre imágenes de documentos.
- Funciona como adaptador PEFT que requiere el modelo base fijado; no es un modelo autónomo.
- Capacidades multimodales heredadas del modelo base DeepSeek-OCR-2 (no detalladas en la información proporcionada).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del vietnamita.

## Casos de uso

- Digitalización de documentos vietnamitas en entornos de investigación: el adaptador puede extraer texto de páginas escaneadas en vietnamita, aunque su uso está restringido a fines de investigación y no a extracción de alta criticidad.
- Prototipado de pipelines OCR para idiomas de bajos recursos: sirve como punto de partida para experimentar con ajuste fino LoRA sobre modelos OCR multimodales.
- Evaluación comparativa de adaptadores ligeros: permite medir el impacto de un ajuste LoRA de 48 pasos sobre un modelo base OCR en un idioma concreto.
- Generación de datos sintéticos de entrenamiento: el enfoque de páginas sintéticas con separación de frases y fuentes puede replicarse para otros idiomas.
- Investigación académica sobre OCR en vietnamita: útil para estudiar la brecha entre rendimiento en datos sintéticos y documentos reales.
- Integración en notebooks de experimentación: el notebook fijado documenta el generador, el collator y la rutina de inferencia para reproducir el flujo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER micro (subconjunto sintetico de 4 paginas, antes) | 77,15% |
| CER micro (subconjunto sintetico de 4 paginas, despues) | 3,41% |
| WER micro (subconjunto sintetico de 4 paginas, antes) | 97,46% |
| WER micro (subconjunto sintetico de 4 paginas, despues) | 4,66% |

Estos resultados corresponden a un subconjunto fijo de cuatro páginas sintéticas y no a resultados de conjunto completo ni de documentos reales. En la ejecución piloto inicial, dos escaneos reales completados presentaron un CER alto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el entrenamiento registró un pico de VRAM CUDA reservada de aproximadamente 9,4 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con el modelo base `unsloth/DeepSeek-OCR-2` fijado; se recomienda revisar el código remoto del modelo antes de habilitarlo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo base `unsloth/DeepSeek-OCR-2` es el punto de comparación natural, pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no es adecuado para calificación no supervisada, registros oficiales ni extracción de alta criticidad.
- Precisión en documentos reales no establecida; la ejecución piloto inicial mostró CER alto en dos escaneos reales.
- Los splits sintéticos separan frases y fuentes pero reutilizan familias de maquetación, lo que limita la generalización.
- No es un modelo autónomo de 3B: requiere el checkpoint base fijado y PEFT.
- El checkpoint publicado es una ejecución de reentrenamiento; las mediciones previas del repositorio no describen este checkpoint exacto.
- Licencia Apache-2.0 para el modelo base; el notebook de entrenamiento tiene licencia LGPL-3.0.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Restricciones de contexto e idioma: solo vietnamita; longitud de contexto no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hzjanuary/VietInk-OCR-3B
- Repositorio de investigación: https://github.com/hzjanuary/vietink-ocr
- Notebook fijado: https://github.com/hzjanuary/vietink-ocr/blob/22c757912d57220eabdb4e3e8aedec9f60d67f95/notebooks/vietink_ocr_3b_pilot.ipynb
- Modelo base: https://huggingface.co/unsloth/DeepSeek-OCR-2
