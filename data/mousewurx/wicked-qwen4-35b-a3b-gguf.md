# MouseWurX/Wicked-Qwen4-35B-A3B-GGUF

## Resumen

Wicked-Qwen4-35B-A3B-GGUF es una colección de cuantizaciones GGUF de precisión mixta del modelo Qwen4-35B-A3B de Alibaba, publicada por MouseWurX bajo el método propio denominado WickTrim. El objetivo es reducir el modelo base MoE de 35B parámetros activos (3B por token) a ficheros de entre 24,1 GB y 37,0 GB que puedan ejecutarse en GPU de consumo mediante llama.cpp, manteniendo una divergencia mínima respecto al modelo original.

La relevancia de esta release radica en su comparación sistemática frente a las recetas estándar de llama.cpp y frente a cuantizaciones de terceros como las de Unsloth o Xylolabs: el autor publica métricas de error de predicción (next-token) para cada tamaño, tanto en texto de Wikipedia como en código. Según esos datos, sus ficheros reducen el error entre un 50% y un 60% frente a la receta de llama.cpp en tamaños equivalentes, con una penalización de velocidad de entre el 5,3% y el 7,7%.

El modelo base es una arquitectura MoE de Qwen (Qwen4-35B-A3B), con 56.376.690.560 parámetros totales según los metadatos del Hub, licencia Apache-2.0 y compatibilidad con endpoints de inferencia. No es una release oficial de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, según el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (precisión mixta con matriz de importancia, imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) desarrollada por el equipo Qwen de Alibaba, con 56.376.690.560 parámetros totales almacenados en el Hub y aproximadamente 3B activos por token según la denominación A3B. Esta ficha no contiene información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento; esos datos corresponden a la documentación de Qwen y no están incluidos en la información disponible.

La aportación técnica de esta release es el método de cuantización WickTrim, que combina cuantización de precisión mixta con una matriz de importancia (imatrix) para asignar bits de forma no uniforme entre tensores. El autor publica un informe técnico, código en GitHub y un vídeo explicativo. Un detalle de implementación relevante es que 11,5 GB de cada fichero corresponden a la tabla de embeddings de tokens, que puede mantenerse en memoria del sistema en lugar de la VRAM mediante la opción `-ot per_layer_token_embd=CPU` de llama.cpp, lo que permite que el peso en GPU sea sensiblemente menor que el tamaño del fichero. Los ficheros de llama.cpp usados en la comparativa incluyen una corrección equivalente, de modo que la comparación es homogénea.

## Capacidades

- Generación de texto conversacional, con plantilla de chat compatible con `--jinja` en llama.cpp.
- Razonamiento y generación de código, evaluados explícitamente por el autor en su conjunto de pruebas de código.
- Ejecución como modelo MoE con 3B parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso de tamaño equivalente.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los metadatos del Hub).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada (depende de la capacidad del modelo base Qwen4-35B-A3B, no documentada en esta ficha).
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en estaciones de trabajo con GPU de consumo: con los ficheros de 24,1 GB a 29,4 GB (IQ2_M a Q3_K_M) el modelo ocupa entre 12 GB y 17 GB de VRAM si la tabla de embeddings se delega a CPU, lo que permite ejecutarlo en tarjetas de 16 GB o 24 GB con contexto amplio.
- Asistente de programación en local: el autor publica métricas específicas de error en código, y el fichero Q4_K_M (33,7 GB, 21 GB de VRAM) ofrece un error de 0,036 frente a 0,075 de la receta de llama.cpp, por lo que es la opción razonable cuando se dispone de una GPU de 24 GB para autocompletado y generación de código sin salida a la nube.
- Servidor de chat con API compatible con OpenAI: el modelo se sirve con `llama-server` y `--jinja`, lo que permite integrarlo en aplicaciones existentes que consumen endpoints de tipo chat completions con un contexto de 32.768 tokens según el ejemplo de arranque del autor.
- Prototipado de agentes y cadenas de razonamiento en entornos aislados: al ser un MoE de 3B activos, la latencia por token es contenida y no requiere hardware de centro de datos, lo que facilita iterar sobre prompts y herramientas en máquinas sin conexión.
- Comparación y auditoría de cuantizaciones: los datos publicados por el autor (error en Wikipedia y en código para cada tamaño) permiten evaluar el compromiso entre huella de memoria y fidelidad frente al modelo original, útil para equipos que calibran su propio pipeline de cuantización.
- Despliegue en portátiles o equipos con poca VRAM: los ficheros IQ2_M (24,1 GB, 12 GB de VRAM) e IQ3_XXS (26,1 GB, 14 GB de VRAM) apuntan a escenarios de 12-14 GB de memoria gráfica, con el coste de error más alto de la familia (0,183 y 0,110 respectivamente en texto).
- Evaluación de infraestructura de inferencia: la release documenta la tasa de escritura relativa frente a los ficheros de llama.cpp (94,7% para el de 25 GB y 92,3% para el de 29 GB), dato útil para dimensionar throughput en servidores compartidos.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de divergencia de predicción next-token respecto al modelo original: menor error significa mayor fidelidad. Los datos de la model card son los siguientes:

| Fichero | Descarga | VRAM | Error WickTrim (Wikipedia) | Error llama.cpp (Wikipedia) | Error WickTrim (código) | Error llama.cpp (código) |
|---|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 12 GB | 0.183 | 0.374 | 0.201 | 0.325 |
| 25.1GB-Q2_K | 25 GB | 13 GB | 0.140 | 0.365 | 0.169 | 0.333 |
| 26.1GB-IQ3_XXS | 26 GB | 14 GB | 0.110 | 0.235 | 0.131 | 0.235 |
| 27.2GB-IQ3_S | 27 GB | 15 GB | 0.086 | 0.169 | 0.105 | 0.166 |
| 29.4GB-Q3_K_M | 29 GB | 17 GB | 0.058 | 0.148 | 0.068 | 0.151 |
| 31.1GB-IQ4_XS | 31 GB | 19 GB | 0.048 | 0.087 | 0.053 | 0.088 |
| 33.7GB-Q4_K_M | 34 GB | 21 GB | 0.036 | 0.075 | 0.038 | 0.078 |
| 37.0GB-Q5_K_M | 37 GB | 25 GB | 0.031 | 0.041 | 0.030 | 0.046 |

En comparación con otros autores, los gráficos de la model card indican que, en texto de Wikipedia, cada fichero de WickTrim tiene menos error que cualquier fichero de otro autor que ocupe la misma VRAM o menos. En código, esa ventaja solo se mantiene a partir de 19 GB de VRAM; por debajo, los ficheros de Unsloth presentan menor error (entre un 5% y un 26% menos en el rango de 12 a 17 GB). En velocidad de escritura, los ficheros de 25 GB y 29 GB alcanzan el 94,7% y el 92,3% respectivamente de la velocidad de los ficheros de llama.cpp.

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 12 GB (IQ2_M) y 25 GB (Q5_K_M) si se mantiene la tabla de embeddings en CPU; sin esa opción, el fichero completo debe caber en memoria gráfica (24,1 GB a 37,0 GB).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M con la tabla en CPU; A100 40 GB, H100 o L40S para Q5_K_M y para contextos largos sin delegar embeddings.
- Cabe en GPU de consumo: sí, desde tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) usando IQ2_M con `-ot per_layer_token_embd=CPU`, hasta 24 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y cualquier frontend basado en llama.cpp (Ollama, LM Studio u otros) que soporte Qwen 4 y GGUF; también vLLM o TGI si convierten a un formato de pesos soportado, aunque la información disponible solo documenta llama.cpp.
- Comando de referencia del autor: `llama-server -m Wicked-Qwen4-35B-A3B-26.1GB-IQ3_XXS.gguf --jinja -ngl 99 -c 32768 -ot per_layer_token_embd=CPU`.
- Latencia y throughput: no disponible de forma absoluta. La única referencia relativa es la tasa de escritura frente a los ficheros de la receta de llama.cpp (94,7% en el de 25 GB, 92,3% en el de 29 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Qwen4-35B-A3B-GGUF (esta release) | 56,4B totales, 3B activos | No disponible (ejemplo con 32.768) | Error 0,036-0,183 en Wikipedia según tamaño | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B (llama.cpp, receta estándar) | 56,4B totales, 3B activos | No disponible | Error 0,041-0,374 en Wikipedia (peor en todos los tamaños) | Apache-2.0 | Hugging Face, llama.cpp |
| Unsloth Qwen4-35B-A3B-GGUF | 56,4B totales, 3B activos | No disponible | Mejor en código por debajo de 19 GB (5-26% menos error en el rango 12-17 GB); peor en Wikipedia (4-20% más de error) | Apache-2.0 (hereda del base) | Hugging Face |
| Xylolabs GSQ-RCO y ficheros regulares | 56,4B totales, 3B activos | No disponible | Comparable en el rango 12-15 GB: GSQ-RCO 0,178 a 0,105 frente a 0,181 a 0,085 de WickTrim | Apache-2.0 (hereda del base) | Hugging Face |

Las cifras de los competidores proceden de los gráficos publicados por el autor y se midieron con la misma tabla de embeddings salvo en el caso de llama.cpp, cuya tabla más pequeña añade como máximo 0,003 de error.

## Limitaciones y advertencias

- No es una release oficial de Alibaba; el autor declara explícitamente que Alibaba no respalda esta versión.
- Las métricas de error publicadas miden fidelidad respecto al modelo original, no calidad absoluta en tareas: un error menor no implica mejor razonamiento o mejor código que otro modelo o receta, solo mayor cercanía al base.
- Por debajo de 19 GB de VRAM, las cuantizaciones de Unsloth obtienen menor error en código que las de esta release.
- Las cuantizaciones de 2 bits (IQ2_M, Q2_K) presentan errores de 0,140-0,183 y son adecuadas solo cuando la restricción de memoria es severa; el autor recomienda usar el fichero más grande que quepa.
- Para que el requisito de VRAM anunciado se cumpla es imprescindible usar la opción `-ot per_layer_token_embd=CPU`; sin ella, el fichero completo debe residir en GPU.
- El tamaño total del repositorio es de 443,3 GB, por lo que descargar únicamente el fichero deseado.
- Riesgo de alucinación: no disponible en la información proporcionada más allá del error de predicción medido.
- Idiomas soportados, sesgos conocidos, longitud de contexto certificada y restricciones adicionales de la licencia Apache-2.0 (que exige conservar avisos de copyright y licencia) no están detallados en la información proporcionada.
- La model card contiene observaciones del autor sobre licencia declarada por terceros que no están verificadas en la documentación del modelo base; debe comprobarse la licencia en la ficha de Qwen.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-A3B-GGUF)
- [Modelo base Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE)
- [Perfil del autor en Hugging Face](https://huggingface.co/MouseWurX)
- [Informe técnico WickTrim (Space)](https://huggingface.co/spaces/MouseWurX/WickTrim-paper)
- [Código en GitHub](https://github.com/MouseWurX/WickTrim)
- [Vídeo explicativo](https://www.youtube.com/watch?v=_x4YjVZVz5Q)
- [Cuantización Unsloth de Qwen4-35B-A3B](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
