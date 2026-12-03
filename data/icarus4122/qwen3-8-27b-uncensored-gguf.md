# Icarus4122/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Icarus4122. El trabajo principal consiste en una "abliteración" (eliminación de direcciones de rechazo) aplicada con la herramienta Heretic sobre los pesos en bf16 del modelo base, seguida de una conversión a GGUF con matrices de importancia (imatrix) calculadas directamente desde f16. El resultado es un modelo de 27.320.697.856 parámetros (27,3 mil millones) con comportamiento de rechazo sustancialmente reducido, aunque no eliminado.

El modelo conserva la arquitectura y las capacidades del base: arquitectura `Qwen3_5ForConditionalGeneration`, 64 capas, vocabulario de 248.320 tokens, ventana de contexto de 262.144 tokens, capacidad de visión y una cabeza de predicción multi-token (MTP) de una capa que se mantiene y verifica para decodificación especulativa. Se distribuye en seis niveles de cuantización (IQ2_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) más variantes sin MTP, un proyector de visión F16 y cabezas draft separadas en Q8_0 y Q4_0.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo de ~27B con contexto muy largo, visión y decodificación especulativa integrada, y que requieren un comportamiento menos restrictivo en las respuestas. La licencia es Apache 2.0, lo que permite uso comercial. No obstante, la propia model card advierte de que la abliteración puede degradar capacidades y de que los datos de rechazo medidos tienen caveats importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, 64 capas, con cabeza MTP de 1 capa) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (más variantes noMTP y draft Q4_0/Q8_0) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 231,3 GB; vocabulario 248.320 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer de 64 capas con vocabulario de 248.320 tokens y una ventana de contexto de 262.144 tokens. Incluye una cabeza de predicción multi-token (MTP) de una capa que actúa como draft integrado para decodificación especulativa, y soporte de visión mediante un proyector multimodal. El proceso de esta publicación no entrena el modelo: aplica abliteración con Heretic, que minimiza conjuntamente el recuento de rechazos y la divergencia KL respecto al modelo base, sin código de eliminación de rechazo escrito a mano, sin fine-tuning y sin datos de entrenamiento adicionales.

La abliteración se ejecuta en bf16 (no sobre una cuantización de 4 bits) y el LoRA resultante se fusiona en el base bf16, de modo que los pesos publicados no son un viaje de ida y vuelta por cuantización. Los tensores `mtp.*` se copian literalmente del checkpoint base tras la fusión y la abliteración nunca los toca; en su lugar modifica `attn.o_proj` y `mlp.down_proj` en la pila principal. La imatrix se calcula directamente desde f16 (wikitext-2 raw, 200 chunks), de forma que la calibración ve los pesos reales. La conversión se hizo con llama.cpp `a94d563ed`. Como la cabeza draft se entrenó contra el modelo sin modificar, la tasa de aceptación en decodificación especulativa puede caer ligeramente, pero como cada token se verifica contra el objetivo, la calidad de salida no se ve afectada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matemáticas heredados del modelo base Qwen3.8-27B (no se detallan benchmarks en la información disponible).
- Generación de código y soporte de tool calling / function calling (heredado del base; no verificado explícitamente en esta ficha).
- Capacidad de visión: entrada de imágenes mediante el proyector `mmproj-Qwen3.8-27B-Uncensored-F16.gguf` con un runtime compatible.
- Decodificación especulativa con cabeza MTP integrada (familia "Fused") o con draft explícito vía `--model-draft` (familia "Target + draft").
- Multilingüe limitado a inglés y chino según los metadatos del modelo.
- Comportamiento de rechazo sustancialmente reducido (no eliminado) respecto al base.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp / llama-server.

## Casos de uso

- Asistente conversacional local de contexto largo: con 262.144 tokens de ventana puede mantener sesiones extensas o procesar documentos completos sin truncar, ejecutándose en una sola máquina con llama.cpp.
- Análisis de documentos e imágenes: usando el proyector de visión F16 junto con un runtime compatible, permite extraer información de capturas, diagramas o documentos escaneados en flujos locales.
- Generación de código en pipelines de CI/CD: al heredar el soporte de tool calling del base, puede integrarse en herramientas de revisión o generación de parches, con la ventaja de ejecución on-premise sin dependencia de API.
- Investigación sobre alineación y rechazo: la abliteración medida con Heretic y las tablas de comportamiento permiten estudiar empíricamente la relación entre eliminación de rechazo y capacidades.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_M (10,6 GB) y Q4_K_M (16,8 GB) permiten ejecutar un modelo de 27B en GPU consumer con VRAM ajustada.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP integrada o el draft separado (`--model-draft`) aceleran la generación en llama-server manteniendo la verificación token a token.
- Prototipado de agentes multi-paso: el contexto largo y el tool calling permiten cadenas de razonamiento con múltiples llamadas a herramientas en entornos controlados.

## Benchmarks y rendimiento

La información disponible incluye perplejidad sobre wikitext-2 medida en esta misma build, con todas las cuantizaciones comparadas contra la misma línea base f16:

| Archivo | PPL (wikitext-2) | vs f16 |
|---|---|---|
| f16 (baseline, no distribuido) | 7,1557 ± 0,25104 | — |
| Q5_K_M | 7,1573 ± 0,25055 | +0,0016 |
| IQ4_XS | 7,1583 ± 0,25019 | +0,0026 |
| Q6_K | 7,1689 ± 0,25149 | +0,0132 |
| Q8_0 | 7,1764 ± 0,25195 | +0,0207 |
| Q4_K_M | 7,1814 ± 0,25227 | +0,0257 |
| IQ2_M | 7,8581 ± 0,27481 | +0,7024 |

La propia model card advierte de que, salvo IQ2_M, todas las filas caen dentro de un margen de 0,026 frente a un error estándar de aproximadamente 0,25, por lo que no son separables entre sí ni del f16 y su ordenación es ruido. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ2_M ≈ 10,6 GB; IQ4_XS ≈ 15,3 GB; Q4_K_M ≈ 16,8 GB; Q5_K_M ≈ 19,5 GB; Q6_K ≈ 22,4 GB; Q8_0 ≈ 29,0 GB. Las variantes noMTP ahorran entre 0,2 y 0,4 GB.
- Cabeza draft separada: Q4_0 ≈ 1,7 GB; Q8_0 ≈ 3,2 GB (Q8_0 es la predeterminada y la usada en las mediciones de decodificación especulativa).
- Proyector de visión: `mmproj-...-F16.gguf` ≈ 0,9 GB adicionales si se usa entrada de imágenes.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, Q4_K_M y Q5_K_M encajan en GPU consumer de 24 GB (RTX 3090/4090) con margen limitado; Q8_0 requiere 32 GB o más (A100 40 GB, H100, o partición en varias GPU).
- Despliegue: llama.cpp / llama-server (conversión verificada con `a94d563ed`), ComfyUI (sección de uso en la model card). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles como cifras absolutas; la model card incluye una sección de decodificación especulativa medida sobre este modelo (detallada para IQ2_M) pero no se aportan tokens/s en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored (esta ficha) | 27,3 B | 262.144 | sí (mmproj) | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3 B | 262.144 | sí | Apache 2.0 | safetensors (original) |
| Otras cuantizaciones GGUF del mismo base | 27,3 B | 262.144 | según build | Apache 2.0 | GGUF |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a modelos de otros autores, por lo que la comparación se limita al modelo base y a variantes de cuantización del mismo. Para alternativas de otros desarrolladores: no disponible.

## Limitaciones y advertencias

- El comportamiento de rechazo está "sustancialmente reducido, no eliminado"; la model card remite a su sección de comportamiento medido y a sus caveats, que no se detallan en la información disponible.
- La abliteración modifica `attn.o_proj` y `mlp.down_proj` y puede degradar capacidades del base; la model card no cuantifica esta degradación en benchmarks de tareas.
- La cabeza draft se entrenó contra el modelo sin modificar, por lo que la tasa de aceptación en decodificación especulativa puede caer ligeramente (la calidad de salida no se ve afectada por la verificación token a token).
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente al modelo base; no se aportan mediciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo con rechazo reducido puede incumplir políticas de plataformas o normativa aplicable; la responsabilidad recae en el desplegador.
- La ordenación de perplejidades entre cuantizaciones (excepto IQ2_M) no es estadísticamente significativa; no debe usarse para elegir cuantización por calidad.
- El repo ocupa 231,3 GB; la descarga completa no es necesaria si solo se usa una cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Icarus4122/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- llama.cpp: no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
