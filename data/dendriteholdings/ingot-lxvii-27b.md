# dendriteholdings/Ingot-LXVII-27B

## Resumen

Ingot-LXVII-27B es un modelo de lenguaje de 26.895.998.464 parámetros (aproximadamente 27B) publicado por dendriteholdings en formato GGUF para llama.cpp. No es un entrenamiento desde cero: se trata de un finetune cuantizado de Ternary-Bonsai-2-27B, el modelo ternario de Prism ML, obtenido como ganador de la subred Bittensor Ingot, donde los mineros compiten por producir la cuantización que permanece más cerca del modelo profesor original.

El modelo se distribuye como un archivo GGUF de aproximadamente 10 GB con el layout y tokenizador de Ingot-genesis-27B-Q2, y requiere el fork de llama.cpp de Dendrite (commit `40e2018`) para ejecutarse, ya que el llama.cpp estándar no lo soporta. Su relevancia radica en ser un ejemplo de cuantización competitiva verificada por KL-divergence frente al profesor BF16, con métricas de rendimiento medidas en GPU y Mac, y con soporte opcional de decodificación especulativa mediante un drafter DFlash 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ternario de Prism ML; familia con rotación Hadamard y actualización de estado de atención lineal según el fork de Dendrite) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (layout Q2, archivo de ~10 GB); drafter opcional DFlash2-Q8_0; mmproj Q8_0 y BF16 para visión |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un finetune cuantizado del profesor Ternary-Bonsai-2-27B de Prism ML, un modelo ternario de 27B parámetros. La model card indica que la familia emplea rotación Hadamard y una actualización de estado de atención lineal, ya que el fork de Dendrite aplica un parche Metal que fusiona ambas operaciones. No se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El proceso de obtención es competitivo: en la subred Bittensor Ingot, los mineros cuantizan un modelo profesor fijo y el validador corona la copia más cercana a él. Ingot-LXVII-27B fue enviado por el hotkey `5GGjxFofjoJTDMzcQ7SeJNegxKrLxBZcnDZZuDAVSH8VVCmi` (uid 90) y coronado a partir de la submission `c072325d-f151-4499-9458-cc904c358317`. Los pesos son exactamente los subidos por el minero, sin modificaciones. La cercanía al profesor se mide como KL(teacher ‖ model) por token de respuesta frente al profesor BF16, con un valor de 0.02747 en su evaluación ganadora, frente a 0.02800 del rey al que superó.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de respuestas multi-turno (no se detallan capacidades específicas de código o matemáticas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades de visión: opcionales, añadiendo el tower de visión de Ternary-Bonsai-2-27B como proyector (`Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `Ternary-Bonsai-2-27B-mmproj-BF16.gguf`); la calidad de imagen no está probada porque el proyector se hizo para el modelo génesis.
- Decodificación especulativa: soportada mediante el drafter DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2`), que propone varios tokens y el modelo verifica cada uno.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue en local con llama.cpp: el modelo está pensado para ejecutarse con el fork de Dendrite de llama.cpp (commit `40e2018`), lo que permite servir un 27B cuantizado en un solo archivo GGUF de ~10 GB con `llama-server` y `--jinja`.
- Inferencia en GPU de gama alta: con una RTX PRO 6000 Blackwell (96 GB) se miden 137 tok/s de decodificación y 3.865 tok/s de prompt, adecuado para servicios de chat de baja latencia en un solo stream.
- Inferencia en Apple Silicon: en un Mac Studio M3 Ultra (80-core GPU, 512 GB) con el parche Metal del fork de Dendrite se alcanzan 56,4 tok/s de decodificación (frente a 44,5 tok/s con el fork de PrismML sin parche).
- Chat conversacional con aceleración especulativa: añadiendo el drafter DFlash 2 se obtiene aproximadamente 1,8x más velocidad en chat greedy de un solo stream y 1,3-1,4x con sampling, a cambio de unos 6 GB extra de VRAM.
- Evaluación de técnicas de cuantización: al ser un ganador de la subred Ingot con KL medido frente al profesor BF16 (0.02747), sirve como referencia reproducible para comparar métodos de cuantización ternaria.
- Experimentación multimodal opcional: cargando el proyector mmproj de Ternary-Bonsai-2-27B se puede probar entrada de imágenes, aunque la calidad no está validada para estos pesos.
- Investigación sobre modelos ternarios y atención lineal: el modelo y el fork de llama.cpp permiten estudiar el comportamiento de arquitecturas ternarias con rotación Hadamard y atención lineal en hardware consumer y de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de fidelidad al profesor y de velocidad:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model) en evaluación ganadora | 0.02747 |
| KL del rey superado en la misma evaluación | 0.02800 |

Rendimiento medido con `llama-bench` (tg128 y pp512, `-ngl 99 -fa 1`):

| Hardware | Build | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | Dendrite fork | 137 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB) | PrismML llama.cpp fork, stock | 44,5 | 432 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB) | Dendrite fork, parche Metal | 56,4 | 432 |

PrismML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa aproximadamente 10 GB, por lo que la inferencia requiere al menos ese espacio más overhead de contexto y KV cache; no se da una cifra exacta de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s; RTX 5090 reportada por PrismML a 142 tok/s para el modelo base PQ2_0.
- Consumer GPU: cabe en GPUs de 16 GB o más si el overhead de contexto lo permite, aunque no hay mediciones publicadas en tarjetas consumer distintas de la RTX 5090.
- Apple Silicon: Mac Studio M3 Ultra (80-core GPU, 512 GB) medido a 56,4 tok/s con el parche Metal.
- Opciones de despliegue: llama.cpp fork de Dendrite (commit `40e2018`), con `llama-server` y `--jinja`; el llama.cpp estándar no ejecuta el modelo. El drafter DFlash 2 requiere el mismo fork con `--spec-type draft-dflash`.
- Latencia y throughput: 137 tok/s decode y 3.865 tok/s prompt en RTX PRO 6000 Blackwell; 56,4 tok/s decode y 432 tok/s prompt en M3 Ultra con parche Metal. Con DFlash 2 se estima 1,8x en greedy y 1,3-1,4x con sampling, a cambio de ~6 GB más de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXVII-27B | 26.895.998.464 | No disponible | KL 0.02747 vs profesor; 137 tok/s en RTX PRO 6000 | No disponible | GGUF en Hugging Face, requiere fork de Dendrite |
| Ternary-Bonsai-2-27B (Prism ML) | 27B (ternario) | No disponible | 142 tok/s en RTX 5090 (PQ2_0) | No disponible | GGUF en Hugging Face |
| Ingot-genesis-27B-Q2 | 27B (Q2) | No disponible | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks estándar para comparar rendimiento de tareas entre estos modelos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar con el autor antes de usarlo en producción.
- Idiomas no especificados: no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas sin verificarla.
- Requiere un fork específico de llama.cpp (Dendrite, commit `40e2018`); el llama.cpp estándar no ejecuta el modelo, lo que complica el despliegue y el mantenimiento.
- El proyector de visión fue entrenado para el modelo génesis, no para estos pesos, y la calidad de imagen no está probada.
- El modelo es una cuantización competitiva de un profesor ternario; la fidelidad al profesor está medida por KL (0.02747), pero no hay benchmarks de tareas que confirmen el rendimiento real.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin historial de uso en producción.
- El drafter especulativo añade unos 6 GB de VRAM y su ganancia depende del modo de muestreo (mayor en greedy que con sampling).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXVII-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo génesis (layout y tokenizador): https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector mmproj Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector mmproj BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
