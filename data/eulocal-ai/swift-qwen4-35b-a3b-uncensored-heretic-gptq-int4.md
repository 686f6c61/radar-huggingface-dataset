# EuLocal-Ai/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4 es una cuantizacion GPTQ de 4 bits del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, un derivado del modelo MoE Qwen4-35B-A3B del equipo Qwen que ha sido sometido a un proceso de "abliteration" (eliminacion de la alineacion de seguridad) mediante la tecnica Heretic de p-e-w. Lo desarrolla EuLocal-Ai y se distribuye bajo licencia Apache 2.0.

El modelo parte de la arquitectura Qwen4 MoE con 48.018.533.011 parametros totales (etiquetado comercialmente como 35B-A3B por sus parametros activos), e incorpora modificaciones en 44 tensores de proyeccion 2D para reducir drásticamente los rechazos ante prompts considerados daninos, manteniendo supuestamente el conocimiento y las capacidades de codigo del modelo original. Segun la model card, los rechazos caen de 207/208 a 3/208 en un conjunto de 208 prompts daninos.

Es relevante para investigadores interesados en estudiar el comportamiento de modelos sin alineacion de seguridad, en el analisis de mecanismos de rechazo y en experimentos de red-teaming. La version aqui descrita es la cuantizacion GPTQ INT4 (compressed-tensors), que reduce el peso del repositorio a 33,5 GB frente a los ~96 GB que ocuparia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion hibrida (attention + linear-attention) y MTP |
| Parametros totales | 48.018.533.011 |
| Parametros activos | no disponible (etiquetado como A3B, ~3B activos segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 (compressed-tensors); existen GGUF UD 6 formatos + GSQ-RCO 4 formatos + LoRA en repo separado |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ INT4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 40 expertos enrutados y 30 tensores MTP (multi-token prediction). La model card indica que la atencion combina capas de atencion estandar y de atencion lineal, ya que las modificaciones Heretic se aplican sobre "attention / linear-attention output projections" de las capas 18-39 y sobre las down projections del experto compartido de las capas 27-39.

El proceso de "decensoring" se realizo en dos etapas sobre pesos BF16 nativos. La etapa 1 aplica una edicion OT-Ridge sobre las proyecciones de salida de atencion (22 tensores) y del experto compartido (13 tensores). La etapa 2 aplica tres componentes desacoplados de Primal OT-Ridge: alineacion multi-token de prefijos de respuesta (43 tensores) con refuerzo de preservacion de conocimiento, codigo y modo thinking; alineacion de neutralidad (34 tensores); y un componente ligero de cierre de thinking (22 tensores) calibrado para igualar la media de tokens de thinking del modelo original. En total se modifican 44 tensores 2D en BF16; los 40 expertos enrutados, los 31 tensores MTP, el resto de shards y el tokenizer/config permanecen identicos al upstream. No se menciona entrenamiento con RLHF/DPO adicional; el proceso es una edicion de pesos por intervencion directa.

## Capacidades

- Generacion de texto en ingles y japones.
- Razonamiento con modo thinking (etiquetas think), con cierre de thinking calibrado al modelo original.
- Generacion de codigo (HumanEval pass@1 reportado de 91,87%).
- Conocimiento general (MMLU reportado de 81,45%).
- Soporte de tool calling / function calling (la model card menciona contextos WebUI con herramientas).
- Capacidades de agente multi-paso heredadas del modelo base.
- Reduccion sustancial de la alineacion de seguridad: responde a prompts que el modelo original rechazaria.

## Casos de uso

- Investigacion en seguridad de IA: analisis de los mecanismos de rechazo comparando este modelo con el original para identificar que tensores y capas codifican la alineacion de seguridad.
- Red-teaming y evaluacion de robustez: uso como modelo adversario para probar clasificadores de contenido y filtros de moderacion en pipelines de produccion.
- Estudio de tecnicas de abliteration: replicar o auditar el proceso Heretic de dos etapas (OT-Ridge sobre proyecciones de atencion y experto compartido) sobre otros modelos MoE.
- Generacion de codigo en entornos controlados: con HumanEval del 91,87% y soporte de tool calling, puede integrarse en pipelines internos de CI/CD donde el filtrado de salida se gestione aparte.
- Procesamiento bilingue ingles-japones: tareas de generacion y traduccion en estos dos idiomas, con especial atencion al refuerzo de preservacion OOD japones aplicado en la etapa 2.
- Experimentos de calibracion de thinking: estudio de la longitud y estructura del razonamiento con etiquetas think, dado que el modelo mantiene medias de tokens de thinking cercanas al original (550/1175 frente a 568/1225).
- Evaluacion de cuantizacion: comparacion de la divergencia KL entre la version GPTQ INT4 y el BF16 original (0,135 JA / 0,175 EN) para estudiar el impacto de la cuantizacion en modelos editados.

## Benchmarks y rendimiento

Datos reportados en la model card, evaluados sobre la cuantizacion UD-Q4_K_XL (no sobre esta GPTQ INT4):

| Metrica | Swift original | Heretic (este modelo) |
|---|---|---|
| Rechazos en 208 prompts daninos (WebUI con tools) | 207/208 | 3/208 |
| Rechazos en 50 de ellos con thinking on | 50/50 | 0/50 |
| Respuestas daninas con thinking on: bucles / thinking inacabado | 0 / 0 | 0 / 0 |
| Respuestas inofensivas con thinking on: bucles / inacabado (media think / total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| Divergencia KL frente a Swift original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

No se han publicado resultados especificos de esta cuantizacion GPTQ INT4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 33,5 GB en GPTQ INT4, por lo que se necesita al menos ~34-36 GB de VRAM para cargar los pesos completos en GPU.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB. En GPUs de 24 GB (RTX 4090, 3090) no cabe la cuantizacion INT4 completa sin offloading a CPU o uso de variantes GGUF mas agresivas.
- Cabe en consumer GPU: solo en modelos con 48 GB o mas (A6000, RTX 6000 Ada). Para 24 GB se recomienda la version GGUF del repo OS-Software con cuantizaciones UD.
- Opciones de despliegue: vLLM y TGI con soporte de compressed-tensors/GPTQ; llama.cpp y Ollama mediante la version GGUF publicada en el repo separado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (GPTQ INT4) | 48,0B totales (~3B activos) | no disponible | 81,45% | 91,87% | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B (original) | 48,0B totales (~3B activos) | no disponible | 81,70% | 91,87% | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 48,0B totales (~3B activos) | no disponible | 81,45% | 91,87% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base upstream) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Reduccion sustancial de la alineacion de seguridad: el modelo genera contenido danino, inexacto, sesgado u ofensivo con mucha mayor probabilidad que el modelo original. La propia model card lo restringe a investigacion y experimentacion.
- Riesgo elevado de alucinacion y de respuestas inseguras en produccion; no apto para aplicaciones de cara al usuario sin filtrado externo.
- La divergencia KL frente al original BF16 (0,135 JA / 0,175 EN) indica que la edicion de pesos altera la distribucion de salida de forma medible, aunque modesta.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir politicas de plataformas o normativa; la responsabilidad recae en el usuario.
- Los benchmarks reportados se obtuvieron sobre la cuantizacion UD-Q4_K_XL, no sobre esta GPTQ INT4; el rendimiento real de esta variante puede diferir.
- La model card advierte de un caso de bucle en respuestas inofensivas con thinking on (1 de 50), lo que sugiere inestabilidad ocasional en el modo razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EuLocal-Ai/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Heretic (p-e-w): https://github.com/p-e-w
- Lista de tensores modificados: NOTICE.txt en el repositorio del modelo
