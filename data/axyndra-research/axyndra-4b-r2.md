# Axyndra-Research/Axyndra-4B-R2

## Resumen

Axyndra-4B-R2 es un modelo de lenguaje de 4.022 millones de parametros (4.022.468.096 segun los metadatos del Hub) desarrollado por Axyndra Research como un ajuste fino (finetune) del modelo Qwen/Qwen3-4B. Esta orientado a razonamiento matematico, resolucion de problemas de competicion y generacion de codigo, con soporte explicito de modo de razonamiento mediante etiquetas think.

El modelo se construye combinando tres tecnicas: ajuste fino catalizado continuo (Continual Catalyzed Finetuning, arXiv:2612.34081), aprendizaje por refuerzo con recompensa verificable y presupuesto de pensamiento adaptativo (RLVR con GRPO y DAPO), y souping lineal en el espacio de pesos (mezcla 0.5 x R2-Cat-L050 + 0.5 x R2-CatRLVR sobre un ancestro comun Axyndra-4B-R1-Catalyzed). Segun el autor, el entrenamiento completo se realizo en hardware de consumo (RTX 4090 y RTX 3090) sin gasto en la nube.

Su relevancia radica en que, con solo 4.000 millones de parametros, reporta resultados competitivos en MATH-500 (85,2 %) y AMC 2023 (85,0 %) en modo 8K, superando segun el autor al Qwen3-4B base y al Qwen3-14B base en el agregado de matematicas de competicion. Esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen/Qwen3-4B (no se detalla la configuracion interna) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks se evaluan con ventanas de 4.096 y 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo publica safetensors en BF16; la cuantizacion a GGUF/AWQ no se menciona) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de un transformer denso heredada de Qwen/Qwen3-4B, con 4.022 millones de parametros y sin mezcla de expertos (no hay parametros activos diferenciales). El modelo es un finetune del checkpoint base Qwen3-4B, por lo que conserva su tokenizador, su familia de arquitectura y la interfaz de transformers.

El entrenamiento consta de tres componentes segun la model card: primero, un ajuste fino catalizado continuo (definido en arXiv:2612.34081) sobre datos de razonamiento; segundo, RLVR con presupuesto de pensamiento adaptativo usando GRPO y DAPO sobre conjuntos de datos de refuerzo verificado; y tercero, un model soup lineal que combina dos ramas (R2-Cat-L050 y R2-CatRLVR) al 50 % de peso cada una, ambas derivadas del mismo ancestro Axyndra-4B-R1-Catalyzed. Los conjuntos de datos declarados son nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y aimar00/OpenFrontier-10K. El autor reporta una deriva de KL 5,0 veces menor que con SFT estandar. No se indica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activable (etiquetas think) y un modo de respuesta estricta posterior a dichas etiquetas.
- Razonamiento matematico avanzado: aritmetica, algebra, geometria y problemas de competicion tipo AIME, AMC y HMMT.
- Razonamiento cientifico de nivel graduado (evaluado en GPQA Diamond).
- Generacion de codigo y resolucion de problemas de programacion (HumanEval+ y MBPP+).
- Seguimiento de instrucciones con restricciones formales (evaluado en IFEval, con metricas de prompt e instruccion).
- Conversacion multi-turno (la model card incluye la etiqueta conversational).
- No se declaran capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Tutoria de matematicas de nivel bachillerato y competicion: el modelo puede generar explicaciones paso a paso en modo thinking para resolver problemas de algebra, geometria y combinatoria, aprovechando su precision reportada del 85 % en MATH-500 y el 85 % en AMC 2023.
- Asistente de resolucion de problemas en plataformas educativas: integrado via transformers o TGI para responder consultas con ventanas de 4K a 8K tokens, el modelo mantiene una cadena de razonamiento larga antes de dar la respuesta final.
- Generacion de codigo asistida en editores y pipelines: con un 73,17 % en HumanEval+ y un 74,87 % en MBPP+ en modo 8K y 4K respectivamente, es apto para autocompletado, generacion de funciones y correccion de fragmentos de codigo.
- Evaluacion interna de modelos como modelo de referencia barato: al ser Apache 2.0 y caber en GPU de consumo, sirve como linea base en tareas de razonamiento y codigo dentro de experimentos academicos o de investigacion aplicada.
- Procesamiento de enunciados cientificos de nivel graduado: su 42,93 % en GPQA Diamond (modo 8K) lo hace util para prototipos de asistencia en ciencias experimentales y fisica avanzada, con supervision humana.
- Automatizacion de tareas de analisis con restricciones formales de formato: su 75,05 % en IFEval (prompt) y 82,01 % (instruccion) permite usarlo en generacion de informes estructurados y salidas con formato controlado.
- Despliegue de bajo coste en entornos sin nube: por su tamano de 4B y formato safetensors, puede ejecutarse en una sola GPU consumer para pruebas de concepto o desarrollo local.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| MATH-500 | 8192 tokens | Accuracy | 85,2 % |
| MATH-500 | 4096 tokens | Accuracy | 81,6 % |
| AIME 2024 | 8192 tokens | Accuracy | 46,7 % |
| AIME 2025 | 8192 tokens | Accuracy | 26,7 % |
| AMC 2023 | 8192 tokens | Accuracy | 85,0 % |
| GPQA Diamond | 8192 tokens | Accuracy | 42,93 % |
| HMMT Feb 2025 | 8192 tokens | Accuracy | 20,0 % |
| HumanEval+ | 8192 tokens | Accuracy | 73,17 % |
| MBPP+ | 4096 tokens | Accuracy | 74,87 % |
| IFEval | 4096 tokens | Prompt-Strict Accuracy | 75,05 % |
| WikiText-2 | 16384 tokens | Perplexity | 18,51 |

El autor reporta ademas un agregado de matematicas de competicion de 933/1200 (77,8 %) sumando configuraciones de 4.096 y 8.192 tokens, y un Tier 1 Frontier emparejado de 494/770 (64,16 %) frente a 468/770 (60,78 %) del Qwen3-4B base, con una mejora de 1,61x en tiempo de reloj y un 32,7 % menos de tokens de salida. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- En BF16 (formato de los safetensors del repo), el modelo de 4.022 M de parametros requiere aproximadamente 8 GB de VRAM para los pesos; el repositorio ocupa 8,1 GB.
- Cabe en GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB puede ejecutar el modelo en BF16 o cuantizado (en FP16/INT8/INT4 la huella baja de los ~8 GB a ~4 GB o menos, aunque estos formatos no se proporcionan en el repo).
- Para despliegue en produccion con procesamiento por lotes se recomiendan GPUs profesionales (A100, H100) o configuraciones de una o dos RTX 4090; no se especifican throughput ni latencia.
- Opciones de despliegue: transformers y TGI (esta declarada la etiqueta text-generation-inference y compatibilidad con endpoints); otras herramientas (vLLM, llama.cpp, Ollama) no se mencionan, aunque el autor cita evaluaciones con vLLM en BF16.
- El entrenamiento se realizo, segun el autor, en RTX 4090 y RTX 3090; no se indica hardware minimo para inferencia en servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (matematicas/razonamiento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra-4B-R2 | 4,022 B | No disponible (benchmarks a 4K y 8K) | MATH-500 85,2 % (8K), AMC 2023 85,0 %, GPQA Diamond 42,93 % | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen3-4B (base declarado por el autor) | 4 B | No disponible | Resultado agregado declarado: 468/770 (60,78 %) vs 494/770 (64,16 %) | No disponible | Hugging Face |
| Qwen3-14B (base declarado por el autor) | 14 B | No disponible | Resultado agregado declarado: 768 puntos vs 933 de Axyndra-4B-R2 | No disponible | Hugging Face |
| Axyndra-4B-R1 | No disponible | No disponible | Agregado declarado: 908 vs 933 | No disponible | Hugging Face (repo de Axyndra Research) |

La comparativa se basa exclusivamente en cifras declaradas por el autor del modelo; no se ha obtenido verificacion independiente.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas, incluido el espanol, no esta documentado y probablemente sea inferior.
- Los resultados de los benchmarks son datos declarados por el autor y marcados como no verificados en el model-index; deben considerarse como orientativos hasta disponer de evaluaciones independientes.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad; como modelo de razonamiento, puede producir cadenas de pensamiento plausibles con conclusiones erroneas en tareas de alto riesgo.
- La arquitectura y la configuracion interna (numero de capas, atencion, tokenizador) no se detallan en la informacion proporcionada; para produccion se recomendaria consultar el config.json del repositorio.
- El modo de razonamiento requiere respetar la convencion de etiquetas think; aunque el autor usa evaluacion "strict post-tag", la model card no garantiza que el modelo siempre emita dichas etiquetas correctamente.
- Aunque la licencia Apache 2.0 permite uso comercial y modificacion, el modelo hereda las limitaciones de su base Qwen3-4B y el idioma de entrenamiento esta restringido al ingles.
- El modelo no declara soporte de tool calling, agentes ni vision; no debe usarse en esos escenarios sin validacion adicional.
- Las cifras de aceleracion (1,61x) y reduccion de tokens (32,7 %) son mediciones del autor en vLLM BF16 con una semilla concreta (20261224) y una configuracion de evaluacion especifica, por lo que no son extrapolables a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R2
- Paper declarado (DOI): https://doi.org/10.5281/zenodo.25613747
- arXiv:2612.34081 (referencia de Continual Catalyzed Finetuning, citada en la model card; no se proporciona URL)
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset open-r1/Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset aimar00/OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
