# Binade/Qwen3.5-9B

## Resumen

Binade/Qwen3.5-9B es un checkpoint del modelo Qwen3.5-9B de Alibaba Qwen empaquetado con Binade, una tecnica de compresion sin perdidas desarrollada por Guy Shafir y Tulber. El objetivo no es crear un modelo nuevo, sino reducir el espacio en disco y memoria del checkpoint original (19,31 GB en BF16) hasta 13,27 GB sin alterar un solo bit de los pesos: la decodificacion produce logits y tokens identicos al modelo BF16 de referencia, no aproximados. Esto lo diferencia de las cuantizaciones convencionales (MLX 8-bit, GGUF Q4, etc.), que son lossy y degradan la salida.

El modelo base es un transformer de Qwen con 10.485.553.060 parametros reales (segun safetensors), de los cuales el runtime carga la parte de texto a traves de mlx-lm. El checkpoint conserva todos los tensores del original, incluidos los de vision y los de prediccion multi-token, aunque la exactitud solo se ha verificado en generacion de texto.

Su relevancia actual es doble: por un lado, demuestra que es posible comprimir pesos de un LLM de ~10.000 millones de parametros de forma bit-exacta con una ganancia de ~31% en tamano; por otro, ofrece una via para ejecutar el modelo en Apple Silicon (M3/M4) con mayor velocidad que BF16 (34,4 frente a 26,9 tok/s en decodificacion greedy con M4 Max) y con verificacion criptografica de integridad de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), pesos empaquetados con formato Binade 2 |
| Parametros totales | 10.485.553.060 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Empaquetado Binade sin perdidas (10,722 bits por peso en los tensores empaquetados); el Hub lo etiqueta como 8-bit por almacenarse como uint8, pero los pesos son BF16 completos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y Binade) |
| Formato de pesos | safetensors empaquetados (uint8), restaurables a BF16 con `binade unpack`; runtime via mlx-lm |

## Arquitectura y entrenamiento

El checkpoint no incluye informacion sobre el entrenamiento del modelo base Qwen3.5-9B: no se detallan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de empaquetado: Binade codifica el exponente de cada peso por su rango de frecuencia y conserva signo y mantisa intactos. Los kernels decodifican los pesos dentro de los productos matriciales y suman los productos en el mismo orden que los kernels BF16 del framework, de modo que los logits coinciden bit a bit con el original.

La verificacion de exactitud es exhaustiva: 775 tensores desempaquetados y comparados sin ninguna diferencia; los 4 ficheros restaurados con el SHA-256 que el Hub lista para el checkpoint original; 16.352 posiciones de WikiText-2 con logits identicos en Apple M4 Max y en NVIDIA RTX PRO 6000 Blackwell; y 32 generaciones greedy de 128 tokens identicas en tokens y log-probabilidades. Como contraste, la cuantizacion MLX 8-bit no coincide en ninguna de las 16.352 posiciones (98,2% de acuerdo en argmax). El checkpoint conserva tambien los pesos de vision y de prediccion multi-token, aunque el runtime solo sirve texto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante `apply_chat_template` y mlx-lm.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-9B (no se detallan capacidades especificas en la model card).
- Salida bit-identica al modelo BF16 de referencia, incluidos logits y log-probabilidades.
- Restauracion exacta del checkpoint original con `binade unpack`, con verificacion SHA-256 por fichero.
- Ejecucion en Apple Silicon (M3/M4) y en NVIDIA (RTX PRO 6000, L4, A100 verificadas).
- Capacidades de vision y prediccion multi-token presentes en los pesos, pero no servidas por el runtime de texto.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con M3/M4: el modelo se ejecuta con mlx-lm y kernels fusionados de Binade, logrando 34,4 tok/s frente a 26,9 tok/s en BF16, con la ventaja adicional de ocupar 13,27 GB en disco en lugar de 19,31 GB.
- Despliegue con requisitos de reproducibilidad estricta: al ser bit-exacto, los resultados son indistinguibles del checkpoint BF16, lo que permite auditar salidas y comparar experimentos sin la variabilidad introducida por cuantizaciones lossy.
- Distribucion de pesos con verificacion de integridad: `binade unpack --check` valida el SHA-256 de cada fichero restaurado, util para pipelines que necesitan garantizar que los pesos no han sido alterados.
- Investigacion sobre compresion de LLM: sirve como referencia para comparar tecnicas lossless frente a cuantizacion (MLX 8-bit, GGUF) en terminos de tamano, velocidad y fidelidad de logits.
- Entornos con memoria limitada en Apple Silicon: la reduccion de ~6 GB en el checkpoint facilita cargar el modelo en equipos con RAM unificada ajustada, manteniendo la fidelidad BF16.
- Evaluacion de modelos Qwen3.5-9B en texto: al servir texto via mlx-lm, es adecuado para pruebas de generacion y conversacion, aunque no para tareas de vision con este runtime.
- Reproduccion de benchmarks y comparativas: al ser bit-exacto, cualquier metrica medida sobre este checkpoint es valida para el modelo BF16 original, sin necesidad de reejecutar en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de exactitud y velocidad:

| Metrica | BF16 | Binade | MLX 8-bit |
|---|---|---|---|
| Tamano del checkpoint | 19,31 GB | 13,27 GB | no disponible |
| Bits por peso (tensores empaquetados) | 16 | 10,722 | no disponible |
| Decodificacion greedy, M4 Max | 26,9 tok/s | 34,4 tok/s | 48,7 tok/s |
| Posiciones WikiText-2 con logits identicos (de 16.352) | referencia | 16.352 | 0 |
| Generaciones greedy identicas (de 32) | referencia | 32 | no disponible |
| Acuerdo de argmax | referencia | 100% | 98,2% |

## Requisitos de hardware

- VRAM/RAM: el checkpoint ocupa 13,27 GB en disco; en memoria, los pesos empaquetados se decodifican durante la inferencia, por lo que se requiere espacio para los pesos empaquetados y los buffers de computo (cifra exacta de VRAM no disponible).
- Apple Silicon: M3 y M4 ejecutan los kernels fusionados de prompt; requiere MLX 0.32.2 y mlx-lm 0.31.3 (instalados por `pip install binade`).
- NVIDIA: verificado en RTX PRO 6000 Blackwell Server Edition, L4 y A100 con CUDA 12 (`pip install "binade[cuda]"`). En otras GPUs los prompts reconstruyen pesos BF16, lo que es exacto pero mas lento.
- GPU consumer: no se confirma soporte verificado en RTX 4090 u otras consumer; solo se listan las GPUs NVIDIA probadas.
- Despliegue: runtime propio de Binade sobre mlx-lm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 34,4 tok/s en decodificacion greedy con M4 Max; no se publican cifras de throughput en NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Binade/Qwen3.5-9B | 10.485.553.060 | no disponible | 13,27 GB | Apache-2.0 | Bit-exacto a BF16; runtime mlx-lm |
| Qwen/Qwen3.5-9B (BF16) | 10.485.553.060 | no disponible | 19,31 GB | Apache-2.0 | Referencia sin comprimir |
| Qwen3.5-9B en MLX 8-bit | 10.485.553.060 | no disponible | no disponible | Apache-2.0 | Lossy; 48,7 tok/s en M4 Max, 98,2% de acuerdo en argmax |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La exactitud bit a bit esta ligada a los kernels de MLX; cambios de version de MLX o mlx-lm pueden romper la garantia, por lo que se fijan MLX 0.32.2 y mlx-lm 0.31.3.
- En GPUs NVIDIA no verificadas (fuera de RTX PRO 6000, L4 y A100), los prompts reconstruyen pesos BF16, lo que es exacto pero mas lento.
- El runtime solo sirve texto: aunque el checkpoint conserva pesos de vision y de prediccion multi-token, no se sirven a traves de mlx-lm, y la exactitud solo se ha probado en generacion de texto.
- El Hub etiqueta el repositorio como 8-bit y cuenta parametros por bytes (uint8), lo que puede inducir a error: los pesos son BF16 completos y se restauran bit a bit.
- No se documentan sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base; habria que consultar la model card de Qwen/Qwen3.5-9B.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos del checkpoint original.
- El ecosistema de despliegue es limitado: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El modelo tiene pocas descargas (191) y cero likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Binade/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Binade: https://github.com/GuyShafir/binade
- Paper de Binade: https://github.com/GuyShafir/binade/blob/main/paper/binade.pdf
- Resultados de roundtrip: https://github.com/GuyShafir/binade/blob/main/results/Qwen3.5-9B/roundtrip_v2.md
- Resultados de exactitud (Apple): https://github.com/GuyShafir/binade/blob/main/results/Qwen3.5-9B/exactness_scale.md
- Resultados de exactitud (CUDA): https://github.com/GuyShafir/binade/blob/main/results/cuda/Qwen3.5-9B/exactness_scale.md
- Velocidad de decodificacion: https://github.com/GuyShafir/binade/blob/main/results/Qwen3.5-9B/decode_speed.md
- Resultados en NVIDIA: https://github.com/GuyShafir/binade/tree/main/results
