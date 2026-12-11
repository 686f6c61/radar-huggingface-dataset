# jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api

## Resumen

Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct desarrollado por el usuario jfrancoboeta en el marco del proyecto academico CS6120 "Outdated AI Code Checker". El objetivo concreto es que el modelo prefiera APIs actuales de librerias Python frente a variantes obsoletas o eliminadas, como `datetime.utcnow`, `time.clock`, `DataFrame.append`, `np.in1d`, `collections.Container` o `Thread.isDaemon`. El entrenamiento combina DPO (Direct Preference Optimization) con LoRA sobre las capas lineales del modelo base.

La relevancia practica del modelo es acotada pero clara: los asistentes de codigo tienden a reproducir patrones obsoletos presentes en grandes volumenes de codigo historico, y este ajuste demuestra que un modelo de 1.500 millones de parametros puede corregir ese sesgo con un conjunto de preferencias relativamente pequeno (779 pares) y un coste de entrenamiento minimo (unos 15 minutos en una GPU de portatil RTX 5090). El resultado reportado por el autor es una reduccion de respuestas con APIs obsoletas del 7,2 % al 0 % en el conjunto de evaluacion, con un aumento de respuestas que pasan los tests del 37,0 % al 52,3 %.

Se trata de un modelo pequeno (1.543.714.304 parametros segun los pesos en safetensors, aproximadamente 3,1 GB de repositorio), pensado para generacion de texto y codigo en Python, con licencia Apache 2.0 heredada del modelo base. No es un modelo de proposito general ni compite en razonamiento o contexto largo con modelos frontera; es una especializacion narrow sobre un problema muy concreto de mantenimiento de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con DPO + LoRA sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | bf16 en el modelo merged; GGUF q8_0 publicado por el autor; el modelo base admite cuantizaciones habituales (q4, q5, q8) |
| Idiomas soportados | no disponibles en la model card; el modelo base Qwen2.5-Coder tiene soporte multilingue, pero no se documenta en esta ficha |
| Licencia | apache-2.0 (modelo base); datos de entrenamiento generados con Llama 3.1, sujetos a Llama 3.1 Community License |
| Formato de pesos | safetensors (transformers); GGUF q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parametros. Sobre el se aplico un ajuste fino con DPO (TRL `DPOTrainer`) y LoRA con r=16, alpha=32, aplicado a todas las capas lineales, beta 0.1, learning rate 5e-5, 2 epocas, batch efectivo 16 y precision bf16. El entrenamiento completo requirio aproximadamente 15 minutos en una unica RTX 5090 Laptop GPU.

Los datos de preferencia se construyeron de forma automatica: 39.000 respuestas generadas por Llama 3.1 8B Instruct (AWQ int4) a preguntas de AceCode, con prompts planos y prompts "nudged" que empujan hacia una libreria concreta (pandas, datetime, etc.). Cada respuesta se ejecuto contra los tests de la pregunta en un sandbox con Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15, y se etiqueto como CURRENT (pasa sin warnings), OUTDATED (warning de deprecacion o error de API eliminada) o BROKEN (descartada). Se filtraron etiquetas OUTDATED basadas en errores de APIs inventadas y se limito el par `utcnow` al 25 % del conjunto. El resultado fueron 779 pares (elegido = CURRENT, rechazado = OUTDATED para la misma pregunta), divididos por pregunta en 625 de entrenamiento, 90 de validacion y 64 de test. La precision de recompensa en validacion paso de 0,54 a 0,97 y la perdida de validacion de 0,69 a 0,12.

La innovacion tecnica no esta en la arquitectura sino en el pipeline de generacion de preferencias: el uso de un sandbox de ejecucion real con versiones modernas de librerias para etiquetar automaticamente respuestas obsoletas es un mecanismo replicable y barato para corregir sesgos de deprecacion en asistentes de codigo.

## Capacidades

- Generacion de codigo Python con preferencia por APIs actuales frente a variantes deprecadas o eliminadas en librerias como datetime, pandas, numpy, collections, threading y scikit-learn.
- Generacion de texto conversacional en formato instruct (heredado de Qwen2.5-Coder-1.5B-Instruct).
- Respuesta a prompts planos y a prompts con "nudge" que mencionan explicitamente una libreria.
- Correccion de codigo existente cuando el prompt nombra la API de reemplazo (benchmark de 35 casos reportado por el autor).
- Capacidades del modelo base Qwen2.5-Coder-1.5B-Instruct: generacion de codigo, explicacion de codigo y completado, aunque no se documentan en esta ficha.
- Soporte de tool calling / function calling: no documentado especificamente para este ajuste; heredado del modelo base en la medida en que este lo soporte.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas en la model card.
- Capacidades especiales: no se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Revision de codigo en CI/CD: el modelo puede integrarse como paso de linting semantico que detecta y sugiere reemplazos de APIs deprecadas en pull requests, usando su preferencia entrenada por APIs actuales en lugar de reglas estaticas fragiles.
- Migracion de bases de codigo legacy: dado un fragmento con `DataFrame.append`, `np.in1d` o `datetime.utcnow`, el modelo propone la version moderna (`pd.concat`, `np.isin`, `datetime.now(timezone.utc)`) con bajo coste computacional al ser un modelo de 1.500 millones de parametros.
- Asistente de autocompletado en IDE: su tamano permite ejecucion local en portatiles con GPU consumer, ofreciendo sugerencias que no reintroducen patrones obsoletos que otros asistentes copian del codigo historico.
- Generacion de tests y ejemplos de codigo actualizados: util para equipos que mantienen documentacion o tutoriales y necesitan que los snippets no usen APIs eliminadas.
- Formacion y evaluacion academica: el pipeline de generacion de preferencias con sandbox es un caso de estudio replicable para ensenar DPO, LoRA y evaluacion automatica de codigo.
- Filtrado de datasets de codigo: el modelo puede usarse como clasificador generativo para marcar respuestas obsoletas en corpus de instrucciones de codigo antes de usarlos en entrenamiento.
- Prototipado rapido de correctores de API especificos: el mismo pipeline (Llama 3.1 como generador, sandbox como etiquetador, DPO+LoRA como ajuste) se puede replicar para otras librerias o lenguajes.

## Benchmarks y rendimiento

Evaluacion del autor sobre 56 preguntas del split de test no vistas en entrenamiento, con prompts planos y 11 nudges, 2 muestras por prompt y mismas semillas para ambos modelos, etiquetadas por el sandbox (1.288 y 1.213 respuestas etiquetadas tras eliminar duplicados y respuestas sin codigo):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Respuestas OUTDATED | 93 (7,2 %) | 0 (0 %) |
| Respuestas CURRENT (pasan tests) | 476 (37,0 %) | 635 (52,3 %) |
| Respuestas BROKEN | 719 | 578 |
| Prompts planos, CURRENT | 62 | 63 |

Benchmark separado de correccion (35 casos en los que el prompt nombra la API de reemplazo):

| Modelo | Resultado |
|---|---|
| Qwen2.5-Coder-1.5B stock via Ollama q4 | 74,3 % limpio |
| Este modelo GGUF q8_0 via Ollama | 80,0 % limpio |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y cache KV; en la practica unos 4-6 GB segun longitud de contexto y batch.
- VRAM estimada en GGUF q8_0: alrededor de 1,7 GB de pesos; en q4, en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para q8_0 o q4 basta con GPUs de 4-6 GB o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, y en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF q8_0 publicado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face), vLLM como alternativa para el formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (2 epocas sobre 625 pares) se ejecuto en unos 15 minutos en una RTX 5090 Laptop GPU, lo que da una idea del orden de magnitud del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api) | 1,54 B | no disponible | Codigo Python con preferencia por APIs actuales | Apache 2.0 (datos con Llama 3.1 Community License) | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | no disponible en esta ficha | Asistente de codigo general | Apache 2.0 | Hugging Face, Ollama |
| Llama 3.1 8B Instruct (AWQ int4) | 8 B | no disponible en esta ficha | Asistente general; usado aqui como generador de preferencias | Llama 3.1 Community License | Hugging Face, Ollama |

La comparativa con modelos de proposito general no es directa: este ajuste esta especializado en un sesgo concreto (deprecaciones de API en Python) y no se ha evaluado en benchmarks generales de codigo o razonamiento. Frente al modelo base, la diferencia medible es la eliminacion de respuestas OUTDATED en el conjunto de test (7,2 % a 0 %) y el aumento de respuestas que pasan tests (37,0 % a 52,3 %).

## Limitaciones y advertencias

- El conjunto de test contiene preguntas nuevas, pero las familias de APIs deprecadas y los prompts nudge son los mismos que en entrenamiento: la evaluacion demuestra que el modelo desaprende deprecaciones conocidas, no que detecte deprecaciones nuevas.
- El propio autor advierte que el benchmark de correccion (80 % limpio) no mejora sustancialmente respecto al modelo base en q4 (74,3 %), por lo que la ventaja es modesta cuando el prompt ya nombra la API de reemplazo.
- El modelo base Qwen2.5-Coder-1.5B-Instruct tiene 1.500 millones de parametros, con las limitaciones de razonamiento, contexto y conocimiento general propias de ese tamano.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede inventar APIs o firmas de funciones; el ajuste DPO reduce la preferencia por APIs obsoletas pero no garantiza correccion sintactica ni semantica.
- Sesgos conocidos: no documentados en la model card; el sesgo mas evidente es el sesgo de deprecacion que el ajuste intenta corregir, y el sesgo hacia las librerias y versiones concretas usadas en el sandbox (Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9, torch 2.15).
- Restricciones de licencia: el modelo base es Apache 2.0, pero los datos de preferencia se generaron con Llama 3.1 8B Instruct y estan sujetos a la Llama 3.1 Community License; conviene revisar esa licencia antes de uso comercial si se redistribuyen los datos o derivados.
- Idiomas soportados no documentados: no se puede asumir soporte multilingue mas alla de lo que el modelo base ofrezca.
- Longitud de contexto no documentada en la model card; debe consultarse la del modelo base antes de usarlo en produccion con prompts largos.
- El repositorio tiene pocas descargas (74) y cero likes en el momento de la consulta, lo que indica poca validacion externa independiente.
- El nombre del modelo incluye "Llama-distilled" por el generador de datos, no porque la arquitectura sea Llama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api
- Adaptador LoRA: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora
- GGUF q8_0 para Ollama / llama.cpp: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del proyecto CS6120 "Outdated AI Code Checker": https://github.com/ScottBiggs2/NLP-Class-Project
