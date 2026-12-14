# davia1337/Fonlume-3-Refine-3B

## Resumen

Fonlume 3 Refine 3B es un adaptador LoRA experimental desarrollado por davia1337 sobre el modelo base Nanbeige4.3-3B. Su función es la de un editor de texto para borradores de dictado: recibe una transcripción en portugués de Brasil, inglés o una mezcla de ambos y sugiere una edición en el mismo idioma, gestionando reinicios, muletillas y correcciones propias del habla espontánea. Es la continuación C2 del modelo Compose C1 del mismo autor.

El modelo no es un modelo fundacional autónomo, sino un adaptador de rango 8 que se carga sobre el base congelado. Está orientado a un flujo muy concreto: transcripción de voz seguida de limpieza supervisada por una persona. No realiza reconocimiento de voz ni captura de micrófono, tareas que quedan fuera de su alcance.

Su relevancia es doble: por un lado, aborda un caso de uso poco cubierto (limpieza de dictado con preservación de intención e incertidumbre); por otro, publica una evaluación honesta que expone sus propias limitaciones, con tasas de preservación de entradas limpias del 66,30% y de coincidencia exacta de ediciones requeridas del 24,74%. Es un artefacto experimental, no un componente listo para producción sin supervisión humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (base Nanbeige4.3-3B), rank 8 en query y value |
| Parámetros totales | 3B (base) + 425.984 parámetros entrenables del adaptador |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | base cuantizado a 4 bits en la ruta MLX; evaluación en BF16 |
| Idiomas soportados | portugués de Brasil (pt), inglés (en), mezcla de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA en float32 (16 tensores); base en MLX 4-bit o BF16 |
| Librería | MLX (Apple Silicon), PyTorch/CUDA para entrenamiento y evaluación |
| Dataset de entrenamiento | davia1337/Fonlume-3-Messages, davia1337/NexoCorpus |

## Arquitectura y entrenamiento

El adaptador se inicializa desde los 16 tensores float32 del LoRA de Compose C1 y se entrena manteniendo el base Nanbeige4.3-3B congelado. Las dos pasadas por los bloques físicos 18 a 21 comparten actualizaciones de query y value con rango 8; alpha 16 fija una escala de 2,0. El total de parámetros entrenables es de 425.984.

La mezcla de entrenamiento contiene 2.912 filas por época y 2.521 pares distintos: 638 filas de 319 entradas de Compose repetidas dos veces, 999 filas de la receta estricta de NexoCorpus (incluyendo 40 pares de Barali) y 1.275 pares auxiliares de Barali. La validación incluye 20 ejemplos de Compose, 36 de desarrollo estricto y 64 de desarrollo Barali, con 120 pares distintos y sin repetición exacta de pares de entrenamiento. Se usó PyTorch 2.8.0 con CUDA 12.8, AdamW, learning rate 0,000095, weight decay 0,01, límite de norma de gradiente 1, batches de ocho y semilla 743. Solo los tokens de respuesta y el token final de fin contribuyeron a la pérdida.

El objetivo de entrenamiento cubre reinicios, muletillas y correcciones preservando la intención y la incertidumbre del hablante. No se documenta uso de RLHF ni DPO.

## Capacidades

- Edición de transcripciones de dictado en portugués de Brasil, inglés o mezcla de ambos, manteniendo el idioma de entrada.
- Gestión de reinicios y autocorrecciones del habla ("cuatro, digo, seis cajas").
- Eliminación de muletillas y ruido conversacional preservando la intención original.
- Conservación de condiciones, negaciones, cantidades y fechas cuando el modelo acierta.
- Generación de texto general (heredada del base Nanbeige4.3-3B).
- No realiza reconocimiento de voz ni captura de micrófono.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking; la evaluación se realizó con thinking desactivado.

## Casos de uso

- Limpieza de notas de voz para actas de reunión: el modelo recibe la transcripción cruda de una intervención y devuelve un borrador editable que elimina repeticiones y muletillas, siempre con revisión humana antes de fijar el texto.
- Post-procesado de dictado en aplicaciones de productividad personal: integrado tras un motor de ASR, sugiere una versión refinada que el usuario acepta o rechaza, manteniendo visible la transcripción original.
- Normalización de mensajes de voz en portugués de Brasil para correo o mensajería: convierte un audio transcrito en un párrafo legible conservando el idioma y el registro del hablante.
- Edición bilingüe para equipos que alternan portugués e inglés: al mantener el idioma de entrada, sirve en contextos de trabajo con code-switching sin forzar traducción.
- Herramienta de accesibilidad para usuarios con movilidad reducida que dictan: el modelo reduce el esfuerzo de revisión al proponer una versión limpia del texto dictado.
- Investigación sobre edición controlada de texto: la publicación de la evaluación y del scorer permite reproducir y comparar variantes del adaptador en el mismo conjunto de prueba.

## Benchmarks y rendimiento

Evaluación sobre los 374 ejemplos públicos en inglés del Dictation Cleanup Dataset de Abhishek Barali, con base BF16 congelado en NVIDIA A100 80 GB PCIe, decodificación greedy y thinking desactivado. Cada métrica tiene su propio denominador.

| Medida | Casos | Tasa |
|---|---:|---:|
| Entrada limpia preservada exactamente | 122 / 184 | 66,30% |
| Edición requerida coincidente exacta | 47 / 190 | 24,74% |
| Entrada limpia preservada, permitiendo diferencias cosméticas | 143 / 184 | 77,72% |
| Edición requerida coincidente, permitiendo diferencias cosméticas | 59 / 190 | 31,05% |
| Indicador de daño (menor es mejor) | 82 / 374 | 21,93% |

El chequeo de daño detectó 2.353 ocurrencias de palabras ausentes en la predicción respecto a la respuesta esperada. De 205 fallos estrictos, 172 se clasificaron como sustantivos y 33 como cosméticos, incluyendo 26 diferencias de salto de línea. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base es de 3B; en 4 bits la ruta MLX requiere aproximadamente 2-3 GB, en BF16 en torno a 6-7 GB.
- GPU recomendadas: la evaluación se realizó en NVIDIA A100 80 GB PCIe; para inferencia basta una GPU consumer con suficiente VRAM para el base cuantizado.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en BF16 y en 4 GB o más en cuantización 4-bit.
- Opciones de despliegue: MLX en Apple Silicon (ruta documentada con conversión pinneada de Xylolabs a 4 bits), PyTorch/CUDA para generación; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 3 Refine 3B | 3B + LoRA (425.984 entrenables) | no disponible | Edición de dictado pt/en | Apache 2.0 | Hugging Face |
| Fonlume 3 Compose 3B (C1) | 3B + LoRA | no disponible | Edición de dictado pt/en | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 3B | no disponible | Modelo fundacional | no disponible en la información | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; el autor advierte explícitamente que la evaluación no establece que C2 sea mejor que C1.

## Limitaciones y advertencias

- En la prueba de limpieza en inglés, el modelo modificó 62 de 184 entradas que debían permanecer intactas (33,70% de fallo en preservación exacta).
- El indicador de daño marcó 82 de 374 casos (21,93%) con posible pérdida de contenido; se contabilizaron 2.353 ocurrencias de palabras ausentes.
- La evaluación cubre solo ejemplos en inglés de una única fuente; no mide portugués, cambio de idioma, audio real ni calidad de escritura valorada por evaluadores independientes.
- El conjunto de entrenamiento comparte personas ficticias con la evaluación pública, aunque el archivo de evaluación se mantuvo fuera del entrenamiento.
- La ruta en Apple Silicon usa base cuantizado y límites de salida distintos, por lo que las predicciones pueden diferir de las de CUDA.
- Riesgo de alucinación y de alteración de hechos: una paráfrasis puede disparar el indicador de daño y un dato erróneo puede escaparse de él.
- No debe usarse para inserción, envío o ejecución automática de peticiones generadas; requiere revisión humana con la transcripción visible.
- No apto para producción sin supervisión: es un artefacto experimental con cero descargas y cero likes en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre calidad ni idoneidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Refine-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo predecesor Compose C1: https://huggingface.co/davia1337/Fonlume-3-Compose-3B
- Conversión MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Repositorio del proyecto: https://github.com/davi-1337/nexo-model
- Dataset de evaluación: https://github.com/AbhishekBarali/dictation-cleanup-dataset
- Scorer de evaluación: https://github.com/AbhishekBarali/dictation-cleanup-dataset/blob/a587a62960bc40b24c717c2524d03062c9208ffa/scoring/score_comparison.py
- Evaluación agregada: benchmarks/c2-public.json (dentro del repositorio del modelo)
- Script de generación CUDA: https://github.com/davi-1337/nexo-model/blob/84e1775324878d313727cced65a7dbb18f8cb4a8/lab/linux/nanbeige/grade_cuda.py
- Wrapper de scoring: https://github.com/davi-1337/nexo-model/blob/74aa5e819d51bc634e14ceef179fc89039903970/lab/compose/score_public.py
- Entrenador C2: https://github.com/davi-1337/nexo-model/blob/84e1775324878d313727cced65a7dbb18f8cb4a8/lab/linux/nanbeige/compose_cuda.py
- Mezcla de datos: https://github.com/davi-1337/nexo-model/blob/84e1775324878d313727cced65a7dbb18f8cb4a8/lab/compose/cuda_data.py
