# lugman/Llama-3.2-1B-MuSiQue-SGR-Opus-DeepSeek

## Resumen

Llama-3.2-1B-MuSiQue-SGR-Opus-DeepSeek es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El objetivo declarado es mejorar el razonamiento multi-salto sobre el conjunto de datos MuSiQue, que plantea preguntas cuya respuesta exige encadenar entre dos y tres saltos de inferencia sobre varios documentos. Para ello se entrenó sobre 2.000 preguntas de MuSiQue cuyas soluciones de un profesor (teacher) fueron reescritas por DeepSeek v4.1 Flash siguiendo una instrucción afinada por Claude Opus 5.5 con una técnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que produciría el propio modelo estudiante.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 1B, con 1.235.814.400 parámetros reales según los pesos en safetensors, y está pensado exclusivamente para generación de texto en inglés. Su relevancia es acotada: se trata de un experimento de investigación sobre destilación y reescritura guiada por sorpresa en modelos pequeños, no de un modelo de propósito general. La licencia es llama3.2, heredada del modelo base.

El ajuste se realizó durante tres épocas con semilla 3407, y el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios. El tamaño del repositorio es de 7,4 GB, lo que sugiere que contiene múltiples conjuntos de pesos además del checkpoint principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B, 128k tokens segun la familia, pero no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 1B Instruct: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni componentes SSM. El ajuste fino se realizó sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos, utilizando soluciones de profesor reescritas por DeepSeek v4.1 Flash. La innovación metodológica declarada es Surprisal-Guided Rewriting (SGR): una instrucción afinada por Claude Opus 5.5 que guía la reescritura de las soluciones del profesor para reducir la discrepancia de sorpresa respecto a lo que el propio modelo estudiante generaría, acercando la distribución del texto de entrenamiento a la del alumno.

El entrenamiento se ejecutó durante tres épocas con semilla 3407; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset más allá de las 2.000 preguntas de MuSiQue, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se especifican técnicas de decodificación especulativa ni variantes de atención.

## Capacidades

- Generacion de texto en ingles con estilo conversacional e instructivo, heredado del modelo base Llama 3.2 1B Instruct.
- Razonamiento multi-salto: el ajuste esta orientado especificamente a preguntas de MuSiQue con 2 y 3 saltos de inferencia.
- Respuesta a preguntas (QA) sobre documentos encadenados, con enfasis en la recuperacion y combinacion de evidencia dispersa.
- Razonamiento matematico basico: el benchmark MATH reporta 9,3 % de precision, lo que indica capacidad limitada.
- Seguimiento de instrucciones: IFEval reporta 40,1 % de precision.
- Generacion de codigo basica: MBPP reporta 24,6 % de pass rate.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del multi-hop de QA.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion sobre destilacion y reescritura guiada por sorpresa: el modelo sirve como banco de pruebas para estudiar si Surprisal-Guided Rewriting mejora la transferencia de conocimiento de un profesor grande (DeepSeek v4.1 Flash) a un estudiante pequeno (Llama 3.2 1B). Se usaria comparando sus resultados en MuSiQue frente al modelo base sin ajustar.
- Evaluacion de razonamiento multi-salto en modelos pequenos: util para medir hasta que punto un modelo de 1,2 mil millones de parametros puede encadenar dos o tres saltos de inferencia sobre documentos, con F1 de 42,9 y exact match de 35,3 como referencia.
- Prototipado de sistemas de QA sobre corpus documentales: en entornos de investigacion donde se quiera un modelo ligero que combine evidencia de varios pasajes, aunque con la advertencia de que su exact match es moderado.
- Generacion de respuestas encadenadas en pipelines de recuperacion aumentada (RAG): el ajuste en MuSiQue lo hace adecuado para experimentar con la fase de sintesis multi-documento, siempre que el corpus y las preguntas esten en ingles.
- Educacion e investigacion academica: analisis de como la reescritura de datos de entrenamiento afecta al rendimiento en benchmarks de razonamiento, comparando las ramas `epoch-1` y `epoch-2` para estudiar el efecto del numero de epocas.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de 1,2 mil millones de parametros, puede ejecutarse en GPU de consumo para pruebas de concepto de QA multi-salto, aunque con las limitaciones de calidad descritas.

## Benchmarks y rendimiento

Resultados publicados en la model card, media de tres ejecuciones de evaluacion, en porcentaje:

| Benchmark | Resultado |
|---|---|
| MuSiQue (F1) | 42,9 |
| MuSiQue (exact match) | 35,3 |
| MATH (accuracy) | 9,3 |
| IFEval (accuracy) | 40,1 |
| ARC-Challenge (accuracy) | 38,2 |
| MBPP (pass rate) | 24,6 |

No se proporcionan en la informacion disponible resultados de modelos comparables en los mismos benchmarks, por lo que no se incluye tabla comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 1.235.814.400 parametros, en precision bf16/fp16 requiere aproximadamente 2,5 GB solo para los pesos, mas memoria para el KV cache y activaciones; en cuantizacion de 8 bits rondaria 1,3 GB y en 4 bits unos 0,7 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas en bf16, y en GPUs integradas o de gama baja si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente en el repositorio) y endpoints compatibles; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MuSiQue (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-Opus-DeepSeek | 1,2 B | No disponible | 42,9 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1,2 B | 128k (familia) | No disponible | llama3.2 | Hugging Face |
| Otros fine-tunes de Llama 3.2 1B para QA multi-salto | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de alternativas comparables, por lo que la comparativa se limita al modelo base y a una categoria generica de fine-tunes sin datos numericos.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado y probablemente degrade el rendimiento.
- Riesgo de alucinacion elevado en razonamiento multi-salto: con un exact match de 35,3 en MuSiQue, mas de la mitad de las respuestas exactas no coinciden con la referencia, lo que exige validacion en produccion.
- Rendimiento bajo en matematicas (9,3 % en MATH) y en generacion de codigo (24,6 % en MBPP), lo que desaconseja su uso para tareas cuantitativas o de programacion.
- Seguimiento de instrucciones moderado (40,1 % en IFEval): puede ignorar restricciones de formato o contenido en prompts complejos.
- El ajuste se realizo sobre solo 2.000 preguntas de un unico dataset (MuSiQue), lo que puede provocar sobreajuste a ese dominio y escasa generalizacion.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion; debe revisarse antes de un despliegue comercial.
- El repositorio incluye multiples ramas (`epoch-1`, `epoch-2`) y un tamano de 7,4 GB, por lo que conviene verificar que checkpoint se esta cargando.
- No se documentan cuantizaciones oficiales ni soporte para llama.cpp u Ollama, lo que limita el despliegue en entornos sin transformers o TGI.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; se heredan los sesgos del modelo base y del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-Opus-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset MuSiQue (referencia del benchmark): no disponible en la informacion proporcionada
- Paper de Surprisal-Guided Rewriting: no disponible en la informacion proporcionada
