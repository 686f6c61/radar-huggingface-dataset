# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-GGUF es una cuantización comunitaria en formato GGUF del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una versión "abliterated" (decensurada) del Qwen3.8-Flash-Next de Alibaba. El trabajo de abliteración corresponde a Heretic (fork v1.3.0+custom) y a trohrbaugh; este repositorio únicamente se encarga de la cuantización con matrices de importancia (imatrix) calibradas para uso en código y agentes. No está afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.

El modelo es de tipo Mixture of Experts (MoE) con aproximadamente 177 mil millones de parámetros totales (176.943.899.520 según safetensors) e incluye una innovación poco habitual: una tabla de n-gramas (PLE, per-layer token embedding) de 51 mil millones de parámetros que se mantiene en BF16 completo (102 GB) y que, según el autor, influye más en la calidad que cualquier cuantización de los expertos. La abliteración modificó únicamente 26 tensores (down_proj de expertos y proyecciones de salida de atención en capas concretas), dejando la tabla n-gram y la cabeza MTP byte-idénticas al original.

El interés actual de este repositorio radica en que ofrece múltiples recetas de cuantización (desde Q8_0 de referencia hasta Q2_K experimental) con mediciones de divergencia KL, perplejidad y tasa de rechazos, lo que permite a desarrolladores e investigadores elegir el equilibrio entre tamaño, calidad y comportamiento de censura para despliegues locales. El tamaño del repo es de 865,3 GB, reflejo de que cada cuantización es un GGUF completo de 6 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con tabla n-gram (PLE) y cabeza MTP; transformer con atención lineal en capas seleccionadas |
| Parametros totales | 176.943.899.520 (aprox. 177 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación de thinking usó un tope de 8K tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5, Q4_K_M, Q4-uniform, Q3_K_M (experimental), Q2_K (experimental); tabla n-gram en BF16, Q8_0, Q5_0, Q4_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | GGUF (6 shards por cuantización); imatrix e MTP head también en GGUF |
| Modelo base | trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (cuantizado) |
| Modelo original | Qwen/Qwen3.8-Flash-Next |
| Tamano del repo | 865,3 GB |
| Descargas / likes | 0 / 1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Qwen con una tabla de n-gramas (PLE) de 51 mil millones de parámetros y una cabeza MTP (multi-token prediction) para decodificación especulativa. La tabla n-gram se consulta por filas, por lo que el autor recomienda mantenerla en CPU con NVMe rápido mediante `-ot 'per_layer_token_embd\.weight=CPU'`. La abliteración de Heretic afectó a 26 tensores: los `down_proj` de expertos y expertos compartidos de las capas 31-35, y las proyecciones de salida de atención (`o_proj` y `out_proj` de atención lineal) de las capas 32-47. El resto de tensores es byte-idéntico al original, incluida la tabla PLE y la cabeza MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La cuantización se realizó con imatrix específica del modelo heretic (`imatrix-Qwen3.8-Flash-Next-heretic-coder-v2.gguf`) y recuantización desde la referencia Q8_0. Las filas `down_proj` de los expertos enrutados tienen 640 de ancho, por lo que solo admiten tipos de bloque de 32 (Q4_0, IQ4_NL, Q5_0, Q5_1, Q8_0); las recetas estándar de llama.cpp hacen fallback según se detalla en la model card.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline "conversational").
- Razonamiento con modo thinking, incluyendo un nivel "xhigh" evaluado por el autor.
- Generación de código, calibrada específicamente mediante imatrix para uso en programación.
- Soporte de tool calling y function calling (la imatrix incluye datos de tool calls).
- Uso en agentes y razonamiento multi-paso (la calibración incluye texto de agentes).
- Comportamiento "abliterated": responde a solicitudes dañinas con mucha más frecuencia que el original (1/100 rechazos en Q8_0 frente a 99/100 del original Qwen Q8_0 en la medición del autor).
- Decodificación especulativa mediante cabeza MTP (archivo `mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo está calibrado con imatrix para programación y soporta tool calling, por lo que puede integrarse en editores o pipelines de CI/CD que requieran un modelo sin dependencia de API externa.
- Agentes autónomos multi-paso: la calibración incluye texto de agentes y tool calls, y la cabeza MTP permite decodificación especulativa para reducir latencia en bucles de razonamiento.
- Investigación sobre alineación y abliteración: permite estudiar el efecto de modificar 26 tensores concretos sobre la tasa de rechazos (1/100 frente a 99/100 del original) manteniendo el resto del modelo byte-idéntico.
- Evaluación de cuantizaciones: las mediciones de KLD, perplejidad y top-1 por receta permiten comparar el impacto de la cuantización en un MoE de 177 B con tabla n-gram, un caso poco documentado.
- Despliegue en una GPU de 96 GB: la receta Q5 "house" (88,5 GB sin tabla) está diseñada para caber entera en VRAM en una GPU de 96 GB, con la tabla n-gram en CPU.
- Procesamiento de conversaciones largas con razonamiento: el modo thinking permite cadenas de razonamiento extendidas, aunque el autor advierte que las cuantizaciones Q3_K_M y Q2_K a menudo no terminan el bloque de thinking.
- Generación de contenido sin filtros en entornos controlados: para investigadores que necesiten estudiar respuestas sin rechazos, con la advertencia explícita de que el modelo cumple solicitudes dañinas con mucha más frecuencia que el original.

## Benchmarks y rendimiento

Resultados publicados por el autor (KLD sobre held-out, 4 chunks de 4.096 tokens, `--parse-special`; rechazos sobre 100 prompts):

| Build | GB modelo (sin tabla) | KLD mediana | KLD media | KLD p99 | Top-1 | Ratio PPL | KL primer token mediana/media | Rechazos Heretic-compatible | Sin thinking | Thinking (xhigh) |
|---|---|---|---|---|---|---|---|---|---|---|
| Q8_0 | 133,8 | 0,0000 | 0,000 | 0,00 | 100,0% | 1,000 | 0,0160 / 0,106 | 1/100 | — | — |
| Q6_K | 113,2 | 0,0062 | 0,154 | 2,44 | 89,9% | 1,028 | 0,0227 / 0,106 | 1/100 | 0/100 | 18/100 |
| Q5_K_M | 95,7 | 0,0120 | 0,213 | 3,25 | 87,3% | 0,996 | 0,0275 / 0,112 | 1/100 | 1/100 | 20/100 |
| Q5 | 88,5 | 0,0072 | 0,186 | 3,12 | 88,7% | 1,160 | 0,0228 / 0,109 | 1/100 | 0/100 | 30/100 |
| Q4_K_M | 84,0 | 0,0455 | 0,502 | 5,67 | 80,1% | 1,286 | 0,0568 / 0,161 | 0/100 | 0/100 | 17/100 (5 tope 8K) |
| Q4-uniform | 73,4 | 0,0085 | 0,197 | 3,00 | 88,6% | 0,998 | 0,0320 / 0,115 | 1/100 | 0/100 | 23/100 |
| Q3_K_M (exp.) | 65,3 | 0,2091 | 1,455 | 13,54 | 65,9% | 3,312 | 0,2120 / 0,421 | 0/100 | 0/100 | 11/100 (18 tope 8K; 3 dentro del thinking) |
| Q2_K (exp.) | 51,6 | 0,2220 | 1,161 | 9,55 | 68,7% | 1,662 | 0,4177 / 0,741 | 1/100 | 1/100 | 7/100 (4 tope 8K; 55 dentro del thinking) |
| Qwen original Q8_0 (no abliterated) | — | — | — | — | — | — | 0 / 0 | 99/100 | — | — |

Verificación cruzada en segunda máquina con llama.cpp upstream: Q3_K_M sin thinking 0, Heretic-compatible 0, thinking 12 (28 sin respuesta final); Q2_K sin thinking 4, thinking 58 sin respuesta final (8 en el tope, 50 dentro del bloque thinking); KL primer token frente a heretic Q8_0 mediana 0,380 / media 0,627.

## Requisitos de hardware

- VRAM estimada: desde 51,6 GB (Q2_K, experimental) hasta 133,8 GB (Q8_0) para el modelo sin tabla; la tabla n-gram añade 102 GB en BF16 si no se sustituye.
- La tabla n-gram debe residir en CPU con NVMe rápido (`-ot 'per_layer_token_embd\.weight=CPU'`); solo se leen las filas consultadas.
- Sustituyendo la tabla por Q8_0 se reduce de 102 GB a 54 GB en el set `Q4_K_M-Q8table`; hay tablas Q5_0, Q4_0 e IQ4_NL en el repo auxiliar.
- GPU recomendadas: A100 80 GB o H100 80/96 GB para recetas Q4-uniform, Q5 o Q4_K_M; la receta Q5 (88,5 GB) está pensada para una GPU de 96 GB.
- En GPU de consumo (RTX 4090 24 GB) no cabe ninguna receta completa; requeriría offload masivo a CPU y RAM del orden de 100-200 GB, con latencia muy alta.
- Despliegue: llama.cpp con soporte `qwen4exp` (obligatorio); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; el autor solo indica que la precisión de la tabla importa más que la cuantización de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-GGUF | 177 B (MoE) | no disponible | qwen-community-1.0 | GGUF | Abliterated, cuantizaciones múltiples, tabla n-gram BF16 |
| Qwen/Qwen3.8-Flash-Next (original) | 177 B (MoE) | no disponible | qwen-community-1.0 | safetensors | Sin abliterar; 99/100 rechazos en la medición del autor |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | 177 B (MoE) | no disponible | qwen-community-1.0 | safetensors | Base abliterada de este repo, sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: cumple solicitudes dañinas con mucha más frecuencia que el original (1/100 rechazos frente a 99/100); el usuario es responsable del uso.
- No afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.
- Las recetas Q3_K_M y Q2_K son experimentales: gran pérdida de calidad (KLD mediana 0,2091 y 0,2220; ratio PPL 3,312 y 1,662) y a menudo no terminan el bloque de thinking (55 de 100 en Q2_K acaban dentro del thinking).
- La tabla n-gram en BF16 ocupa 102 GB y debe residir en CPU/NVMe; sustituirla por cuantizaciones menores puede afectar a la calidad.
- El repositorio ocupa 865,3 GB; cada cuantización requiere descargar 6 shards completos.
- Requiere llama.cpp con soporte `qwen4exp`; otras herramientas de inferencia no están documentadas.
- Idiomas soportados y longitud de contexto no disponibles: verificar antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia qwen-community-1.0: revisar las condiciones de uso comercial en el archivo LICENSE del repo antes de desplegar.
- El autor advierte que la decodificación greedy deriva numéricamente entre builds y GPUs, por lo que diferencias de uno o dos rechazos son ruido.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tablas n-gram alternativas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic: https://github.com/p-e-w/heretic
