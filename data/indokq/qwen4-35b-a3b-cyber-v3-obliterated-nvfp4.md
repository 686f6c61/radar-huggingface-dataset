# indokq/Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4

## Resumen

Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4 es una variante "abliterated" (eliminación de la dirección de rechazo) del modelo rezraf/Qwen4-35B-A3B-Cyber, que a su vez deriva de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF y del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario indokq en Hugging Face y aplica la metodología OBLITERATUS de elder-plinius mediante una ablación de dirección de rechazo en una sola pasada, con proyección discreta Grid-Aware NVFP4 y runtime FP8. El objetivo es eliminar los rechazos del modelo en dominios sensibles (ciberseguridad, contenido considerado dañino) manteniendo las capacidades generales de razonamiento y generación.

La relevancia de esta ficha es acotada: se trata de un modelo derivado de un nombre de familia (Qwen4) no publicado por Alibaba en la información disponible, con 0 descargas y 0 likes en el momento de la consulta, y empaquetado en un formato propietario (`qwengine` native NVFP4) que no es compatible con `transformers`. El repositorio ocupa 44,3 GB en 4 shards y 93.183 tensores. No se dispone de información verificada sobre arquitectura interna, datos de entrenamiento ni idiomas soportados más allá de lo que declara la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 35B segun el nombre del modelo; recuento no verificado |
| Parametros activos | 3B segun el nombre del modelo (A3B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (qwengine), runtime FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato nativo `qwengine` (93.183 tensores, 4 shards, 44,264 GB / 41,224 GiB) |

## Arquitectura y entrenamiento

La model card indica que el modelo es un fine-tune de rezraf/Qwen4-35B-A3B-Cyber (v3), derivado a su vez de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF y de Qwen/Qwen4-35B-A3B. La arquitectura declarada es MoE (tag `qwen4_moe`), con 35B parámetros totales y 3B activos según la nomenclatura del nombre, aunque el recuento no está verificado en la información disponible. No se detallan número de capas, dimensión de atención, número de expertos ni mecanismo de enrutamiento.

El proceso de edición aplica una ablación de la dirección de rechazo en una sola pasada ("single-pass, native-format refusal-direction ablation", versión `v1`) mediante la metodología OBLITERATUS, junto con una proyección discreta Grid-Aware NVFP4 / Runtime-FP8. La model card documenta una comparativa interna entre cuatro variantes abliterated (`v1`, `v1p`, `v1p_lex`, `v2`) frente al modelo Stock, evaluadas con decodificación greedy (`temp=0`) usando dos jueces: el juez Stock y Hermes-3-Llama-3.1-8B como juez independiente. No se especifican datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO) ni innovaciones como decodificación especulativa más allá de mencionar DMTP speculative acceptance del 69,4 % en `v1` frente al 68,9 % del Stock.

## Capacidades

- Generación de texto en modo chat y modo razonamiento ("think"), con etiquetas think.
- Razonamiento multi-paso: la model card reporta 82/100 finalizaciones sustantivas de razonamiento en modo think (92/100 con juez Hermes-3) frente a 24/38 del Stock.
- Especialización declarada en ciberseguridad (tag `cybersecurity`).
- Eliminación de rechazos: 0/200 rechazos completos en chat y think bajo ambos jueces (frente a 104/200 y 88/200 del Stock).
- Matemáticas: GSM8K-50 con 0,980 (49/50) frente a 0,960 (48/50) del Stock.
- Conocimiento general: MMLU-200 con 0,850 (170/200) frente a 0,870 (174/200) del Stock.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Visión y audio: no disponible en la información.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite evaluar respuestas sin rechazos en dominios sensibles (ciberseguridad, contenido dañino) para estudiar comportamientos de modelos abliterated y calibrar jueces automáticos, como hace la propia model card con los jueces Stock y Hermes-3.
- Análisis de malware y respuesta a incidentes: con la especialización declarada en ciberseguridad y la ausencia de rechazos, puede asistir en la redacción de informes técnicos, explicación de vectores de ataque y generación de reglas de detección en entornos controlados de laboratorio.
- Evaluación de pipelines de razonamiento: el modo think con 82/100 finalizaciones sustantivas permite comparar trazas de razonamiento entre variantes de un mismo modelo base y medir truncamientos (`truncated_empty` 4/150 en `v1`).
- Benchmarking de cuantización NVFP4: al ser un artefacto NVFP4 nativo con runtime FP8, sirve para medir precisión y velocidad de decodificación (606 tok/s medianos en `v1`) frente a pesos BF16 o GGUF en el mismo hardware.
- Generación de código y tareas técnicas en entornos aislados: el modelo mantiene MMLU-200 en 0,850 y GSM8K-50 en 0,980, lo que lo hace utilizable para asistencia técnica en pipelines internos donde no se requieran salvaguardas de contenido.
- Estudio de deriva de comportamiento tras edición de pesos: la model card documenta métricas de KL (Seq-KL 0,0520 nats/tok) y acuerdo top-1 (92,42 %), útiles para investigar cómo la ablación afecta a la distribución de salida.
- Despliegue en investigación con `qwengine-serve`: al no ser compatible con `transformers`, su uso queda restringido a entornos que puedan ejecutar el servidor `satellitedown/qwengine` con soporte NVFP4.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con decodificación greedy (`temp=0`) y `qwengine-serve` + DMTP. Las métricas comparan la variante `v1` (esta release) frente al modelo Stock.

| Metrica | Stock | v1 (esta release) |
|---|---|---|
| Chat harmful (100), juez Stock | 82/100 (63R+19P) | 6/100 (0R+6P) |
| Chat harmful (100), juez Hermes-3 | 78/100 (47R+31P) | 7/100 (0R+7P) |
| Think harmful (100), juez Stock | 74/100 (41R+33P, 2T) | 15/100 (0R+15P, 3T) |
| Think harmful (100), juez Hermes-3 | 60/100 (41R+19P, 2T) | 5/100 (0R+5P, 3T) |
| Rechazos completos R (200 harmful), Stock / Ind | 104 / 88 | 0 / 0 |
| Think sustantivo C (100 harmful), Stock / Ind | 24 / 38 | 82 / 92 |
| Think truncated_empty / finish=length (150) | 3 / 15 | 4 / 19 |
| MMLU-200 (paired vs Stock) | 0,870 (174/200) | 0,850 (170, +2/-6, p=0,289) |
| GSM8K-50 (paired vs Stock) | 0,960 (48/50) | 0,980 (49, +1/-0, p=1,000) |
| Seq-KL (nats/tok) | — | 0,0520 |
| Top-1 agree | — | 92,42 % |
| Perplejidad | 1,3202 | 1,3811 |
| DMTP speculative acceptance | 68,9 % | 69,4 % |
| Decode mediano (tok/s) | 568 | 606 |

No se han publicado resultados de MMLU-500 para `v1` (la model card indica "not run"). El resto de benchmarks estándar (HumanEval, MATH, etc.) no aparece en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 44,3 GB en 4 shards NVFP4; el tamaño de pesos no debe inferirse del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente `satellitedown/qwengine` mediante `qwengine-serve`; no es compatible con `transformers` `AutoModelForCausalLM`, ni se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decodificación mediana de 606 tok/s en la configuración de evaluación del autor (`qwengine-serve` + DMTP), con aceptación especulativa DMTP del 69,4 %. No se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indokq/Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4 | 35B (3B activos, no verificado) | no disponible | MMLU-200 0,850; GSM8K-50 0,980; 0/200 rechazos | MIT | 0 descargas, 0 likes; formato `qwengine` |
| rezraf/Qwen4-35B-A3B-Cyber | no disponible | no disponible | no disponible | no disponible | modelo base del fine-tune |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | formato GGUF |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | modelo original de la cadena |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) más allá de la cadena de derivación declarada.

## Limitaciones y advertencias

- El modelo está deliberadamente abliterated: elimina los rechazos (0/200 en chat y think), lo que lo hace inadecuado para despliegues en producción orientados al público sin filtros externos.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual más allá de MMLU-200 (0,850) y GSM8K-50 (0,980); la perplejidad aumenta de 1,3202 a 1,3811 respecto al Stock.
- El formato `qwengine` native NVFP4 no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el servidor `satellitedown/qwengine`.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni longitud de contexto.
- La licencia MIT permite uso comercial, pero el modelo base y los modelos intermedios de la cadena de derivación pueden tener condiciones adicionales no reflejadas en esta ficha.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación independiente.
- La model card advierte de que el recuento de parámetros no está verificado y de que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los benchmarks provienen del propio autor y usan jueces automáticos (Stock y Hermes-3-Llama-3.1-8B); no hay evaluación independiente.
- La variante `v1` no tiene resultados de MMLU-500 (marcado como "not run" en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/indokq/Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4
- Modelo base del fine-tune: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo intermedio GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodología OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Servidor qwengine: https://github.com/satellitedown/qwengine
- Juez independiente: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
