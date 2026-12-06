# lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS es un ajuste fino supervisado del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de "caballeros y escuderos" (Knights and Knaves), un tipo de problema de razonamiento lógico donde cada personaje miente o dice la verdad de forma consistente y hay que deducir la identidad de cada uno a partir de sus afirmaciones. El ajuste se realizó sobre 3.000 puzles de entre 3 y 5 personas cuyas soluciones docentes fueron reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR), sin la regla que fija el primer ejemplar del alumno como apertura y disposición.

Se trata de un modelo pequeño (1.543.714.304 parámetros, aproximadamente 1,5 mil millones) con arquitectura transformer densa heredada de la familia Qwen2.5, licencia Apache 2.0 y pesos en formato safetensors. Su relevancia es acotada: no compite como modelo generalista, sino como experimento de especialización mediante destilación de soluciones generadas por un profesor de mayor tamaño (gpt-oss-120b) sobre una tarea de razonamiento formal muy concreta. Los resultados publicados muestran una mejora clara en puzles de 3 a 5 personas (58,4 % de precisión) que se desploma en puzles de 6 a 8 personas (20,6 %), lo que evidencia tanto el valor como el límite del enfoque.

El modelo se distribuye con las ramas `epoch-1` y `epoch-2` correspondientes a los pesos tras la primera y segunda de las tres épocas de entrenamiento, con semilla 3407. El repositorio ocupa 9,3 GB, un tamaño desproporcionado para el número de parámetros, probablemente por acumular múltiples checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención por ventanas deslizantes y RoPE, del que hereda toda la arquitectura y el tokenizador. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con 3.000 puzles de Knights and Knaves de 3 a 5 personas. Las soluciones de referencia no son las originales del dataset, sino reescrituras producidas por gpt-oss-120b mediante Exemplar-Guided Rewriting (EGR): el profesor reescribe las soluciones docentes guiándose por ejemplos, y en esta variante "no-anchor" se elimina la restricción de que el primer ejemplar del alumno determine la apertura y la disposición del razonamiento. El entrenamiento usó semilla 3407 y constó de tres épocas, con checkpoints intermedios publicados en las ramas `epoch-1` y `epoch-2`.

No se documentan en la información disponible ni el número total de tokens de entrenamiento, ni la composición exacta del dataset más allá del recuento de puzles, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se detallan innovaciones arquitectónicas propias: el interés técnico reside en el pipeline de destilación de soluciones desde un profesor de mayor tamaño hacia un alumno pequeño, no en cambios estructurales del modelo.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento lógico formal aplicado a puzles de Knights and Knaves de 3 a 5 personas, con precisión del 58,4 %.
- Razonamiento matemático básico: 24,5 % de precisión en MATH.
- Seguimiento de instrucciones: 33,0 % de precisión en IFEval.
- Razonamiento científico de opción múltiple: 57,8 % en ARC-Challenge.
- Generación de código Python: 37,3 % de pass rate en MBPP.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en destilación de razonamiento: sirve como banco de pruebas para medir cuánto razonamiento lógico formal puede transferir un profesor de 120B a un alumno de 1,5B mediante reescritura de soluciones, comparando las variantes con y sin anclaje de ejemplares.
- Generación de datos sintéticos para puzles lógicos: el modelo puede producir cadenas de razonamiento estilo docente que luego se filtran y reutilizan para entrenar modelos mayores o para aumentar datasets de Knights and Knaves.
- Evaluación de robustez en razonamiento composicional: al rendir bien en 3-5 personas y caer a 20,6 % en 6-8, permite estudiar la degradación del razonamiento con el número de entidades y diseñar experimentos de generalización.
- Docencia y divulgación de lógica: integrado en un cuaderno o demo interactiva, puede explicar paso a paso la deducción de identidades en puzles pequeños, siempre con supervisión humana por su tasa de error.
- Baseline para ajustes finos especializados: al ser un modelo de 1,5B con licencia Apache 2.0, sirve como punto de partida barato para quien quiera replicar el pipeline EGR sobre otras tareas de razonamiento formal.
- Pruebas de infraestructura de inferencia: su tamaño reducido permite validar pipelines de despliegue (vLLM, TGI, llama.cpp) y comparar latencia y throughput antes de escalar a modelos mayores.
- Filtrado y anotación de puzzles: puede usarse como clasificador generativo para descartar puzles mal formados o soluciones inconsistentes en un corpus mayor, combinándolo con verificación simbólica.

## Benchmarks y rendimiento

Resultados publicados por el autor, media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 58,4 |
| Knights and Knaves, 6-8 personas (accuracy) | 20,6 |
| MATH (accuracy) | 24,5 |
| IFEval (accuracy) | 33,0 |
| ARC-Challenge (accuracy) | 57,8 |
| MBPP (pass rate) | 37,3 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB o superior es más que suficiente en FP16, y una RTX 4090 o A100/H100 quedan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU consumer: GTX 1660 de 6 GB, RTX 3050, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama si se generan pesos GGUF, aunque no se distribuyen en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera decodificación en el orden de decenas a cientos de tokens por segundo en GPU consumer, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS | ~1,5 B | no disponible | Knights and Knaves (3-5 personas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | no disponible en esta ficha | Generalista, instrucciones | Apache 2.0 | Hugging Face |
| Modelos de razonamiento pequeños (p. ej. variantes de 1-3B ajustadas para lógica) | ~1-3 B | no disponible | Razonamiento formal | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: el autor solo publica los resultados absolutos de su modelo, sin ejecutar los mismos benchmarks sobre la base Qwen2.5-1.5B-Instruct ni sobre otros ajustes. Cualquier afirmación de mejora relativa requeriría reproducir las evaluaciones.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se centra en puzles de 3 a 5 personas; el rendimiento cae al 20,6 % en 6-8 personas, por lo que no debe esperarse generalización a problemas de mayor tamaño.
- Riesgo de alucinación elevado en tareas generales: MATH al 24,5 % e IFEval al 33,0 % indican que el ajuste degrada o no preserva las capacidades generales de la base.
- Solo inglés declarado; no hay evidencia de soporte multilingüe.
- Longitud de contexto no documentada; no se debe asumir la ventana nativa de Qwen2.5 sin verificarla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta sesgos, composición completa del dataset ni procesos de alineación de seguridad.
- Los pesos del repositorio (9,3 GB) incluyen varios checkpoints; conviene seleccionar explícitamente la rama o revisión deseada para no cargar pesos no previstos.
- No hay información sobre tool calling, agentes ni modo de razonamiento explícito; no se recomienda asumir estas capacidades en producción.
- El modelo es un experimento de investigación con 231 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
