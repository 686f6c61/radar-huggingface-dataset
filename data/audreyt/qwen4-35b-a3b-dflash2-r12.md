# audreyt/Qwen4-35B-A3B-DFlash2-r12

## Resumen

Qwen4-35B-A3B-DFlash2-r12 es un modelo borrador (draft model) de decodificación especulativa DFlash2, desarrollado por el usuario audreyt, diseñado para acelerar la inferencia de un modelo principal Qwen4-35B-A3B. No es un modelo de chat autónomo: por sí solo no genera texto utilizable y debe emparejarse con un modelo principal compatible en un runtime que soporte borradores DFlash2. Su relevancia radica en que reduce la latencia de generación en cargas de trabajo con tool calling, con una mejora medida del 37,63 % en tiempo de generación mediano frente al borrador de referencia RadixArk.

El modelo parte del fine-tune de contexto largo de Inco sobre el borrador de RadixArk, y se ha reentrenado en dos rondas con objetivos generados por un profesor cuantizado Swift-Qwen4-35B-A3B y con prompts del archivo público SayIt (CC0). Solo se entrenaron los tensores del borrador (78 tensores, 267.494.656 parámetros), manteniendo congelados el modelo principal, los embeddings, la cabeza de salida y tres tensores selectores.

Los pesos reales del repositorio suman 395.158.784 parámetros en formato safetensors BF16, con un tamaño de repo de 1,2 GB. La licencia es Apache-2.0 y el modelo está etiquetado como `inference: false`, lo que subraya su carácter de componente auxiliar no autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash2 sobre Qwen4-35B-A3B |
| Parámetros totales | 395.158.784 (safetensors); 267.494.656 entrenados (78 tensores del borrador) |
| Parámetros activos | no disponible (el modelo principal es A3B, pero el borrador no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (nativo) y Q8 empaquetado (`.yskn`, conversión con pérdida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y `.yskn` (Q8 empaquetado) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa para el modelo principal Qwen4-35B-A3B (arquitectura MoE con 35B totales y 3B activos, según la nomenclatura). El borrador DFlash2 predice tokens que el modelo principal verifica, acelerando la decodificación sin alterar la distribución objetivo. Solo se entrenaron los tensores del borrador; el resto del grafo (modelo principal, embeddings, cabeza de salida y tres selectores) permaneció congelado.

El entrenamiento se realizó en dos rondas. La primera usó 10.000 prompts sintéticos con objetivos generados por el profesor Swift-Qwen4-35B-A3B, más 400 prompts de aceptación reservados con plantillas distintas; la selección del checkpoint se hizo por mínima pérdida de validación interna (paso 1.234). La segunda ronda partió de ese checkpoint BF16: de 5.000 prompts, 3.600 usaron solo el campo `instruction` del archivo público SayIt (CC0) y 1.400 fueron sintéticos (600 de tool, 500 de código, 300 de matemáticas). Se usaron 4.896 prompts para entrenamiento y 104 para validación, con 600 adicionales reservados para evaluación y conjuntos de documentos disjuntos. Con semilla 42, learning rate máximo de 1e-5 y 32 posiciones por actualización, la pérdida de validación mínima se alcanzó en el paso 600 de 612. No se usaron conversaciones privadas ni las respuestas publicadas como objetivos.

## Capacidades

- Aceleración de decodificación especulativa: predice tokens para que el modelo principal Qwen4-35B-A3B los verifique, reduciendo la latencia de generación.
- Optimizado para tool calling: el entrenamiento incluyó 600 prompts sintéticos de herramientas y la evaluación se centró en casos de tool.
- Soporte de prompts de código y matemáticas en el entrenamiento (500 y 300 prompts sintéticos respectivamente).
- Integración con runtimes compatibles DFlash2: YASAKANI (Q8, flag `--dflash2`) y Splash (BF16, flag `--draft-model`).
- No es un modelo de chat: no produce salida de texto utilizable de forma autónoma.
- No soporta visión, audio ni agentes multi-paso por sí mismo; esas capacidades dependen del modelo principal.

## Casos de uso

- Aceleración de asistentes con tool calling: emparejado con Qwen4-35B-A3B en YASAKANI, reduce el tiempo mediano de generación de 265,0 ms a 155,7 ms en 55 prompts sintéticos de herramientas, lo que se traduce en menor latencia percibida en agentes que invocan APIs.
- Servicios de atención al cliente con latencia ajustada: al recortar el tiempo de decodificación, permite mantener conversaciones multi-turno con menor coste por token generado en el modelo principal.
- Pipelines de generación de código asistida: el borrador se entrenó con 500 prompts de código, por lo que puede acelerar la decodificación en IDE y CI/CD donde el modelo principal genera parches o tests.
- Herramientas de cálculo y conversión de unidades: los casos de tool del entrenamiento incluyen argumentos con unidades; útil en asistentes que rellenan parámetros de funciones, aunque la validación estricta de argumentos no es perfecta (53/60 en la comparación Swift).
- Despliegue en hardware de consumo: el borrador Q8 empaquetado ocupa espacio reducido y se ejecutó en una RTX 5090 con un objetivo de 32 GB, lo que permite montar un stack de inferencia acelerada en una sola GPU consumer de gama alta.
- Evaluación y benchmarking de decodificación especulativa: sirve como componente para medir tasas de aceptación y latencia en runtimes DFlash2 antes de adoptar un borrador en producción.

## Benchmarks y rendimiento

| Prueba | r12 | Referencia | Contexto |
|---|---|---|---|
| Latencia mediana de generación (55 prompts de tool, RTX 5090, Q8, objetivo 32 GB) | 155,7 ms | 265,0 ms (RadixArk) | Ahorro mediano pareado del 37,63 %; r12 más rápido en todos los casos |
| Tasa de decodificación en 100 prompts de tool (piloto Swift) | +40,85 % | borrador Inco original | Piloto, una ejecución por grupo |
| Tasa de decodificación en 60 prompts largos de tool (piloto Swift) | +63,37 % | borrador Inco original | Piloto, una ejecución por grupo |
| Tasa de decodificación en chino, inglés, código y matemáticas (piloto Swift) | entre -4 % y -7 % | borrador Inco original | No alcanzó los umbrales de adopción del piloto; la mayoría de sets limitados a 192 tokens |
| Coincidencia estricta de argumentos de tool (emparejamiento Swift) | 53/60 | no disponible | Fallos en cadenas de nombres de unidad con valores y dirección de conversión correctos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es un modelo de chat autónomo.

## Requisitos de hardware

- VRAM estimada: el borrador BF16 ocupa 1,2 GB de repo; el Q8 empaquetado es menor. El modelo principal Qwen4-35B-A3B requiere su propio presupuesto de VRAM (objetivo de 32 GB en las pruebas).
- GPU validadas: RTX 5090 (pruebas nativas con YASAKANI 0.7.3 y 0.7.4). No se documentan otras GPU.
- Cabe en GPU consumer de gama alta: sí, el borrador es ligero; el límite lo marca el modelo principal.
- Opciones de despliegue: YASAKANI (Q8, `--dflash2 q4_dflash2_r12_q8.yskn`) y Splash (BF16, `--draft-model` apuntando al directorio con `model.safetensors` y `config.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 155,7 ms por prompt de tool en RTX 5090 con Q8 y profundidad de borrador 7; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audreyt/Qwen4-35B-A3B-DFlash2-r12 | 395.158.784 (267.494.656 entrenados) | no disponible | 155,7 ms medianos en tool (RTX 5090) | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | 265,0 ms medianos en tool (RTX 5090) | no disponible | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | contexto largo (fine-tune) | +40,85 % y +63,37 % en tool; -4 % a -7 % en otros sets frente a r12 | no disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible (profesor cuantizado) | no disponible | Usado como profesor, no como borrador comparable | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: no produce texto utilizable sin el modelo principal Qwen4-35B-A3B y un runtime DFlash2 compatible.
- Sensibilidad a la partición del prefill: un prefijo reutilizado de 9 tokens de otra petición hizo que el modelo devolviera `2025-02-08` en lugar de `2月8日`, añadiendo un año no aportado por el usuario; el mismo resultado se reprodujo particionando el prefill en 9 + 390 tokens. No se debe confiar en el borrador para validar argumentos.
- Coincidencia estricta de argumentos de tool imperfecta: 53/60 en el emparejamiento Swift; los fallos fueron cadenas de nombres de unidad con valores y dirección de conversión correctos.
- Rendimiento no generalizado: la mejora del 37,63 % se midió solo en tool calling con Q8 en RTX 5090; no predice rendimiento en chat general ni en BF16.
- El piloto Swift no alcanzó los umbrales de adopción en chino, inglés, código y matemáticas (entre -4 % y -7 %), y la mayoría de sets estaban limitados a 192 tokens, por lo que describen solo el segmento inicial.
- La conversión Q8 es con pérdida, aunque los 66 tensores empaquetados pasaron verificación de lectura.
- No se establecieron calidad en generación larga, imágenes ni conversación general.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales más allá de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/audreyt/Qwen4-35B-A3B-DFlash2-r12
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Borrador original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Profesor cuantizado: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Dataset SayIt (CC0): https://huggingface.co/datasets/audreyt/sayit-archive-tw/tree/82dbe6bf7392081cfef3564814ba39d0aa68be4c
