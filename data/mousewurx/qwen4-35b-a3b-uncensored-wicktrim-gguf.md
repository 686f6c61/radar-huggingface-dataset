# MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF

## Resumen

MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF es una cuantización GGUF en precisión mixta del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) de 35B parámetros con aproximadamente 56,4 mil millones de parámetros en los ficheros de pesos según los metadatos del Hub. La cuantización ha sido producida por el usuario MouseWurX mediante la receta WickTrim, que combina una tabla de embeddings agrupada por tokens, calibración con un imatrix propio y asignación de tipos de cuantización por capa en distintas precisiones.

El problema que resuelve es hacer viable la inferencia local de un modelo MoE de 35B en GPUs de consumo (desde 12 GB de VRAM en la variante IQ2_M hasta 25 GB en Q5_K_M), degradando menos la distribución de salida del modelo original que la receta estándar de llama.cpp a igual presupuesto de memoria. Según su model card, el error de divergencia frente al modelo completo es entre un 40 % y un 55 % menor que el de la receta de llama.cpp en los mismos tamaños, y el throughput se sitúa entre el 92 % y el 95 % del de los ficheros de llama.cpp.

La relevancia actual es doble: por un lado, el repositorio acumula 15 292 descargas en menos de cuatro días desde su creación (21 de diciembre de 2026), lo que indica interés por cuantizaciones de calidad superior a la estándar; por otro lado, la model card indica que el modelo base ha sido "uncensored" (sin filtros de rechazo), lo que tiene implicaciones en usos en producción que conviene ponderar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo MoE (mixture of experts), según tags `moe` y `qwen4_moe`; detalles de capas y atención no disponibles |
| Parámetros totales | 56 376 690 560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | A3B (aproximadamente 3B), según la nomenclatura del nombre del modelo; desglose oficial no disponible |
| Longitud de contexto | No disponible en la información; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantización | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (cuantización mixta por capa) |
| Idiomas soportados | No disponibles (el repositorio no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla de embeddings separable a memoria RAM vía `-ot per_layer_token_embd=CPU` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo MoE de la familia Qwen, con 35B parámetros totales y aproximadamente 3B activos por token según la nomenclatura "35B-A3B". No se dispone en la información proporcionada de detalles sobre número de capas, número de expertos, tipo de atención (full, GQA, lineal o híbrida), datos de entrenamiento, número de tokens ni si hubo etapas de RLHF o DPO.

La contribución específica de esta ficha no es el entrenamiento sino la cuantización. WickTrim aplica una asignación de tipos GGUF por capa (mixed-precision), calibración con un imatrix propio y una tabla de embeddings agrupada por tokens que, según la model card, ocupa 11,5 GB en todos los ficheros y puede residir en memoria RAM del sistema en lugar de VRAM, lo que reduce en esa cantidad la huella efectiva sobre la GPU. La model card reporta errores de divergencia de salida del orden de 0,036 a 0,183 según la variante, frente a 0,075 a 0,374 de la receta estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y en al menos otros idiomas presumiblemente heredados de Qwen, aunque el repositorio no declara lista de idiomas.
- El tag `conversational` indica formato de chat; la model card recomienda ejecutar llama-server con `--jinja` para procesar correctamente las etiquetas de plantilla.
- Razonamiento y conocimiento general a nivel de los benchmarks del modelo Qwen4-35B-A3B original, no publicados en esta información.
- Generación de código: las gráficas publicadas incluyen un eje específico de error sobre código, por lo que el modelo base sí se ha evaluado en ese dominio.
- El sufijo "Uncensored" del nombre indica una versión del modelo base con filtros de rechazo reducidos o eliminados; no se aporta detalle sobre el proceso de modificación.
- Soporte de tool calling, función de agente, visión, audio, thinking mode o contextos extensos: no disponible en esta información.

## Casos de uso

- Inferencia local en escritorio con GPU de 12-16 GB: la variante IQ2_M (12 GB de VRAM efectiva) permite ejecutar un MoE de 35B en tarjetas como RTX 3060 12 GB o RTX 4070, usando la tabla de embeddings en RAM. Es el caso principal de la cuantización.
- Servidor personal con RTX 3090 o RTX 4090 (24 GB): la variante IQ4_XS (19 GB) o Q4_K_M (21 GB) entran con margen para el contexto de chat, y el error sobre el modelo original es de los más bajos de la serie (0,036-0,048).
- Experimentación con fundición (fine-tuning) y evaluación de cuantizaciones: el repositorio publica métricas de error frente al original en dos dominios (Wikipedia y código) y comparativas frente a otros cuantizadores (Unsloth, ISTA DASLab, Xylolabs), lo que sirve como punto de partida reproducible para estudios sobre impacto de la cuantización en MoE.
- Generación de código offline en estaciones sin acceso a red: la variante IQ4_XS o superior compite en error con los ficheros de Unsloth y GSQ-RCO en el rango 19-21 GB de VRAM, adecuada para entornos aislados.
- Chat conversacional en turnos múltiples con contexto de 32 768 tokens: el ejemplo de la model card usa `-c 32768`, y la partición de la tabla de embeddings a CPU libera 11,5 GB de VRAM que se pueden dedicar a contextos largos.
- Servicio de inferencia con `endpoints_compatible` (tag del Hub): puede desplegarse detrás de servidores compatibles con la API de llama.cpp (llama-server) para pruebas de integración en aplicaciones locales.
- Investigación sobre modelos sin censura: usuarios que necesitan respuestas sin rechazos en contextos creativos o de red-teaming pueden usar la marca "Uncensored", asumiendo los riesgos detallados más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card ofrece únicamente métricas de divergencia (error de predicción del siguiente token frente al modelo original) por tamaño de fichero y frente a otras cuantizaciones, no resultados de MMLU, HumanEval, GSM8K ni similares.

Tabla resumen de las métricas publicadas (error de salida frente al modelo original, menor es mejor):

| Variante | Tamaño descarga | VRAM efectiva | Error texto (WickTrim) | Error texto (llama.cpp) | Error código (WickTrim) | Error código (llama.cpp) |
|---|---|---|---|---|---|---|
| WICK-24GB-R-IQ2_M | 24 GB | 12 GB | 0,183 | 0,374 | 0,201 | 0,325 |
| WICK-25GB-R-Q2_K | 25 GB | 13 GB | 0,140 | 0,365 | 0,169 | 0,333 |
| WICK-3-R-IQ3_XXS | 26 GB | 14 GB | 0,110 | 0,235 | 0,131 | 0,235 |
| WICK-27GB-R-IQ3_S | 27 GB | 15 GB | 0,086 | 0,169 | 0,105 | 0,166 |
| WICK-29GB-R-Q3_K_M | 29 GB | 17 GB | 0,058 | 0,148 | 0,068 | 0,151 |
| WICK-4-R-IQ4_XS | 31 GB | 19 GB | 0,048 | 0,087 | 0,053 | 0,088 |
| WICK-4-R-Q4_K_M | 34 GB | 21 GB | 0,036 | 0,075 | 0,038 | 0,078 |
| WICK-5-R-Q5_K_M | 37 GB | 25 GB | 0,031 | 0,041 | 0,030 | 0,046 |

Velocidad relativa declarada por el autor: los ficheros de 25 GB y 29 GB escriben al 94,7 % y 92,3 % de la velocidad de los de llama.cpp correspondientes.

## Requisitos de hardware

- VRAM efectiva: entre 12 GB (IQ2_M) y 25 GB (Q5_K_M) por fichero, según la columna "graphics memory it fills" de la model card.
- RAM del sistema: se necesita al menos 11,5 GB adicionales si se deja la tabla de embeddings en CPU con `-ot per_layer_token_embd=CPU`; en caso contrario, esa cantidad se suma al consumo de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB o RTX 4060 Ti 16 GB para IQ2_M y Q2_K; RTX 3090, RTX 4090 o RTX 4080 Super para IQ3_S, IQ3_XXS y (con margen ajustado) IQ4_XS; A100 40 GB, H100 o RTX 5090 para IQ4_XS, Q4_K_M y Q5_K_M con contexto largo.
- Cabe en GPU de consumo: sí, desde una tarjeta de 12 GB con la variante IQ2_M; en 16 GB entran IQ2_M a IQ3_XXS; en 24 GB entran hasta IQ4_XS con margen.
- Opciones de despliegue: llama.cpp (llama-server, instrucción concreta en la model card: `llama-server -m Qwen4-35B-A3B-WICK-3-R-IQ3_XXS.gguf --jinja -ngl 99 -c 32768 -ot per_layer_token_embd=CPU`), y cualquier frontend basado en llama.cpp que soporte Qwen4 (por ejemplo, interfaces locales que importen GGUF). vLLM y TGI no procesan GGUF nativamente y no están documentados para esta cuantización.
- Latencia y throughput: no disponibles en valores absolutos (tokens/s). El autor solo reporta velocidad relativa frente a los ficheros de llama.cpp: 94,7 % para el de 25 GB y 92,3 % para el de 29 GB. Los MoE de 3B activos suelen ser más rápidos que los densos equivalentes, pero no hay medición publicada en esta información.

## Comparativa con modelos similares

Comparación con cuantizaciones alternativas del mismo modelo base, con las métricas publicadas por el autor:

| Cuantización | VRAM mínima comparable | Error texto (menor es mejor) | Error código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WickTrim (este repo) | 12-25 GB | 0,183-0,031 | 0,201-0,030 | Apache 2.0 | Hugging Face, 15 292 descargas |
| llama.cpp receta estándar | 12-25 GB | 0,374-0,041 | 0,325-0,046 | Apache 2.0 (heredada del base) | Generado localmente con `llama-quantize` |
| Unsloth Qwen4-35B-A3B-GGUF | 11-23 GB | 0,189-0,034 | 0,159-0,035 | Apache 2.0 (del base) | Hugging Face |
| ISTA DASLab GSQ-RCO | 12-19 GB | 0,206-0,044 | 0,210-0,051 | Apache 2.0 (del base) | Hugging Face |
| Xylolabs GSQ-RCO | 12-15 GB | 0,178-0,085 | 0,184-0,094 | No disponible | Hugging Face |
| Xylolabs ficheros regulares | 15-26 GB | 0,105-0,025 | 0,115-0,026 | No disponible | Hugging Face |

El autor indica que, en texto en inglés (Wikipedia) promete menos error que todos los cuantizadores evaluados a igual presupuesto de VRAM; en código, solo desde 19 GB, y por debajo de esa cifra Unsloth gana entre un 5 % y un 26 % menos de error con 0,8 GB menos de presupuesto. Frente a ISTA DASLab GSQ-RCO, indique un 8-18 % menos de error en texto hasta 17 GB y paridad en código, con ventaja en 17 GB. A partir de 19 GB, ISTA DASLab supera ligeramente en ambos dominios consumiendo 0,5 GB más.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (no se documentan evaluaciones de sesgo en el base ni en la cuantización). La etiqueta "Uncensored" implica que probablemente se han reducido o eliminado los filtros de seguridad del base, lo que puede aumentar la generación de contenido ofensivo o dañino; el proceso exacto no está documentado.
- Riesgo de alucinación: inherente a los modelos generativos; una cuantización a IQ2_M o Q2_K multiplica el error de salida frente al modelo original (0,183 frente a un ideal de 0), lo que se traduce en más derivas, repeticiones y menor adherencia a instrucciones complejas.
- Limitaciones de idioma: la model card solo valida errores en texto en inglés y en código; la degradación en castellano no está medida. No se declara lista de idiomas soportados.
- Licencia: Apache 2.0 (heredada del modelo base Qwen/Qwen4-35B-A3B), uso comercial permitido; conviene verificar los términos exactos de la licencia del base en el fichero LINCE del repo original.
- La receta WickTrim requiere la opción `-ot per_layer_token_embd=CPU` para que la tabla de embeddings quede fuera de la VRAM; sin ella, los ficheros de 12 GB efectivos podrían no caber en su presupuesto de VRAM objetivo.
- El repositorio ocupa 443,3 GB en total y cada fichero descargado pesa entre 24 y 37 GB; se recomienda descargar solo la variante que se vaya a usar.
- Repositorio con 0 likes y menos de una semana de vida (creado el 21 de diciembre de 2026): no hay validación independiente de las métricas reportadas por el autor.
- El propio autor reconoce que en código y por debajo de 19 GB, Unsloth produce un error menor; la elección de WickTrim en ese rango no está justificada por sus propias cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENCE
- Informe técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Referencias arXiv recogidas en los tags del repositorio: 2505.22988, 2406.11235, 2402.04396, 2307.13304, 2611.26157, 2210.17323, 2604.18556, 2605.00649, 2510.13999, 2609.18916, 2406.11717, 1609.07843 (no se detalla qué paper corresponde a cada técnica en la información disponible).
- Cuantizaciones comparadas en la model card: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF y https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
