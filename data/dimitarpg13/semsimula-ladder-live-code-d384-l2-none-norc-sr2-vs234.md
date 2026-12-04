# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234 (abreviado SR4a-CODE) es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. No es un transformer ni emplea atención: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecánica lagrangiana, en el que cada capa avanza los estados de los tokens un paso de un flujo amortiguado de segundo orden. El modelo se entrena sobre código Python (CodeParrot clean) y su interés es puramente científico: estudia si una red de este tipo puede comportarse como la discretización de un flujo continuo.

La variante concreta que nos ocupa explora el fenómeno de refinamiento (refinement): si las capas fueran pasos de integración de un mismo tiempo T = 8, dividir ese tiempo en más pasos debería dar resultados casi idénticos. Los modelos entrenados a un número fijo de pasos fallan esa prueba; este se entrena con el número de pasos N muestreado por paso de optimizador entre {2, 3, 4}. El veredicto del autor es que el refinamiento funciona solo dentro de la banda entrenada: a N = 3 y N = 4 mejora, pero a N = 8 pierde 1,39 nats.

Tiene 76.572.110 parámetros, dos capas, se entrenó con 315.392.000 tokens (19.250 pasos × 32 × 512) y alcanza una perplejidad de validación de 6,1423 en block 512 sobre el split de validación de CodeParrot. Su relevancia es experimental: sirve para estudiar arquitecturas no transformer con inferencia de memoria constante y para validar o refutar hipótesis pre-registradas sobre flujos conservativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (potential-flow language model, ParFLM): flujo amortiguado de segundo orden sobre un potencial gaussiano anisotrópico, sin atención, con integrador BAOAB/CFC; geometría riemanniana con métrica de Jacobi |
| Parametros totales | 76.572.110 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a block 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (conservative language model, ParFLM) en el que cada capa aplica un paso Δt de un flujo de segundo orden amortiguado sobre un potencial escalar gaussiano anisotrópico. No hay mecanismo de atención ni transformer: es un modelo attention-free con inferencia de memoria constante, integrado mediante BAOAB y CFC y formulado sobre geometría riemanniana con geodésicas y métrica de Jacobi. El modelo tiene dos capas (L = 2) y un ancho de 384 (d384), con espacio de Fock en la formulación.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean (Python), con el schedule WSD de la escalera durante 16.250 pasos y 3.000 adicionales en el suelo de learning rate, partiendo del paso 0 con semilla 0 sobre los mismos batches que SO-CODE. La innovación clave es el entrenamiento a pasos variables: en cada paso de optimizador se muestrea N de {2, 3, 4} y el paso j de la caminata usa la capa entrenada ⌊jL/N⌋, sin añadir parámetros. La ejecución duró 8,3 h en una sesión (1,55 s por paso), con pico de memoria de 60,5 GB en entrenamiento (46,2 GB en evaluación), norma de gradiente mediana de 0,45 tras el paso 2.000 y máximo de 1,94 (paso 750, warmup); sin normas no finitas y con el monitor de fugas SCAF en CLEAN en los pasos 5.000, 10.000 y 15.000.

## Capacidades

- Generación de texto de código Python: el modelo se entrenó exclusivamente sobre CodeParrot clean y su tarea declarada es text-generation.
- Modelado de lenguaje autorregresivo con evaluación de perplejidad a block 512.
- Inferencia de memoria constante gracias a la ausencia de atención y al flujo conservativo.
- Evaluación de refinamiento: puede ejecutarse con distintos números de pasos N (2, 3, 4, 6, 8) reutilizando las mismas capas entrenadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de pasos variables (variable-step), potencial gaussiano anisotrópico y formulación en espacio de Fock; no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas no transformer: permite comparar directamente un flujo conservativo de dos capas contra un baseline transformer del mismo presupuesto de tokens (315 M) en modelado de código, usando la perplejidad como métrica controlada.
- Estudio del refinamiento en flujos discretizados: el modelo es un banco de pruebas para medir la penalización ln(PPL_N / PPL_2) al cambiar el número de pasos de integración, con la banda entrenada {2, 3, 4} como referencia.
- Ablación de mecanismos pre-registrada: sirve para validar hipótesis fijadas de antemano sobre si el entrenamiento multi-paso corrige la falta de refinamiento de los modelos de paso fijo.
- Reproducción de experimentos de física informada: al ser un modelo pequeño (76 M parámetros, repo de 0,3 GB) y con licencia CC BY 4.0, se puede reentrenar y auditar en un solo servidor con GPU de 80 GB.
- Docencia y divulgación sobre modelos de energía y mecánica lagrangiana aplicados al lenguaje: su formulación explícita (potencial escalar, integrador BAOAB, métrica de Jacobi) lo hace útil para explicar alternativas a la atención.
- Evaluación de inferencia de memoria constante: adecuado para medir el coste de memoria y el throughput de un modelo sin atención en comparación con transformers del mismo tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Metrica | Valor | Contexto |
|---|---:|---|
| Perplejidad de validación (settled) | 6,1423 | block 512, media de las tres últimas evaluaciones de 500 pasos, primeros 2 M tokens de validación de CodeParrot |
| Perplejidad de validación (mejor) | 6,03 | paso 18.000 |
| Perplejidad SO-CODE (referencia) | 6,00 | mismo protocolo |
| Diferencia frente a SO-CODE | +2,5 % | settled 6,14 frente a 6,00 |

Evolución del entrenamiento (perplejidad):

| Paso | SO-CODE | SR4a-CODE | Diferencia |
|---:|---:|---:|---:|
| 500 | 44,02 | 49,55 | +12,6 % |
| 1.000 | 25,13 | 28,93 | +15,1 % |
| 2.000 | 17,67 | 18,91 | +7,0 % |
| 5.000 | 9,27 | 9,68 | +4,4 % |
| 10.000 | 7,45 | 7,91 | +6,2 % |
| 16.000 | 6,12 | 6,27 | +2,5 % |
| 18.000 | 5,87 | 6,03 | +2,7 % |
| 19.000 | 6,10 | 6,24 | +2,3 % |

Diferencia emparejada frente a SO-CODE (log-perplejidad, nats):

| Pasos | Diferencia | SD | Evaluaciones |
|---|---:|---:|---:|
| 2.000–4.000 | +0,052 | 0,019 | 5 |
| 8.000–10.500 | +0,049 | 0,011 | 6 |
| 11.000–16.000 | +0,034 | 0,007 | 11 |
| 16.000–19.000 | +0,025 | 0,002 | 7 |

Refinamiento (penalización ln(PPL_N / PPL_2) en nats, 12 batches fijos de 4 × 512 tokens):

| N | Δt | Entrenado a N | PPL SR4a-CODE | Penalización | PPL SO-CODE | Penalización |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 4,00 | sí | 5,21 | 0 | 5,06 | 0 |
| 3 | 2,67 | sí | 5,01 | −0,039 | 9,59 | +0,639 |
| 4 | 2,00 | sí | 5,07 | −0,027 | 20,91 | +1,418 |
| 6 | 1,33 | no | 8,17 | +0,450 | 50,95 | +2,311 |
| 8 | 1,00 | no | 20,98 | no disponible en el extracto | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M parámetros en fp32 los pesos ocupan unos 0,3 GB, y el pico de memoria de evaluación registrado por el autor es de 46,2 GB (incluye el estado del flujo y los batches de evaluación).
- GPU recomendadas: el autor reporta 60,5 GB de pico en entrenamiento (un paso N = 4 mantiene las activaciones de cuatro pasos de capa), lo que encaja en A100 80 GB o H100 80 GB.
- GPU de consumo: no hay datos publicados sobre ejecución en RTX 4090 u otras GPU de consumo; el pico de evaluación de 46,2 GB sugiere que no cabe en tarjetas de 24 GB sin optimizaciones no documentadas.
- Opciones de despliegue: solo se declara PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato de velocidad es el entrenamiento a 1,55 s por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (block 512, CodeParrot valid) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR4a-CODE (este) | 76,57 M | no disponible | 6,1423 (settled) | CC BY 4.0 | Hugging Face |
| SO-CODE (dimitarpg13) | 76,57 M | no disponible | 6,00 | no disponible en la información | Hugging Face |
| Variantes de la colección depth-on-code (2, 4 y 8 capas) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con transformers de referencia del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para generación de código fiable; su métrica principal es la perplejidad.
- Solo inglés y solo Python: entrenado sobre CodeParrot clean, sin cobertura multilingüe ni de otros lenguajes.
- El refinamiento no se generaliza fuera de la banda entrenada: a N = 8 la pérdida es de 1,39 nats y creció durante el entrenamiento.
- Coste frente al baseline: +2,5 % de perplejidad settled (6,14 frente a 6,00) y peor rendimiento que SO-CODE en todos los puntos de control registrados.
- Riesgo de alucinación: no evaluado; no hay datos de fidelidad factual ni de generación condicionada.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para ese fin.
- Advertencia operativa: el autor señala que la auditoría del paso 19.250 imprimió perplejidades nan, como en la mayoría de ejecuciones del notebook; el resultado settled se calcula con las evaluaciones de los pasos 18.000, 18.500 y 19.000.
- Memoria: el pico de evaluación de 46,2 GB limita el despliegue a hardware de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas sobre experimentos de refinamiento y pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Notebook de diagnóstico de la escalera de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
