# dendriteholdings/Ingot-XXIII-9B-Q2

## Resumen

Ingot-XXIII-9B-Q2 es un modelo de generación de texto de 8.953.803.264 parámetros (aproximadamente 9B) publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que se mantiene más próxima a él. El modelo parte de prism-ml/Ternary-Bonsai-2-9B-gguf y aplica un fine-tune sobre los pesos no ternarios, manteniendo los códigos ternarios originales, para acercar la distribución de salida al profesor Qwen3.5-9B.

La relevancia del modelo es doble: por un lado, demuestra un pipeline de cuantización competitiva mediada por incentivos económicos (Bittensor) en lugar de por un laboratorio centralizado; por otro, ofrece pesos ternarios reales (1,75 bits por peso en el repack PTQ1_0) en un contenedor de 2 bits, lo que reduce el peso del modelo a entre 2,00 y 2,42 GB según el fichero. La métrica declarada es una divergencia KL por token de respuesta frente al profesor BF16 de 0,05587, frente a 0,05770 del modelo coronado al que superó.

El modelo se distribuye únicamente en formato GGUF y requiere un fork específico de llama.cpp (DendriteLabs/llama.cpp en el commit 40e2018), por lo que no es ejecutable con llama.cpp estándar. Está pensado para inferencia local en GPU y como base para experimentación con cuantización extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ternary Bonsai 2 9B / Qwen3.5-9B como profesor); pesos ternarios con escalas fp16 por bloque de 128 pesos |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 a 1,75 bits por peso (2,00 GB) y PQ2_0 a 2,125 bits por peso en contenedor de 2 bits (2,42 GB); mismas pesos ternarios en ambos ficheros |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); también existe un pack MLX de 2 bits para Apple Silicon en dendriteholdings/Ingot-XXIII-9B-MLX-2bit |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Ternary Bonsai 2 9B, que a su vez es una variante ternaria de un transformer de la familia Qwen3.5-9B. Los códigos ternarios se conservan intactos y el minero reajusta el resto de pesos (escalas y componentes no ternarios) para minimizar la divergencia respecto al profesor BF16. El empaquetado usa bloques de 128 pesos con sus códigos y escala fp16, de modo que cada peso decodifica al mismo valor en ambos ficheros publicados; el repack PTQ1_0 es sin pérdida respecto al fichero original del minero (Ingot-XXIII-9B-PQ2_0.gguf), y el mismo procedimiento aplicado al fichero PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el propio esquema de cuantización ternaria con rotación de Hadamard (heredada de Ingot-genesis-9B-Q2) y el proceso de selección por fidelidad al profesor medido como KL por token de respuesta, ponderado por dominio. La submission fue realizada por el hotkey de minero 5CSGVCutN6QrpzUEynvcY8oV8Xv2Rcs8MQ48CeHQjRjzcxdW (uid 118) y coronada a partir de la submission 9b818652-526d-43cb-aa79-9aa2346f4434.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generación de código y matemáticas: capacidad heredada del profesor Qwen3.5-9B, aunque no se publican evaluaciones específicas.
- Entrada de imágenes opcional: requiere añadir el tower de visión de prism-ml/Ternary-Bonsai-2-9B-gguf como proyector (Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf o BF16). El proyector se creó para genesis, no para estos pesos, y la calidad de imagen no está probada.
- Tool calling / function calling: no confirmado en la información disponible; el ejemplo de ejecución usa --jinja, lo que habilita plantillas de chat en llama-server, pero no se documenta soporte explícito de herramientas.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas.
- Modo thinking: no documentado (no se mencionan etiquetas think en la model card).

## Casos de uso

- Inferencia local en GPU de consumo: con 2,00-2,42 GB de pesos, el modelo cabe en GPUs con 4-6 GB de VRAM efectiva, lo que permite desplegar un modelo de 9B en hardware modesto usando el fork de llama.cpp indicado.
- Experimentación con cuantización ternaria: sirve como referencia reproducible para investigar el impacto de 1,75-2,125 bits por peso en la calidad de salida, comparando la KL frente al profesor BF16.
- Evaluación de pipelines de Bittensor/Ingot: útil para replicar el proceso de validación (medición de KL por token de respuesta ponderada por dominio) y comparar submissions.
- Prototipado de asistentes conversacionales offline: el tag conversational y el soporte de llama-server con --jinja permiten levantar un servidor compatible con endpoints en local sin conexión.
- Despliegue en Apple Silicon: el pack MLX de 2 bits (dendriteholdings/Ingot-XXIII-9B-MLX-2bit) habilita ejecución en Macs con memoria unificada, útil para desarrollo y demos.
- Pruebas de concepto multimodales con imágenes: añadiendo el mmproj de Bonsai 2 se puede experimentar con entrada visual, asumiendo que la calidad no está validada y que el modelo fue puntuado solo como modelo de texto.
- Investigación sobre fidelidad a un profesor: caso de estudio de destilación implícita vía cuantización, midiendo cómo un reajuste de pesos no ternarios reduce la KL de 0,05770 a 0,05587.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad al profesor (KL por token de respuesta frente al profesor BF16, ponderada por dominio):

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-XXIII-9B-Q2 (esta submission, en su eval ganadora) | 0,05587 |
| Modelo coronado al que superó, misma eval | 0,05770 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,00 GB (PTQ1_0, 1,75 bpw) o 2,42 GB (PQ2_0, 2,125 bpw); con overhead de contexto y KV cache, un despliegue práctico requiere del orden de 4-6 GB de VRAM, aunque no se publican cifras oficiales.
- GPU recomendadas: no especificadas. El ejemplo de la model card usa -ngl 99 -fa on con compilación CUDA (GGML_CUDA=ON), lo que sugiere descarga completa en GPU; cabe en GPUs de consumo con suficiente VRAM, pero no se detallan modelos concretos (RTX 4090, A100, H100, etc.).
- Cabe en GPU de consumo: sí, por tamaño de pesos; la cifra exacta de VRAM necesaria no está disponible.
- Opciones de despliegue: llama-server del fork DendriteLabs/llama.cpp en el commit 40e2018879d328e41cb0695ecaa862755172612c (llama.cpp estándar no lo ejecuta); pack MLX de 2 bits para Apple Silicon. No se documenta soporte en vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: no disponibles. La model card señala que el fichero de 2 bits decodifica más rápido en GPU que el de 1,75 bpw, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits por peso | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-XXIII-9B-Q2 | 8,95B | no disponible | GGUF, 1,75-2,125 bpw | no disponible | Requiere fork de llama.cpp; KL 0,05587 |
| prism-ml/Ternary-Bonsai-2-9B-gguf (modelo base) | ~9B | no disponible | GGUF ternario (PQ2_0/PTQ1_0) | no disponible | Profesor de partida; incluye tower de visión |
| dendriteholdings/Ingot-genesis-9B-Q2 | ~9B | no disponible | GGUF, mismo layout y rotación Hadamard | no disponible | Origen del layout y tokenizer reutilizados |
| Qwen3.5-9B (profesor) | ~9B | no disponible | BF16 (referencia) | no disponible | Usado como referencia de KL, no como modelo desplegable ternario |

No se dispone de datos de rendimiento (benchmarks estándar) para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp estándar; exige el fork DendriteLabs/llama.cpp en un commit concreto, lo que complica el mantenimiento y la integración en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; la licencia del modelo base tampoco se detalla en la información proporcionada.
- Idiomas no documentados: se desconoce la cobertura multilingüe real.
- Contexto no documentado: no se puede planificar el uso con ventanas largas sin verificación empírica.
- Calidad multimodal no validada: el proyector de visión procede de genesis y no fue entrenado para estos pesos; Ingot solo puntúa el modelo de texto.
- Riesgo de alucinación: inherente a modelos de 9B con cuantización extrema; no hay evaluaciones de factualidad publicadas.
- Sesgos: no documentados; al derivar de Qwen3.5-9B y de un proceso de optimización de KL, pueden persistir los sesgos del profesor sin mitigaciones específicas.
- Reproducibilidad de la evaluación: la métrica KL se publica solo para "su eval ganadora", sin detallar el conjunto de dominios ni los pesos exactos.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XXIII-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Pack MLX de 2 bits: https://huggingface.co/dendriteholdings/Ingot-XXIII-9B-MLX-2bit
- Modelo genesis (layout y tokenizer): https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
