# feverdoingwork/Qwen3.8-Flash-Next-iq3_s_turbo-Starlight

## Resumen

Qwen3.8-Flash-Next iq3_s_turbo-Starlight es una cuantización de un modelo de lenguaje de tipo mixture-of-experts (MoE) publicada por el usuario feverdoingwork. No se trata de un checkpoint original, sino de un fichero GGUF con extensiones propietarias (`.starlight.gguf`) pensado exclusivamente para el motor de inferencia Starlight. El modelo base es Qwen/Qwen3.8-Flash-Next, con 179.023.045.248 parámetros totales según los safetensors del repositorio, organizado en 48 capas con 512 expertos por capa y 10 expertos activos por token.

La relevancia de esta publicación es práctica: comprime el modelo a un único fichero de 64,78 GiB que puede ejecutarse en una sola tarjeta gráfica de 16 GB (AMD RX 9070 XT, NVIDIA RTX 5070 Ti o RTX 5060 Ti), manteniendo en RAM del sistema los expertos que no caben en VRAM y leyéndolos bajo demanda. Incorpora además una cabeza de borrador para predicción multi-token (MTP) y una poda de vocabulario de 248.320 a 141.312 tokens.

El contexto declarado alcanza 245.760 tokens en una sola tarjeta y 262.144 tokens en configuraciones de dos GPU o con desbordamiento de la caché de atención a RAM. La licencia es Qwen Community License 1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos por capa, 10 activos por token), con atención y atención lineal |
| Parametros totales | 179.023.045.248 |
| Parametros activos | no disponible (10 expertos de 512 por token, sin cifra agregada publicada) |
| Longitud de contexto | 245.760 tokens en una tarjeta; 262.144 tokens con dos GPU o caché en RAM |
| Tipos de cuantizacion | IQ2_S, IQ2_XXS, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q6_K y tipos menores; receta `iq3_s_turbo` sobre calibración GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF con extensiones Starlight (`.starlight.gguf`); no compatible con Transformers, llama.cpp, Ollama ni LM Studio |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 512 expertos enrutados por capa y 10 expertos activos por token. La arquitectura combina capas de atención con capas de atención lineal, e incorpora un experto compartido, router y una cabeza de predicción multi-token (MTP) que actúa como borrador para decodificación especulativa. El fichero cuantizado conserva esa cabeza MTP (1,21 GiB, 3,97 bits por peso) dentro del mismo contenedor.

La cuantización parte de la calibración GSQ-RCO de ISTA-DASLab y se repacka con la receta `iq3_s_turbo` del proyecto Starlight. El desglose interno es: expertos enrutados 39,98 GiB a 2,84 bits por peso; tabla de tokens por capa leída bajo demanda 20,30 GiB a 3,41 bits; atención, atención lineal, experto compartido, router y resto 2,83 GiB a 6,58 bits; embedding y cabeza de salida 0,46 GiB a 5,41 bits; cabeza MTP 1,21 GiB a 3,97 bits. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 245.760 tokens en una tarjeta).
- Razonamiento y respuesta a prompts extensos: se documenta la lectura correcta de un prompt de 236.286 tokens.
- Decodificación especulativa mediante la cabeza MTP incluida en el fichero, que acelera la generación.
- Ejecución con expertos fuera de VRAM: los expertos no residentes se leen desde RAM del sistema, lo que permite inferencia en GPU de 16 GB.
- Soporte de reparto tensorial entre dos GPU NVIDIA (tensor split).
- Compatibilidad con hardware AMD y NVIDIA (se citan RX 9070 XT, RTX 5070 Ti, RTX 5060 Ti).
- Tool calling, function calling, capacidades de agente, multilingüismo, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos dentro de la ventana de 245.760 tokens, útil para atención al cliente con historial completo o análisis de contratos largos.
- Procesamiento de documentación técnica: con 236.286 tokens de prompt leídos correctamente en pruebas, encaja en tareas de resumen y pregunta-respuesta sobre bases de código o manuales extensos.
- Inferencia en estación de trabajo con una sola GPU de 16 GB: permite desplegar un modelo de 179.000 millones de parámetros en equipos con RX 9070 XT o RTX 5070 Ti, manteniendo expertos en RAM del sistema.
- Despliegue en clúster de dos GPU de consumo: con dos RTX 5060 Ti se miden 96-109 tok/s entre 2k y 64k de contexto, adecuado para servicios internos de generación de texto.
- Generación de texto por lotes con contexto medio: a 8k de contexto se alcanzan 97,9 tok/s en RX 9070 XT y 101,9 tok/s en RTX 5070 Ti, útil para pipelines de síntesis de datos o clasificación.
- Prototipado e investigación sobre cuantización: el fichero incluye métricas de divergencia KL frente a BF16, lo que lo hace útil para estudiar el impacto de la cuantización IQ3 en modelos MoE grandes.
- Evaluación comparativa de motores de inferencia: al estar atado al motor Starlight, sirve para medir latencia de primer token y throughput en configuraciones de VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de cuantización frente a los logits BF16 de referencia (12 casos de texto, 16.561 posiciones evaluadas, motor Starlight en RTX 5070 Ti, 2 de noviembre de 2026):

| Fichero | KLD a BF16 | Top-1 igual a BF16 | Perplejidad (BF16: 3,126) | Tamano total (GiB) |
|---|---:|---:|---:|---:|
| ISTA-DASLab GSQ-RCO IQ3_S (referencia) | 0,193 | 86,71 % | 3,463 | 77,88 |
| `iq3_s_turbo` | 0,257 | 84,08 % | 3,593 | 64,78 |
| ISTA-DASLab GSQ-RCO IQ3_XXS (referencia) | 0,276 | 84,05 % | 3,657 | 70,63 |
| `iq3_xxs_turbo` | 0,310 | 83,56 % | 3,566 | 54,68 |
| `iq3_xxs_turbo_mini` | 0,318 | 83,78 % | 3,508 | 50,03 |

Rendimiento medido (medianas de tres ejecuciones, 20 de octubre de 2026, 62 GiB de RAM, 38 GiB asignados a Starlight):

| Tarjeta | Decodificación a 2k / 8k / 32k (tok/s) | Primer token tras prompt de 8k / 32k |
|---|---:|---:|
| RX 9070 XT | 84,9 / 97,9 / 104,3 | 2,1 s / 10,9 s |
| RTX 5070 Ti | 91,1 / 101,9 / 100,4 | 2,9 s / 7,3 s |
| Dos RTX 5060 Ti (tensor split) | 96-109 (2k a 64k) | 2,5 s / 10,4 s |

En equipos con 32 GiB de RAM, la RX 9070 XT decodifica unos 30 tok/s (primer token 9,2 s a 8k y 24 s a 32k) y la RTX 5070 Ti unos 35 tok/s (8,7 s y 22 s).

## Requisitos de hardware

- VRAM: una tarjeta de 16 GB es suficiente; los expertos no residentes se leen desde RAM del sistema.
- RAM del sistema: clase de 64 GB recomendada (38 GiB asignados a Starlight en las pruebas); en clase de 32 GB el rendimiento cae a 30-35 tok/s.
- GPU compatibles probadas: AMD RX 9070 XT, NVIDIA RTX 5070 Ti, NVIDIA RTX 5060 Ti (una o dos en tensor split).
- Almacenamiento: fichero de 69.554.574.592 bytes (64,78 GiB); se recomienda NVMe por la lectura de expertos desde disco y RAM.
- Enlace PCIe: relevante para el rendimiento; el mismo RTX 5070 Ti en x16 decodificó aproximadamente un tercio más rápido que en x4.
- Opciones de despliegue: exclusivamente el motor Starlight. No es compatible con llama.cpp, Ollama, LM Studio, vLLM, TGI ni Transformers.
- Latencia y throughput: ver tabla de benchmarks; primer token de 2,1-2,9 s con prompt de 8k y de 7,3-10,9 s con prompt de 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (`iq3_s_turbo`) | 179,0 B totales (MoE) | 245.760-262.144 | `.starlight.gguf` / Starlight | Qwen Community 1.0 | Hugging Face, 234 descargas |
| ISTA-DASLab GSQ-RCO IQ3_S | 179,0 B totales (MoE) | no disponible | GGUF / no especificado | Qwen Community 1.0 | Hugging Face (referencia de calibración) |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 179,0 B totales (MoE) | no disponible | GGUF / no especificado | Qwen Community 1.0 | Hugging Face (referencia de calibración) |
| Qwen/Qwen3.8-Flash-Next (BF16) | 179,0 B totales (MoE) | no disponible | Safetensors / Transformers | Qwen Community 1.0 | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con el motor Starlight; no es un checkpoint de Transformers ni safetensors y no está soportado en llama.cpp, Ollama ni LM Studio.
- Pérdida de calidad medible: la divergencia KL frente a BF16 es de 0,257 frente a 0,193 del IQ3_S de referencia, con un top-1 del 84,08 % frente al 86,71 %; la perplejidad sube de 3,126 (BF16) a 3,593.
- Poda de vocabulario: se eliminan 107.172 tokens (de 248.320 a 141.312), lo que puede afectar a la cobertura de idiomas o dominios poco representados, aunque cada token conservado mantiene su texto original.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgo; al ser una cuantización de 2,84 bits en expertos, la degradación puede ser mayor en tareas de razonamiento largo.
- Idiomas soportados: no disponible; la poda de vocabulario añade incertidumbre sobre el rendimiento multilingüe.
- Licencia: Qwen Community License 1.0 impone condiciones al uso comercial; debe revisarse antes de desplegar en producción.
- Dependencia de hardware: el rendimiento depende fuertemente del ancho de banda de PCIe y de la RAM del sistema; con 32 GiB de RAM el throughput cae a 30-35 tok/s.
- Madurez: el repositorio tiene 0 likes y 234 descargas, con fecha de creación en noviembre de 2026; no hay evidencia de validación independiente más allá de las métricas del propio autor.

## Enlaces

- [Hugging Face: feverdoingwork/Qwen3.8-Flash-Next-iq3_s_turbo-Starlight](https://huggingface.co/feverdoingwork/Qwen3.8-Flash-Next-iq3_s_turbo-Starlight)
- [Modelo base: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Cuantización de referencia: ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Logits BF16 de referencia: jyohukuchan/qwen38-flash-next-bf16-logits](https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits)
