# dendriteholdings/Ingot-I-35B-Q2

## Resumen

Ingot-I-35B-Q2 es una cuantización GGUF de 2 bits del modelo Qwen/Qwen4-35B-A3B, publicada por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. No se trata de un modelo entrenado desde cero, sino de una compresión agresiva cuyos pesos son exactamente los que subió el minero `5D9vKxVCNuJrgJqWP35wdHcdsdXa3icYDUQH6vQFpgLRYEtS` (uid 231), coronada a partir de la submission `4f5c075d-9b0d-480d-9fa7-3dce64c17d79`.

El modelo base es un transformer de tipo MoE con 35B parámetros nominales y 3B activos por token (según la nomenclatura A3B), aunque el recuento real de parámetros reportado en safetensors asciende a 55.518.065.792, lo que sugiere que la cifra de 35B del nombre comercial no coincide con el total almacenado. El artefacto distribuido ocupa 18,1 GB en formato GGUF y está pensado para ejecutarse con una bifurcación específica de llama.cpp mantenida por DendriteLabs, no con llama.cpp estándar.

Su relevancia es doble: por un lado, demuestra hasta dónde se puede comprimir un MoE de gran tamaño manteniendo una divergencia KL baja respecto al profesor en BF16 (0,38302 frente a 0,41709 del rey anterior); por otro, ilustra un caso de uso emergente de Bittensor como mercado de cuantización competitiva, donde el criterio de calidad es una métrica objetiva de fidelidad y no una evaluación humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parámetros totales | 55.518.065.792 (dato real en safetensors); 35B nominales en el nombre |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2 (GGUF de 2 bits); el archivo se denomina `Ingot-I-35B-PQ2_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (18,1 GB de repo); requiere fork de llama.cpp de DendriteLabs |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: quantized) |
| Rotación aplicada | Hadamard, con layout y tokenizer de Ingot-genesis-35B-Q2 |
| Compatibilidad | endpoints_compatible, llama.cpp (fork), conversational |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos en el que solo se activan aproximadamente 3B parámetros por token, lo que reduce el coste computacional de inferencia frente a un denso de tamaño equivalente. Sobre esa base, el proceso de Ingot no entrena: cuantiza. El minero aplica una compresión a 2 bits con una rotación Hadamard previa, un layout y un tokenizer tomados de Ingot-genesis-35B-Q2, y el validador mide la fidelidad resultante mediante la divergencia KL entre las distribuciones del siguiente token del modelo cuantizado y las del profesor en BF16, calculada token a token sobre las respuestas de cada dominio y ponderada por la cuota de muestras de cada uno.

No hay información disponible sobre el dataset de entrenamiento original, el número de tokens, ni sobre si el modelo base pasó por RLHF o DPO; todo ello corresponde a Qwen y no se detalla en la model card. La innovación técnica destacable es el propio pipeline de cuantización: la rotación Hadamard busca redistribuir la energía de los pesos para que la cuantización a 2 bits sea menos destructiva, y el resultado se empaqueta en un GGUF que exige un fork concreto de llama.cpp (commit `40e2018` de DendriteLabs) y el flag `--spec-type ngram-mod` para decodificación especulativa basada en n-gramas. La calidad se certifica con una única métrica: KL de 0,38302 en su evaluación ganadora.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas: capacidad presumible del base, aunque no se aportan evaluaciones específicas tras la cuantización.
- Generación de código: no se documenta explícitamente en la model card; depende del comportamiento del base.
- Tool calling y function calling: el tag `endpoints_compatible` y el uso de `--jinja` en llama-server sugieren soporte de plantillas de chat con herramientas, pero no se detalla.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no disponible; el modelo base es multilingüe, pero no se especifica el subconjunto conservado.
- Visión: el archivo principal es solo texto; se puede añadir la torre visual de Ingot-genesis-35B-Q2 como proyector (`mmproj-Q8_0` o `mmproj-BF16`), pero fue creada para genesis y su calidad con estos pesos no está probada.
- Decodificación especulativa n-gramas mediante `--spec-type ngram-mod` en el fork de llama.cpp.

## Casos de uso

- Investigación en cuantización extrema: servir como referencia reproducible de hasta dónde llega un MoE de 55B parámetros comprimido a 2 bits, con una métrica KL pública frente al profesor en BF16.
- Despliegue en hardware con VRAM limitada: con 18,1 GB de pesos, el modelo cabe en GPUs de consumo alto (24 GB) y permite ejecutar un MoE grande donde un BF16 no cabría, a costa de calidad.
- Evaluación de subnets de Bittensor: usar el artefacto como ejemplo de submission ganadora y como banco de pruebas para validadores que implementen métricas KL sobre distribuciones del siguiente token.
- Generación de texto conversacional en entornos con restricciones de memoria: chat multi-turno con plantilla Jinja en llama-server, siempre que la pérdida de fidelidad a 2 bits sea aceptable.
- Prototipado rápido de pipelines con MoE: probar arquitecturas de enrutamiento y decodificación especulativa n-gramas sin necesidad de un clúster multi-GPU.
- Reproducción de experimentos: el commit exacto del fork y los flags de ejecución están documentados, lo que permite replicar la evaluación que coronó al modelo.
- Base para comparativas de fidelidad: enfrentar este Q2 contra otras cuantizaciones del mismo profesor (Q4, Q8, BF16) y medir la degradación en tareas concretas.

## Benchmarks y rendimiento

| Métrica | Ingot-I-35B-Q2 | Rey anterior en la misma evaluación |
|---|---|---|
| KL(profesor ‖ modelo), media ponderada por dominio | 0,38302 | 0,41709 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la divergencia KL frente al profesor en BF16, que mide fidelidad de distribución y no calidad absoluta en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 18-20 GB para los pesos GGUF Q2 más overhead de contexto y caché KV; el repo pesa 18,1 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), L40S (48 GB), A100 (40/80 GB) y H100 (80 GB) para mayor margen de contexto y batch.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; en 16 GB probablemente no sin offloading a CPU.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de DendriteLabs en el commit `40e2018`, con `-ngl 99 -fa on --jinja --spec-type ngram-mod`. llama.cpp estándar no lo ejecuta; no hay soporte documentado en vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, el coste por token debería ser moderado, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-I-35B-Q2 | 55,5B totales / 3B activos | no disponible | GGUF Q2 | no disponible | Requiere fork de llama.cpp; KL 0,38302 |
| Ingot-genesis-35B-Q2 | mismo base | no disponible | GGUF Q2 | no disponible | Mismo layout y tokenizer; referencia para el proyector visual |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B totales / 3B activos | no disponible | safetensors | la del modelo base | Profesor de referencia; calidad máxima, mucho más pesado |
| Rey anterior de Ingot (sin identificar) | no disponible | no disponible | GGUF Q2 | no disponible | KL 0,41709 en la misma evaluación |

No se dispone de datos para comparar con cuantizaciones Q2 de otros MoE de tamaño similar (por ejemplo, variantes de DeepSeek o Mixtral) en esta información.

## Limitaciones y advertencias

- Cuantización a 2 bits: la pérdida de fidelidad es sustancial; la KL de 0,38302 indica una divergencia apreciable respecto al profesor, y el rendimiento en tareas concretas puede degradarse de forma desigual.
- Compatibilidad restringida: no funciona con llama.cpp estándar ni, presumiblemente, con la mayoría de runtimes de inferencia; depende de un fork y un commit concretos que pueden quedar sin mantenimiento.
- Visión no validada: el proyector visual disponible fue entrenado para genesis, no para estos pesos, y la evaluación de Ingot solo cubre texto.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que remitirse a la licencia de Qwen4-35B-A3B y a las condiciones del subnet.
- Idiomas no especificados: se desconoce qué cobertura multilingüe sobrevive a la cuantización.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la compresión; no hay evaluaciones de factualidad.
- Sesgos: no documentados; se heredan los del profesor y pueden agravarse con la cuantización.
- Procedencia y soporte: es un espejo de una submission de minero, sin garantías de mantenimiento, documentación completa ni soporte del autor original del modelo base.
- Longitud de contexto no publicada: planificar el despliegue sin asumir la ventana del Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-I-35B-Q2
- Modelo de referencia (layout, tokenizer y proyector visual): https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector visual Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector visual BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit exacto de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
