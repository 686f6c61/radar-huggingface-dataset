# lugman/Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1

## Resumen

Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones fueron generadas por un modelo profesor (gpt-oss-120b) y posteriormente reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por una instrucción elaborada con Claude Fable 5.2. El objetivo de SGR es acercar el estilo de las soluciones del profesor a lo que el propio modelo estudiante escribiría, reduciendo la discrepancia distribucional entre la salida del profesor y la del alumno durante el ajuste.

Se trata de un modelo de nicho, con arquitectura transformer densa de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), pensado para investigación en destilación y razonamiento simbólico más que para uso general en producción. Su relevancia radica en que documenta un pipeline completo de generación de datos sintéticos con reescritura guiada por sorpresa y evalúa su efecto en benchmarks de razonamiento lógico y matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el ajuste no documenta cambios) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; al ser un modelo transformers estandar es compatible con cuantizacion via GPTQ, AWQ, GGUF, etc., aunque el autor no las publica) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención de tipo causal estándar, normalización RMSNorm y RoPE para codificación posicional. El ajuste fino es un SFT sobre 3.000 ejemplos del dataset `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `sgr-fable-run1`, con semilla de entrenamiento 3407 y tres épocas. El repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos intermedios tras la primera y la segunda época.

La innovación metodológica es el Surprisal-Guided Rewriting (SGR): las soluciones del profesor (gpt-oss-120b) se reescriben bajo una instrucción diseñada con Claude Fable 5.2 para minimizar la sorpresa que esas soluciones generan en el modelo estudiante. En la práctica, esto produce datos de entrenamiento con una distribución más próxima a la del alumno, lo que reduce el desajuste entre el estilo del profesor y la capacidad del estudiante de reproducirlo. No se documenta el uso de RLHF ni DPO, ni el número total de tokens de entrenamiento más allá de los 3.000 ejemplos.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento deductivo especializado en puzles de caballeros y escuderos de 3 a 5 personas, con una precisión media del 76,6 % en tres ejecuciones de evaluación.
- Razonamiento matemático básico (31,7 % en MATH) y resolución de problemas de código sencillos (40,6 % de pass rate en MBPP).
- Seguimiento de instrucciones limitado (34,1 % en IFEval), por debajo de lo esperable en el modelo base.
- Soporte de tool calling y function calling: no documentado específicamente para este ajuste; el modelo base lo soporta, pero el SFT puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el entrenamiento se centra en un único tipo de tarea.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve como caso de estudio para evaluar si la reescritura guiada por sorpresa (SGR) mejora la transferencia de un profesor grande (gpt-oss-120b) a un alumno pequeño (1,5B) en tareas de razonamiento lógico.
- Evaluación de pipelines de datos sintéticos: permite comparar la calidad de soluciones generadas por profesor frente a soluciones reescritas con SGR, usando los puzles de caballeros y escuderos como banco de pruebas controlado.
- Generación de explicaciones paso a paso en problemas de lógica proposicional: el modelo puede producir cadenas de razonamiento para puzles de 3 a 5 personas, útil como generador de datos de entrenamiento para modelos mayores.
- Benchmark de razonamiento simbólico: se puede integrar en suites de evaluación que midan la degradación de capacidades generales (MATH, IFEval, ARC) tras un SFT muy especializado.
- Prototipado educativo: con 1,5B parámetros y licencia Apache 2.0, es viable desplegarlo en entornos docentes para ilustrar técnicas de ajuste fino y evaluación de sesgos de profesor.
- Análisis de generalización fuera de distribución: la caída del 76,6 % al 37,3 % al pasar de puzles de 3-5 a 6-8 personas lo convierte en un caso útil para estudiar cómo los modelos pequeños sobreajustan a la longitud de la tarea.
- Despliegue en hardware modesto para experimentación: al ser un modelo de 1,5B en safetensors, cabe en GPUs de consumo con cuantización, lo que facilita reproducir los experimentos del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Knights and Knaves, 3-5 personas | Accuracy | 76,6 |
| Knights and Knaves, 6-8 personas | Accuracy | 37,3 |
| MATH | Accuracy | 31,7 |
| IFEval | Accuracy | 34,1 |
| ARC-Challenge | Accuracy | 58,5 |
| MBPP | Pass rate | 40,6 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en los mismos benchmarks dentro de la información disponible, por lo que no es posible cuantificar la ganancia o pérdida atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos (1,543 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- Cuantización a 8 bits: alrededor de 1,6 GB de pesos; a 4 bits: alrededor de 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto corto (RTX 3060 Ti, RTX 4060, RTX 3070). Para mayor throughput, A10G, L4 o A100. Cabe holgadamente en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4070.
- Despliegue: compatible con transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente con vLLM y llama.cpp tras conversión a GGUF, aunque el autor no publica artefactos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Para un modelo de 1,5B en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo con vLLM, pero es una estimación general no verificada para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1 | 1,54B | No disponible | Apache 2.0 | Puzles Knights and Knaves (SFT) | Hugging Face, 254 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | 32.768 tokens (documentado por Qwen) | Apache 2.0 | Instrucciones generales, multilingüe | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (documentado por Qwen) | Apache 2.0 | Modelo base preentrenado | Hugging Face |
| Meta Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Instrucciones generales, multilingüe | Hugging Face |

La comparación directa con el modelo base es la más relevante: este ajuste sacrifica capacidades generales (IFEval 34,1 %, MATH 31,7 %) a cambio de un rendimiento alto en una tarea concreta (76,6 % en puzles de 3-5 personas). No se dispone de datos de benchmarks del modelo base en la información proporcionada para cuantificar el intercambio.

## Limitaciones y advertencias

- Fuerte sobreajuste a la tarea: la precisión cae del 76,6 % en puzles de 3-5 personas al 37,3 % en puzles de 6-8, lo que indica poca generalización más allá de la longitud vista en entrenamiento.
- Degradación de capacidades generales: los resultados en IFEval (34,1 %) y MATH (31,7 %) sugieren que el SFT especializado ha erosionado el seguimiento de instrucciones y el razonamiento matemático del modelo base.
- Idioma: solo se declara inglés; no hay evidencia de comportamiento fiable en castellano u otros idiomas.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base y de los datos sintéticos generados por gpt-oss-120b y reescritos con Claude Fable 5.2.
- Riesgo de alucinación: alto en tareas fuera del dominio de puzles lógicos, dado el ajuste estrecho y el tamaño reducido del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como experimento de investigación.
- Datos de entrenamiento sintéticos: la calidad depende del profesor (gpt-oss-120b) y del pipeline de reescritura, no verificados de forma independiente.
- No se publican artefactos cuantizados (GGUF, GPTQ, AWQ) ni resultados de latencia, lo que complica su uso directo en producción.
- El repositorio ocupa 9,3 GB, probablemente por incluir múltiples ramas de épocas; conviene revisar qué rama se descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
