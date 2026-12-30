# jpllm/tiny-hybrid-6.4m

## Resumen

Tiny-Hybrid 6.4M (`jpllm/tiny-hybrid-6.4m`) es un modelo de lenguaje de 6,43 millones de parámetros desarrollado por el usuario `jpllm`, diseñado como experimento de arquitectura híbrida a escala reducida. Combina cuatro capas minGRU (un modelo recurrente con estado lineal) y dos capas de atención con Grouped Query Attention (GQA), con una anchura residual de 512 dimensiones y una longitud máxima de secuencia de 512 tokens.

Su principal aportación técnica es el método de expansión de residuales mediante una matriz de Walsh-Hadamard podada, que permite ampliar el modelo predecesor (`tiny-hybrid-3.2m`, de 256 a 512 dimensiones) sin reiniciar el entrenamiento. Todo el proceso de cuatro fases, con 550 millones de tokens, se completó en menos de 14 minutos sobre dos GPUs NVIDIA Tesla T4, lo que lo convierte en un caso de estudio reproducible y de bajo coste para investigar inicialización ortogonal, entrenamiento con optimizador Muon y arquitecturas híbridas recurrente-atención.

Es relevante ahora por su carácter didáctico y experimental: no compite en rendimiento con modelos de producción, sino que documenta con detalle métricas de perplejidad, dinámica de subespacios y receta de entrenamiento completa. El modelo está publicado en abierto con licencia Apache 2.0 y soporta exclusivamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 4 capas minGRU (recurrente lineal) + 2 capas GQA-Attention con RoPE; pre-norm RMSNorm; FFN con ReLU² (W2 · ReLU²(W1 · x)) |
| Parametros totales | 6.445.568 (6,43 M); 4.325.376 parámetros internos entrenados con Muon + 2.097.152 de embedding/lm_head con pesos compartidos (4096 × 512) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | No disponible en la información publicada; entrenado en FP16 con pesos maestros FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors (librería `pytorch`, etiqueta `safetensors` en Hub) |

Hiperparámetros relevantes adicionales: `d_model=512`, `d_ff=512`, `d_inner=128` en minGRU, 4 cabezas de consulta y 2 cabezas KV con `d_head=32`, RMSNorm con `eps=5e-7` y vocabulario de 4.096 tokens (tokenizador de `nkthebass/tinybrainbot-3m-base`).

## Arquitectura y entrenamiento

La topología de capas es `[minGRU] -> [minGRU] -> [GQA-Attn] -> [minGRU] -> [minGRU] -> [GQA-Attn]`, una estructura híbrida que intercala recurrencia lineal eficiente con atención clásica cada tres capas. La expansión de 256 a 512 dimensiones se logra aplicando una matriz de Walsh-Hadamard normalizada y podada $P \in \mathbb{R}^{512 \times 256}$ ($P^T P = I_{256}$) a todos los pesos acoplados al residual ($E$, `Wzh`, `Wqkv`, `W1`, `Wo`, `W2`), más una ruptura de simetría ortogonal en el nuevo subespacio y una inyección posterior de ruido estrictamente ortogonal ($\|δW\|_F = 0.20 \|W\|_F$) que provoca solo un aumento de pérdida de `+0.016` a `+0.028` en el paso 0, mientras acelera la utilización de las nuevas dimensiones (fracción de norma en $P_\perp$ entre 28,7 % y 52,5 % al finalizar).

El entrenamiento se divide en cuatro fases con un total de 550 millones de tokens, en FP16 con pesos maestros en FP32, pérdida escalada dinámicamente, kernels Triton propios y DDP con NCCL sobre 2× Tesla T4 (lote global de 65.536 tokens por paso). S1 (200 M tokens) usa `fineweb`; S2 (100 M tokens) usa una mezcla 50 % `fineweb-edu`, 20 % `cosmopedia-v2`, 20 % `smol-smoltalk` y 10 % `simplestories`; S3 (50 M tokens) continúa con la misma mezcla tras la expansión; S4 (200 M tokens) repite dos épocas sobre un shard de 100 M. El optimizador es Muon para los parámetros internos, acompañado de AdamW con tasas de aprendizaje del 5 % al 10 % de Muon. Tiempo total: 13,91 minutos, sin pasos omitidos, a unas 522-548 mil tokens por segundo en las fases 3 y 4.

## Capacidades

- Generación de texto autoregresivo en inglés con hasta 512 tokens de contexto.
- Modelado de lenguaje y predicción de siguiente token, orientado a perplejidad en corpus de texto.
- Procesamiento de instrucciones conversacionales muy básico derivado del ajuste con `smol-smoltalk` y `simplestories` en la mezcla de entrenamiento.
- Razonamiento sencillo sobre historias cortas, gracias a la proporción de datos de `simplestories`.
- No dispone de capacidades multimodales (sin visión ni audio), tool calling, function calling, agentes, modo de razonamiento extendido, matemáticas avanzadas ni generación de código de calidad.
- El tokenizador de 4.096 tokens limita la expresividad léxica y penaliza términos técnicos, nombres propios y vocabulario fuera del corpus de entrenamiento.

## Casos de uso

- Investigación educativa sobre inicialización ortogonal: el repositorio documenta de forma reproducible la expansión 256→512 mediante Hadamard y el efecto de la ruptura de simetría, útil para investigadores que quieran replicar el método en modelos mayores.
- Estudio de entrenamiento con Muon en modelos pequeños: las cuatro fases con cronogramas cosenos de LR permiten comparar Muon + AdamW frente a AdamW puro en un entorno de dos T4.
- Análisis de dinámica de subespacios: la métrica de fracción de norma en $P_\perp$ y la perplejidad por shard ofrecen un caso de validación para experimentos de rank y anisotropía de representaciones.
- Generación de historias cortas demostrativa: la perplejidad de 2,18 (8,87 bits) en `simplestories` lo convierte en un modelo adecuado para prototipos de generación narrativa infantil en inglés, siempre a título de demostración.
- Benchmark de referencia para modelos tiny: sus cifras de perplejidad frente a `tinybrainbot-3m` y `tinybrainbot-10m` permiten calibrar mejoras en arquitecturas híbridas frente a transformers convencionales del mismo orden.
- Despliegue en entornos sin GPU: los 6,43 M de parámetros permiten inferencia en CPU con latencia muy baja, apropiada para pruebas de integración de pipelines de generación o evaluación en ciertas aplicaciones embebidas con restricciones estrictas de memoria.
- Base para experimentos de cuantización y destilación a modelos aún más pequeños, dado que la arquitectura está bien documentada y el coste de reproducción es de minutos.

## Benchmarks y rendimiento

Los únicos datos publicados son de perplejidad en validación retenida con `T=512`, comparados con `tinybrainbot-3m` y `tinybrainbot-10m` de `nkthebass`:

| Shard de validación | Tokens | tinybrainbot-3m (2,35 M int.) | tiny-hybrid-3.2m (2,16 M int.) | tiny-hybrid-6.4m (4,33 M int.) | tinybrainbot-10m (8,85 M int.) |
|---|---|---|---|---|---|
| fineweb | 1.048.576 | 3,6219 (37,41) | 3,4612 (31,86) | 3,3871 (29,58) | 3,3147 (27,52) |
| fineweb-edu | 524.288 | 3,4032 (30,06) | 3,3180 (27,61) | 3,1614 (23,60) | 3,0690 (21,52) |
| simplestories | 131.072 | 3,0601 (21,33) | 2,5207 (12,44) | 2,1823 (8,87) | 2,7281 (15,30) |
| cosmopedia-v2 | 131.072 | 2,6913 (14,75) | 2,9561 (19,22) | 2,6364 (13,96) | 2,2668 (9,65) |
| smol-smoltalk | 131.072 | 2,8463 (17,22) | 2,6435 (14,06) | 2,2956 (9,93) | no disponible en el fragmento recibido |

Entre paréntesis se muestra el equivalente en bits por token (perplejidad en log base 2). En la información disponible no hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad. La tabla muestra que `tiny-hybrid-6.4m` supera a su predecesor y a `tinybrainbot-3m` en todos los shards publicados, y supera a `tinybrainbot-10m` en `simplestories`, mientras queda por detrás en `fineweb`, `fineweb-edu` y `cosmopedia-v2` pese a tener solo la mitad de parámetros internos.

## Requisitos de hardware

- VRAM para inferencia: el modelo ocupa aproximadamente 13 MB en FP16 (6,43 M × 2 bytes), lo que permite ejecutarlo cómodamente en cualquier GPU, en CPU o incluso en memoria caché de dispositivo.
- GPU recomendadas para entrenamiento: la receta documentada usa dos NVIDIA Tesla T4 (16 GB cada una), suficiente para FP16 y lote global de 65.536 tokens por paso con kernel Triton propio y DDP.
- GPU para inferencia: cualquier GPU consumer, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4090, etc. La memoria es irrelevante comparada con los modelos actuales; el cuello de botella será el overhead del runtime más que el peso del modelo.
- Cabe en GPU consumer en todas las configuraciones habituales, así como en CPU con PyTorch nativo o en entornos embebidos.
- Opciones de despliegue: PyTorch con safetensors (formato publicado) funciona directamente. Para `transformers` es necesario implementar o cargar una clase personalizada del modelo; no se han publicado pesos en GGUF ni integraciones verificadas con vLLM, llama.cpp, Ollama o TGI. Las etiquetas del Hub indican `library_name: pytorch` y no librería `transformers`.
- Latencia y throughput de inferencia: no disponibles en la información proporcionada. En entrenamiento se reportan ~522–548 mil tokens por segundo en fases 3 y 4 sobre 2× T4.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Arquitectura | Licencia | Idiomas | Rendimiento publicado |
|---|---|---|---|---|---|---|
| tiny-hybrid-6.4m | 6,43 M (4,33 M internos) | 512 | 4× minGRU + 2× GQA | Apache 2.0 | Inglés | PPL fineweb 3,39; fineweb-edu 3,16; simplestories 2,18 |
| tiny-hybrid-3.2m | 3,2 M (2,16 M internos) | 512 | 4× minGRU + 2× GQA, d=256 | no disponible en el fragmento | Inglés | PPL fineweb 3,46; fineweb-edu 3,32; simplestories 2,52 |
| tinybrainbot-3m-base | 2,35 M internos | no disponible | transformer pequeño | no disponible | Inglés | PPL fineweb 3,62; fineweb-edu 3,40; simplestories 3,06 |
| tinybrainbot-10m-base | 8,85 M internos | no disponible | transformer pequeño | no disponible | Inglés | PPL fineweb 3,31; fineweb-edu 3,07; simplestories 2,73 |

En comparación con modelos híbridos de producción de escala equivalente, no hay alternativas equivalentes publicadas en la información disponible. La comparación natural es contra los modelos `tinybrainbot` con los que el autor ha evaluado el modelo sobre shards idénticos.

## Limitaciones y advertencias

- Capacidad muy limitada: 6,43 M de parámetros y entrenamiento con 550 M de tokens implican un modelo con conocimiento factual casi inexistente, incapaz de razonamiento complejo y propenso a alucinaciones si se le pregunta por hechos del mundo.
- Contexto máximo de 512 tokens: no apto para conversaciones largas, documentos extensos ni tareas multi-turno complejas.
- Vocabulario de 4.096 tokens: la tokenización es fragmentada en términos técnicos, nombres propios y vocabulario poco frecuente, lo que degrada la coherencia y aumenta la longitud efectiva de las secuencias.
- Solo inglés: no hay soporte multilingüe; la generación en castellano será deficiente.
- Sin ajuste de instrucciones sistemático: aunque la mezcla incluye `smol-smoltalk`, el modelo no está perfilado como asistente conversacional ni soporta tool calling ni function calling.
- Sesgos heredados del corpus: `fineweb`, `fineweb-edu`, `cosmopedia-v2`, `smol-smoltalk` y `simplestories` pueden transmitir sesgos de género, cultura angloparlante y estilo enciclopédico que el modelo no mitiga.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar la licencia de los datasets de entrenamiento (en particular `smol-smoltalk` y `cosmopedia-v2`, que provienen de `HuggingFaceTB`) por si impusieran condiciones adicionales en la redistribución de modelos derivados.
- No se han publicado evaluaciones de seguridad, toxicidad, robustez frente a jailbreaks ni de sesgo; no es recomendable para producción en sistemas que atiendan al público.
- Pese a haber sido publicado en el Hub, el repositorio muestra un tamaño de 0,0 GB, lo que puede indicar que los archivos de pesos no están presentes o se han publicado incompletos en el momento de redactar esta ficha; conviene verificar antes de intentar su descarga.
- La ficha del Hub muestra 0 descargas y 0 likes, por lo que no hay evidencia de revisión por parte de la comunidad ni de reproducibilidad independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpllm/tiny-hybrid-6.4m
- Modelo predecesor: https://huggingface.co/jpllm/tiny-hybrid-3.2m
- Tokenizador y modelos de referencia: https://huggingface.co/nkthebass/tinybrainbot-3m-base
- Modelo de referencia (10 M): https://huggingface.co/nkthebass/tinybrainbot-10m-base
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset: https://huggingface.co/datasets/SimpleStories/SimpleStories
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
