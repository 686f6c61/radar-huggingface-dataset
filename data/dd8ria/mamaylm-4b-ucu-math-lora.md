# dd8ria/MamayLM-4B-ucu-math-lora

## Resumen

MamayLM-4B-ucu-math-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4B parametros de la familia Gemma 3. Lo desarrolla el usuario dd8ria en el contexto academico del curso UCU AI 2026 (HW4), y su proposito es resolver problemas matematicos de enunciado verbal (word problems) de quinto de primaria en ucraniano.

El modelo no responde directamente con el resultado numerico: genera un plan corto en ucraniano seguido de codigo Python que se ejecuta de forma separada, tomando la variable `answer` como prediccion final. Esta estrategia de "plan + codigo ejecutable" reduce errores aritmeticos frente a la generacion directa de la respuesta y se apoya en capacidades de tool-use.

La relevancia es acotada: se trata de un adaptador de investigacion para un benchmark educativo en ucraniano, con 0 descargas y 0 likes en el momento de la consulta. No obstante, documenta una tecnica reproducible (destilacion desde un profesor Qwen3-4B con rejection sampling y QLoRA sobre una sola T4) que puede interesar a quien trabaje en matematicas de bajo recurso o en idiomas poco representados. El repo del adaptador ocupa 0,2 GB; los pesos fusionados en 16 bits estan en un repo aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre modelo base |
| Parametros totales | 4B (heredados del base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento; pesos fusionados en 16-bit; cuantizaciones posteriores no disponibles |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador LoRA); pesos fusionados en 16-bit en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4B parametros. El entrenamiento usa Unsloth con QLoRA de 4 bits, rango r=16, alpha=16, learning rate 2e-4, 2 epocas, batch efectivo 4x4, longitud maxima 1024 tokens y calculo de perdida solo sobre las respuestas. Todo el ajuste se ejecuto en una unica GPU T4.

Los datos combinan 1205 ejemplos del split de entrenamiento de `train.csv` de la competicion (excluyendo validacion) y 2851 problemas sinteticos generados para 29 habilidades, con respuestas calculadas por el generador y descartando duplicados con los conjuntos de test y validacion. Las soluciones se destilaron desde Qwen/Qwen3-4B (sin modo thinking) con 4 muestras por problema a temperatura 0,7, aplicando rejection sampling: solo se conservaron soluciones cuyo codigo devuelve la respuesta correcta y cuyo plan esta en ucraniano. El total es de 4056 ejemplos sobre 4120 problemas. La innovacion principal es el formato de salida "plan corto + codigo Python" con ejecucion externa de la variable `answer`, que externaliza el calculo aritmetico al interprete.

## Capacidades

- Resolucion de problemas matematicos de enunciado verbal de nivel de quinto de primaria en ucraniano.
- Generacion de un plan de resolucion breve en ucraniano antes del codigo.
- Generacion de codigo Python ejecutable que calcula la respuesta en la variable `answer`.
- Uso de herramientas (tool-use) integrado en el flujo de inferencia, segun los tags del modelo.
- Capacidades generales heredadas del modelo base Gemma 3 4B (generacion de texto, instrucciones), no validadas especificamente para este adaptador.
- Capacidades multilingues: limitadas al ucraniano en el dominio de entrenamiento.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Evaluacion academica de razonamiento matematico: el modelo sirve como referencia reproducible para medir exactitud en problemas de primaria en ucraniano mediante el pipeline plan + codigo + ejecucion.
- Investigacion en destilacion de modelos pequenos: el flujo completo (profesor Qwen3-4B, rejection sampling, QLoRA en una T4) es replicable para otros dominios o idiomas de bajo recurso.
- Generacion de tutoria educativa: el plan en ucraniano puede mostrarse al alumno como explicacion paso a paso, mientras el codigo se ejecuta de forma aislada para verificar la respuesta.
- Benchmark de tool-use en matematicas: el formato de salida permite comparar estrategias (zero-shot, CoT, tool, few-shot) sobre el mismo conjunto de validacion.
- Prototipado de asistentes educativos en ucraniano: con 4B parametros y pesos fusionados en 16 bits, es viable en hardware modesto para pruebas internas.
- Generacion de datos sinteticos de problemas matematicos: el generador descrito (29 habilidades, respuestas calculadas) puede reutilizarse para ampliar datasets en ucraniano.
- Integracion en pipelines de evaluacion automatica: la respuesta se obtiene ejecutando codigo, lo que facilita la verificacion determinista frente a la comparacion de texto libre.

## Benchmarks y rendimiento

Resultados de validacion sobre un split estratificado fijo del 20% de `train.csv` (semilla 42), tal como publica el autor:

| Configuracion (MamayLM) | Exactitud de validacion |
|---|---|
| tool | 0,595 |
| zero_shot | 0,719 |
| cot | 0,820 |
| few_shot_cot | 0,833 |
| tool_few_shot | 0,912 |
| tool_few_shot_sc5 | 0,938 |
| ft_tool | 0,987 |
| ft_tool_sc5 | 0,997 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4B en 16 bits se situa en torno a 8-10 GB, y en cuantizacion 4-bit en torno a 3-4 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una unica T4; para inferencia son adecuadas T4, RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB en 16 bits o 4 GB en 4-bit, segun la estimacion anterior.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM, llama.cpp, Ollama o TGI tras convertir los pesos fusionados; no se documentan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-ucu-math-lora | 4B | no disponible | LoRA SFT matematicas ucraniano | gemma | Hugging Face (adaptador y pesos fusionados) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Base instructivo Gemma 3 | gemma | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | Modelo general con modo thinking, usado como profesor | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Dominio muy estrecho: solo problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese ambito no esta validado.
- Riesgo de alucinacion en el plan o en el codigo generado; la fiabilidad depende de la ejecucion externa y de la validacion del codigo antes de correrlo.
- La licencia gemma impone restricciones de uso comercial heredadas del modelo base; conviene revisar los terminos de Gemma antes de cualquier despliegue productivo.
- El adaptador tiene 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- El contexto maximo no esta documentado, lo que limita la planificacion de cargas con enunciados largos.
- El sesgo linguistico hacia el ucraniano puede degradar respuestas en otros idiomas.
- Los benchmarks publicados corresponden a un split interno del propio autor; no hay comparacion con modelos de referencia en el mismo conjunto de test.
- El codigo generado debe ejecutarse en un entorno aislado (sandbox) para evitar riesgos de seguridad.

## Enlaces

- Adaptador LoRA: https://huggingface.co/dd8ria/MamayLM-4B-ucu-math-lora
- Pesos fusionados en 16 bits: https://huggingface.co/dd8ria/MamayLM-4B-ucu-math
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
