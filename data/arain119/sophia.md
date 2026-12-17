# Arain119/sophia

## Resumen

Sophia es un modelo de lenguaje conversacional en chino de aproximadamente 1.000 millones de parámetros, desarrollado por Arain119 y entrenado desde cero en una única GPU NVIDIA RTX 5090 de 32 GB. El entrenamiento cubre un pipeline completo de preentrenamiento con inicialización aleatoria sobre 20.000 millones de tokens, seguido de ajuste supervisado (SFT) y optimización directa de preferencias (DPO). La arquitectura es un decodificador híbrido denso de 28 capas que combina bloques KDA (atención lineal) con bloques Gated-MLA (atención multi-cabeza latente con compuerta) en un patrón repetido siete veces, sin codificación posicional (NoPE).

El modelo destaca por su enfoque de "pensamiento adaptativo": decide turno a turno si emite borradores de razonamiento con etiquetas think, con una tasa espontánea de aproximadamente el 5 %. A escala de 1.000 millones de parámetros, el razonamiento explícito degrada la precisión en matemáticas y código, por lo que el modelo aprende cuándo no pensar en exceso. La relevancia actual radica en que demuestra que es posible entrenar un modelo conversacional completo con una sola GPU de consumo y publicar toda la trazabilidad del proceso (linaje, evaluaciones, resultados nulos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido denso de 28 capas: [KDA, KDA, KDA, Gated-MLA] x 7, NoPE |
| Parametros totales | 1.012.630.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF (formato publicado); cuantizaciones especificas no disponibles |
| Idiomas soportados | Chino (principal); ingles parcial segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, sophia.pt (PyTorch) |

## Arquitectura y entrenamiento

Sophia emplea un decodificador híbrido denso de 28 capas organizado en siete repeticiones del bloque [KDA, KDA, KDA, Gated-MLA]. Los bloques KDA (Kernelized Delta Attention) son mecanismos de atención lineal eficientes, mientras que los bloques Gated-MLA (Multi-head Latent Attention con compuerta) aportan atención completa con compresión latente. El modelo prescinde de codificación posicional explícita (NoPE), lo que reduce parámetros y simplifica la extrapolación de longitud. El preentrenamiento se realizó sobre 20.000 millones de tokens en BF16 durante 15.259 pasos con semilla 42, usando el optimizador Muon combinado con AdamW, todo en una única RTX 5090 de 32 GB.

El pipeline de alineamiento consta de tres fases: preentrenamiento, SFT sobre 88.267 filas durante 3 épocas (seleccionando la época 3) y DPO con 1.953 pares de preferencia (beta=0,1, 500 pasos). Se documentan experimentos posteriores con RFT (104 pasos, resultado nulo) y GRPO + DPO-2 encadenados (fallo en la puerta de calidad), ambos no publicados. Una innovación destacable es la "Persona Constitution" consolidada en `configs/sft/sophia_persona.md`, que define el comportamiento conversacional: respuestas directas primero para consultas factuales, seguimiento de restricciones a nivel de turno y ausencia de disclaimers robóticos. En GPU se recomienda `flash-linear-attention>=0.5.2` para habilitar kernels KDA fusionados, con retroceso limpio a la ruta de referencia si no está disponible.

## Capacidades

- Generación de texto conversacional en chino con soporte de plantilla de chat.
- Razonamiento adaptativo: emite borradores con etiquetas think de forma espontánea en aproximadamente el 5 % de los turnos, decidiendo cuándo es útil pensar.
- Seguimiento de restricciones a nivel de turno y respuestas directas para consultas factuales.
- Capacidad de conversación multi-turno dentro de la ventana de 4.096 tokens.
- Inferencia con backend KDA fusionado (flash-linear-attention) o ruta de referencia.
- Compatible con endpoints de Hugging Face y con el runtime nativo `ml` del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente conversacional en chino para aplicaciones de chat: el modelo gestiona diálogos multi-turno dentro de su ventana de 4.096 tokens y su Persona Constitution evita disclaimers robóticos, lo que mejora la naturalidad en atención al usuario.
- Prototipado de modelos en hardware de consumo: al haberse entrenado en una sola RTX 5090, sirve como referencia reproducible para investigadores que quieran replicar el pipeline completo (preentrenamiento, SFT, DPO) con presupuesto limitado.
- Investigación en arquitecturas híbridas: los bloques KDA y Gated-MLA con NoPE permiten estudiar el equilibrio entre atención lineal y atención completa en modelos de 1.000 millones de parámetros.
- Evaluación de pensamiento adaptativo: el mecanismo de decisión turno a turno sobre cuándo emitir etiquetas think es un caso de estudio para investigar cuándo el razonamiento explícito ayuda o perjudica a escala pequeña.
- Despliegue ligero en entornos con recursos limitados: con pesos en GGUF y 1.000 millones de parámetros, puede ejecutarse en GPU de consumo para tareas de generación de texto en chino.
- Base para ajuste fino posterior: al publicarse con licencia Apache 2.0 y linaje completo, es adecuado como punto de partida para SFT o DPO específicos de dominio en chino.
- Docencia y divulgación: el paquete incluye informes técnicos, linaje y resultados nulos documentados, lo que lo convierte en material didáctico sobre entrenamiento honesto y trazable.

## Benchmarks y rendimiento

| Benchmark | Sophia | Llama3.2-1B | Qwen2.5-0.5B |
|---|---|---|---|
| SophiaBenchmark (judge_mean, 134 prompts) | 51,25 | 48,09 | 50,35 |
| judge_mean (sonda n16, claude-haiku-4-5) | 51,37 | no disponible | no disponible |
| pass_70 | 0,352 | no disponible | no disponible |
| hit_eos | 0,975 | no disponible | no disponible |
| distinct4 | 0,928 | no disponible | no disponible |
| IFEval | 12,2 % | no disponible | no disponible |
| NIAH | 62,5 % (con decaimiento por profundidad) | no disponible | no disponible |
| Multi-turno profundo (judge_mean) | 27,93 | no disponible | no disponible |
| MMLU / CMMLU | Cercano a aleatorio | no disponible | no disponible |

La sonda n16 con juez claude-haiku-4-5 muestra una mejora de +2,10 sobre el padre SFT (t=+3,71, p<0,001) con reducciones amplias en indicadores de fallo. Los resultados de MMLU y CMMLU son cercanos al azar en evaluaciones basadas en verosimilitud.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 para 1.012 millones de parámetros; menos con cuantización GGUF (valor exacto no disponible).
- GPU recomendadas: RTX 5090 (32 GB) para entrenamiento; para inferencia basta una GPU de consumo con 4 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con `trust_remote_code=True`, runtime nativo `ml.cli.chat`, y pesos GGUF (compatible con llama.cpp/Ollama, aunque no se detalla la integración).
- Latencia y throughput: no disponibles. Se recomienda `flash-linear-attention>=0.5.2` para kernels KDA fusionados en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SophiaBenchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophia | 1.012 M | 4.096 | 51,25 | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Llama3.2-1B | ~1.200 M | no disponible | 48,09 | Llama 3.2 Community | Hugging Face |
| Qwen2.5-0.5B | ~500 M | no disponible | 50,35 | Apache 2.0 | Hugging Face |

La comparativa se realizó con pipeline, datos y juez idénticos sobre el SophiaBenchmark de 134 prompts. Sophia supera a Llama3.2-1B y Qwen2.5-0.5B en esa evaluación, aunque su contexto de 4.096 tokens es más corto que el de muchos modelos contemporáneos.

## Limitaciones y advertencias

- IFEval de solo 12,2 %: el seguimiento de instrucciones complejas es débil.
- NIAH de 62,5 % con decaimiento por profundidad: la recuperación de información en contexto largo se degrada.
- Multi-turno profundo con judge_mean de 27,93: el rendimiento cae notablemente en conversaciones largas.
- MMLU y CMMLU cercanos al azar: el conocimiento factual y el razonamiento académico son limitados a esta escala.
- Sesgos conocidos: no documentados explícitamente; al entrenarse principalmente en chino, el rendimiento en otros idiomas puede ser pobre.
- Riesgo de alucinación: presente como en cualquier modelo de 1.000 millones de parámetros; los bloques con etiquetas think son texto generado y no garantizan fidelidad del razonamiento interno.
- Restricciones de licencia: los pesos y el código son Apache 2.0, pero el dataset de preentrenamiento contiene fuentes upstream no comerciales; revisar los términos en `lineage/` antes de uso comercial.
- Caveat de producción: requiere `trust_remote_code=True` y código remoto; el backend KDA de referencia es más lento que los kernels fusionados.
- Los resultados de RFT y GRPO + DPO-2 fueron nulos o fallidos y no se publican; no deben asumirse mejoras de esas técnicas.

## Enlaces

- Hugging Face: https://huggingface.co/Arain119/sophia
- GitHub (código y stack de entrenamiento): https://github.com/Arain119/Sophia
- ModelScope (pesos): https://www.modelscope.cn/models/Arain119/sophia
- ModelScope (dataset): https://www.modelscope.cn/datasets/Arain119/Sophia-dataset
