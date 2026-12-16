# detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B (del equipo Qwen) con el LoRA Pi-Hermes-Concise de dymoo ya fusionado en los pesos, publicada por el usuario detectivevoke. El LoRA está afinado para agentes, uso de herramientas y código, y se ofrece en dos variantes: v3 (LoRA del 10 de diciembre de 2026, fusionado a escala 0,75) y v1 (primera versión del LoRA, fusionado a escala 1,0, con menor generación de tokens en modo razonamiento).

El repositorio incluye cuantizaciones desde 1 bit hasta 8 bits (UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_M, UD-Q6_K, Q8_0), cada una en su propia carpeta junto con una tabla engram (n-gram por capa) en precisión IQ4_NL o Q8_0. La propuesta es práctica: permitir ejecutar un modelo de 35B parámetros con arquitectura MoE (3B activos) en GPUs de consumo manteniendo la tabla engram en RAM del sistema mediante `-ot per_layer_token_embd=CPU` en llama.cpp.

Es relevante porque resuelve un problema concreto de despliegue: llama.cpp no soporta `--lora` cuando el modelo se reparte entre GPUs con tensor parallelism (`-sm tensor`), por lo que la fusión previa del adaptador permite servir el modelo en configuraciones multi-GPU. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla engram (n-gram por capa) |
| Parámetros totales | 35B (según nombre del modelo; no verificado) |
| Parámetros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | 128K (evaluado en el benchmark de contexto largo) |
| Tipos de cuantización | UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_M, UD-Q6_K, Q8_0; tabla engram en IQ4_NL, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de descarga por cuantización (v3):

| Cuantización | Modelo | Tabla engram | Descarga total |
|---|---:|---:|---:|
| UD-IQ1_M | 10.8 GB | 11.5 GB (IQ4_NL) | 22.3 GB |
| UD-Q2_K_XL | 16.2 GB | 11.5 GB (IQ4_NL) | 27.7 GB |
| UD-Q3_K_XL | 19.4 GB | 11.5 GB (IQ4_NL) | 30.9 GB |
| UD-Q4_K_M | 23.7 GB | 11.5 GB (IQ4_NL) | 35.2 GB |
| UD-Q6_K | 29.2 GB | 21.8 GB (Q8_0) | 50.9 GB |
| Q8_0 | 38.2 GB | 21.8 GB (Q8_0) | 60.0 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B del equipo Qwen, con arquitectura MoE de 35B parámetros totales y 3B activos. Una característica destacada es su tabla engram: una tabla de n-gram por capa de gran tamaño almacenada en un archivo GGUF independiente, que se puede intercambiar con `--ple engram/<archivo>`. El repositorio ofrece tres precisiones de esa tabla con sus errores frente a BF16 según cifras de Unsloth: IQ4_NL (11.5 GB, error 0.0758), Q8_0 (21.8 GB, error 0.0053) y BF16 (41.0 GB, error 0).

El adaptador LoRA Pi-Hermes-Concise fue entrenado por dymoo para agentes, tool use y código. La versión v3 se entrenó para no alterar el razonamiento interno del modelo, por lo que no reduce la longitud del pensamiento; la v1 sí lo hacía (generación de tokens un 44% menor en HumanEval y un 21% menor en GSM8K). Las cuantizaciones provienen de Unsloth y el autor las ha fusionado con el LoRA. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de alineación (RLHF/DPO).

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think), con parámetro `reasoning_effort` (evaluado en `high`).
- Tool calling y function calling: evaluado con BFCL v3 (90,67% en el base, 89,33% en v3 a 0,75).
- Uso en agentes y tareas multi-paso, que es el objetivo del LoRA Pi-Hermes-Concise.
- Generación de código: HumanEval pass@1 de 93,90% en v3 a 0,75 y 94,5% en v1.
- Matemáticas: MATH-500 de 92,80% en v3 a 0,75; GSM8K de 96,8% en v1.
- Seguimiento de instrucciones: IFEval de 84,0% / 88,66% (prompt / instrucción) en v3 a 0,75.
- Contexto largo: 100% en la prueba de 128K en v3 a 0,75.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes de código en producción: el modelo muestra HumanEval de ~94% y soporte de tool calling (BFCL v3 ~89%), lo que permite integrarlo en pipelines que generan, ejecutan y verifican código con herramientas externas.
- Automatización de atención al cliente multi-turno: con contexto de 128K y buen seguimiento de instrucciones (IFEval ~88%), puede gestionar conversaciones largas manteniendo el hilo y las restricciones del sistema.
- Despliegue en hardware de consumo: las cuantizaciones UD-Q4_K_M (23,7 GB de modelo) y UD-Q3_K_XL (19,4 GB) caben en GPUs de 24 GB o en configuraciones de dos RTX 5060 Ti de 16 GB con la tabla engram en RAM, según las pruebas del autor.
- Servidores multi-GPU con llama.cpp: al estar el LoRA pre-fusionado, se evita el fallo de `--lora` con tensor parallelism (`-sm tensor`), permitiendo repartir el modelo entre varias GPUs.
- Asistentes de razonamiento con control de coste: la variante v1 reduce un 44% los tokens generados en HumanEval y un 21% en GSM8K frente al base, útil cuando el coste por token o la latencia importan más que una pequeña caída de precisión.
- Evaluación de calidad de respuestas: el benchmark HaluEval (82,5% en v3 a 0,75, frente a 81,7% del base) sugiere su uso en tareas donde la fidelidad factual a la instrucción es crítica.
- Investigación en ajuste fino: el repositorio incluye los scripts de evaluación (`eval/humaneval_bench.py`, `eval/gsm8k_bench.py`, `eval/gsm8k_regrade.py`) y las respuestas guardadas, útiles como referencia reproducible para comparar adaptadores.

## Benchmarks y rendimiento

Resultados publicados por dymoo para v3 (medidos con el LoRA aplicado sobre otra cuantización, SG-IQ4_XS; este repositorio usa la columna 0,75):

| Benchmark | Base | v3 a 1.0 | v3 a 0.75 |
|---|---:|---:|---:|
| IFEval, prompt / instrucción (150) | 78,0% / 84,03% | 82,0% / 85,71% | 84,0% / 88,66% |
| HumanEval (164) | 94,51% | 95,12% | 93,90% |
| BFCL v3, tool calling (150) | 90,67% | 89,33% | 89,33% |
| MATH-500 (125) | 94,40% | 94,40% | 92,80% |
| GPQA-Diamond (100) | 65,00% | 63,00% | 64,00% |
| MMLU-Pro (140) | 78,57% | 80,71% | 76,43% |
| HaluEval accuracy (120) | 81,7% | 80,0% | 82,5% |
| Media de los siete | 84,12% | 84,04% | 83,95% |
| Contexto largo 128K | 100,0% | 83,3% | 100,0% |

Resultados propios del autor para v1 (solo los dos archivos Q4 de nivel superior):

| Benchmark | Base | v1 | Cambio |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 157 (95,7%) | 155 (94,5%) | −1,2 pts |
| HumanEval, tokens generados | 115.846 | 64.535 | −44% |
| HumanEval, tiempo de pared | 1.034 s | 605 s | −41% |
| GSM8K accuracy (primeras 250 del test) | 248 (99,2%) | 242 (96,8%) | −2,4 pts |
| GSM8K, tokens generados | 71.589 | 56.455 | −21% |
| GSM8K, tiempo de pared | 684 s | 565 s | −17% |
| Velocidad de decodificación | 122 tok/s | 122 tok/s | igual |

Prueba rápida de funcionamiento (no es un benchmark: dos preguntas aritméticas, una tarea de código y una llamada a herramienta a temperatura 0): 4/4 en todas las cuantizaciones v3. Velocidades medidas en dos RTX 5060 Ti de 16 GB con la tabla engram en RAM: 58–90 tok/s (Q1), 60–70 tok/s (Q2), 28–65 tok/s (Q3), 47–65 tok/s (Q4), 77–81 tok/s (Q6), 21–32 tok/s (Q8).

## Requisitos de hardware

- VRAM para inferencia: depende de la cuantización. El modelo va en VRAM y la tabla engram puede quedarse en RAM del sistema. Tamaños de modelo: 10,8 GB (Q1), 16,2 GB (Q2), 19,4 GB (Q3), 23,7 GB (Q4), 29,2 GB (Q6), 38,2 GB (Q8). Hay que dejar margen para el contexto.
- GPUs recomendadas: el autor ha probado con dos RTX 5060 Ti de 16 GB (32 GB totales). Q8 no cabe en 32 GB de VRAM y parte se ejecutó desde RAM del sistema, con la consiguiente caída de velocidad. Para Q6 y Q8 conviene una GPU de 48 GB o más (A6000, A100 80 GB, H100).
- GPU de consumo: Q1, Q2 y Q3 caben en una GPU de 24 GB (RTX 3090, 4090) si se deja la tabla engram en RAM; Q4 queda muy justo en 24 GB.
- Despliegue: llama.cpp mediante `llama-server` con `-ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU`. El repositorio es compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 122 tok/s de decodificación en el entorno de pruebas del autor para v1 (misma velocidad que el base). En las pruebas de cuantización v3, el rango va de 21 a 90 tok/s según tamaño y carga de la máquina.
- Intercambio de tabla engram: `--ple engram/<archivo>` permite usar IQ4_NL (11,5 GB), Q8_0 (21,8 GB) o BF16 (41,0 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 128K | HumanEval 95,7%, GSM8K 99,2%, IFEval 78,0% / 84,03%, BFCL v3 90,67% | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Este modelo (v3 a 0,75) | 35B totales / 3B activos | 128K | HumanEval 93,90%, MATH-500 92,80%, IFEval 84,0% / 88,66%, BFCL v3 89,33% | Apache 2.0 | GGUF en este repositorio |
| Este modelo (v1) | 35B totales / 3B activos | 128K | HumanEval 94,5% con −44% tokens; GSM8K 96,8% con −21% tokens | Apache 2.0 | GGUF en este repositorio |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales / 3B activos | 128K | Sin datos en la información disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La v3 está entrenada para no modificar el razonamiento interno, por lo que no ofrece el ahorro de tokens de la v1; quien busque menor coste de generación debe usar la v1.
- En la v3 a 0,75 el rendimiento cae ligeramente frente al base en matemáticas (MATH-500 −1,6 pts), MMLU-Pro (−2,1 pts) y HumanEval (−0,6 pts), aunque mejora en IFEval y HaluEval.
- En la v1, la caída de GSM8K (−2,4 pts) se considera real según el autor: el modelo base resolvió 6 preguntas que la v1 falló y nunca al revés.
- Los benchmarks de la v3 son resultados de dymoo medidos sobre otra cuantización (SG-IQ4_XS), no sobre los archivos de este repositorio; hay que tratarlos como orientativos.
- La prueba rápida 4/4 no es un benchmark, solo una comprobación de que cada archivo funciona.
- La tabla engram debe ir en RAM del sistema con `-ot per_layer_token_embd=CPU`; si se carga en VRAM, el consumo total crece entre 11,5 y 41 GB adicionales según la precisión elegida.
- Q8 no cabe en 32 GB de VRAM y parte se ejecuta desde RAM del sistema, con velocidades de 21–32 tok/s.
- llama.cpp no soporta `--lora` con tensor parallelism (`-sm tensor`); por eso este repositorio ofrece el LoRA pre-fusionado, pero no se puede aplicar o retirar el adaptador en tiempo de ejecución.
- No hay datos sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos más allá del 82,5% de HaluEval.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base y del LoRA original.
- El tamaño del repositorio es de 268,6 GB, lo que implica descargar solo la carpeta de la cuantización deseada con `--include`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-GGUF
- LoRA original de dymoo: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
