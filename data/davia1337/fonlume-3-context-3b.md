# davia1337/Fonlume-3-Context-3B

## Resumen

Fonlume 3 Context 3B es un adaptador LoRA experimental publicado por davia1337 sobre el modelo base Nanbeige4.3-3B (3.000 millones de parámetros, licencia Apache 2.0). Su tarea no es la generación de texto general, sino la limpieza de dictado: recibe una transcripción en bruto en portugués de Brasil, inglés o una mezcla de ambos y devuelve un borrador editado que corrige disfluencias, retractos y formato. Es la cuarta iteración (C4) de la familia Fonlume 3, continuación de Refine C2, y se entrenó con mensajes y párrafos más largos para mejorar la preservación del texto ya correcto.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX, con un adaptador cuantizado en 4 bits sobre el base de Xylolabs, y se distribuye junto a una demo local en Python. Su relevancia actual es acotada: es un experimento de autor único, sin descargas ni validación externa, que documenta de forma inusualmente honesta sus fallos. La model card reconoce que el modelo sigue alterando mensajes que deberían quedar intactos (46 de 374 casos) y que su benchmark se apoya en un conjunto ficticio de personas que aparece parcialmente en entrenamiento.

La cifra clave es la mejora frente a C2: en 374 casos públicos en inglés, C4 preservó 16 mensajes limpios más y generó 17 avisos menos de posible pérdida de palabras, manteniendo los mismos 47 aciertos en ediciones requeridas. No obstante, queda muy por debajo del sistema de referencia flow-ft en todas las métricas principales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre transformer Nanbeige4.3-3B) |
| Parámetros totales | 3B (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits MLX (base cuantizado Xylolabs); adaptador en BF16 para evaluación |
| Idiomas soportados | Portugués de Brasil (pt) e inglés (en), incluida mezcla de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); base en MLX 4 bits |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Nanbeige4.3-3B, un transformer de 3.000 millones de parámetros, mediante LoRA. La model card no detalla la arquitectura interna del base ni la configuración exacta del adaptador (rango, alpha, capas objetivo). El entrenamiento usa dos datasets propios: davia1337/Fonlume-3-Messages y davia1337/NexoCorpus, con mensajes y párrafos de mayor longitud que en la iteración anterior. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; el pipeline parece ser fine-tuning supervisado sobre pares de transcripción bruta y borrador editado.

La evaluación se realizó con decodificación greedy, base nativo en BF16 sobre CUDA (GPUs RTX 5090), con lotes de hasta 32 entradas y un límite de salida igual al prompt más largo más 64 tokens, acotado entre 128 y 2.048. El checkpoint seleccionado es el paso 290. La innovación principal no es arquitectónica sino de datos: el entrenamiento con mensajes más largos redujo los avisos de daño en entradas de 500 o más palabras de 22 a 13 y las ocurrencias de palabras perdidas de 1.488 a 524, aunque a costa de acertar solo 2 de 30 ediciones solicitadas en esos casos.

## Capacidades

- Limpieza de dictado: corrige disfluencias, retractos y peticiones de formato en transcripciones en bruto.
- Preservación de texto limpio: deja intactos mensajes que no necesitan cambios (138 de 184 en el benchmark público).
- Reparación de disfluencias: 9 de 18 casos resueltos correctamente.
- Manejo de retractos: 17 de 41 casos correctos.
- Formato: 2 de 22 peticiones de formato atendidas correctamente.
- Comandos hablados: 2 de 24 comandos interpretados correctamente.
- Bilingüe pt/en con mezcla de idiomas en el mismo mensaje.
- Ejecución local en Apple Silicon vía MLX con CLI de Python.

No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Limpieza de notas de voz en portugués: el modelo recibe la transcripción de un dictado y devuelve un borrador con puntuación y retractos corregidos, útil para usuarios que revisan el texto antes de enviarlo.
- Post-procesado de transcripciones en inglés para documentación interna: se integra en un pipeline que toma la salida de un ASR y genera un borrador editable, siempre con revisión humana.
- Dictado bilingüe pt/en: adecuado para profesionales que alternan idiomas en el mismo mensaje, ya que el modelo fue entrenado explícitamente con mezclas.
- Prototipado en Apple Silicon: sirve como banco de pruebas para evaluar adaptadores LoRA cuantizados en 4 bits sobre Mac antes de invertir en infraestructura GPU.
- Investigación sobre preservación de texto: el benchmark publicado y el código de evaluación permiten reproducir y comparar estrategias de limpieza de dictado.
- Edición asistida con revisión obligatoria: en flujos donde el borrador se muestra junto al original y el usuario decide qué aceptar, el modelo reduce el trabajo manual en mensajes largos.
- No es adecuado para inserción o envío automático de mensajes, según advierte el propio autor.

## Benchmarks y rendimiento

Resultados sobre el test público de Dictation Cleanup en inglés (374 casos, 184 limpios, 190 ediciones requeridas):

| Sistema | Limpios preservados / 184 | Ediciones correctas / 190 | Avisos de daño / 374 | Ocurrencias de palabras perdidas |
|---|---:|---:|---:|---:|
| Compose C1 | 49 | 23 | 256 | 12.944 |
| Refine C2 (paso 704) | 122 | 47 | 82 | 2.353 |
| Scale C3 (paso 967) | 113 | 43 | 92 | 2.080 |
| C3best (paso 64) | 120 | 45 | 94 | 2.814 |
| Context C4 (paso 290) | 138 | 47 | 65 | 1.126 |
| flow-ft (referencia externa) | 164 | 90 | 36 | 292 |

Frente a C2, la preservación de limpios sube 8,70 puntos porcentuales y la tasa de daño baja 4,55 puntos. Los intervalos de confianza exploratorios al 95 % son +3,95 a +14,81 para preservación, −7,14 a −2,32 para daño y −2,60 a +2,70 para ediciones correctas. En mensajes de 500 o más palabras, C4 baja los avisos de daño de 22 a 13 y las palabras perdidas de 1.488 a 524, pero solo acierta 2 de 30 ediciones. En mensajes de menos de 50 palabras, preserva 60 de 73 limpios y acierta 30 de 80 ediciones (C2: 61 y 31). El benchmark no valida portugués, mezcla de idiomas, hablantes no vistos ni transcripciones reales de micrófono.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el base de 3B en 4 bits MLX requiere aproximadamente 2-3 GB de memoria unificada, aunque el dato no se confirma en la información proporcionada.
- GPU de referencia para evaluación: RTX 5090 en CUDA con BF16 nativo.
- Apple Silicon: soportado mediante MLX con el base cuantizado de Xylolabs; requiere Python 3.12 y uv.
- GPU de consumo: el base de 3B en 4 bits cabe previsiblemente en GPUs de consumo, pero no se documentan requisitos oficiales.
- Despliegue: CLI de Python del repositorio nexo-model; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 3 Context 3B | 3B (adaptador LoRA) | No disponible | Limpieza de dictado | Apache 2.0 | Hugging Face, 0 descargas |
| Fonlume 3 Refine 3B (C2) | 3B | No disponible | Limpieza de dictado | Apache 2.0 | Hugging Face |
| Fonlume 3 Compose 3B (C1) | 3B | No disponible | Limpieza de dictado | Apache 2.0 | Hugging Face |
| flow-ft | No disponible | No disponible | Limpieza de dictado | No disponible | Predicciones publicadas en el repo del benchmark |

Dentro de la propia familia, C4 es la mejor versión en preservación de texto limpio y en reducción de daño, pero no supera a flow-ft en ninguna métrica principal. No se dispone de comparación con modelos generalistas de 3B para esta tarea concreta.

## Limitaciones y advertencias

- El modelo sigue alterando mensajes que deberían quedar intactos: 46 de 374 casos en el benchmark público.
- En mensajes largos (500+ palabras) apenas acierta ediciones solicitadas (2 de 30) y puede omitir cientos de ocurrencias de palabras (hasta 365 en el peor caso limpio).
- El benchmark se apoya en 44 personas ficticias, 34 de las cuales aparecen en entrenamiento (254 casos), lo que limita la generalización.
- No hay validación en portugués, mezcla de idiomas, hablantes no vistos ni transcripciones reales de micrófono.
- El chequeo de daño puede marcar como error una reformulación válida y no detectar cambios de significado; no certifica precisión factual.
- Riesgo de alucinación y de pérdida de nombres, fechas, cantidades, negaciones, peticiones y condiciones.
- El autor recomienda mantener desactivada la inserción y el envío automáticos y revisar siempre el borrador junto al original.
- No se debe apilar con el adaptador C2: contaría dos veces las actualizaciones anteriores.
- La CLI cuantizada local puede producir borradores distintos a los del benchmark.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de validación externa desaconsejan producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Context-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base MLX 4 bits: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit/tree/ba34e6093c3b7342174bc1d9d10bb2f40cfec095
- Demo local en Python: https://github.com/davi-1337/fonlume-3-demo
- Evolución de los modelos: https://github.com/davi-1337/nexo-model
- Colección Fonlume 3: https://huggingface.co/collections/davia1337/fonlume-3-6b1f40ce71bfb89b06122bc1
- Dataset Dictation Cleanup: https://github.com/AbhishekBarali/dictation-cleanup-dataset/tree/a587a62960bc40b24c717c2524d03062c9208ffa
- Scorer publicado: https://github.com/AbhishekBarali/dictation-cleanup-dataset/blob/a587a62960bc40b24c717c2524d03062c9208ffa/scoring/score_comparison.py
- Predicciones flow-ft: https://github.com/AbhishekBarali/dictation-cleanup-dataset/blob/a587a62960bc40b24c717c2524d03062c9208ffa/model-outputs/heldout-374/flow-ft.jsonl
- Código de evaluación: https://github.com/davi-1337/nexo-model/tree/3a97398d512ab6c78b94fc176f03905da2a63710/lab/linux/nanbeige
- Refine C2: https://huggingface.co/davia1337/Fonlume-3-Refine-3B
- Compose C1: https://huggingface.co/davia1337/Fonlume-3-Compose-3B
- Scale C3: https://huggingface.co/davia1337/Fonlume-3-Scale-3B
