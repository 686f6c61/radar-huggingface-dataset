# dendriteholdings/Ingot-L-27B-Q2

## Resumen

Ingot-L-27B-Q2 es un modelo de lenguaje de 27.000 millones de parámetros publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que permanece más cerca de él. El modelo parte de prism-ml/Ternary-Bonsai-2-27B-gguf y aplica un refinamiento de los pesos no ternarios para acercar la distribución de salida a la del profesor Qwen3.8-27B.

La particularidad técnica es que los códigos ternarios se mantienen intactos y solo se reajustan el resto de pesos, lo que da lugar a ficheros GGUF de entre 1,75 y 2,125 bits por peso (5,95 GB y 7,21 GB respectivamente). Esto permite ejecutar un modelo de 27B en GPUs de consumo con una huella de memoria muy reducida, a costa de requerir un fork específico de llama.cpp (DendriteLabs) que implementa la rotación de Hadamard y la actualización de estado de atención lineal propias de esta familia.

El modelo se distribuye únicamente como pesos GGUF para llama.cpp, sin model card convencional con datos de entrenamiento, idiomas o licencia. Su interés actual reside en la combinación de compresión extrema (ternaria) con un proceso de destilación por fidelidad medido con KL divergence, y en la disponibilidad de un drafter de decodificación especulativa (DFlash 2) que acelera la generación entre 1,3x y 1,8x.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal e hibridación Hadamard (familia Ternary Bonsai 2); detalles completos no disponibles |
| Parámetros totales | 26.895.998.464 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria: PTQ1_0 (1,75 bpw) y PQ2_0 (2,125 bpw, mismos pesos ternarios en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); también existe un pack MLX para Apple Silicon según la model card (referencia truncada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary Bonsai 2 27B de Prism ML, que combina atención lineal con una rotación de Hadamard aplicada a los pesos; la model card menciona explícitamente que el fork de Dendrite fusiona la rotación de Hadamard y la actualización de estado de atención lineal en Metal para esta familia. Los pesos ternarios (códigos de -1, 0 y +1) se mantienen idénticos a los del modelo base y solo se reajustan los pesos restantes (escalas y componentes no ternarios) mediante un proceso de fine-tuning llevado a cabo por el minero.

El entrenamiento no se describe en términos de número de tokens, composición del dataset ni uso de RLHF o DPO. El criterio de selección en la subred Ingot es la fidelidad al profesor: se mide KL(profesor ‖ modelo) de las distribuciones de siguiente token sobre los tokens de respuesta de cada dominio, ponderando por la cuota de muestras de cada dominio. El modelo ganador obtuvo KL 0,07823 frente a 0,07944 del rey al que destronó, en la misma evaluación. No hay información sobre la innovación de decodificación especulativa dentro del propio modelo; el drafter DFlash 2 es un componente externo opcional.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, presumiblemente heredados del profesor Qwen3.8-27B, aunque no se detallan evaluaciones.
- Soporte de imágenes mediante la torre de visión de Ternary-Bonsai-2-27B añadida como proyector mmproj (Q8_0 o BF16); la calidad de imagen no está probada según el autor.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Decodificación especulativa opcional mediante el drafter Ingot-27B-DFlash2, con aceleración de ~1,8x en greedy y ~1,3-1,4x con sampling.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo con memoria limitada: el fichero PTQ1_0 ocupa 5,95 GB, lo que permite cargar un modelo de 27B en tarjetas de 8-12 GB con cuantización ternaria y contexto moderado, usando el fork de Dendrite de llama.cpp.
- Servicio de chat en un único servidor con GPU profesional: en una RTX PRO 6000 Blackwell (96 GB) el modelo decodifica a 137-145 tok/s con `-ngl 99 -fa 1`, suficiente para atender varias sesiones concurrentes con el drafter DFlash 2 activado.
- Inferencia en Apple Silicon: en un Mac Studio M3 Ultra (80 núcleos GPU, 512 GB) el fork de Dendrite alcanza 56,4 tok/s de decodificación con el fichero PQ2_0, lo que hace viable un asistente local en estaciones de trabajo Mac.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien compresión ternaria y destilación por fidelidad pueden reproducir el pipeline de Ingot usando los dos ficheros (PTQ1_0 y PQ2_0) y medir KL frente al profesor.
- Prototipado de asistentes conversacionales con entrada de imagen: añadiendo el proyector mmproj de Ternary-Bonsai-2-27B se obtiene un modelo multimodal de bajo coste de memoria, adecuado para demos y pruebas de concepto (calidad de imagen no validada).
- Aceleración de pipelines de generación con decodificación especulativa: integrando el drafter Ingot-27B-DFlash2 se reduce la latencia en chat de un solo flujo, útil en aplicaciones interactivas donde el tiempo hasta el primer token y el throughput por usuario son críticos.
- Investigación en subredes de Bittensor: el modelo sirve como referencia de submission ganadora para estudiar los criterios de validación (KL ponderada por dominio) y comparar estrategias de refinamiento de pesos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad es la KL divergence frente al profesor:

| Métrica | Este modelo | Rey anterior |
|---|---|---|
| KL(profesor ‖ modelo), media ponderada por dominio | 0,07823 | 0,07944 |

Rendimiento medido (llama-bench, batch 1):

| Hardware | Fichero | Decode tok/s (tg128) | Prompt tok/s (pp512) |
|---|---|---|---|
| RTX PRO 6000 Blackwell (96 GB), `-ngl 99 -fa 1` | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell (96 GB), `-ngl 99 -fa 1` | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite (Metal patch) | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite (Metal patch) | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6 GB para PTQ1_0 y ~7,2 GB para PQ2_0 solo en pesos; añadir KV cache según contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell (medida), RTX 5090 (referencia de PrismML), GPUs de consumo con 8-12 GB o más para los ficheros ternarios.
- Cabe en GPU de consumo: sí, con los ficheros de 5,95-7,21 GB; el drafter DFlash 2 añade ~6 GB adicionales de VRAM.
- Opciones de despliegue: llama.cpp con el fork de DendriteLabs (commit `40e2018879d328e41cb0695ecaa862755172612c`); llama.cpp estándar no ejecuta estos ficheros. También existe un pack MLX para Apple Silicon según la model card (referencia truncada).
- Latencia y throughput: 137-145 tok/s de decodificación en RTX PRO 6000 Blackwell; 43-56 tok/s en Mac Studio M3 Ultra según fork; con DFlash 2 se estima ~1,8x en greedy y ~1,3-1,4x con sampling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ingot-L-27B-Q2 | 26,9B | no disponible | no disponible | GGUF (llama.cpp fork Dendrite) | Ternario, 1,75-2,125 bpw; KL 0,07823 frente a profesor |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B (aprox.) | no disponible | no disponible | GGUF (llama.cpp fork PrismML) | Modelo base; 142 tok/s en RTX 5090 según PrismML |
| Qwen3.8-27B | 27B (aprox.) | no disponible | no disponible | no disponible en la información | Profesor de referencia para la evaluación KL de Ingot |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B (aprox.) | no disponible | no disponible | GGUF (mismo layout) | Modelo de la misma familia con layout y tokenizer compartidos |

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar el modelo base antes de producción.
- Idiomas soportados no documentados; se desconoce la cobertura multilingüe real.
- Longitud de contexto no disponible; no se puede planificar el dimensionamiento de KV cache sin medirla empíricamente.
- Requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`); llama.cpp estándar no carga estos ficheros, lo que limita la portabilidad y el soporte a largo plazo.
- La cuantización ternaria a 1,75-2,125 bpw implica una pérdida de fidelidad medible (KL 0,07823 frente al profesor); no es equivalente al modelo BF16.
- La torre de visión está pensada para el modelo genesis, no para estos pesos; la calidad de imagen no está validada y Ingot solo evalúa el modelo de texto.
- Riesgo de alucinación y sesgos: no documentados en la model card; al ser un fine-tune de un profesor no identificado públicamente en detalle, no hay evaluación de sesgos.
- El drafter DFlash 2 consume ~6 GB adicionales de VRAM y solo acelera en un único flujo; en cargas concurrentes el beneficio puede diluirse.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; ecosistema y soporte comunitario inexistentes.
- Procede de una subred de Bittensor con criterios de validación propios (KL frente a profesor), no de una evaluación estándar de capacidades; el rendimiento en tareas reales no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-L-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo de la misma familia (layout y tokenizer): https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificación especulativa: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
