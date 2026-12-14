# Anjielon/Thor-T-35B-A3B

## Resumen

Thor-T-35B-A3B es una familia de cuantizaciones ternarias en formato GGUF del modelo Ornith-1.5-35B-A3B, un transformer híbrido de tipo mixture-of-experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Lo desarrolla Anjielon, autor independiente, y se publica bajo licencia CC BY 4.0. El modelo no entrena pesos desde cero: parte del checkpoint post-entrenamiento de Ornith y aplica una receta de cuantización ternaria propia (pesos en −1, 0 o +1 almacenados en planos ternarios) mediante la herramienta abierta Fucina, ejecutada íntegramente en una APU doméstica (AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada).

El objetivo es claro: comprimir un MoE de 35B hasta ficheros de entre 8 y 12 GiB que mantengan una fracción alta de la calidad del profesor Q8_0, de modo que el modelo pueda ejecutarse en hardware de consumo (portátiles con 8 GB de VRAM, APUs, CPU) sin renunciar a un rendimiento razonable. La variante M alcanza el 99,34 % del MMLU completo del profesor Q8_0 ocupando 12,19 GiB, mientras que la XS baja a 8,04 GiB con un 89,70 % de esa calidad.

La relevancia actual reside en dos frentes: por un lado, demuestra que la cuantización ternaria post-entrenamiento con cabezas de predicción multi-token (MTP) ternarias es viable en modelos MoE híbridos; por otro, introduce un fichero experimental repackado en el formato PTQ1_0 de PrismML con rotación Hadamard, pendiente de integración en llama.cpp upstream. Requiere un fork específico de llama.cpp (etiqueta `thor-t-v1`, y `ternary-v2` para el fichero PTQ1_0) con soporte Vulkan, CUDA y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mixture-of-experts (MoE) y capas SSM; cuantización ternaria de pesos |
| Parametros totales | 54.763.428.992 (~54,8B según metadatos del Hub; el autor lo denomina 35B-A3B) |
| Parametros activos | ~3B por token (según el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria multi-plano (2,949 / 2,135 / 1,946 / 1,993 bits por parámetro en M, S, XS y root); PTQ1_0 (tipo 143 de llama.cpp) con rotación Hadamard en el fichero XS-PTQ1_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (llama.cpp), con cabeza MTP ternaria incluida en cada fichero |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer híbrido que combina capas de atención con capas de espacio de estados (SSM), organizado como mixture-of-experts con unos 3B parámetros activos por token sobre un total de ~35B (los metadatos del Hub reportan 54,76B de parámetros de pesos, discrepancia que el autor no aclara en la model card). Thor-T no modifica la arquitectura: sustituye los pesos densos por representaciones ternarias multi-plano, donde cada tensor se descompone en uno a cuatro planos de valores −1, 0 o +1 con escalas por bloque, y conserva una cabeza de predicción multi-token (MTP) también ternaria que permite decodificación especulativa interna.

El proceso es post-entrenamiento, sin RLHF ni DPO adicionales: se parte del checkpoint Ornith y se aplica la receta de Fucina sobre una única APU AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada. La receta produce cuatro checkpoints (M, S, XS y root) más un repack posterior de XS en PTQ1_0 con rotación Hadamard (`prism.hadamard`) sobre 298 tensores ternarios rotados y 8 tensores del bloque MTP listados como rotados; los 61 tensores restantes (`ssm_alpha`, `ssm_beta`, `nextn.eh_proj`) se almacenan como F32 densos con pesos efectivos equivalentes. El método y las métricas completas están en el paper PDF enlazado en la model card.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno (etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU completo y en el subconjunto MMLU-2000).
- Decodificación especulativa mediante cabeza MTP ternaria integrada en cada fichero GGUF, con aceptación de borradores reportada en torno al 51 % con 2 tokens de borrador.
- Ejecución en Vulkan, CUDA y CPU a través del fork de llama.cpp `Anjielon/llama.cpp` (etiquetas `thor-t-v1` y `ternary-v2`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Inferencia local en portátiles con GPU de 8 GB: la variante XS (8,04 GiB) genera a 66,1 tokens/s en un RTX 4060 Laptop con parte de los expertos en RAM del sistema (`-ncmoe 14`), lo que permite asistentes conversacionales offline en hardware de consumo.
- Despliegue en APUs y equipos sin GPU dedicada: la variante M alcanza 77,53 tokens/s en una AMD Ryzen AI Max+ 395 vía Vulkan, adecuada para estaciones de trabajo compactas o mini-PC.
- Servicio de chat de bajo coste: al ocupar 8-12 GiB y activar solo ~3B parámetros por token, el modelo puede servirse en una sola GPU consumer con buena concurrencia para prototipos y demos públicas.
- Investigación en cuantización ternaria: los checkpoints root y las recetas de replay (`fucina replay examples/thor/recipe_c.yaml`) permiten reproducir el pipeline y comparar planos ternarios frente a cuantizaciones densas convencionales.
- Evaluación comparativa de calidad bajo compresión: útil para estudiar la degradación de MMLU y KL divergence frente al profesor Q8_0 en distintos regímenes de bits por parámetro (1,95 a 2,95 bpw).
- Pruebas de decodificación especulativa con MTP: la cabeza ternaria incluida permite medir tasas de aceptación de borradores y throughput en motores llama.cpp modificados.
- Benchmarking de formatos emergentes: el fichero XS-PTQ1_0 sirve para validar la integración de PTQ1_0 y la rotación Hadamard en PRs de llama.cpp (#29672, #29600) antes de su merge upstream.

## Benchmarks y rendimiento

Resultados publicados en la model card (MMLU completo como porcentaje del profesor Q8_0; tokens/s medidos con MTP activo, un token de borrador, 5 prompts × 256 tokens, greedy):

| Fichero | GiB | bits/param | MMLU (% del Q8_0) | tok/s APU (Ryzen AI Max+ 395) | tok/s portátil 8 GB (RTX 4060) |
|---|---:|---:|---:|---:|---:|
| Thor-T-35B-A3B-M | 12,19 | 2,949 | 99,34 | 77,53 | 39,2 |
| Thor-T-35B-A3B-S | 8,82 | 2,135 | 96,59 | 84,41 | 53,7 |
| Thor-T-35B-A3B-XS | 8,04 | 1,946 | 89,70 | 95,42 | 66,1 |
| Thor-T-35B-A3B-root | 8,24 | 1,993 | 92,47 | 87,78 | 61,3 |

Comparativa XS frente a XS-PTQ1_0 en la APU (13 de diciembre de 2026, motor `ternary-v2`):

| Métrica | XS | XS-PTQ1_0 |
|---|---:|---:|
| KL divergence al profesor Q8_0 (wikitext-2, c=512, 200 chunks) | 0,5588 ± 0,0036 | 0,5592 ± 0,0036 |
| Mismo token top que el profesor | 69,92 % | 69,82 % |
| MMLU-2000 | 73,05 | 72,80 (McNemar p = 0,53) |
| Prompt processing pp512 (`llama-bench -ngl 99 -r 5`) | 1656 | 1307 |
| Generación tg128 | 87,8 | 82,5 |
| MTP con 2 borradores, aceptados | 1172/2289 = 51,2 % | 1142/222 (dato truncado en la model card) |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 8,04 GiB (XS), 8,82 GiB (S), 12,19 GiB (M) y 8,24 GiB (root) para los pesos; añadir overhead de contexto KV y buffers del motor.
- GPU recomendadas: RTX 4060 Laptop (8 GB) funciona con XS, S y M usando `-ncmoe` (14, 18 y 22 respectivamente) para descargar parte de los expertos a RAM del sistema; APU AMD Ryzen AI Max+ 395 (128 GB unificados) ejecuta todas las variantes vía Vulkan.
- Cabe en GPU consumer de 8 GB con descarga parcial de expertos; en GPUs de 12-16 GB (RTX 4070 Ti, 4080) la variante M debería caber completa, aunque no se documenta explícitamente.
- Opciones de despliegue: exclusivamente el fork `Anjielon/llama.cpp` (etiquetas `thor-t-v1` para M/S/XS/root y `ternary-v2` para XS-PTQ1_0), con backends Vulkan, CUDA y CPU. No carga en llama.cpp upstream todavía; no se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Throughput estimado: 77,53-95,42 tokens/s en la APU según variante con MTP activo; 39,2-66,1 tokens/s en un portátil con RTX 4060 de 8 GB. Prompt processing pp512 de 1656 (XS) y 1307 (XS-PTQ1_0) en la APU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thor-T-35B-A3B (este) | ~35B totales / ~3B activos | no disponible | 89,70-99,34 % del MMLU del Q8_0 según variante | CC BY 4.0 | GGUF en HF, fork de llama.cpp |
| Ornith-1.5-35B-A3B (profesor) | ~35B totales / ~3B activos | no disponible | Referencia Q8_0 (100 %) | no disponible en la información | HF (modelo base) |
| Cuantizaciones densas tipo Q4_K_M del mismo MoE | ~35B totales / ~3B activos | no disponible | El autor sitúa a M a la par de Q4_K_M con un 60 % de sus bytes | depende del base | llama.cpp upstream |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada; la comparación se limita al profesor Q8_0 y a las cuantizaciones densas citadas por el autor.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Requiere un fork no oficial de llama.cpp; la integración upstream está pendiente (PRs #29672 y #29600) y el soporte CUDA del fichero PTQ1_0 presenta caveats según la model card.
- La cuantización ternaria agresiva (1,95-2,95 bpw) implica degradación medible: la variante XS retiene el 89,70 % del MMLU del profesor, con divergencia KL de ~0,56 frente a Q8_0.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad ni de sesgos.
- La discrepancia entre el nombre comercial (35B) y los parámetros reportados por el Hub (54,76B) no se explica en la model card y conviene verificarla antes de dimensionar despliegues.
- El dato de aceptación MTP de XS-PTQ1_0 aparece truncado en la model card (1142/222), por lo que no puede citarse como cifra completa.
- Licencia CC BY 4.0 permite uso comercial con atribución, pero al ser una cuantización derivada conviene revisar también las condiciones del modelo base Ornith-1.5-35B-A3B.
- No hay información sobre tool calling, agentes, visión ni modo thinking; no asumir estas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anjielon/Thor-T-35B-A3B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper (PDF): https://huggingface.co/Anjielon/Thor-T-35B-A3B/blob/main/Thor-T-35B-A3B-paper.pdf
- Fucina (herramienta de cuantización): https://github.com/Anjielon/fucina
- Fork de llama.cpp, rama `thor-t-v1`: https://github.com/Anjielon/llama.cpp/tree/thor-t-v1
- Release del motor `ternary-v2`: https://github.com/Anjielon/llama.cpp/releases/tag/ternary-v2
- Datos y logs de benchmark: https://huggingface.co/datasets/Anjielon/Thor-T-bench
- PR llama.cpp #29672 (tipo PTQ1_0): https://github.com/ggml-org/llama.cpp/pull/29672
- PR llama.cpp #29600 (rotación Hadamard): https://github.com/ggml-org/llama.cpp/pull/29600
