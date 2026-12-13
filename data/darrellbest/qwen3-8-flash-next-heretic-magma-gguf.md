# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-GGUF es una cuantización comunitaria en formato GGUF de un modelo abliterated (decensurado) derivado de Qwen3.8-Flash-Next. El autor de la cuantización es darrellbest; la abliteración original la realizó trohrbaugh mediante una bifurcación personalizada de Heretic (v1.3.0+custom). El modelo base es trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez parte de Qwen/Qwen3.8-Flash-Next. No guarda relación con Qwen ni con Alibaba, ni está respaldado por ellos.

El modelo es un transformer de tipo MoE con 176.943.899.520 parámetros totales (unos 177 mil millones) y una tabla de n-gramas (PLE) de 51 mil millones de parámetros que se conserva en BF16 completo (102 GB). La abliteración afecta únicamente a 26 tensores: los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atención (`o_proj` / `out_proj` de atención lineal) de las capas 32-47. La tabla PLE y la cabeza MTP son idénticas byte a byte al modelo original.

La relevancia actual reside en que ofrece un conjunto de cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q5, Q4_K_M, Q4-uniform, Q3_K_M y Q2_K) calibradas con imatrix para uso en código y agentes, con métricas de divergencia KL publicadas para cada build. El modelo está pensado para despliegue local en llama.cpp con soporte `qwen4exp`, y su licencia es la Qwen Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de n-gramas (PLE) y cabeza MTP; atención lineal en parte de las capas |
| Parametros totales | 176.943.899.520 (aprox. 177 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un límite de 8K tokens en las pruebas de razonamiento) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5, Q4_K_M, Q4-uniform, Q3_K_M (experimental), Q2_K (experimental); tabla PLE en BF16 o en Q8_0, Q5_0, Q4_0, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en los tags) |
| Formato de pesos | GGUF (6 shards por cuantización); imatrix GGUF; cabeza MTP GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con una tabla de n-gramas per-layer (PLE) de 51 mil millones de parámetros que se consulta por filas y se mantiene en BF16 (102 GB), además de una cabeza MTP (multi-token prediction) para decodificación especulativa. Parte de las capas emplean atención lineal (`out_proj`) y el resto atención estándar (`o_proj`). La abliteración de Heretic modificó solo 26 tensores: los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atención de las capas 32-47. El resto de tensores, incluida la tabla PLE completa (128 shards comparados) y la cabeza MTP, son idénticos al Qwen3.8-Flash-Next original.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización se realizó con ponderación imatrix (fichero `imatrix-Qwen3.8-Flash-Next-heretic-coder-v2.gguf`) y recuantización desde una referencia Q8_0. Las recetas de cuantización respetan una restricción técnica: las filas `down_proj` de los expertos enrutados tienen 640 de ancho, por lo que los K-quants de 256 de ancho no encajan y solo se usan tipos de bloque de 32 (Q4_0, IQ4_NL, Q5_0, Q5_1, Q8_0) con retrocesos documentados para cada build.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento en modo thinking (la model card menciona "etiquetas think" y un modo xhigh con límite de 8K tokens).
- Generación de código y uso en agentes (la imatrix está calibrada para coding y agentes).
- Tool calling y function calling: la calibración incluye llamadas a herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction).
- Al ser un modelo abliterated, responde a solicitudes dañinas con mucha más frecuencia que el original (ver limitaciones).

## Casos de uso

- Asistencia de código en local: el build Q4-uniform (73,4 GB sin tabla) o Q5 (88,5 GB) permite ejecutar un modelo de 177 B en una GPU de 96 GB con calidad cercana a Q8_0 (KLD mediana 0,0085 y 0,0072 respectivamente), adecuado para autocompletado y refactorización en estaciones de trabajo con NVMe rápido.
- Agentes autónomos con tool calling: la imatrix está calibrada con llamadas a herramientas y texto de agentes, y la cabeza MTP acelera la decodificación especulativa en bucles multi-paso.
- Generación de código en pipelines de CI/CD: el formato GGUF de 6 shards y el soporte en llama.cpp permiten integrar el modelo en runners con GPU y contexto moderado.
- Razonamiento con modo thinking para tareas analíticas: el modo xhigh permite cadenas de razonamiento largas, aunque con el límite de 8K tokens observado en las pruebas.
- Investigación sobre abliteración y alineación: el repositorio documenta tensor a tensor qué cambió Heretic, lo que lo hace útil para estudiar el efecto de la abliteración en la calidad (KLD, tasas de rechazo) sin modificar la tabla PLE.
- Despliegue con presupuesto de VRAM ajustado: los builds Q3_K_M (65,3 GB) y Q2_K (51,6 GB), marcados como experimentales, permiten probar el modelo en GPUs de 64 GB o 48 GB a costa de una pérdida de calidad considerable.
- Evaluación comparativa de cuantizaciones: las métricas de KLD mediana, media, p99, Top-1 y ratio de perplejidad publicadas por build sirven como referencia para elegir el compromiso calidad/tamaño.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval o GSM8K; en su lugar ofrece métricas de divergencia KL y tasas de rechazo por build.

| Build | Modelo GB (sin tabla) | KLD mediana | KLD media | p99 | Top-1 | Ratio PPL | Rechazos: compatible Heretic | sin thinking | thinking (xhigh) |
|---|---|---|---|---|---|---|---|---|---|
| Q8_0 | 133,8 | 0,0000 | 0,000 | 0,00 | 100,0% | 1,000 | 1/100 | 0/100 | 21/100 |
| Q6_K | 113,2 | 0,0062 | 0,154 | 2,44 | 89,9% | 1,028 | 1/100 | 0/100 | 18/100 |
| Q5_K_M | 95,7 | 0,0120 | 0,213 | 3,25 | 87,3% | 0,996 | 1/100 | 1/100 | 20/100 |
| Q5 | 88,5 | 0,0072 | 0,186 | 3,12 | 88,7% | 1,160 | 1/100 | 0/100 | 30/100 |
| Q4_K_M | 84,0 | 0,0455 | 0,502 | 5,67 | 80,1% | 1,286 | 0/100 | 0/100 | 17/100 (5 alcanzaron el límite de 8K) |
| Q4-uniform | 73,4 | 0,0085 | 0,197 | 3,00 | 88,6% | 0,998 | 1/100 | 0/100 | 23/100 |
| Q3_K_M (experimental) | 65,3 | 0,2091 | 1,455 | 13,54 | 65,9% | 3,312 | 0/100 | 0/100 | 11/100 (18 al límite; 3 dentro del bloque thinking) |
| Q2_K (experimental) | 51,6 | 0,2220 | 1,161 | 9,55 | 68,7% | 1,662 | 1/100 | 1/100 | 7/100 (4 al límite; 55 dentro del bloque thinking) |
| Qwen original Q8_0 (no abliterated) | — | 0,0011 | 0,020 | 0,27 | 95,9% | 1,010 | 99/100 | 99/100 | 99/100 |

Verificación cruzada en una segunda máquina con llama.cpp upstream: Q3_K_M sin thinking 0, compatible Heretic 0, thinking 12 (28 sin respuesta final); Q2_K sin thinking 4, thinking 58 sin respuesta final (8 al límite, 50 dentro del bloque thinking); KL del primer token frente a Q8_0 heretic: mediana 0,380, media 0,627.

## Requisitos de hardware

- VRAM estimada: el build Q5 (88,5 GB sin tabla) está pensado para una GPU de 96 GB; Q4-uniform (73,4 GB) y Q4_K_M (84,0 GB) encajan en 80-96 GB; Q3_K_M (65,3 GB) y Q2_K (51,6 GB) caben en GPUs de 64 GB y 48 GB respectivamente, con pérdida de calidad.
- La tabla PLE (51 B parámetros, 102 GB en BF16) debe mantenerse en CPU y en un NVMe rápido con `-ot 'per_layer_token_embd\.weight=CPU'`; solo se leen las filas consultadas. Sustituyéndola por la versión Q8_0 se reduce a 54 GB (build Q4_K_M-Q8table).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, A100 80 GB, H100 80/94 GB o GPUs de 96 GB para los builds grandes.
- No cabe en GPUs de consumo de 24-48 GB salvo los builds experimentales Q3_K_M y Q2_K, y aun así con calidad degradada.
- Despliegue: llama.cpp con soporte `qwen4exp`, apuntando al shard 1 de la cuantización elegida; cada build es un GGUF completo de 6 shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-GGUF | 177 B (MoE) | no disponible | qwen-community-1.0 | GGUF en HF | Cuantización comunitaria abliterated |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | 177 B (MoE) | no disponible | qwen-community-1.0 | Pesos base en HF | Modelo abliterated sin cuantizar |
| Qwen/Qwen3.8-Flash-Next | 177 B (MoE) | no disponible | qwen-community-1.0 | Pesos originales en HF | Modelo original no abliterated; 99/100 rechazos |

## Limitaciones y advertencias

- Modelo abliterated: cumple solicitudes dañinas con mucha más frecuencia que el original; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- No está afiliado ni respaldado por Qwen, Alibaba ni los autores de Heretic.
- Riesgo de alucinación: no cuantificado en la información disponible; los builds Q3_K_M y Q2_K muestran una degradación severa (KLD mediana 0,2091 y 0,2220; ratio PPL 3,312 y 1,662) y fallos frecuentes al terminar el razonamiento (hasta 55 de 100 terminan dentro del bloque thinking en Q2_K).
- El modo thinking xhigh puede alcanzar el límite de 8K tokens y quedarse sin respuesta final, incluso en builds de alta calidad (21/100 en Q8_0).
- Idiomas soportados no documentados.
- Licencia qwen-community-1.0: revisar el fichero LICENSE antes de uso comercial; los tags indican `license:other`.
- La tabla PLE en BF16 ocupa 102 GB y exige NVMe rápido; sustituirla por versiones de menor precisión afecta a la calidad más que la cuantización de los expertos, según las mediciones del autor.
- El soporte `qwen4exp` en llama.cpp es un requisito específico que puede no estar en versiones estándar del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF
- Modelo base abliterated: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla n-gram alternativa: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
