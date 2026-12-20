# dendriteholdings/Ingot-LXVI-27B

## Resumen

Ingot-LXVI-27B es un modelo de lenguaje de 27B parám etros (26.895.998.464 pesos según los metadatos del Hub) publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo maestro fijo y el validador premia la copia que se mantiene más cerca de él. El modelo maestro o "genesis" de esta competición es Ternary Bonsai 2 27B de Prism ML, y los pesos de Ingot-LXVI-27B son el upload del minero `5CaAqS6KjyoiW3bGyRjgXEscs38Vm11hX5BahXUuzJwusHYF` (uid 227), byte a byte, según la model card.

El interés de este modelo no está en una arquitectura nueva, sino en el proceso de cuantización competitiva: se evalúa la divergencia KL por token de respuesta frente al maestro BF16 en el mismo conjunto de respuestas, y esta submission obtuvo KL 0,02756 frente a 0,02810 del "king" al que superó. Se distribuye como GGUF con el layout y el tokenizador de Ingot-genesis-27B-Q2, y requiere un fork específico de llama.cpp (Dendrite fork de PrismML llama.cpp) para ejecutarse, ya que llama.cpp stock no lo soporta.

Es relevante ahora porque documenta una vía práctica de compresión agresiva (q2) con métricas objetivas de fidelidad al maestro y con datos de rendimiento medidos en hardware concreto (RTX PRO 6000 Blackwell y Mac Studio M3 Ultra), además de incluir un drafter de decodificación especulativa (DFlash 2) entrenado para esta familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: Ternary Bonsai 2 27B de Prism ML; la model card menciona rotación de Hadamard y actualización de estado de atención lineal en el parche Metal del fork) |
| Parametros totales | 26.895.998.464 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q2 (layout de Ingot-genesis-27B-Q2); el maestro de referencia se publica como PQ2_0; el drafter DFlash 2 se ofrece en Q8_0; el proyector de visión en Q8_0 y BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (tamaño del repo: 10,0 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Ternary Bonsai 2 27B más allá de referencias indirectas: el parche Metal del Dendrite fork "fusiona la rotación de Hadamard y la actualización de estado de atención lineal para esta familia de modelos", lo que indica que la familia emplea atención lineal y transformaciones de Hadamard en su cómputo. No se especifican número de capas, dimensión de hidden, cabezas de atención ni longitud de contexto.

En cuanto al entrenamiento, Ingot-LXVI-27B no es un modelo entrenado desde cero sino una cuantización de un maestro fijo (Ternary Bonsai 2 27B) producida por un minero en la subnet Ingot de Bittensor. El criterio de selección es la divergencia KL (maestro ‖ modelo) de las distribuciones de siguiente token sobre los tokens de respuesta, ponderada por dominio según la proporción de muestras de cada dominio; valores más bajos indican mayor fidelidad. La submission ganadora obtuvo 0,02756 frente a 0,02810 del rey anterior en la misma evaluación. No se detallan el dataset de calibración, el número de tokens de entrenamiento ni si hubo RLHF o DPO. Como complemento, dendriteholdings entrenó un drafter de decodificación especulativa DFlash 2 para esta familia, que propone varios tokens a la vez y el modelo verifica cada uno.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del Hub).
- Ejecución en llama.cpp mediante el Dendrite fork de PrismML llama.cpp (commit `40e2018`), con soporte de `--jinja` para plantillas de chat.
- Decodificación especulativa opcional mediante el drafter Ingot-27B-DFlash2 (`--spec-type draft-dflash --spec-draft-n-max 5`), con aproximadamente 1,8x de aceleración en greedy single-stream y 1,3-1,4x con sampling, a cambio de unos 6 GB adicionales de VRAM.
- Entrada de imágenes opcional añadiendo el proyector de visión de prism-ml/Ternary-Bonsai-2-27B-gguf (`Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o BF16); la model card advierte que el proyector se hizo para genesis y no para estos pesos, y que la calidad de imagen no está probada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue de chat conversacional en servidor con una sola GPU: el GGUF q2 ocupa 10 GB y la model card reporta 137 tok/s de decode y 3.865 tok/s de prompt en una RTX PRO 6000 Blackwell de 96 GB con `-ngl 99 -fa 1`, lo que permite servir conversaciones multi-turno con baja latencia.
- Inferencia en estación de trabajo Mac: en un Mac Studio M3 Ultra (GPU de 80 núcleos, 512 GB) con Metal se miden 44,5 tok/s de decode con el fork de PrismML stock y 56,4 tok/s con el parche Metal del Dendrite fork, a 432 tok/s de prompt; útil para desarrollo local y prototipado sin GPU dedicada.
- Aceleración de chat single-stream con decodificación especulativa: añadiendo el drafter DFlash 2 Q8_0 se obtiene aproximadamente 1,8x en greedy y 1,3-1,4x con sampling, adecuado para asistentes interactivos donde la latencia por token es crítica y hay unos 6 GB extra de VRAM disponibles.
- Evaluación de fidelidad de cuantizaciones: el modelo sirve como referencia práctica de una cuantización q2 con KL 0,02756 frente al maestro BF16, útil para investigadores que comparan técnicas de compresión o estudian el efecto de la cuantización en la distribución de siguiente token.
- Integración en pipelines con plantillas Jinja: el servidor llama.cpp con `--jinja` permite exponer el modelo tras una API compatible con endpoints y aplicar plantillas de chat personalizadas.
- Experimentación multimodal condicional: cargando el mmproj de Ternary Bonsai 2 se puede probar entrada de imágenes, aunque la model card advierte que la calidad no está verificada para estos pesos y que Ingot solo puntúa el modelo de texto.
- Reproducción de benchmarks de la subnet Ingot: los datos de KL y de velocidad publicados permiten replicar la evaluación del minero y comparar submissions sobre el mismo maestro.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento son la métrica de fidelidad al maestro y las mediciones de velocidad:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model) en la eval ganadora | 0,02756 |
| KL del "king" superado, misma eval | 0,02810 |

Rendimiento en GPU (llama-bench, tg128 y pp512, `-ngl 99 -fa 1`):

| GPU | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (server, 96 GB) | Ingot-LXVI-27B.gguf | 137 | 3.865 |

Rendimiento en Mac (Mac Studio M3 Ultra, GPU de 80 núcleos, 512 GB, Metal, llama-bench tg128 y pp512):

| Build | Fichero | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| PrismML llama.cpp fork, stock | Ingot-LXVI-27B.gguf | 44,5 | 432 |
| Dendrite fork, parche Metal | Ingot-LXVI-27B.gguf | 56,4 | 432 |

Como referencia, PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; la model card indica que no han medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 10,0 GB (tamaño del repo), por lo que la inferencia completa con `-ngl 99` cabe en GPUs de 12-16 GB de VRAM, aunque no se publica una medición de VRAM pico.
- GPU recomendadas según mediciones publicadas: NVIDIA RTX PRO 6000 Blackwell (server edition, 96 GB), con 137 tok/s de decode y 3.865 tok/s de prompt.
- Referencia de otra GPU: PrismML reporta 142 tok/s para el modelo base PQ2_0 en una RTX 5090; no hay mediciones de Ingot-LXVI-27B en esa tarjeta.
- Mac: Mac Studio M3 Ultra (GPU de 80 núcleos, 512 GB) con Metal, 44,5-56,4 tok/s de decode y 432 tok/s de prompt.
- Decodificación especulativa: añade aproximadamente 6 GB de VRAM con el drafter DFlash 2 Q8_0.
- Visión: requiere además el mmproj `Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o BF16 de prism-ml/Ternary-Bonsai-2-27B-gguf.
- Opciones de despliegue: llama.cpp mediante el Dendrite fork de PrismML llama.cpp en el commit `40e2018` (`cmake -B build -DGGML_CUDA=ON`), con `llama-server -m Ingot-LXVI-27B.gguf -ngl 99 -fa on --jinja`. llama.cpp stock no ejecuta el modelo. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: los valores de tok/s anteriores; no se publican latencias p50/p95 ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXVI-27B | 26.895.998.464 | No disponible | KL 0,02756 frente al maestro; 137 tok/s decode en RTX PRO 6000 Blackwell | No disponible | GGUF en Hugging Face; requiere Dendrite fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-gguf (maestro/genesis) | No disponible | No disponible | 142 tok/s decode en RTX 5090 (PQ2_0) | No disponible | GGUF en Hugging Face; ejecutable con el fork de PrismML |
| dendriteholdings/Ingot-genesis-27B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face; mismo layout y tokenizador que Ingot-LXVI-27B |
| dendriteholdings/Ingot-27B-DFlash2 | No disponible (drafter) | No disponible | Acelera el decode 1,8x en greedy y 1,3-1,4x con sampling | No disponible | GGUF Q8_0 en Hugging Face; requiere el mismo fork |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial, modificación o redistribución; hay que contactar con el autor antes de usarlo en producción.
- Idiomas no disponibles: no hay información sobre cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla empíricamente.
- Requiere un fork específico de llama.cpp (Dendrite fork de PrismML llama.cpp, commit `40e2018`); llama.cpp stock no ejecuta el modelo, lo que complica el despliegue en entornos estándar.
- Es una cuantización q2: la fidelidad al maestro se mide con KL 0,02756, pero no se han publicado evaluaciones de calidad en tareas estándar (razonamiento, código, matemáticas) que permitan estimar la degradación frente al BF16.
- El proyector de visión disponible se hizo para genesis, no para estos pesos; la model card advierte que la calidad de imagen no está probada y que Ingot solo puntúa el modelo de texto.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de idioma; al ser un espejo de una submission de minería, no hay información sobre el dataset de calibración ni sobre el proceso de alineamiento.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado el 2026-12-20, por lo que no hay validación comunitaria independiente.
- La decodificación especulativa con DFlash 2 consume unos 6 GB adicionales de VRAM y solo acelera la generación; no reduce el coste de prefill.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXVI-27B
- Modelo base (maestro): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Modelo genesis con el mismo layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificación especulativa DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
