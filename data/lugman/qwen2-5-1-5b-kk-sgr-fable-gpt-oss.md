# lugman/Qwen2.5-1.5B-KK-SGR-Fable-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-Fable-GPT-OSS es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman, orientado especificamente a la resolucion de acertijos logicos del tipo "caballeros y escuderos" (knights and knaves). El modelo parte de la base instructiva de 1.500 millones de parametros de Qwen y se entrena sobre 3.000 puzzles de 3 a 5 personas cuyas soluciones docente fueron reescritas por gpt-oss-120b bajo una instruccion afinada por Claude Fable 5.2 mediante Surprisal-Guided Rewriting (SGR), una tecnica que acerca las reescrituras al estilo que el propio estudiante base generaria.

La relevancia de este modelo es acotada y experimental: no busca competir en capacidades generales, sino demostrar el efecto de una estrategia concreta de destilacion de datos sobre una tarea de razonamiento logico muy delimitada. Con 1.543.714.304 parametros reales en safetensors y una licencia Apache 2.0, es un artefacto de investigacion reproducible (semilla de entrenamiento 3407) mas que un modelo de proposito general.

El modelo se distribuye en formato transformers con pesos safetensors, un repositorio de 9,3 GB (que incluye multiples ramas de epochs) y solo declara soporte para ingles. Su tamano compacto permite ejecutarlo en hardware de consumo, lo que lo hace util para experimentar con tecnicas de reescritura de datos y evaluacion de razonamiento logico a pequena escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, un modelo denso de aproximadamente 1.500 millones de parametros con atencion causal estandar y sin componentes MoE ni SSM. No se documentan cambios arquitectonicos respecto al modelo base: el ajuste es exclusivamente de pesos mediante fine-tuning supervisado sobre el dataset indicado.

El entrenamiento se realizo sobre 3.000 puzzles de caballeros y escuderos con 3 a 5 personas. Las soluciones del profesor (gpt-oss-120b) fueron reescritas bajo una instruccion afinada por Claude Fable 5.2 aplicando Surprisal-Guided Rewriting (SGR), una tecnica que selecciona o modifica las reescrituras para que se aproximen a la distribucion que el propio estudiante base produciria, reduciendo la discrepancia entre datos docente y capacidad del alumno. Se ejecutaron tres epochs, con ramas `epoch-1` y `epoch-2` que contienen los pesos tras la primera y segunda epoch. La semilla de entrenamiento fue 3407. No se documenta el uso de RLHF, DPO ni datos adicionales fuera del dataset de reescrituras.

## Capacidades

- Generacion de texto y respuesta conversacional, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento logico deductivo en acertijos de caballeros y escuderos de 3 a 5 personas, con precision reportada del 76,6 %.
- Razonamiento en acertijos mas grandes (6-8 personas), con precision del 37,3 %.
- Resolucion de problemas matematicos de nivel MATH, con precision del 31,7 %.
- Seguimiento de instrucciones formato IFEval, con precision del 34,1 %.
- Razonamiento cientifico en ARC-Challenge, con precision del 58,5 %.
- Generacion de codigo en MBPP, con tasa de acierto del 40,6 %.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; el modelo base soporta conversacion multi-turno, pero no hay evidencia de rendimiento agentico.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de destilacion de datos: el modelo sirve como banco de pruebas para medir el impacto de Surprisal-Guided Rewriting frente a reescrituras convencionales en una tarea de razonamiento acotada, comparando las ramas epoch-1 y epoch-2.
- Investigacion en razonamiento logico: permite estudiar como un modelo de 1.500 millones de parametros generaliza en puzzles de caballeros y escuderos de distinto tamano (3-5 frente a 6-8 personas), con una brecha de precision documentada del 76,6 % al 37,3 %.
- Generacion de datos sinteticos de razonamiento: puede emplearse para producir cadenas de razonamiento en puzzles logicos que luego se filtren o se usen como material de entrenamiento en modelos mayores.
- Prototipado de asistentes educativos: en entornos de ensenanza de logica proposicional, el modelo puede resolver y explicar puzzles de 3 a 5 personas con una tasa de acierto razonable, siempre con supervision humana.
- Despliegue en hardware de consumo: con 1.543 millones de parametros, cabe en GPUs de gama media y permite experimentar con fine-tuning adicional o evaluacion local sin infraestructura dedicada.
- Reproduccion de experimentos: la semilla fija (3407), el dataset publico y las ramas por epoch permiten reproducir y auditar el pipeline de entrenamiento en un entorno controlado.
- Benchmark de razonamiento en pipelines de evaluacion: puede integrarse como modelo de referencia de baja latencia para comparar tecnicas de prompting o de reescritura de datos en tareas logicas.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje, segun la model card:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 76,6 |
| Knights and Knaves, 6-8 personas (accuracy) | 37,3 |
| MATH (accuracy) | 31,7 |
| IFEval (accuracy) | 34,1 |
| ARC-Challenge (accuracy) | 58,5 |
| MBPP (pass rate) | 40,6 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma tabla, por lo que no es posible cuantificar la mejora atribuible al ajuste fino con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, en torno a 0,8-1 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 no son necesarias para este tamano, pero permitirian mayor throughput en lote.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes; tambien en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama son viables tecnicamente pero no se han publicado conversiones GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Fable-GPT-OSS | 1.543.714.304 | no disponible | apache-2.0 | Ajuste fino en puzzles knights-and-knaves | Hugging Face (219 descargas) |
| Qwen2.5-1.5B-Instruct | ~1.500 millones | 32.768 tokens (segun documentacion de Qwen) | apache-2.0 | Instructivo general | Hugging Face |
| Qwen2.5-1.5B (base) | ~1.500 millones | 32.768 tokens (segun documentacion de Qwen) | apache-2.0 | Modelo base preentrenado | Hugging Face |

La comparativa se limita a la familia Qwen2.5-1.5B porque la informacion proporcionada no incluye otros modelos especializados en knights-and-knaves con los que contrastar. No se dispone de resultados de benchmarks del modelo base en la misma tabla para cuantificar la mejora.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino esta disenado para puzzles de caballeros y escuderos; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Brecha de generalizacion: la precision cae del 76,6 % en puzzles de 3-5 personas al 37,3 % en puzzles de 6-8 personas, lo que indica poca robustez ante mayor complejidad.
- Riesgo de alucinacion: como todo modelo generativo de 1.500 millones de parametros, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas logicos con muchas variables.
- Idiomas: solo se declara soporte para ingles; el uso en castellano no esta validado y probablemente degrade la calidad.
- Datos de entrenamiento limitados: 3.000 puzzles es un corpus pequeno, lo que puede provocar sobreajuste a los patrones especificos del dataset y escasa diversidad de estilos de enunciado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene verificar las condiciones del dataset de reescrituras.
- Falta de documentacion: no se detallan hiperparametros de entrenamiento, composicion exacta del dataset, contexto maximo efectivo ni evaluaciones independientes, lo que limita la reproducibilidad completa.
- Uso en produccion: no recomendado como modelo de proposito general sin validacion previa; su valor es principalmente experimental y de investigacion.
- Ausencia de cuantizaciones oficiales: no hay GGUF ni AWQ publicados, lo que obliga a generarlas manualmente si se quiere desplegar en entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
