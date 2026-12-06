# lugman/Qwen2.5-1.5B-KK-SGR-Astra-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-Astra-GPT-OSS es un ajuste fino (fine-tuning) supervisado del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento lógico en el que cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 puzles de 3 a 5 personas cuyas soluciones docentes fueron generadas por gpt-oss-120b y posteriormente reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por instrucciones de un sistema llamado GPT-6.2 Astra. El objetivo de esta reescritura es acercar el estilo de las soluciones al que produciría el propio modelo estudiante, lo que constituye una forma de destilación con control de estilo.

El modelo mantiene la arquitectura y el tamaño del Qwen2.5-1.5B-Instruct original (1.543.714.304 parámetros, transformer decoder-only) y se distribuye con licencia Apache 2.0. Es relevante como ejemplo de especialización estrecha de un modelo pequeño para una tarea de razonamiento lógico concreta, y como caso de estudio de técnicas de reescritura de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors; no se listan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de aproximadamente 1,54 mil millones de parámetros. El ajuste fino es supervisado (SFT) sobre un conjunto de 3.000 puzles de Knights and Knaves con 3 a 5 personas. Las soluciones docentes fueron generadas por gpt-oss-120b y reescritas mediante Surprisal-Guided Rewriting (SGR) bajo una instrucción diseñada por GPT-6.2 Astra; la técnica SGR busca reducir la "sorpresa" de las soluciones respecto al modelo estudiante, acercando la distribución del texto docente a la que el propio Qwen2.5-1.5B produciría.

El entrenamiento se realizó con semilla 3407 y consta de tres épocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente. El dataset asociado es `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `sgr-astra-run1`. No se mencionan en la información disponible fases de RLHF, DPO ni otras innovaciones arquitectónicas (atención lineal, decodificación especulativa, etc.); el modelo conserva la arquitectura del base.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del Qwen2.5-1.5B-Instruct base.
- Razonamiento lógico específico sobre puzles de Knights and Knaves de 3 a 5 personas, con un rendimiento notablemente superior al de modelos comparables en esa tarea concreta (60,3 % de precisión).
- Razonamiento matemático básico (25,5 % en MATH) y resolución de problemas de código sencillos (38,3 % de pass rate en MBPP).
- Seguimiento de instrucciones de formato (35,9 % en IFEval).
- Capacidades de conocimiento general y razonamiento científico (65,1 % en ARC-Challenge).
- Soporte de tool calling / function calling: no confirmado en la información disponible para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente; el modelo está orientado a una tarea de razonamiento de un solo paso lógico.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan modos especiales (thinking mode, visión, audio) en la información proporcionada.

## Casos de uso

- Resolución automática de puzles lógicos de Knights and Knaves: el modelo está entrenado específicamente para deducir la identidad de 3 a 5 personajes a partir de sus afirmaciones, por lo que puede integrarse en generadores de acertijos o en plataformas educativas de lógica.
- Evaluación de técnicas de destilación y reescritura de datos: sirve como referencia para estudiar el efecto de Surprisal-Guided Rewriting sobre el rendimiento de un modelo pequeño en una tarea acotada.
- Generación de explicaciones paso a paso en problemas de lógica: útil en herramientas docentes que necesitan justificar cada deducción a partir de las pistas dadas.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 1,5B parámetros, puede ejecutarse en una sola GPU de consumo para experimentos de investigación sobre razonamiento.
- Filtrado y validación de datasets de lógica: puede usarse como modelo juez para comprobar la coherencia de soluciones generadas por otros sistemas en tareas de Knights and Knaves.
- Base para nuevos ajustes finos en dominios de razonamiento simbólico: su naturaleza compacta y su licencia Apache 2.0 facilitan reentrenamientos sobre datasets propios de lógica o matemáticas discretas.
- Investigación sobre calibración y alucinación en modelos pequeños: permite comparar el comportamiento del ajuste frente al base en tareas de razonamiento con respuesta verificable.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 60,3 |
| Knights and Knaves, 6-8 personas (accuracy) | 22,6 |
| MATH (accuracy) | 25,5 |
| IFEval (accuracy) | 35,9 |
| ARC-Challenge (accuracy) | 65,1 |
| MBPP (pass rate) | 38,3 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuración de evaluación, por lo que no es posible cuantificar la mejora atribuible al ajuste con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 4-6 GB en función de la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: en torno a 1,6 GB de pesos; en 4 bits, en torno a 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100). Para cuantizaciones de 4 bits puede caber en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas con 6 GB o más en fp16 y con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se confirman variantes GGUF para llama.cpp u Ollama, aunque al derivar de Qwen2.5-1.5B-Instruct es plausible su conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Astra-GPT-OSS | ~1,54B | No disponible (base: 32.768) | Knights and Knaves 3-5 personas | Apache 2.0 | Hugging Face (155 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-1.5B | ~1,54B | 32.768 tokens | Modelo base | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | ~3,1B | 32.768 tokens | Instrucciones generales | Apache 2.0 (Qwen license en algunas variantes) | Hugging Face |

La comparación directa de rendimiento con el base no es posible con los datos disponibles, ya que la model card no incluye las puntuaciones del Qwen2.5-1.5B-Instruct en los mismos benchmarks.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste está orientado a puzles de Knights and Knaves de 3 a 5 personas; el rendimiento cae drásticamente en puzles de 6 a 8 personas (22,6 % de precisión), lo que sugiere poca generalización fuera del rango de entrenamiento.
- Riesgo de sobreajuste al formato y estilo de las soluciones docentes reescritas con SGR, lo que puede degradar el rendimiento en tareas generales respecto al Qwen2.5-1.5B-Instruct original.
- Idiomas: la model card declara únicamente inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo de 1,5B parámetros, puede generar deducciones lógicamente inválidas o inventar información cuando el puzle excede su capacidad.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al derivar de Qwen2.5, puede heredar los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la idoneidad para tareas distintas de la especializada.
- No se confirman capacidades de tool calling ni de agente; no debe asumirse su disponibilidad sin validación previa.
- El repositorio tiene un tamaño de 9,3 GB, superior al esperado para un modelo de 1,5B en fp16 (~3,1 GB), probablemente por contener múltiples ramas de pesos (epoch-1, epoch-2 y pesos finales); conviene revisar qué rama se descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Astra-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: no disponible en la información proporcionada
- Paper o blog de Surprisal-Guided Rewriting: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
