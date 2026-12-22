# defiaudit/meddroid-v9-format-finetune-GGUF

## Resumen

MedDroid-v9 Format Fine-Tune (GGUF Q4_K_M) es un ajuste fino del modelo médico MedGemma 4B instruction-tuned de Google, desarrollado por DefiAudit para la competición MedDroid-v9 Hackathon en Kaggle. El modelo resuelve una tarea concreta: dado un informe clínico, generar una "segunda opinión" estructurada en JSON estricto con diagnóstico diferencial ordenado, códigos ICD-10, banderas rojas, comprobación de anclaje diagnóstico, preguntas no formuladas y las pruebas siguientes más económicas.

Se trata de un fine-tune únicamente de lenguaje (sin proyector de visión ni entrenamiento del tower visual del modelo base), construido sobre el LoRA publicado CryptoGod97/meddroid-v9-lora con rango r=8 y alpha=16 en todas las capas lineales, continuado en cuatro etapas sucesivas sobre datos sintéticos generados a partir del split de entrenamiento de MedCaseReasoning. El repositorio distribuye tres ficheros GGUF cuantizados a Q4_K_M para llama.cpp y Ollama, con el checkpoint gentle-v7 final como fichero recomendado.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste fino orientado a cumplimiento de formato sin sacrificar el ranking diagnóstico, con métricas de evaluación publicadas y trazabilidad completa de las etapas de entrenamiento y de las puertas de promoción fallidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MedGemma 4B instruction-tuned, fine-tune LoRA fusionado) |
| Parametros totales | No disponible de forma verificada (modelo base MedGemma 4B; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (tres ficheros GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | hai-def (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un transformer decoder-only instruction-tuned de la familia MedGemma, y se ajusta mediante LoRA de rango r=8 y alpha=16 aplicado a todas las capas lineales. El adaptador inicial es el LoRA publicado CryptoGod97/meddroid-v9-lora, que se continúa (no se reinicia) a lo largo de cuatro etapas. El entrenamiento se realizó íntegramente sobre pares sintéticos generados por modelo a partir de casos del split de entrenamiento de MedCaseReasoning, con verificación programática de solapamiento con los casos de test y los 20 casos puntuados (cero solapamiento).

Las etapas fueron: Stage 1 (checkpoint-16), 60 pares por rejection sampling con decodificación restringida por gramática, 2 épocas, lr 5e-5, 16 pasos; Stage 2 (checkpoint-44), 347 pares de hint-and-repair, 1 época, lr 2e-5; Gentle-v6 (checkpoint-27), 271 pares únicos, lr 8e-6, 34 pasos; Gentle-v7 (fichero recomendado), 127 pares únicos nunca vistos antes, lr 5e-6, 16 pasos. Se descartaron dos experimentos que no superaron sus puertas predefinidas: una ronda de 1.161 pares (el diferencial colapsó a una sola entrada) y una interpolación de pesos entre checkpoint-27 y gentle-v7 (se perdió el ranking).

La innovación técnica destacable es el uso de decodificación restringida por gramática GBNF junto con un post-procesador de reparación de eco, ambos incluidos en el bundle de inferencia. Ningún profesional médico revisó los datos de entrenamiento ni el modelo; los códigos ICD-10 se comprobaron solo a nivel de formato.

## Capacidades

- Generación de texto en inglés orientada a tareas clínicas y de razonamiento diagnóstico.
- Producción de salida JSON estricta según el esquema MedDroid Second Opinion: diagnóstico diferencial ordenado con códigos ICD-10, hechos a favor y en contra de cada posibilidad, banderas rojas (incluyendo medicamentos a suspender y pruebas a evitar), comprobación de anclaje diagnóstico, preguntas clave no formuladas y las pruebas siguientes más económicas.
- Cumplimiento de formato reforzado mediante gramática GBNF y post-procesador de reparación de eco.
- Capacidad conversacional (pipeline text-generation, etiqueta conversational).
- No incluye visión: el modelo es únicamente de lenguaje y el tower visual del modelo base no se entrenó; no hay fichero mmproj.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Segunda opinión diagnóstica estructurada: dado un informe clínico en inglés, el modelo genera un JSON con diagnóstico diferencial ordenado y códigos ICD-10, adecuado para sistemas de apoyo a la decisión que requieren salida parseable y auditable.
- Comprobación de anclaje diagnóstico: el modelo evalúa si un diagnóstico de trabajo sigue estando respaldado por la evidencia del caso, útil en revisiones de historias clínicas o auditorías de calidad asistencial.
- Identificación de preguntas no formuladas: el modelo propone preguntas clave que faltan en el informe, aplicable en triaje o en la preparación de entrevistas clínicas.
- Priorización de pruebas diagnósticas: el modelo sugiere las pruebas siguientes más económicas, útil en entornos con recursos limitados o en protocolos de uso racional de pruebas.
- Detección de banderas rojas y medicamentos a suspender: el modelo señala riesgos y fármacos a retirar, aplicable como capa de alerta en sistemas de revisión de prescripciones.
- Evaluación comparativa de fine-tunes: los tres checkpoints incluidos (checkpoint-16, checkpoint-44 y gentle-v7) permiten reproducir la comparativa de formato y ranking publicada en la model card.
- Integración en pipelines locales con llama.cpp u Ollama: al distribuirse en GGUF Q4_K_M, el modelo puede ejecutarse en entornos sin GPU de datacenter para prototipado y pruebas offline.

## Benchmarks y rendimiento

Evaluación con coincidencia estricta de palabras, temperatura 0,2, top-k 40, top-p 0,95, semilla 42, con gramática GBNF salvo que se indique lo contrario. Conjunto de selección de 80 casos (60 de validación + 20 puntuados):

| Checkpoint + gramática | Problemas de formato | Válidos | Top-1 | Válidos+top-1 | Válidos+top-5 |
|---|---|---|---|---|---|
| checkpoint-44 | 27/80 | 53 | 17 | 10 | 19 |
| gentle-v6 checkpoint-27 | 20/80 | 60 | 19 | 14 | 22 |
| gentle-v7 final (recomendado) | 12/80 | 68 | 18 | 14 | 24 |

Confirmación en 100 casos de validación nuevos, con regla escrita antes de la ejecución:

| Checkpoint + gramática | Problemas de formato | Válidos | Top-1 | Válidos+top-1 | Válidos+top-5 |
|---|---|---|---|---|---|
| gentle-v6 checkpoint-27 | 28/100 | 72 | — | 16 | 21 |
| gentle-v7 final (recomendado) | 23/100 | 77 | 21 | 18 | 24 |

Evaluación sin restricciones de gramática en 80 casos: checkpoint-16 con 52/80 problemas de formato, 28 válidos, 16 top-1 y 5 válidos+top-1; checkpoint-44 con 32/80 problemas de formato, 48 válidos, 17 top-1 y 9 válidos+top-1.

Historial de puertas: checkpoint-44 falló su puerta de promoción en top-1 (16 < 18) y se promovió por decisión explícita del autor. Gentle-v7 falló su puerta de superación frente a checkpoint-27+gramática en top-1 (18 < 19), pero ganó la confirmación en 100 casos nuevos en todas las métricas bajo la regla predefinida.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero recomendado pesa 2.489.893.856 bytes (aproximadamente 2,32 GiB); con Q4_K_M el modelo cabe holgadamente en GPUs de 8 GB de VRAM o menos, aunque no se publican mediciones de VRAM en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de fichero, cualquier GPU consumer con 6-8 GB de VRAM debería poder cargarlo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores; no se confirma con mediciones publicadas.
- Opciones de despliegue: llama.cpp y Ollama (cuantización Q4_K_M nativa); el bundle de inferencia incluye gramática GBNF y post-procesador de reparación de eco.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Format Fine-Tune (este) | Base 4B (no verificado) | No disponible | Formato 12/80, válidos 68/80, válidos+top-1 14/80 (selección); formato 23/100, válidos 77/100, válidos+top-1 18/100 (confirmación) | hai-def | GGUF en Hugging Face |
| google/medgemma-4b-it | 4B | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| CryptoGod97/meddroid-v9-lora | Adaptador LoRA sobre MedGemma 4B | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| checkpoint-16 (medgemma-4b-it.Q4_K_M.gguf) | Base 4B | No disponible | Sin gramática: formato 52/80, válidos 28/80, top-1 16/80 | hai-def | Incluido en el mismo repo |
| checkpoint-44 (meddroid-v9-ckpt44-Q4_K_M.gguf) | Base 4B | No disponible | Con gramática: formato 27/80, válidos 53/80, top-1 17/80 | hai-def | Incluido en el mismo repo |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el fine-tune no es una afirmación de precisión diagnóstica establecida; las métricas publicadas son sobre muestras pequeñas y con coincidencia estricta de palabras.
- Todos los datos de entrenamiento son sintéticos y generados por modelo; ningún profesional médico revisó los datos ni el modelo.
- Los códigos ICD-10 se comprobaron solo a nivel de formato (y en stage 2 contra la lista ICD-10-CM), nunca con verificación clínica.
- Riesgo de alucinación en contenido clínico: el modelo puede generar diagnósticos, códigos o recomendaciones plausibles pero incorrectos; no debe usarse como sustituto de juicio clínico.
- El modelo es solo de lenguaje: no procesa imágenes ni incluye proyector de visión, pese a derivar de un modelo base con capacidades multimodales.
- Soporte únicamente en inglés; no se documentan capacidades multilingües.
- Licencia hai-def (etiquetada como "other"): las restricciones de uso comercial no están detalladas en la información disponible y deben consultarse antes de un despliegue en producción.
- El post-procesador de reparación de eco tiene un efecto simulado y divulgado, no medido de forma independiente.
- El fichero recomendado (gentle-v7) falló su puerta de superación predefinida en top-1 frente a checkpoint-27+gramática; se recomienda por los resultados de la confirmación en 100 casos nuevos.
- Longitud de contexto no disponible: no se puede garantizar el manejo de informes clínicos extensos.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/defiaudit/meddroid-v9-format-finetune-GGUF
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA inicial: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Competición MedDroid-v9 Hackathon (Kaggle): https://www.kaggle.com/competitions/meddroid-v9-hackathon
