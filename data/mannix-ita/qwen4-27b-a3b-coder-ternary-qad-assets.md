# ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-QAD-assets

## Resumen
Repositorio de activos auxiliares (assets) asociado a la cuantización ternaria del modelo Qwen4-27B-A3B-Coder, publicada en el repo `ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF`. Lo desarrolla el usuario ManniX-ITA y contiene todo lo necesario para reproducir bit a bit los GGUF ternarios (formatos PTQ1_0 / PQ2_0 e IQ4NL), auditarlos o arrancar una nueva ejecución de QAD (Quantization-Aware Distillation) sin repetir el trabajo de GPU.

El contenido principal son los latentes finales de la run 8 (64,5 GB), la caché QAD con 84 shards de ventanas de 16.384 tokens y los logits top-64 del profesor BF16 (34 GB), las semillas ternarias paso 0 (46 GB) y el registro completo de W&B. El modelo base es MoE, con unos 27.000 millones de parámetros totales y alrededor de 3.000 millones activos, según la nomenclatura A3B del nombre. La licencia es Apache-2.0, igual que el modelo base.

Resulta relevante porque la cuantización ternaria de un MoE de este tamaño es poco habitual y este repo permite reproducir y auditar el proceso completo (redondeo K-FAC, construcción de caché y 5.318 pasos de QAD en 2× RTX PRO 6000) sin acceso a las GPU originales. Es un repositorio técnico para ingenieros de cuantización e investigadores, no un modelo listo para inferencia directa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con MTP head y elementos híbridos (`hc_*`, `ssm_alpha/beta`) según la model card; detalles de atención no disponibles |
| Parametros totales | 27B nominales (A3B); 37.599.865 según metadatos del Hub; 24,8B entrenados en la run 8 (expertos enrutados + MTP head) |
| Parametros activos | 3B nominales (sufijo A3B); valor exacto no disponible |
| Longitud de contexto | Ventanas de entrenamiento de 16.384 tokens; longitud máxima de inferencia no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 / PQ2_0 e IQ4NL; atención Q6_K, 8-bit Q8_0; particiones IQ2_M, IQ2_XXS como referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `final.pt` (PyTorch), GGUF en el repo hermano; cache `imatrix.gguf`/`.pt`; layouts ternarios |
| Tamano del repo | 168,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo base es un MoE con expertos enrutados, expertos compartidos, cabezal MTP (multi-token prediction) y componentes híbridos denominados `hc_*` y `ssm_alpha/beta` en la model card. La cuantización se realiza con QAD (Quantization-Aware Distillation): se congela todo salvo expertos enrutados y MTP head (24,8B parámetros entrenables) y se exportan directamente en formato ternario. El redondeo inicial usa K-FAC/GPTQ sobre los latentes de expertos enrutados por capa, con factores K-FAC almacenados aparte (84,6 GB).

La run 8 hizo 5.318 pasos con learning rate 1e-5 (warm-up de 100 pasos), ventanas de 16.384 tokens, destilación sobre los logits top-64 del profesor BF16 y solo posiciones generadas. La evaluación final queda en KL 0,2283 y top-1 0,8592, frente a 0,5362 / 0,7696 en el paso 0, sobre un conjunto held-out de 305 ventanas y 1.202.514 posiciones puntuadas. El corpus es mayoritariamente sesiones agénticas (opencode, tool use y chat de instrucciones); programación competitiva y matemáticas son escasos (31 y 37 filas), lo que explica el comportamiento en tareas de razonamiento largo.

## Capacidades
- Generación de texto y código en el modelo destino (heredadas del base Qwen4-27B-A3B-Coder).
- Tool calling y uso en sesiones agénticas, por la distribución del corpus de entrenamiento (opencode, tool use).
- Razonamiento de múltiples pasos y enrutamiento MoE con expertos compartidos.
- Capacidad multilingüe: no disponible en la información.
- Modo thinking ni visión: no disponibles en la información.
- Las capacidades mostradas por el QAD son principalmente: reproducir, auditar y reanudar cuantización ternaria de un MoE.

## Casos de uso
- Reproducción bit a bit de los GGUF publicados: usando `checkpoint/final.pt` y `layout/` se puede reexportar la cuantización ternaria sin repetir ~1 día de redondeo K-FAC y los 5.318 pasos de QAD en 2× RTX PRO 6000.
- Auditoría de la cuantización: con `layout/` (0,8 GB) se verifica qué tensores fueron entrenados, su tipo de exportación y las etiquetas de signo, útil para revisiones de seguridad o calidad.
- Arranque de una nueva ejecución QAD (run 9): las semillas ternarias paso 0 en `seeds/` (46 GB) permiten comparar contra una referencia fija y medir el efecto de cambios en datos o hiperparámetros.
- Análisis de destilación: la caché QAD (84 shards de 16.384 tokens con logits top-64 del profesor) permite recalcular KL y top-1 sin volver a ejecutar el profesor BF16.
- Integración de métodos ternarios en pipelines propios: el repo `omk-model-optimizer` (`omk_qad`) se puede aplicar a otros MoE usando este layout como plantilla de referencia.
- Evaluación reproducible: `eval.pt` (305 ventanas, 1.202.514 posiciones) sirve para comparar nuevas cuantizaciones con la misma métrica que la model card.
- Publicación de cuantizaciones derivadas: el layout y las tablas PLE (`ple_table/`, 17 GB) permiten construir variantes IQ2_M o Q2_0 coherentes con la suite original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la información disponible. La model card aporta únicamente las métricas de destilación sobre el conjunto held-out:

| Metrica | Paso 0 | Final (run 8) |
|---|---|---|
| KL (logits top-64 del profesor) | 0,5362 | 0,2283 |
| Top-1 agreement | 0,7696 | 0,8592 |
| Posiciones evaluadas | — | 1.202.514 |
| Ventanas de evaluación | — | 305 |

La model card indica, sin cifras, que en tareas de respuesta directa el resultado está a la par de un IQ2_XXS clásico, y por debajo en razonamiento largo (LiveCodeBench, AIME).

## Requisitos de hardware
- Disco: el repo completo ocupa 168,2 GB; el mínimo para solo reproducir la exportación es `checkpoint/` + `layout/` (unos 65,3 GB), más 84,6 GB si se necesitan los factores K-FAC.
- GPU para inferencia del GGUF ternario: no disponible en la información. El peso ternario reduce el tamaño frente al BF16 (27B) pero el GGUF exacto no se detalla aquí.
- GPU para el entrenamiento QAD: 2× RTX PRO 6000, según la model card, con ~1 día de K-FAC + construcción de caché más 5.318 pasos.
- Opciones de despliegue: no disponibles en esta información; el repo hermano publica formato GGUF, compatible con llama.cpp y Ollama, pero no se confirma en la card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
Los únicos puntos de comparación presentes en la información son variantes de cuantización del propio modelo:

| Variante | Tipo | Referencia en la model card |
|---|---|---|
| PTQ1_0 / PQ2_0 ternaria | Ternaria (routed experts + MTP) | Atracción principal del repo hermano |
| IQ4NL (variantes) | 4-bit no lineal con tablas PLE | `ple_iq4_nl.from_IQ2_M` en `ple_table/` |
| IQ2_M (particiones) | 2-bit | IQ2_M en `ple_table/` |
| IQ2_XXS clásico | 2-bit | Nivel similar en respuesta directa |

Comparativas con modelos externos (Qwen4-27B-A3B-Coder original en BF16, otros MoE ternarios o BitNet): no disponibles en la información.

## Limitaciones y advertencias
- No es un modelo de inferencia: es un repositorio de activos para reproducir y auditar; descargarlo no da un modelo ejecutable.
- Sesgos concretos: la model card reconoce que el corpus tiene programación competitiva y matemáticas muy escasos (31 y 37 filas), lo que se traduce en peor rendimiento en LiveCodeBench y AIME.
- Riesgo de alucinación: propio del base Qwen4-27B-A3B-Coder; no se documenta evaluación en la información del repo.
- Idiomas soportados: no disponibles, por lo que no se puede asegurar cobertura multilingüe en la cuantización ternaria.
- Licencia Apache-2.0 permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de cambios; el repo base y el modelo base comparten licencia.
- El repo está a 0 descargas y 0 likes en el momento de la consulta; no hay validación de terceros.
- El tamaño de 168,2 GB y la necesidad de 2× RTX PRO 6000 para reproducir la run hacen que el coste de reentrenamiento sea elevado.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-QAD-assets
- GGUF publicado: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Factores K-FAC (84,6 GB): repo `Qwen4-27B-A3B-Coder-Ternary-v2-kfac-factors` (enlace no verificado)
- Herramienta de cuantización: https://github.com/mann1x/omk-model-optimizer
