# Bizuayeu/Sage-S2.1-Flash-Jammed-XSFP4

## Resumen

Sage-S2.1-Flash Jammed XSFP4 es un checkpoint derivado y cuantizado del modelo multimodal `internlm/Sage-S2.1-Flash`, publicado por el usuario Bizuayeu. No es un lanzamiento oficial de InternLM, Shanghai AI Laboratory, Z.AI ni NVIDIA: se trata de un trabajo de compresión orientado específicamente a sistemas GB10 (clase DGX Spark), que combina seis técnicas de cuantización distintas en un único artefacto de 176,7 GB. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen-texto a texto, y este derivado conserva esa naturaleza multimodal.

La relevancia de este checkpoint es fundamentalmente técnica: demuestra cómo aplicar cuantización de precisión mixta sobre un modelo MoE de gran tamaño para que quepa en dos nodos GB10 con tensor parallelism 2, manteniendo una fidelidad respecto a BF16 medida en KL 0.0454 y una coincidencia top-1 del 93,36% en PyTorch. Emplea expertos enrutados en 4 bits (códigos E2M1 con el −0 leído como +5, escalas E4M3 cada 32 pesos, factores de suavizado aprendidos), atención y expertos compartidos en FP8 oficial, y BF16 para el resto, con 150 matrices almacenadas en el formato sin pérdida DFloat11.

El modelo tiene 333.160.868.078 parámetros totales (dato real de safetensors) y un repositorio de 176,7 GB distribuido en 149 ficheros, incluyendo un drafter DFlash2 de 2,34 GB. Su punto débil principal es la madurez del ecosistema: a fecha de la model card, ningún release de TensorFold ni la rama `main` pueden leerlo sin integrar dos pull requests abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención MLA y KDA, capa MTP y torre de visión |
| Parametros totales | 333.160.868.078 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens en las pruebas de servicio citadas (ventana de 40.960 tokens en las pruebas de TP=2) |
| Tipos de cuantizacion | Mixta: 4 bits en expertos enrutados (NVFP4_NZ5, bloques de 32, escala E4M3/CSF0), FP8 en atención MLA y expertos compartidos, BF16 en el resto, DFloat11 sin pérdida en 150 matrices BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (149 ficheros, 176,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos mecanismos de atención diferenciados (MLA y KDA), una capa de multi-token prediction (MTP) y una torre de visión que habilita la modalidad imagen-texto. Este checkpoint no entrena el modelo desde cero: es una derivación del release oficial `internlm/Sage-S2.1-Flash` y de su variante FP8, sobre la que se aplican técnicas de compresión. Concretamente, los expertos enrutados de las capas 3 a 44 (157,06 GB, el 88,9% del total) se almacenan en 4 bits con códigos E2M1 tratando el −0 como +5, una escala E4M3 cada 32 pesos guardada como CSF0 y factores de suavizado aprendidos sobre texto de calibración. Los expertos enrutados de la capa MTP usan el NVFP4 del checkpoint Mixed NVFP4, byte a byte.

El resto del modelo conserva los bytes del release FP8 oficial para la atención MLA y los expertos compartidos (2,29 GB), mientras que la atención KDA, `kv_b`, `lm_head` y los embeddings (8,16 GB) y el resto de matrices BF16 (5,05 GB, incluidas las MLP densas, el drafter y la torre de visión) se mantienen en BF16, con 150 matrices almacenadas en la forma sin pérdida de DFloat11 y decodificadas en carga. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que se trata de un derivado cuantizado y no de un modelo entrenado por este autor.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Sage-S2.1-Flash.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con torre de visión incluida en el checkpoint.
- Razonamiento y decodificación especulativa mediante el drafter DFlash2 incluido (2,34 GB), que acelera la generación en modo greedy.
- Soporte de predicción multi-token (capa MTP) como alternativa al drafter para decodificación especulativa.
- Capacidad de operar con ventanas de contexto muy largas (hasta 1.048.576 tokens en las pruebas citadas, con cuatro streams y torre de visión cargada).
- Evaluación de uso de herramientas reportada por el autor con puntuaciones de 94 a 96 en tool-eval-bench 3.0.0.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación de formatos de cuantización de 4 bits: el checkpoint permite estudiar en un modelo completo el efecto combinado de suavizado aprendido, bloques de 32, CSF0 y la marca +5, comparándolo con Mixed NVFP4 sobre las mismas posiciones en PyTorch y sobre la misma build del motor en servicio.
- Despliegue en clústeres de dos GB10: con TP=2 y ventana de 40.960 tokens con dos streams, deja al menos 12,25 GiB libres por máquina, lo que permite servir el modelo en hardware de clase DGX Spark con margen para el resto del stack.
- Procesamiento de documentos largos con componente visual: la ventana de hasta 1.048.576 tokens y la torre de visión permiten ingerir lotes grandes de páginas o capturas junto con texto en una sola pasada.
- Aceleración de generación de código en producción: el drafter DFlash2 incluido alcanza 42,5-42,7 tok/s en una petición greedy de código, frente a 36,4-38,4 tok/s con MTP, lo que lo hace adecuado para asistentes de autocompletado con latencia ajustada.
- Evaluación comparativa de fidelidad de cuantización: sirve como referencia para medir KL y coincidencia top-1 (0,0454 y 93,36%) frente a otras estrategias de compresión del mismo modelo base.
- Prototipado de agentes con uso de herramientas: las puntuaciones de 94 a 96 en tool-eval-bench 3.0.0 sugieren viabilidad para pipelines de agentes multi-paso, siempre que se resuelva la dependencia de los pull requests del motor.
- Estudio de compresión sin pérdida con DFloat11: las 150 matrices BF16 almacenadas en este formato permiten analizar el ahorro real de espacio y el coste de decodificación en carga en un modelo de 333.000 millones de parámetros.

## Benchmarks y rendimiento

| Metrica | Jammed XSFP4 | Mixed NVFP4 (referencia) |
|---|---|---|
| KL respecto a BF16 (PyTorch) | 0,0454 | 0,0426 |
| Coincidencia top-1 (PyTorch) | 93,36% | 93,56% |
| Tamano del checkpoint | 176,7 GB | 183,8 GB |
| Memoria en TP=2 (primera maquina) | 86,14 GiB | 92,51 GiB |
| Memoria libre por maquina (TP=2, 40.960 tokens, 2 streams) | al menos 12,25 GiB | 8,54 GiB |
| Decodificacion sin drafts | 4,3% mas lenta que Mixed NVFP4 | referencia |
| Prompt frio de 38.400 tokens | sin diferencia apreciable | referencia |
| Prompt frio de 9.600 tokens | ~1% mas lento en 3 de 4 pares | referencia |
| Peticion greedy de codigo con DFlash2 | 42,5-42,7 tok/s | no disponible |
| Peticion greedy de codigo con MTP | 36,4-38,4 tok/s | no disponible |
| tool-eval-bench 3.0.0 | 94-96 | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada: 86,14 GiB de modelo en la primera máquina con TP=2; el checkpoint completo ocupa 176,7 GB en disco.
- No cabe en una única GB10: el autor lo desaconseja explícitamente para configuraciones de un solo nodo.
- Configuración recomendada: dos sistemas GB10 (clase DGX Spark) con tensor parallelism 2; se citan también cifras a TP=3.
- Con ventana de 1.048.576 tokens, cuatro streams y torre de visión cargada, arranca dejando al menos 8,67 GiB libres por máquina en TP=2.
- Motor de despliegue: TensorFold, compilado con los pull requests #3680 (MLP densas en BF16) y #3807 (DFloat11) integrados sobre `main` en el commit `e3fb56cb09`. Ningún release oficial (incluido 1.2.9) ni la rama `main` sin esos cambios puede leer el checkpoint.
- Alternativa operativa: servir `Sage-S2.1-Flash-Mixed-NVFP4`, que funciona con el release 1.2.9 de TensorFold.
- Throughput: 42,5-42,7 tok/s en decodificación greedy de código con el drafter DFlash2; 36,4-38,4 tok/s con MTP.
- No se documentan requisitos para GPU de consumo (RTX 4090 u otras) ni soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-S2.1-Flash Jammed XSFP4 | 333,16 B | hasta 1.048.576 tokens (probado) | 176,7 GB | MIT | Requiere TensorFold con PR #3680 y #3807 |
| Sage-S2.1-Flash Mixed NVFP4 | mismo base | mismo base | 183,8 GB | MIT | TensorFold 1.2.9 |
| Sage-S2.1-Flash (BF16 original) | mismo base | mismo base | 643 GB | MIT (según base) | Release oficial de InternLM |
| Sage-S2.1-Flash FP8 oficial | mismo base | mismo base | 328,5 GB | MIT (según base) | Release oficial de InternLM |

Frente a Mixed NVFP4, este checkpoint gana 7,1 GB de tamaño y 6,37 GiB de memoria en TP=2 a costa de un KL ligeramente peor (0,0454 frente a 0,0426) y un 4,3% menos de velocidad de decodificación sin drafts. Frente al BF16 original reduce el peso un 72,5% y frente al FP8 oficial un 46,2%.

## Limitaciones y advertencias

- No es un lanzamiento oficial: el autor declara explícitamente que no pertenece a Shanghai AI Laboratory, InternLM, Z.AI, NVIDIA ni incoai.
- Dependencia de software no publicada: a fecha de la model card (2026-11-20), requiere dos pull requests abiertos en TensorFold (#3680 y #3807); ningún release, incluido el 1.2.9, lee el checkpoint.
- No apto para una sola GB10: a TP=2 la primera máquina ya aloja 86,14 GiB de modelo.
- Pérdida de fidelidad respecto a BF16: KL 0,0454 y coincidencia top-1 del 93,36%, ligeramente peores que Mixed NVFP4; implica un riesgo no nulo de degradación en tareas sensibles a la precisión.
- Penalización de velocidad sin drafter: 4,3% más lento que Mixed NVFP4 en decodificación sin drafts; los prompts fríos largos (38.400 tokens) no muestran diferencia, pero los de 9.600 tokens son ~1% más lentos en la mayoría de pares medidos.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Sesgos y riesgo de alucinación: no documentados específicamente para este derivado; hereda los del modelo base, no disponibles en la información proporcionada.
- Licencia MIT declarada, pero conviene verificar las condiciones del modelo base `internlm/Sage-S2.1-Flash` antes de uso comercial en producción.
- Naturaleza experimental: el propio autor lo presenta como material de estudio de formatos de 4 bits y no como un artefacto listo para producción sin validación previa.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Bizuayeu/Sage-S2.1-Flash-Jammed-XSFP4
- Modelo base: https://huggingface.co/internlm/Sage-S2.1-Flash
- Modelo base en FP8: https://huggingface.co/internlm/Sage-S2.1-Flash-FP8
- Checkpoint de referencia Mixed NVFP4: https://huggingface.co/Bizuayeu/Sage-S2.1-Flash-Mixed-NVFP4
- Checkpoints previos del mismo autor: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-XSFP4, https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4, https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5
- Pull request TensorFold #3680 (MLP densas en BF16): https://github.com/ashhart/TensorFold/pull/3680
- Pull request TensorFold #3807 (DFloat11): https://github.com/ashhart/TensorFold/pull/3807
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Paper referenciado (arXiv:2504.11651): https://arxiv.org/abs/2504.11651
- Paper referenciado (arXiv:2501.04052): https://arxiv.org/abs/2501.04052
