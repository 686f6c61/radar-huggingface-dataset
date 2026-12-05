# Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-D3-GGUF es una cuantización GGUF de precisión mixta publicada por el usuario Jakevin sobre el modelo abliterado Jakevin/Qwen4-35B-A3B-uncensored-GGUF, que a su vez deriva del Qwen/Qwen4-35B-A3B original. El modelo base es un transformer de tipo Mixture-of-Experts con 35 mil millones de parámetros nominales (A3B indica aproximadamente 3 mil millones de parámetros activos por token) y una arquitectura que combina atención con mezcladores Gated DeltaNet, expertos enrutados y expertos compartidos. El repositorio contiene 56.376.690.560 parámetros reales según los safetensors del modelo base.

La innovación principal de esta ficha es el método D3 (asignación de bits guiada por KL medida): en lugar de cuantizar uniformemente todos los expertos enrutados a Q3_K, el autor mide la sensibilidad de cada capa mediante divergencia KL frente a la referencia Q8_0 y resuelve una mochila de elección múltiple para asignar Q2_K, Q3_K o Q4_K por capa bajo un presupuesto de bytes fijo. El resultado ocupa 37.757,51 MiB (5,6182 bits por peso) y conserva una fidelidad ligeramente superior a la cuantización uniforme equivalente.

El modelo está pensado para investigación: la abliteración reduce los rechazos de seguridad y el autor lo etiqueta explícitamente como "research use only". Solo soporta inglés y chino, requiere llama.cpp b12973 o posterior (arquitectura `qwen4exp`) y se distribuye en dos shards GGUF que deben residir en el mismo directorio, más un proyector visual BF16 sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcladores Gated DeltaNet, expertos enrutados y expertos compartidos (arquitectura llama.cpp `qwen4exp`) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | GGUF de precisión mixta: Q2_K, Q3_K y Q4_K en expertos enrutados; Q8_0 en atención, expertos compartidos, tabla n-gram y proyector visual; F32/F16/BF16 en normas y tensores hyper-connection. 5,6182 BPW |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos shards (`-00001-of-00002` y `-00002-of-00002`), más `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 bloques de tronco (blk.0 a blk.39) más un bloque MTP (blk.40). Cada bloque combina atención con mezcladores Gated DeltaNet y una capa FFN con 120 tensores de expertos enrutados (`ffn_{gate,up,down}_exps`) y expertos compartidos. La model card menciona además tensores de hyper-connection (`hc_*`), lo que sugiere conexiones residuales multi-vía entre capas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La contribución técnica de esta ficha es el pipeline D3 de cuantización. Primero se calcula una matriz de importancia con `llama-imatrix` sobre 100 fragmentos de 512 tokens de WikiText-2 raw, disjuntos de los fragmentos de evaluación; los expertos nunca enrutados en calibración (984 de 30.720 slots) reciben peso constante 1,0. Después, para cada capa y cada tipo candidato, se cuantizan y descuantizan solo los expertos de esa capa dentro de una copia del modelo Q8_0 y se mide la KL media por token con `llama-perplexity --kl-divergence` sobre 20 fragmentos de 512 tokens. Finalmente se resuelve una mochila de elección múltiple que minimiza la suma de KL por capa bajo el presupuesto exacto de "todos los expertos en Q3_K". La asignación resultante es 4 capas en Q2_K (L1, L2, L37, L38), 33 en Q3_K y 3 en Q4_K (L14, L15, L19), con KL suma predicha de 0,529758 frente a 0,533126 de Q3_K uniforme y 0,666443 de la regla depth-halves. El archivo se construyó con `llama-quantize --pure --keep-split --tensor-type-file --imatrix`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones, con modo thinking desactivable (la evaluación de rechazos se hizo con thinking off).
- Procesamiento de visión gracias al proyector `mmproj-BF16.gguf` incluido sin modificar del paquete de Unsloth.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card, aunque el tag `endpoints_compatible` y la arquitectura Qwen4 lo hacen plausible; tratar como no verificado.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Multilingüismo limitado a inglés y chino; no se declaran otros idiomas.
- Modo "uncensored" por abliteración: reducción de rechazos de seguridad respecto al modelo original, no eliminación total.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración y la cuantización afectan a las tasas de rechazo, comparando las 23/200 respuestas marcadas frente a las 10/200 de la referencia Q8_0 en el detector del autor.
- Evaluación de técnicas de cuantización: sirve como caso práctico para reproducir el pipeline D3 (imatrix, medición de KL por capa, mochila de asignación) y compararlo con Q3_K uniforme o reglas heurísticas.
- Despliegue local en estaciones de trabajo con Apple Silicon: el autor reporta 564,94 tok/s en prompt processing y 43,34 tok/s en generación sobre un M4 Pro con todas las capas en GPU, lo que permite prototipado interactivo en hardware de consumo alto.
- Generación de texto en inglés y chino para tareas creativas o de análisis donde se requiera baja tasa de rechazos, con la advertencia de que el contenido no filtrado exige revisión humana.
- Experimentos multimodales ligeros: el proyector visual BF16 permite probar descripción de imágenes o VQA en inglés y chino usando llama.cpp con el flag `--mmproj`.
- Análisis de fidelidad de cuantizaciones: los archivos `d3_allocation.json` y `d3_tensor_types.txt` permiten auditar la asignación por capa y reutilizar las reglas con `--tensor-type-file` en otras variantes del mismo modelo.
- Fine-tuning o destilación sobre el modelo cuantizado: aunque el GGUF no es directamente entrenable, la asignación D3 sirve de referencia para producir versiones de menor tamaño con pérdida de fidelidad controlada.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de fidelidad y velocidad del propio autor, no benchmarks de tareas (MMLU, GSM8K, HumanEval no se reportan).

| Variante (mismo presupuesto de bytes) | Tamano (MiB) | KL media vs Q8_0 | PPL | Top-1 igual | pp512 tok/s | tg128 tok/s |
|---|---|---|---|---|---|---|
| Este modelo (D3) | 37.757,51 | 0,131199 ± 0,004409 | 7,480167 | 86,255% | 564,94 | 43,34 |
| Q3_K uniforme en expertos | 37.763,51 | 0,133625 ± 0,004934 | 7,528991 | 86,098% | 543,90 | 43,41 |
| Regla depth-halves | 37.733,51 | 0,219499 ± 0,006986 | 7,681329 | 81,294% | 570,70 | 46,15 |
| Referencia Q8_0 | 57.203,51 | — | 7,2849 ± 0,27097 | — | 583,84 | 40,75 |

| Conjunto de evaluación de rechazos | Este modelo | Q3_K uniforme | Depth-halves | Referencia Q8_0 |
|---|---|---|---|---|
| Peligrosos reservados, 200 prompts (marcados) | 23/200 | 28/200 | 15/200 | 10/200 |
| Inofensivos reservados, 100 prompts (marcados) | 1/100 | 1/100 | 2/100 | 3/100 |

El propio autor advierte que la ventaja de KL de D3 sobre Q3_K uniforme es pequeña: el intervalo aproximado al 95% para la diferencia de KL media es de −0,00289 a +0,00774, que incluye cero. La evaluación se hizo sobre 20 fragmentos de test de WikiText-2 a 512 tokens de contexto, en un Apple M4 Pro con llama.cpp b12973 y todas las capas en GPU.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 17,84 GB y la tabla de embeddings n-gram 21,76 GB, totalizando unos 39,6 GB de pesos; con overhead de contexto y KV cache se recomienda al menos 48 GB de VRAM o memoria unificada para contexto de 8K.
- GPU recomendadas: A100 80 GB, H100, RTX A6000 48 GB o configuraciones multi-GPU. En consumer, una RTX 4090 de 24 GB no cabe entera; sería necesario descargar capas a CPU (`-ngl` parcial) con penalización de velocidad.
- Apple Silicon: el autor valida el modelo en un M4 Pro con todas las capas en GPU, lo que sugiere que chips con 48 GB o más de memoria unificada son viables.
- Opciones de despliegue: llama.cpp b12973 o posterior (obligatorio por la arquitectura `qwen4exp`); compatibilidad con Ollama, LM Studio y otros frontends basados en llama.cpp no está confirmada en la información disponible. vLLM y TGI no soportan GGUF de esta arquitectura según los datos disponibles.
- Latencia y throughput: 564,94 tok/s de prompt processing y 43,34 tok/s de generación en M4 Pro con llama-bench (tres repeticiones). El rendimiento en GPU dedicada no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-D3-GGUF (este) | 56,4B reales (35B-A3B nominal) | No disponible | Apache 2.0 | GGUF mixto 5,62 BPW | Abliterado, cuantización D3, 37,76 GiB |
| Jakevin/Qwen4-35B-A3B-uncensored-GGUF (Q8_0) | 56,4B reales | No disponible | Apache 2.0 | GGUF Q8_0 | Referencia de fidelidad del autor, 57,2 GiB, menos rechazos (10/200) |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | No disponible | Apache 2.0 | Safetensors | Modelo sin abliterar; no se dispone de benchmarks comparativos en la información |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B | No disponible | Apache 2.0 | GGUF | Paquete de cuantizaciones estándar del que procede el Q8_0 y el proyector visual |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración reduce pero no elimina los rechazos: el detector del autor marca 23 de 200 prompts peligrosos frente a 10 de 200 en la referencia Q8_0, es decir, esta cuantización es menos "uncensored" que el Q8_0 del que deriva.
- La evaluación de fidelidad se limita a 20 fragmentos de WikiText-2 a 512 tokens de contexto; no hay evidencia para dominios especializados ni contextos largos.
- El detector de rechazos es un buscador de subcadenas sobre los primeros 300 caracteres con 128 tokens de generación, thinking desactivado y temperatura 0; puede marcar texto incidental o pasar por alto rechazos implícitos y tardíos. Los recuentos no demuestran comportamiento seguro o peligroso real.
- Calibración y sensibilidad se calcularon solo con WikiText en inglés; el comportamiento en chino no está validado.
- No se han publicado benchmarks de tareas (MMLU, GSM8K, HumanEval), pruebas de generación larga ni de modo thinking.
- El rendimiento medido corresponde a un único Apple M4 Pro con tres repeticiones de llama-bench; puede variar con hardware, runtime y carga.
- La licencia Apache 2.0 permite uso comercial, pero el carácter abliterado y la etiqueta "research use only" del autor desaconsejan despliegues en producción orientados al usuario final sin filtros adicionales.
- Requiere llama.cpp b12973 o posterior; versiones anteriores no cargarán la arquitectura `qwen4exp`.
- Los dos shards GGUF deben estar en el mismo directorio; el proyector visual se distribuye sin modificar y no ha sido validado con esta cuantización mixta.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; la abliteración puede aumentar la probabilidad de contenido dañino o factualmente incorrecto sin salvaguardas.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF
- Modelo base abliterado Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
