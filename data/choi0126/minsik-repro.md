# CHOI0126/minsik-repro

## Resumen

minsik-repro es un repositorio de Hugging Face publicado por el usuario CHOI0126 que contiene una reproducción en curso del método DFlash (arXiv:2602.06036) aplicado a Qwen/Qwen3.6-27B. No se trata de un modelo generativo autónomo, sino de una cabeza draft (draft head) para decodificación especulativa: escribe un bloque de 16 tokens en una sola pasada hacia delante, condicionada por los estados ocultos del modelo objetivo en las capas 1, 16, 31, 46 y 61, y el modelo objetivo verifica ese bloque y confirma el prefijo coincidente. El autor lo publica de forma incremental, con checkpoints cada media época de las seis planificadas.

La relevancia del artefacto es metodológica: demuestra que una cabeza draft puede entrenarse sobre un modelo objetivo que el paper original no cubre, y que la verificación greedy garantiza que los tokens confirmados son exactamente los que produciría el objetivo en solitario. Un draft peor solo ralentiza la generación, nunca altera la salida; el autor lo verificó empíricamente comparando dos drafts con eficiencia de bloque τ de 2,41 y 7,08, que produjeron salidas idénticas byte a byte en 32 prompts de control, con 5.567 frente a 1.895 ciclos de verificación.

El repositorio ocupa 346 GB en total y aloja checkpoints exportados de 3,46 GB (config.json y model.safetensors) junto con estados completos de entrenamiento de 24,22 GB (modelo, optimizador, scheduler y RNG). El estado del proyecto es explícitamente no final: los números publicados se moverán y el autor advierte que solo reporta τ, no throughput ni speedup, porque las mediciones se hicieron en co-tenencia con el job de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza draft DFlash para decodificación especulativa sobre transformer Qwen3.6-27B; bloque de 16 tokens por pasada, condicionada por estados ocultos en capas 1/16/31/46/61 |
| Parametros totales | No disponible (el checkpoint exportado pesa 3,46 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento usa longitud máxima 3072 y la evaluación 2048 tokens nuevos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (corpus de entrenamiento en inglés: splits English de Nemotron Post-Training Dataset V2 y CodeAlpaca) |
| Licencia | other (derivada de Qwen/Qwen3.6-27B y del dataset Nemotron V2 + CodeAlpaca; aplican las licencias upstream) |
| Formato de pesos | safetensors (checkpoint exportado); estados de entrenamiento en PT con sharding FSDP1 DP4 (`training_state_rank*.pt`) |

## Arquitectura y entrenamiento

La cabeza draft sigue el diseño DFlash descrito en arXiv:2602.06036: en lugar de autoregresión token a token, genera un bloque de 16 tokens en un único forward pass condicionado por los estados ocultos del modelo objetivo en cinco capas intermedias (1, 16, 31, 46 y 61). El objetivo verifica el bloque completo en una pasada y confirma el prefijo que coincide con su propia salida greedy. El tamaño de bloque es 16 y el número de anchors es 512, ambos valores declarados en el paper y replicados aquí.

El entrenamiento parte de Qwen/Qwen3.6-27B con pesos congelados y etiquetas regeneradas: cada respuesta del corpus fue producida por el propio Qwen3.6-27B a temperatura 0. El corpus consta de 775.164 filas procedentes de los splits en inglés de Nemotron Post-Training Dataset V2 más CodeAlpaca. La configuración es de 6 épocas, batch global 8, learning rate 6e-4 con schedule coseno, warmup 0,04, longitud máxima 3072 y 576.704 pasos de optimizador, con checkpoint cada 48.058 pasos. El batch size no figura en el paper y se adoptó de la receta upstream de Qwen3.6. El hardware fueron 6 GPU H200: dos servidores de captura que sostienen el modelo objetivo y cuatro rangos de entrenamiento.

Una particularidad documentada es que la composición real del corpus se desvió de la prevista: el split de código de Nemotron contiene 175.000 filas pero solo 33.884 prompts únicos, y la deduplicación eliminó el 73% de lo solicitado, dejando un 6,8% de código frente al 14,7% previsto. El autor hipotetiza que esto explica los resultados más bajos en los suites de código, aunque no descarta que el código simplemente converja más despacio. También se documenta un reinicio del entrenamiento desde el checkpoint step-96.116 el 2026-09-14 tras un fallo operativo de los servidores de captura, con reordenación del corpus (algunas filas vistas siete veces y otras cinco) pero sin cambios en el presupuesto de pasos.

## Capacidades

- No es un modelo autónomo: no puede generar texto por sí mismo. Requiere el modelo objetivo Qwen/Qwen3.6-27B para verificar y confirmar los bloques propuestos.
- Decodificación especulativa con bloques de 16 tokens por pasada, condicionada por estados ocultos de cinco capas del objetivo.
- Verificación greedy que preserva la salida exacta del objetivo: los tokens confirmados son byte a byte los que produciría el modelo base en solitario.
- Aceleración de inferencia del modelo objetivo; el beneficio depende de la eficiencia de bloque τ, no de la calidad del draft.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step por sí mismo; esas capacidades residen en el modelo objetivo.
- Sin capacidades multilingües propias; el corpus de entrenamiento es en inglés.
- Sin modo thinking, visión ni audio.
- Reanudación de entrenamiento documentada mediante `RESTORE.json` y `scripts/seed_resume_ledger.py`, con requisito de que `num_epochs` y `total_steps` coincidan con el contrato original.

## Casos de uso

- Aceleración de inferencia de Qwen3.6-27B en producción: desplegar la cabeza draft junto al objetivo en SGLang para reducir el número de pasadas de verificación necesarias por respuesta, siempre que el τ medido justifique el coste de memoria adicional de 3,46 GB.
- Servicio de generación de código con latencia ajustada: los suites humaneval y mbpp muestran τ de 7,78 y 5,64 respectivamente en el checkpoint step-48.058, lo que indica que el draft propone bloques más largos en código que en matemáticas, aunque por debajo del draft publicado.
- Razonamiento matemático por lotes: con τ de 5,95 en gsm8k y 6,25 en math500, el draft puede reducir ciclos de verificación en pipelines de evaluación masiva donde el throughput importa más que la latencia interactiva.
- Investigación en decodificación especulativa: el repositorio incluye estados completos de entrenamiento y scripts de reproducción, lo que permite estudiar la convergencia de cabezas draft sobre modelos objetivo no cubiertos por el paper original.
- Reproducción de resultados académicos: el harness de medición con `prompt_set_sha256` verificado en cinco datasets permite comparar de forma controlada contra z-lab/Qwen3.6-27B-DFlash.
- Experimentación con reanudación de entrenamiento distribuido: la documentación de FSDP1 DP4, el ledger de reanudación y `RESTORE.json` sirven como referencia para pipelines de entrenamiento tolerantes a fallos.
- Despliegue en entornos con GPU H200 o A100: el draft exportado de 3,46 GB cabe junto al objetivo de 27B en configuraciones multi-GPU, aunque no se han publicado mediciones de speedup en tarjeta exclusiva.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint step-48.058 (media época de seis), medidos con thinking off, greedy (T=0, top_p 1, top_k 1), concurrencia 1, block size 16, máximo 2048 tokens nuevos, SGLang 0.5.18 y snapshot del objetivo `6a9e13bd`. La comparación es contra z-lab/Qwen3.6-27B-DFlash con conjuntos de prompts idénticos verificados por hash.

| Dataset | τ ours | τ released draft | Rendimiento relativo |
|---|---:|---:|---:|
| gsm8k | 5,9494 | 7,3204 | 81,3% |
| math500 | 6,2513 | 7,8262 | 79,9% |
| humaneval | 7,7830 | 11,2378 | 69,3% |
| mbpp | 5,6396 | 7,5507 | 74,7% |
| mt-bench | 3,9949 | 4,8305 | 82,7% |

τ se define como tokens confirmados por pasada de verificación del objetivo, calculado como `(completion_tokens - 1) / spec_verify_ct` promediado sobre peticiones. Solo se reporta τ: throughput y speedup son medidas de reloj de pared y no sobreviven a la co-tenencia con el job de entrenamiento, por lo que se medirán en tarjeta exclusiva al terminar el entrenamiento. No hay resultados de MMLU, HumanEval en formato de accuracy ni GSM8K en formato de exactitud, porque el draft no genera respuestas propias.

## Requisitos de hardware

- VRAM para la cabeza draft: aproximadamente 3,46 GB en safetensors para el checkpoint exportado; el estado completo de entrenamiento ocupa 24,22 GB.
- VRAM total: debe sumarse a la del objetivo Qwen3.6-27B, que no se especifica en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en 6×H200 (dos de captura, cuatro de entrenamiento); para inferencia no se han publicado mediciones específicas.
- Cabe en GPU consumer: no confirmado; el draft de 3,46 GB sí cabría, pero el objetivo de 27B condiciona el requisito conjunto.
- Opciones de despliegue: SGLang 0.5.18 es el runtime usado en las mediciones; no se documentan otras integraciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles; el autor pospone estas mediciones hasta disponer de tarjeta exclusiva.
- Restauración de estado de entrenamiento: requiere FSDP1 con DP4 y el mismo número de rangos; no es posible reanudar el run original que escribió el checkpoint, solo iniciar un intento nuevo con un directorio de control fresco.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | τ (media de los cinco datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CHOI0126/minsik-repro (step-48.058) | Draft DFlash sobre Qwen3.6-27B | No disponible (3,46 GB) | No disponible | ~5,92 | other | Hugging Face, WIP |
| z-lab/Qwen3.6-27B-DFlash | Draft DFlash sobre Qwen3.6-27B | No disponible | No disponible | ~7,75 | No disponible | Hugging Face |
| Qwen/Qwen3.6-27B | Modelo objetivo completo | 27B (según nombre) | No disponible | No aplica | No disponible | Hugging Face |

La comparativa se limita a estos tres artefactos porque la información proporcionada no incluye otras cabezas draft comparables. El draft publicado por z-lab supera al de esta reproducción en todos los datasets medidos, con una ventaja de entre el 17% y el 31% en τ según el conjunto.

## Limitaciones y advertencias

- Entrenamiento incompleto: los checkpoints publicados corresponden a media época de seis; los números publicados se moverán y no deben tratarse como resultados finales.
- No es un modelo autónomo: no genera texto por sí mismo y carece de valor sin el objetivo Qwen3.6-27B.
- Rendimiento inferior al draft publicado: entre el 69,3% y el 82,7% del τ de z-lab/Qwen3.6-27B-DFlash en los cinco datasets medidos.
- Desviación del corpus: solo un 6,8% de código frente al 14,7% previsto, por deduplicación del split de Nemotron; los resultados en humaneval y mbpp son los más bajos y la causa no está determinada.
- Contaminación conocida: ocho ítems de test de GSM8K aparecen en el corpus de entrenamiento (2 exactos, 6 contenidos), el 0,0010% de las 775.164 filas; ninguno está entre los 128 ítems que miden los barridos de evaluación, por lo que el τ reportado no se midió sobre material entrenado.
- Reinicio con reordenación del corpus: desde el 2026-09-14 algunas filas se han visto siete veces y otras cinco, lo que introduce heterogeneidad en la exposición a los datos.
- Restauración restringida: el estado `-full` solo sirve para iniciar un intento nuevo, no para reanudar el run original, y requiere un ledger con marcador durable igual al paso del checkpoint.
- Licencia "other" con obligaciones upstream: derivado de Qwen/Qwen3.6-27B y de Nemotron Post-Training Dataset V2 más CodeAlpaca; deben revisarse ambas licencias antes de redistribuir o usar comercialmente.
- Idiomas: el corpus de entrenamiento es exclusivamente en inglés; no se declaran idiomas soportados.
- Sin métricas de speedup: no se han publicado mediciones de latencia ni throughput en condiciones exclusivas.
- Riesgo de alucinación: no aplica al draft en sí, ya que la verificación greedy garantiza la misma salida que el objetivo; el riesgo reside en el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CHOI0126/minsik-repro
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Repositorio GitHub de reproducción: https://github.com/ms-choi-126/specforge-dflash-repro
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Draft de referencia: https://huggingface.co/z-lab/Qwen3.6-27B-DFlash
