# dendriteholdings/Ingot-XLIX-27B-Q2

## Resumen

Ingot-XLIX-27B-Q2 es una cuantización ternaria de 27B parámetros publicada por dendriteholdings como espejo público de un modelo ganador en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo maestro fijo y el validador corona la copia que más se le aproxima. El modelo parte de prism-ml/Ternary-Bonsai-2-27B-gguf, del que conserva los códigos ternarios, y el minero reajustó el resto de pesos para acercarse a Qwen3.8-27B.

La relevancia es doble. Por un lado, demuestra que es posible empaquetar un modelo de 27B en ficheros de 5,95 GB (1,75 bits por peso) y 7,21 GB (2,125 bpw) manteniendo una divergencia KL de 0,07775 frente al maestro BF16. Por otro, introduce un ecosistema de ejecución específico: el modelo no funciona en llama.cpp estándar y requiere el fork de Dendrite sobre el fork de PrismML en un commit concreto.

El modelo está pensado para generación de texto conversacional y, con el proyector de visión adecuado, admite entrada de imágenes. Su licencia no está declarada y no se han publicado datos de idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y rotación de Hadamard; pesos ternarios (familia Ternary Bonsai 2) |
| Parámetros totales | 26.895.998.464 (26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 (1,75 bpw, 5,95 GB) y PQ2_0 (2,125 bpw, 7,21 GB); ambos contienen los mismos pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de 26,9B parámetros con pesos ternarios, construido sobre Ternary Bonsai 2 de Prism ML. La arquitectura incorpora atención lineal y una rotación de Hadamard que el fork de Dendrite fusiona con la actualización de estado de la atención lineal en su parche de Metal. Los códigos ternarios son los de Bonsai 2; el resto de pesos fueron reajustados por el minero mediante fine-tuning para reducir la divergencia respecto a Qwen3.8-27B, que actúa como maestro de referencia en la evaluación de la subnet.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La model card solo reporta la métrica de fidelidad al maestro: KL(maestro ‖ modelo) de 0,07775 por token de respuesta, frente a 0,07908 del rey al que desplazó. El fichero PTQ1_0 es un reempaquetado sin pérdida del PQ2_0 del minero: cada bloque de 128 pesos conserva sus códigos y su escala fp16, y el mismo reempaquetado aplicado al fichero PQ2_0 original de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones heredados de Ternary Bonsai 2 y del ajuste del minero.
- Entrada de imágenes opcional mediante el proyector multimodal de Ternary Bonsai 2 (mmproj Q8_0 o BF16); la calidad de visión no está validada para estos pesos.
- Decodificación especulativa mediante el drafter DFlash 2 de dendriteholdings, que acelera la generación entre 1,3x y 1,8x.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantillas de chat vía `--jinja` en llama-server.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: con 5,95 GB en PTQ1_0 o 7,21 GB en PQ2_0, el modelo cabe en GPUs de consumo de 8-12 GB, lo que permite servir un 27B en equipos de gama media donde un modelo BF16 equivalente no cabría.
- Inferencia en estaciones Mac: en un Mac Studio M3 Ultra con el fork de Dendrite se obtienen 56,4 tok/s de decodificación con el fichero PQ2_0, suficiente para chat interactivo en local sin GPU dedicada.
- Servicio conversacional de alta concurrencia: los 3.865 tok/s de prefill en RTX PRO 6000 Blackwell permiten procesar prompts largos con rapidez, adecuado para asistentes con contexto extenso.
- Evaluación de técnicas de cuantización extrema: el modelo sirve como referencia para estudiar la relación entre bits por peso y fidelidad al maestro (KL de 0,07775 a 1,75-2,125 bpw).
- Investigación sobre subnets de Bittensor: permite reproducir el pipeline de Ingot, comparando el modelo coronado con el rey anterior y con el maestro BF16.
- Generación acelerada con decodificación especulativa: integrando el drafter DFlash 2 se obtiene un 1,8x en decodificación greedy para chat de un solo flujo, útil en aplicaciones de baja latencia.
- Prototipado multimodal: añadiendo el mmproj de Bonsai 2 se puede experimentar con entrada de imágenes, asumiendo que la calidad no está garantizada para estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la métrica de fidelidad al maestro y medidas de velocidad.

| Métrica | Valor |
|---|---|
| KL(maestro ‖ modelo), evaluación ganadora | 0,07775 |
| KL(maestro ‖ rey anterior), misma evaluación | 0,07908 |

Rendimiento de decodificación (llama-bench, batch 1):

| GPU / plataforma | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell 96 GB | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite (Metal) | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite (Metal) | PTQ1_0 | 52,8 | 368 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 6 GB con PTQ1_0 y 7,2 GB con PQ2_0, más overhead de contexto y caché KV.
- VRAM adicional con decodificación especulativa: unos 6 GB extra para el drafter DFlash 2 en Q8_0.
- VRAM adicional con visión: el proyector mmproj Q8_0 o BF16 de Bonsai 2.
- GPUs recomendadas: RTX PRO 6000 Blackwell (96 GB) para máximo throughput; RTX 5090 reportada por PrismML a 142 tok/s; cualquier GPU con 8 GB o más debería alojar el modelo, aunque no se han publicado medidas.
- Cabe en GPU de consumo: sí, con 8-12 GB de VRAM en cualquiera de los dos ficheros.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp en el commit `40e2018` (sobre el fork de PrismML). llama.cpp estándar no ejecuta este modelo. Se usa `llama-server` con `-ngl 99 -fa on --jinja`.
- Latencia y throughput: 137-145 tok/s de decodificación en RTX PRO 6000 Blackwell; 52,8-56,4 tok/s en Mac Studio M3 Ultra con el fork de Dendrite. El drafter DFlash 2 multiplica por 1,8 la decodificación greedy y por 1,3-1,4 con sampling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Ejecución |
|---|---|---|---|---|---|
| Ingot-XLIX-27B-Q2 | 26,9B | no disponible | Ternaria, 1,75-2,125 bpw (5,95-7,21 GB) | no disponible | Fork Dendrite de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B (aprox.) | no disponible | Ternaria, PTQ1_0 / PQ2_0 | no disponible | Fork PrismML de llama.cpp |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B (aprox.) | no disponible | Ternaria, Q2 | no disponible | Fork Dendrite de llama.cpp |
| Qwen3.8-27B (maestro de referencia) | 27B (aprox.) | no disponible | BF16 | no disponible | llama.cpp estándar |

La comparación con modelos densos convencionales de 27B en BF16 no es directa: estos ocupan del orden de 54 GB y requieren GPUs de 80 GB o cuantizaciones de 4-8 bits. El modelo aquí descrito compite en el espacio de cuantización ternaria, donde sus alternativas naturales son Bonsai 2 y las variantes genesis de la propia familia Ingot.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada; no se puede planificar el despliegue con prompts largos sin verificarla empíricamente.
- Dependencia de un fork concreto de llama.cpp (`40e2018`): el modelo no funciona en llama.cpp estándar, lo que complica el mantenimiento y la actualización.
- La fidelidad se mide solo frente al maestro en tokens de respuesta; no hay benchmarks de capacidad real (razonamiento, código, matemáticas).
- La visión es experimental: el proyector se creó para genesis, no para estos pesos, y la calidad de imagen no está evaluada.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización ternaria extrema puede degradar la coherencia en tareas de razonamiento largo.
- Sesgos: no documentados.
- El modelo es un espejo de una submission de miner; no hay garantía de soporte ni de mantenimiento por parte de dendriteholdings.
- El drafter DFlash 2 añade 6 GB de VRAM y solo acelera en el fork de Dendrite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLIX-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis relacionado: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter especulativo: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de ejecución: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
