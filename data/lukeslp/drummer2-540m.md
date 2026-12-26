# lukeslp/drummer2-540m

## Resumen

Drummer-540M es un modelo de lenguaje causal de tipo decoder-only con 542.310.720 parámetros, entrenado desde cero por Luke Steuber (lukeslp) como proyecto de investigación sobre preentrenamiento de modelos pequeños. El checkpoint publicado corresponde a la continuación "Foundation 0.12.0", que alcanzó 15,85 mil millones de tokens de entrenamiento tras partir de una ejecución base de 10,85 mil millones de tokens con un presupuesto y una mezcla de datos documentados de forma explícita.

El modelo emplea una arquitectura estilo Llama con 24 capas, tamaño oculto de 1.344, tamaño de feed-forward de 3.584, 21 cabezas de atención y 21 cabezas clave/valor, head size 64, RMSNorm, activación SiLU, posiciones rotatorias con theta 10.000 y embeddings atados. El vocabulario es de 16.384 tokens mediante BPE a nivel de byte y la ventana de contexto es de 2.048 tokens, una limitación notable frente a los modelos contemporáneos de su rango.

La relevancia de este modelo no radica en su rendimiento absoluto, sino en su transparencia metodológica: documenta la composición exacta del dataset, el número de actualizaciones, la semilla, la función de tasa de aprendizaje y los controles de pérdida en distribución retenida, además de publicar evaluaciones comparativas frente a SmolLM2-360M, Qwen2.5-0.5B y Pythia-410M. Está etiquetado explícitamente como proyecto de investigación y no como producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal estilo Llama (RMSNorm, SiLU, RoPE, embeddings atados) |
| Parametros totales | 542.310.720 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en float32; demo con copia en bfloat16) |
| Idiomas soportados | Inglés (idioma principal y evaluado) |
| Licencia | Apache-2.0 (pesos y código); documentación del proyecto bajo CC BY 4.0 |
| Formato de pesos | safetensors (float32, 2,17 GB; repositorio de 2,2 GB) |

## Arquitectura y entrenamiento

El backbone es un decoder-only denso de 24 capas con dimensión oculta 1.344, dimensión de feed-forward 3.584, 21 cabezas de atención y 21 cabezas key/value (por tanto, sin compartición GQA), head dim 64, normalización RMSNorm, activación SiLU, codificación posicional rotatoria con theta 10.000 y embeddings de entrada/salida atados. El tokenizador es BPE a nivel de byte con 16.384 tokens de vocabulario. La suma de parámetros coincide con los 542.310.720 reportados.

La ejecución base consumió 10.846.208.000 tokens en 82.750 actualizaciones de 131.072 tokens cada una, con semilla 20260913. La mezcla fue FineWeb-Edu 50%, Cosmopedia v2 15%, Wikipedia 15%, Project Gutenberg 10% y diálogo 10%, con un esquema warmup-stable-decay y tasa de aprendizaje pico de 5e-4 descendente hasta un suelo del 10% del pico. La continuación llevó el modelo a 15,85B tokens usando nuevos shards de FineWeb-Edu, DCLM-Edu y FineMath junto con replay de las fuentes base; el replay de FineMath implica la inclusión de datos de razonamiento matemático en la fase de continuación. Respecto a la versión 0.11.0, la pérdida retenida mejoró un 3,46% en la distribución antigua y un 3,43% en la nueva, y la pérdida de replay un 2,08%. El gate de publicación preregistrado superó todas sus cláusulas.

Un detalle de procedencia relevante: alrededor del 8% de los tokens base provienen de smol-smoltalk, texto generado por Llama-3.1-405B, cuya licencia incluye una cláusula de atribución; la continuación no empleó texto derivado de Llama. No se documenta uso de RLHF ni de DPO en esta ficha.

## Capacidades

- Generación de texto autoregresiva y experimentos de completado (completion) en inglés.
- Base para fine-tunes estrechos (ajustes específicos de dominio o de tarea).
- Capacidades gramaticales superficiales medibles: 0,8133 en BLiMP, la métrica donde el modelo muestra su mejor resultado relativo.
- Multilingüe: solo inglés de forma significativa; no hay evaluación multilingüe.
- Tool calling / function calling: no fiable. Un fine-tune de herramientas de este checkpoint realizó 0 de 24 llamadas válidas a herramientas no vistas en entrenamiento, igual que el fine-tune de la versión de 10,85B.
- Seguimiento de instrucciones: no medido en este checkpoint; el fine-tune de chat del checkpoint de 8,13B obtuvo 30 de 541 prompts con todas las instrucciones satisfechas en IFEval (prompt-level strict accuracy).
- Razonamiento multi-paso y conocimiento general: débiles; el padre Foundation 0.11.0 puntuó 0,257 en MMLU (nivel de azar) y el checkpoint publicado no tiene ejecución de MMLU registrada.

## Casos de uso

- Investigación sobre preentrenamiento a pequeña escala: replicación de curvas de pérdida frente a presupuesto de tokens y comparación de mezclas de datos. Es el uso declarado por el autor y el checkpoint incluye el estado intermedio documentado.
- Estudios controlados de continuación y replay: la ejecución base más la continuación permiten medir degradación por distribución al añadir fuentes nuevas (FineMath, DCLM-Edu), con métricas de pérdida en distribución antigua, nueva y de replay.
- Experimentos de probing lingüístico: con BLiMP medido en 0,8133 sobre 67 paradigmas y 1.000 pares mínimos por paradigma, el modelo sirve para análisis de morphosyntax en modelos de menos de 1.000 millones de parámetros.
- Fine-tuning de tareas acotadas: dado que el modelo es una base limpia y con licencia Apache-2.0, es adecuado como punto de partida para clasificación, extracción de entidades o modelado de diálogo muy restringido en inglés, siempre que la tarea no exija contexto largo ni razonamiento factual.
- Banco de pruebas de infraestructura: por su tamaño (2,2 GB en float32) y su compatibilidad con transformers y text-generation-inference, resulta útil para validar pipelines de despliegue, cuantización y evaluación sin consumir GPUs grandes.
- Línea base negativa en evaluación de seguridad: un modelo sin ajuste de seguridad, con 0,257 en MMLU y 30/541 en IFEval, sirve como referencia de comportamiento no alineado y débil en seguimiento de instrucciones para calibrar evaluaciones de alineamiento.
- Generación de texto en entornos de recursos muy limitados: ventana de 2.048 tokens y menos de 600 millones de parámetros permiten inferencia CPU con llama.cpp u Ollama para tareas de completado de baja complejidad, fuera de cualquier aplicación sensible.

## Benchmarks y rendimiento

Evaluaciones del autor con lm-evaluation-harness 0.4.13, zero-shot, float32, contexto 2.048 y semilla 20260915:

| Modelo | Parametros | Tokens de entrenamiento | Media de 8 tareas | ARC-e | ARC-c | BoolQ | PIQA | SIQA | HellaSwag | OBQA | WinoGrande |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SmolLM2-360M | 362M | 4T | 0,543 | 0,680 | 0,384 | 0,617 | 0,719 | 0,408 | 0,564 | 0,382 | 0,590 |
| Qwen2.5-0.5B | 494M | 18T | 0,514 | 0,587 | 0,324 | 0,624 | 0,700 | 0,442 | 0,521 | 0,352 | 0,564 |
| Drummer-540M 0.12.0 | 542M | 15,85B | 0,482 | 0,554 | 0,290 | 0,565 | 0,685 | 0,411 | 0,467 | 0,352 | 0,533 |
| Drummer-540M 0.11.0 | 542M | 10,85B | 0,470 | 0,528 | 0,281 | 0,540 | 0,687 | 0,412 | 0,440 | 0,348 | 0,522 |
| Pythia-410M | 405M | 300B | 0,450 | 0,457 | 0,243 | 0,606 | 0,672 | 0,390 | 0,406 | 0,294 | 0,533 |
| GPT-2 medium | 355M | ~10B | 0,444 | 0,436 | 0,250 | 0,586 | 0,664 | 0,391 | 0,394 | 0,302 | 0,531 |

Otros datos publicados:

- MMLU (57 materias, zero-shot, agregado ponderado por ejemplo): Foundation 0.11.0 con 10,85B tokens obtuvo 0,257, nivel de azar. El checkpoint 0.12.0 publicado no tiene ejecución de MMLU registrada.
- BLiMP (67 paradigmas x 1.000 pares mínimos): 0,8133 en 0.12.0 frente a 0,7435 en 0.11.0.
- IFEval, medido sobre Chat 0.18.0 (fine-tune del checkpoint de 8,13B tokens, distinto del publicado): 30 de 541 prompts satisfacen todas las instrucciones en strict accuracy a nivel de prompt.
- Cambio medio de 8 tareas entre 0.11.0 y 0.12.0: de 0,4698 a 0,4821; la peor variación en una tarea individual fue -0,0016.
- Tool calling: 0 de 24 llamadas válidas a herramientas no vistas con un fine-tune de herramientas de este checkpoint.

## Requisitos de hardware

- Inferencia en float32: aproximadamente 2,17 GB de pesos más activaciones y caché KV; en la práctica requiere del orden de 3-4 GB de VRAM para secuencias de hasta 2.048 tokens.
- Inferencia en bfloat16 (la usada en la demo pública): aproximadamente 1,1 GB de pesos; unos 2 GB de VRAM son suficientes, con margen para el margen de activaciones y caché KV.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más (RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090) soporta la inferencia en bf16 sin problemas; en cuantización de 4 bits cabría en GPUs de 2-3 GB, aunque el autor no publica checkpoints cuantizados.
- En CPU: viable con llama.cpp u Ollama si se convierte a GGUF, dado el tamaño inferior a 600 millones de parámetros; no se publican cifras de latencia.
- Despliegue: compatible con transformers, text-generation-inference (el repositorio incluye la etiqueta text-generation-inference y endpoints_compatible), y potencialmente con vLLM y llama.cpp, aunque no se documentan configuraciones verificadas para estos dos últimos.
- Los metadatos del Hub no aportan valores de latencia ni throughput; el término de tokens por segundo en bf16 sobre hardware concreto está marcado como no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 8 tareas | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Drummer-540M 0.12.0 | 542M | 2.048 | 0,482 | Apache-2.0 | Hugging Face (transformers, safetensors) |
| SmolLM2-360M | 362M | no disponible en esta ficha | 0,543 | no disponible en esta ficha | Hugging Face |
| Qwen2.5-0.5B | 494M | no disponible en esta ficha | 0,514 | no disponible en esta ficha | Hugging Face |
| Pythia-410M | 405M | no disponible en esta ficha | 0,450 | no disponible en esta ficha | Hugging Face |
| GPT-2 medium | 355M | 1.024 (estándar) | 0,444 | no disponible en esta ficha | Hugging Face |

Drummer-540M supera a Pythia-410M y a GPT-2 medium en la media de 8 tareas pese a tener menos tokens totales de entrenamiento que Pythia (15,85B frente a 300B), pero queda por debajo de SmolLM2-360M y Qwen2.5-0.5B, ambos entrenados con órdenes de magnitud más de tokens (4T y 18T respectivamente). La ventana de contexto de 2.048 tokens es la limitación estructural más evidente frente a sus competidores.

## Limitaciones y advertencias

- Sin ajuste de seguridad: no debe utilizarse en decisiones críticas, médicas, legales, financieras ni factuales.
- Alucinación: el autor advierte explícitamente de que el modelo inventa hechos, se contradice entre turnos y reproduce sesgos y contenido ofensivo heredados de los datos de entrenamiento.
- Conocimiento y razonamiento débiles: 0,257 en MMLU (nivel de azar) en el padre de 10,85B; el checkpoint publicado no tiene MMLU evaluado, lo que impide certificar mejoría en esa dimensión.
- Seguimiento de instrucciones pobre: 30 de 541 prompts en IFEval con el fine-tune de chat del checkpoint de 8,13B; no hay métrica equivalente para el checkpoint publicado.
- Tool calling inoperativo: 0 de 24 llamadas válidas a herramientas no vistas en un fine-tune de herramientas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos, recuperación aumentada o conversaciones extensas.
- Cobertura lingüística restringida al inglés; no se reportan evaluaciones en otros idiomas.
- Licencia: pesos y código Apache-2.0, pero el ~8% de tokens base derivados de smol-smoltalk presentan una cláusula de atribución a Llama-3.1-405B que puede afectar a redistribuciones y a la trazabilidad de datos en productos derivados.
- Uso comercial: el autor lo describe como investigación, no como producto; no hay garantías de robustez ni soporte.
- Documentación del proyecto bajo CC BY 4.0, distinta de la licencia Apache-2.0 de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeslp/drummer2-540m
- Autor: https://lukesteuber.com
- GitHub del autor: https://github.com/lukeslp
- Demo del proyecto: https://drummer-demo.dr.eamer.dev
- Modelo adicional del autor (Chime 2): https://huggingface.co/lukeslp/chime
- Demo de Chime 2: https://dr.eamer.dev/chime/
- Referencia del autor: Steuber, L. (2026). "Drummer-540M: a small language model trained from scratch, with matched studies of context."
