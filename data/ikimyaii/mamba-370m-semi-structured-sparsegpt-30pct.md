# ikimyaii/Mamba-370M-semi-structured-SparseGPT-30pct

## Resumen

Mamba-370M-semi-structured-SparseGPT-30pct es una variante podada del modelo state-spaces/mamba-370m-hf, publicada por el usuario ikimyaii en Hugging Face. Se trata de un ejercicio de investigación sobre poda one-shot (sin reentrenamiento) aplicada a una arquitectura de espacio de estados (SSM) en lugar de a un transformer convencional. El autor aplica SparseGPT con una modificación propia de la máscara de poda: dentro de cada bloque de 128 columnas, cada fila conserva el mismo número de pesos no nulos, una restricción por fila que el autor identifica con la empleada en los modelos EHWS de su misma cuenta.

El modelo base, Mamba-370M, es un SSM selectivo desarrollado por el equipo de state-spaces (Gu y Dao), con unos 423 millones de parámetros reales según el recuento de safetensors. La poda alcanza una esparsidad medida del 29,39 % en las capas lineales internas de los bloques (in_proj, x_proj, out_proj), manteniendo densos dt_proj, conv1d, A_log, D, los embeddings y la cabeza de lenguaje. El resultado es un checkpoint de referencia para comparar técnicas de poda estructurada en SSM, con una degradación de perplejidad moderada (de 14,33 a 14,94 en WikiText-2) y una caída media de accuracy zero-shot de apenas 0,0027 puntos.

Su relevancia es metodológica más que práctica: demuestra que SparseGPT, diseñado para transformers, puede trasladarse a Mamba con cambios mínimos en el recorrido de capas, y sirve de baseline para variantes de poda más agresivas o con restricciones distintas. No es un modelo pensado para producción: no tiene licencia declarada, no documenta idiomas y no incluye pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo), no transformer |
| Parametros totales | 423.003.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se documenta bfloat16 para evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,8 GB) |
| Modelo base | state-spaces/mamba-370m-hf |
| Esparsidad medida | 0,2939 en capas podadas |
| Precision de poda | bfloat16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atención por una recurrencia con parámetros dependientes de la entrada (matrices A, B, C y delta proyectadas por capa). Cada bloque contiene in_proj, x_proj, dt_proj, out_proj, conv1d, A_log y D. El autor poda exclusivamente las tres proyecciones lineales internas (in_proj, x_proj, out_proj) y deja intactos dt_proj (alrededor del 2 % de los pesos lineales de cada bloque), conv1d, A_log y D.

El proceso de poda es one-shot, sin reentrenamiento ni ajuste fino posterior. Se usa el código oficial de SparseGPT (fasterprune) con una modificación en la máscara: dentro de cada bloque de 128 columnas, cada fila poda el mismo número de sus entradas de menor magnitud según la regla w²/[H⁻¹]_jj², que es la regla N:M de SparseGPT con M igual al tamaño del bloque. La calibración emplea el cargador oficial con 128 secuencias de C4 de 2.048 tokens y semilla 0; los bloques se podan en orden y cada uno se calibra sobre las salidas de los bloques ya podados. El recorrido de capas es código nuevo (los drivers oficiales solo cubren OPT y LLaMA), mientras que la matemática de poda es la oficial. La poda se ejecutó en bfloat16 y tardó 3,0 minutos en una A100 de 40 GB.

## Capacidades

- Generación de texto autoregresiva mediante la recurrencia selectiva de Mamba, con el mismo comportamiento que el modelo base dense.
- Razonamiento y respuesta a preguntas de conocimiento general en inglés, según las tareas zero-shot evaluadas (ARC, BoolQ, HellaSwag, OpenBookQA, RTE, Winogrande).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües no documentadas; la evaluación se limita a tareas en inglés.
- No dispone de modo thinking, visión ni audio.
- El modelo está pensado como checkpoint de investigación para estudiar el efecto de la poda en SSM, no como modelo de propósito general.

## Casos de uso

- Baseline de investigación en poda de SSM: sirve para comparar el efecto de distintas máscaras de poda (por fila, por columna, N:M) sobre la perplejidad y la accuracy zero-shot de Mamba-370M, usando las cifras publicadas como referencia.
- Estudio de transferibilidad de SparseGPT: permite analizar hasta qué punto una técnica diseñada para transformers se comporta igual en una arquitectura recurrente con proyecciones selectivas, aislando el efecto del recorrido de capas nuevo.
- Evaluación de eficiencia en inferencia: al reducir los nonzeros de las proyecciones lineales internas, sirve para medir el ahorro real de memoria y cómputo en kernels dispersos sobre hardware con soporte de sparsity estructurada.
- Reproducción de experimentos: el autor documenta semilla, protocolo de calibración y tiempos, lo que facilita replicar el pipeline con otras tasas de poda o con otros checkpoints Mamba.
- Comparación de protocolos de evaluación: las métricas de perplejidad usan el protocolo de ELSA (WikiText-2 y C4) en bfloat16, lo que permite contrastar resultados entre trabajos que adoptan el mismo estándar.
- Docencia y divulgación: ejemplo concreto de cómo se aplica una restricción por fila a una máscara de poda y cómo se mide su impacto, con números verificables de esparsidad y degradación.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluación de ELSA, en bfloat16 (Mamba desborda en fp16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Dense (mamba-370m-hf) | 14,33 | 19,40 |
| Este modelo (30 % esparsidad) | 14,94 | 20,03 |

Accuracy zero-shot con lm-evaluation-harness:

| Tarea | Dense | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2432 |
| arc_easy | 0,5484 | 0,5307 |
| boolq | 0,6150 | 0,6242 |
| hellaswag | 0,3722 | 0,3653 |
| openbookqa | 0,1960 | 0,2060 |
| rte | 0,5307 | 0,5307 |
| winogrande | 0,5588 | 0,5541 |
| Media | 0,4390 | 0,4363 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El checkpoint pesa 0,8 GB en safetensors y el modelo tiene 423 millones de parámetros; en bfloat16 ocupa aproximadamente 0,85 GB de VRAM solo en pesos, más el estado de inferencia.
- Cabe holgadamente en cualquier GPU de consumo con 8 GB o más (RTX 3060, 4060, 4070, 4080, 4090), así como en A100, H100 y L40S.
- La poda se realizó en una A100 de 40 GB en 3,0 minutos, dato útil para planificar la reproducción del pipeline.
- Opciones de despliegue: transformers con AutoModelForCausalLM.from_pretrained, según indica el autor. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la esparsidad no estructurada por fila no se traduce automáticamente en aceleración sin kernels específicos.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M, 30 % sparse) | 423 M | no disponible | 14,94 | no disponible | Hugging Face, 0 descargas |
| state-spaces/mamba-370m-hf (dense) | ~370 M nominales | no disponible | 14,33 | no disponible en esta ficha | Hugging Face, modelo base |
| SparseGPT sobre LLaMA/OPT | variable | no disponible | no disponible | no disponible | Referencia metodológica, no modelo comparable directo |

La comparación más directa es contra su propio modelo base dense, que sirve de referencia en todas las métricas. No se dispone de datos de otras variantes de poda de Mamba en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base state-spaces/mamba-370m-hf antes de cualquier uso.
- Es un checkpoint de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa.
- La esparsidad es no estructurada a nivel de fila dentro de bloques de 128 columnas; sin kernels dedicados, el ahorro de cómputo en inferencia es limitado y puede no traducirse en menor latencia.
- La degradación es pequeña pero medible: +0,61 en perplejidad WikiText-2 y +0,63 en C4, con caídas en arc_easy, hellaswag y winogrande.
- Algunos pesos conservados son exactamente cero, de modo que el recuento real de nonzeros varía ligeramente por fila (peor capa: 1,00024× la media).
- No hay información sobre sesgos, idiomas ni robustez; la evaluación se limita a tareas zero-shot en inglés.
- Riesgo de alucinación inherente a un modelo de 370 M parámetros, agravado por la poda y por la ausencia de ajuste fino posterior.
- Mamba desborda en fp16 según el autor; debe usarse bfloat16 o fp32 para evitar inestabilidad numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-semi-structured-SparseGPT-30pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
