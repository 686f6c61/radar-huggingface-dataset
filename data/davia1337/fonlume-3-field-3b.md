# davia1337/Fonlume-3-Field-3B

## Resumen

Fonlume 3 Field 3B es un adaptador LoRA experimental publicado por el usuario davia1337 sobre el modelo base Nanbeige/Nanbeige4.3-3B. Su propósito concreto es la edición de mensajes dictados en portugués brasileño, inglés y mezclas de ambos idiomas: se sitúa después del reconocimiento de voz y antes del envío o inserción del texto, proponiendo correcciones de disfluencias, símbolos hablados y retractaciones. No es un modelo de propósito general, sino una pieza de un pipeline de limpieza de dictado.

El adaptador se distribuye en formato MLX para Apple Silicon y hereda el entrenamiento del adaptador previo Context C4, al que añade 194 pares de dictado simulado. La model card es explícitamente cauta: C4 sigue siendo la opción por defecto más sólida en el test público en inglés, y las mejoras de C5 (Field) son pequeñas y con intervalos de confianza que cruzan cero. El autor recomienda mantener siempre el texto original visible y revisar manualmente correcciones, números, nombres, negaciones, peticiones y condiciones antes de usar cualquier borrador.

El modelo tiene 3B parámetros (heredados del base Nanbeige4.3-3B), licencia Apache 2.0, idiomas portugués e inglés, y está pensado para ejecutarse localmente en Mac con cuantización 4-bit. Es relevante como ejemplo de adaptación muy especializada con evaluación honesta y de un caso de uso concreto (post-procesado de dictado) que rara vez se aborda en modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Nanbeige4.3-3B) con adaptador LoRA |
| Parametros totales | 3B (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, runtime local); BF16 en evaluación CUDA |
| Idiomas soportados | Portugués (pt), inglés (en), mezcla pt/en |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador); base MLX 4-bit separado; evaluación en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Nanbeige4.3-3B, un transformer de 3B parámetros, mediante LoRA. El entrenamiento parte de la mezcla heredada de Context C4 (3.809 filas por época) y añade tres pasadas sobre 194 pares de dictado de Field, más 182 controles de copia adicionales, totalizando 4.573 filas antes de la alineación de batches. Los datos provienen del dataset Field Messages (218 ejemplos originales simulados creados con OpenAI Codex), con 8 ejemplos reservados por grupo de idioma para desarrollo; los 194 restantes se reparten en 56 en portugués, 78 en inglés y 60 mixtos, de los cuales 12 ya estaban limpios.

La innovación no está en la arquitectura sino en el enfoque de datos: pares de dictado simulado con disfluencias, retractaciones y símbolos hablados, más controles de copia para preservar mensajes ya limpios. La evaluación se hizo con base BF16 nativa, decodificación greedy en CUDA, batches de hasta 32 filas y un límite de salida igual al prompt más largo del batch más 64 tokens, acotado entre 128 y 2.048. Las generaciones vacías o sin terminar devuelven la entrada. El autor advierte que el runtime MLX cuantizado puede producir borradores distintos a los de la evaluación CUDA.

## Capacidades

- Edición de mensajes dictados: corrige disfluencias, retractaciones y símbolos hablados en portugués, inglés y mezcla de ambos.
- Preservación de mensajes ya limpios mediante controles de copia entrenados.
- Detección y corrección de retractaciones del tipo "quiero decir", "perdón" o equivalentes en portugués.
- Normalización de símbolos hablados (por ejemplo, signos dictados verbalmente).
- Procesamiento de mensajes largos (evaluado hasta 56 mensajes de 500 palabras o más).
- Ejecución local en Apple Silicon mediante MLX 4-bit.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma declarada.
- Sin capacidades de visión, audio ni modo thinking.

## Casos de uso

- Post-procesado de dictado por voz en portugués: el modelo recibe la transcripción ASR y propone un borrador limpio, corrigiendo disfluencias y retractaciones antes de que el usuario lo revise y envíe.
- Limpieza de mensajes en inglés para equipos que trabajan con asistentes de voz: adecuado para dictados cortos y medianos donde el usuario mantiene el original visible.
- Flujos bilingües pt/en: el modelo está entrenado para mezclas de ambos idiomas, útil en equipos o usuarios que alternan lenguas al dictar.
- Herramienta de revisión asistida en aplicaciones de mensajería: se integra como paso previo al envío, nunca con inserción o envío automático, tal como recomienda el autor.
- Prototipado de pipelines de dictado en Mac: el formato MLX 4-bit permite probar el adaptador localmente en Apple Silicon sin GPU dedicada.
- Investigación sobre limpieza de dictado: sirve como referencia de evaluación con test público, scorer oficial y análisis de intervalos de confianza por bootstrap agrupado por persona ficticia.
- Generación de borradores para revisión humana en entornos donde la exactitud factual es crítica: el modelo propone, el humano verifica números, nombres, negaciones y condiciones.

## Benchmarks y rendimiento

Resultados en el test público de Dictation Cleanup (374 entradas en inglés), con el scorer oficial. Las dos últimas columnas son mejores cuando son más bajas.

| Sistema | Clean preserved / 184 | Correct edits / 190 | Damage flags / 374 | Missing word occurrences |
|---|---:|---:|---:|---:|
| Compose C1 | 49 | 23 | 256 | 12.944 |
| Context C4, step 290 | 138 | 47 | 65 | 1.126 |
| Field C5, step 168 | 134 | 46 | 73 | 1.264 |
| flow-ft (predicciones publicadas) | 164 | 90 | 36 | 292 |

Cambios de comportamiento de C5 respecto a C4: coincidió en 11 de 18 reparaciones de disfluencias (frente a 9), en 8 de 15 símbolos hablados (frente a 7) y solo en 14 de 41 retractaciones (frente a 17). Resolvió tres damage flags existentes e introdujo once nuevos. En los 56 mensajes de al menos 500 palabras, C5 preservó 16 de 26 entradas limpias y coincidió en 3 de 30 ediciones requeridas, con 16 casos de posible pérdida de palabras (frente a 13 de C4); en una salida el scorer contó 378 ocurrencias de palabras faltantes.

Incertidumbre (C5 menos C4): preservación limpia −2,17 puntos porcentuales, ediciones correctas −0,53 y tasa de daño +2,14, con intervalos del 95% de [−5,63; +0,63], [−3,04; +2,96] y [0,00; +4,05] respectivamente, usando 10.000 muestras bootstrap emparejadas agrupadas por persona ficticia. Las diferencias son pequeñas y los intervalos alcanzan o cruzan cero. El autor señala que 34 de las 44 personas del test aparecieron en el material de entrenamiento heredado (254 casos), por lo que el benchmark no establece rendimiento en usuarios desconocidos, transcripciones reales de micrófono ni el runtime MLX cuantizado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 3B parámetros y el adaptador se ejecuta en 4-bit MLX, lo que sugiere un consumo moderado en Apple Silicon.
- GPU recomendadas: el autor documenta evaluación en CUDA con BF16 (GPU no especificada); el runtime local objetivo es Apple Silicon.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs consumer con suficiente memoria para un modelo de 3B en 4-bit; el autor no publica cifras concretas.
- Opciones de despliegue: MLX en Apple Silicon (runtime documentado); el CLI oficial usa Python 3.12, uv y el base MLX 4-bit separado (Xylolabs/Nanbeige4.3-3B-MLX-4bit).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en test público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 3 Field 3B (C5) | 3B | no disponible | 134/184 limpios, 46/190 ediciones, 73 flags | Apache 2.0 | Hugging Face (MLX) |
| Fonlume 3 Context 3B (C4) | 3B | no disponible | 138/184 limpios, 47/190 ediciones, 65 flags | Apache 2.0 | Hugging Face |
| Fonlume 3 Compose 3B (C1) | 3B | no disponible | 49/184 limpios, 23/190 ediciones, 256 flags | Apache 2.0 | Hugging Face |
| flow-ft | no disponible | no disponible | 164/184 limpios, 90/190 ediciones, 36 flags | no disponible | Predicciones publicadas en GitHub |

## Limitaciones y advertencias

- C4 sigue siendo la opción por defecto más sólida en el test público en inglés; C5 no demuestra superioridad y sus diferencias tienen intervalos que cruzan cero.
- Los ejemplos de entrenamiento nuevos no establecen mejor rendimiento en portugués ni en dictado mixto.
- Riesgo de pérdida de palabras: el scorer detectó más flags de daño en C5 que en C4, y una parafrasis puede disparar el aviso mientras un error factual puede pasar desapercibido.
- Los mensajes largos (500 palabras o más) requieren revisión cuidadosa: baja preservación de entradas limpias y pocas ediciones correctas.
- El benchmark se ha usado repetidamente y 34 de las 44 personas del test aparecieron en el entrenamiento heredado, por lo que no mide generalización a usuarios nuevos.
- No se ha validado con transcripciones reales de micrófono ni con el runtime MLX cuantizado.
- El autor recomienda mantener el original visible, revisar correcciones, números, nombres, negaciones, peticiones y condiciones, y evitar inserción o envío automáticos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es experimental y no debe desplegarse sin supervisión humana en flujos críticos.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Field-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit/tree/ba34e6093c3b7342174bc1d9d10bb2f40cfec095
- Adaptador previo Context C4: https://huggingface.co/davia1337/Fonlume-3-Context-3B
- Adaptador Compose C1: https://huggingface.co/davia1337/Fonlume-3-Compose-3B
- Dataset Field Messages: https://huggingface.co/datasets/davia1337/Fonlume-3-Field-Messages
- Dataset Fonlume-3-Messages: https://huggingface.co/datasets/davia1337/Fonlume-3-Messages
- Dataset NexoCorpus: https://huggingface.co/datasets/davia1337/NexoCorpus
- Repositorio nexo-model: https://github.com/davi-1337/nexo-model
- Builder de entrenamiento Field: https://github.com/davi-1337/nexo-model/blob/7616bd3d7f38a7c193a8acc705f5b4223de786c1/lab/field/messages.py
- Código de scoring público: https://github.com/davi-1337/nexo-model/blob/7616bd3d7f38a7c193a8acc705f5b4223de786c1/lab/compose/score_public.py
- Dataset Dictation Cleanup: https://github.com/AbhishekBarali/dictation-cleanup-dataset/tree/a587a62960bc40b24c717c2524d03062c9208ffa
- Scorer oficial: https://github.com/AbhishekBarali/dictation-cleanup-dataset/blob/a587a62960bc40b24c717c2524d03062c9208ffa/scoring/score_comparison.py
- Predicciones flow-ft: https://github.com/AbhishekBarali/dictation-cleanup-dataset/blob/a587a62960bc40b24c717c2524d03062c9208ffa/model-outputs/heldout-374/flow-ft.jsonl
