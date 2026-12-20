# detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B (Qwen team) con el LoRA Pi-Hermes-Concise de dymoo ya fusionado, publicado por el usuario detectivevoke. El LoRA está orientado a agentes, uso de herramientas (tool calling) y programación, y la versión v4 añade dos rondas de entrenamiento por preferencias (DPO) cuyo objetivo es reducir la verbosidad del razonamiento sin degradar la precisión.

El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (de ahí la nomenclatura A3B), e incorpora una tabla de n-gramas por capa (engram table) almacenada en un archivo separado, una característica distintiva de la arquitectura Qwen4. El repositorio ofrece cuantizaciones desde 1 bit hasta 16 bits, con la tabla engram en tres precisiones intercambiables.

Su relevancia actual radica en que demuestra que es posible recortar entre un 18 % y un 37 % los tokens generados en tareas de código, matemáticas y tool calling manteniendo la precisión, lo que reduce coste de inferencia y latencia en despliegues de agentes. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de n-gramas por capa (engram) |
| Parametros totales | 35B (según nomenclatura del modelo base; dato no verificado en la ficha) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_M, UD-Q6_K, Q8_0, BF16; tabla engram en IQ4_NL, Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo también incluye safetensors según tags |
| Tamano del repo | 591,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B + LoRA dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA |
| Versiones publicadas | v4 (18 dic 2026), v3 (tag `v3`), v1 (Q4 en tag `v3`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token. Una particularidad destacable es la tabla engram: una tabla de n-gramas por capa de gran tamaño (11,5 GB en IQ4_NL, 21,8 GB en Q8_0, 41,0 GB en BF16) que se almacena en un archivo GGUF independiente y puede mantenerse en RAM del sistema mientras los pesos del modelo residen en VRAM. El error relativo frente a BF16 es de 0,0758 para IQ4_NL y 0,0053 para Q8_0, según cifras de Unsloth.

Sobre el modelo base se aplicó el LoRA Pi-Hermes-Concise de dymoo, entrenado para agentes, uso de herramientas y código. La versión v4 incorpora dos rondas adicionales de DPO (Direct Preference Optimization) orientadas específicamente a reducir el número de tokens de razonamiento manteniendo la respuesta. Las cuantizaciones GGUF provienen de Unsloth y el autor del repositorio las ha fusionado con el LoRA pre-aplicado (pre-merged) en todos los tamaños, de 1 bit a 16 bits. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort: high` en los benchmarks).
- Generación de código: HumanEval pass@1 del 94,5 % en v4 (155/164) y 95,1 % en v3 (156/164).
- Razonamiento matemático: GSM8K con 98,0 % en v4 (245/250) y 98,8 % en v3 (247/250).
- Tool calling / function calling: el LoRA está ajustado para uso de herramientas; en el conjunto no visto de 190 llamadas a herramientas, v4 y v3 obtienen 161 aciertos.
- Capacidad de agente y razonamiento multi-paso, con etiquetas think para el modo de razonamiento.
- Reducción de verbosidad: v4 genera un 28 % menos de tokens en HumanEval y un 37 % menos en una mezcla no vista de tool calls, LeetCode y matemáticas difíciles respecto a v3.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Agentes de programación autónomos: el modelo puede resolver tareas de código con tool calling y razonamiento multi-paso; la reducción del 28 % de tokens en HumanEval de v4 frente a v3 disminuye el coste por tarea en pipelines de agentes.
- Asistentes de atención al cliente con herramientas: el ajuste del LoRA para tool calling permite invocar APIs de consulta de pedidos o tickets; el conjunto no visto de 190 llamadas a herramientas con 161 aciertos indica fiabilidad razonable en la selección de herramienta.
- Generación de código en CI/CD: con 94,5 % en HumanEval pass@1 y cuantización Q4 de 23,7 GB, puede desplegarse en una GPU de 24 GB para autocompletado y revisión de código en pipelines.
- Resolución de problemas matemáticos: GSM8K al 98,0 % lo hace adecuado para tutores o validadores de ejercicios, con la advertencia de fijar `max_tokens` porque las respuestas pueden alargarse.
- Despliegue en hardware de consumo: las cuantizaciones Q1 (10,8 GB) y Q2 (16,2 GB) caben en GPUs de 16 GB como la RTX 5060 Ti, con velocidades de 87-99 tok/s y 66-82 tok/s respectivamente según el autor.
- Servidores de inferencia con llama.cpp: el formato GGUF y la opción `-ot per_layer_token_embd=CPU` permiten mantener la tabla engram en RAM del sistema y liberar VRAM para el contexto, útil en servidores con VRAM limitada.
- Evaluación comparativa de técnicas de reducción de verbosidad: las versiones v1, v3 y v4 con métricas de tokens generados permiten estudiar el compromiso entre precisión y longitud de razonamiento en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q4 UD-Q4_K_M, `reasoning_effort: high`, temperatura 0, una ejecución; v4 medido en A100 aplicando el LoRA sobre el Q4 de v3):

| Benchmark | Base | v1 | v3 | v4 |
|---|---:|---:|---:|---:|
| HumanEval pass@1 (164) | 157 (95,7 %) | 155 (94,5 %) | 156 (95,1 %) | 155 (94,5 %) |
| HumanEval tokens generados | 115.846 | 64.535 (−44 %) | 85.614 (−26 %) | 55.760 (−28 % vs v3) |
| HumanEval mediana tokens/respuesta | 386 | 203 | 305 | 260 |
| GSM8K precisión (primeras 250) | 248 (99,2 %) | 242 (96,8 %) | 247 (98,8 %) | 245 (98,0 %) |
| GSM8K tokens generados | 71.589 | 56.455 (−21 %) | 64.578 (−10 %) | 61.833 (−3 % vs v3) |
| GSM8K mediana tokens/respuesta | 241 | 198 | 224 | no disponible |
| Mezcla no vista (260: tool calls, LeetCode, matemáticas) | no disponible | no disponible | 206 | 210 |
| Tokens en mezcla no vista | no disponible | no disponible | 188.252 | 118.898 (−37 %) |
| Conjunto tool-call no visto (190) | no disponible | no disponible | 161 | 161 |
| Tokens en tool-call no visto | no disponible | no disponible | 27.110 | 22.234 (−18 %) |

El autor indica que las diferencias de 1-3 preguntas en HumanEval y GSM8K están dentro del ruido. Los conjuntos no vistos son preguntas de las fuentes de entrenamiento nunca usadas para entrenar: ToolACE (incluidas 40 donde no debe llamarse ninguna herramienta), LeetCode medio/difícil y MATH niveles 3-5.

Prueba rápida de funcionamiento por cuantización (dos preguntas aritméticas, una tarea de código pequeña y un tool call, temperatura 0, en dos RTX 5060 Ti de 16 GB con tabla engram IQ4_NL en RAM del sistema):

| Cuant | Carpeta | Modelo | Tabla engram | Descarga total | Prueba rápida | Velocidad |
|---|---|---:|---:|---:|:---:|---:|
| Q1 | UD-IQ1_M | 10,8 GB | 11,5 GB (IQ4_NL) | 22,3 GB | 4/4 | 87-99 tok/s |
| Q2 | UD-Q2_K_XL | 16,2 GB | 11,5 GB (IQ4_NL) | 27,7 GB | 4/4 | 66-82 tok/s |
| Q3 | UD-Q3_K_XL | 19,4 GB | 11,5 GB (IQ4_NL) | 30,9 GB | 4/4 | 65-90 tok/s |
| Q4 | UD-Q4_K_M | 23,7 GB | 11,5 GB (IQ4_NL) | 35,2 GB | 4/4 | 74-85 tok/s |
| Q6 | UD-Q6_K | 29,2 GB | 21,8 GB (Q8_0) | 50,9 GB | 4/4 | 60-85 tok/s |
| Q8 | Q8_0 | 38,2 GB | 21,8 GB (Q8_0) | 60,0 GB | 4/4 | 8-22 tok/s |
| 16-bit | BF16 | 71,9 GB | 41,0 GB (BF16) | 112,8 GB | 4/4 | 1-3 tok/s |

## Requisitos de hardware

- VRAM para inferencia: el modelo va en VRAM y la tabla engram puede quedarse en RAM del sistema. El autor recomienda comparar la columna "Modelo" con la VRAM disponible dejando margen para el contexto: 10,8 GB (Q1), 16,2 GB (Q2), 19,4 GB (Q3), 23,7 GB (Q4), 29,2 GB (Q6), 38,2 GB (Q8) y 71,9 GB (BF16).
- GPU recomendadas: en el benchmark del autor se usaron dos RTX 5060 Ti de 16 GB (32 GB totales de VRAM); v4 se midió en una A100. Q8 y BF16 no caben en 32 GB de VRAM y parte de Q8 y la mayor parte de BF16 se ejecutaron desde RAM del sistema, de ahí su lentitud (8-22 tok/s y 1-3 tok/s).
- GPU de consumo: Q1 (10,8 GB) y Q2 (16,2 GB) caben en GPUs de 16 GB; Q3 y Q4 requieren 20-24 GB, compatibles con RTX 4090 o RTX 3090 de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, con `-ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU`), según los tags también llama.cpp y safetensors. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 87-99 tok/s (Q1), 66-82 tok/s (Q2), 65-90 tok/s (Q3), 74-85 tok/s (Q4), 60-85 tok/s (Q6), 8-22 tok/s (Q8) y 1-3 tok/s (BF16), medidos como mínimo y máximo de las cuatro respuestas de la prueba rápida en dos RTX 5060 Ti de 16 GB con tabla IQ4_NL en RAM.
- Descarga total del repositorio: 591,1 GB; cada cuantización se descarga por carpeta (por ejemplo, `--include "UD-Q4_K_M/*"` para Q4, 35,2 GB con tabla IQ4_NL).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa interna entre versiones del propio modelo es la siguiente:

| Version | Base de entrenamiento | HumanEval pass@1 | GSM8K | Tokens HumanEval | Licencia |
|---|---|---:|---:|---:|---|
| Base Qwen4-35B-A3B | Qwen team | 95,7 % | 99,2 % | 115.846 | Apache 2.0 |
| v1 (LoRA 1.0) | dymoo v1 | 94,5 % | 96,8 % | 64.535 (−44 %) | Apache 2.0 |
| v3 (LoRA 0.75) | dymoo v3 | 95,1 % | 98,8 % | 85.614 (−26 %) | Apache 2.0 |
| v4 (DPO) | dymoo v4 | 94,5 % | 98,0 % | 55.760 (−28 % vs v3) | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; como modelo de razonamiento, el autor advierte de que las respuestas pueden alargarse ocasionalmente, por lo que recomienda fijar `max_tokens` en despliegues de agentes.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial; las cuantizaciones provienen de Unsloth y el LoRA de dymoo, ambos con la misma licencia según la ficha.
- Caveats para producción: el autor indica que la prueba rápida (4/4) solo verifica que cada archivo funciona, no es un benchmark; los benchmarks se ejecutaron con una sola pasada a temperatura 0, y las diferencias de 1-3 preguntas en HumanEval y GSM8K están dentro del ruido. Q8 y BF16 no caben en 32 GB de VRAM y se ejecutan parcialmente desde RAM del sistema con velocidades muy reducidas. El tamaño del recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM. El repositorio ocupa 591,1 GB en total, aunque cada cuantización se descarga por separado.

## Enlaces

- Hugging Face: https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF
- LoRA de dymoo: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión v3 (tag): https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF/tree/v3
