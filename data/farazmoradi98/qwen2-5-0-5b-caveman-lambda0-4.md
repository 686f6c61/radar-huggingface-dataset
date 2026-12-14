# farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4

## Resumen

qwen2.5-0.5b-caveman-lambda0.4 es un checkpoint de investigacion derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario farazmoradi98. Forma parte de una serie de seis modelos que estudian la compresion de cadenas de razonamiento (chain-of-thought) en notas telegraficas estilo "cavernicola", controlando el grado de compresion mediante un unico hiperparametro lambda. Este checkpoint concreto corresponde al paso 600 de entrenamiento, con lambda = 0.4.

El modelo se entrena en dos fases de GRPO (Group Relative Policy Optimization) con ajuste fino completo. La primera fase aplica GRPO estandar sobre GSM8K con recompensa binaria por acierto. La segunda introduce un termino de penalizacion sobre la fraccion de palabras de relleno en el razonamiento, con lambda escalado linealmente de 0 a 0.5 a lo largo de 750 pasos. El resultado es un modelo de 494 millones de parametros que resuelve problemas aritmeticos de primaria con razonamientos notablemente mas concisos que el modelo base.

Su relevancia es fundamentalmente metodologica: demuestra que es posible reducir la verbosidad del razonamiento matematico mediante RL con una penalizacion lexica sencilla, manteniendo una precision razonable (53,1% en GSM8K) con solo 236 tokens medios de generacion. No obstante, se trata de un checkpoint de investigacion, no de un modelo para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 494 millones de parametros con atencion por grupos de consultas (GQA) y las innovaciones propias de la familia Qwen2.5. Sobre esta base se aplica un ajuste fino completo (no LoRA) mediante GRPO en dos etapas. La primera etapa replica el entrenamiento de farazmoradi98/qwen2.5-0.5b-grpo-gsm8k, con recompensa igual a la correccion de la respuesta final sobre el conjunto de entrenamiento de GSM8K.

La segunda etapa, que produce este checkpoint, anade un termino de recompensa compuesto: recompensa = correcto - lambda * relleno, donde "relleno" es la fraccion de palabras del razonamiento que son palabras de enlace o relleno (se eliminan los comandos LaTeX; los numeros y simbolos no cuentan como palabras). El dataset de esta fase combina GSM8K con los niveles 1 a 3 de MATH. Lambda se incrementa linealmente de 0 a 0.5 durante 750 pasos, y este checkpoint corresponde al paso 600 (lambda = 0.4). La innovacion tecnica principal es, por tanto, el uso de una penalizacion lexica simple y explicable como senal de RL para comprimir la cadena de pensamiento, sin modificar la arquitectura ni requerir un modelo juez.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matematico sobre problemas aritmeticos de tipo GSM8K y niveles 1 a 3 de MATH.
- Produccion de cadenas de razonamiento comprimidas, con bajo porcentaje de palabras de relleno (media de 0.22 en GSM8K).
- Formato de respuesta estructurado con resultado final en \boxed{}.
- Capacidad de seguir el formato de prompt especificado (un turno de usuario con la plantilla de chat y la instruccion de resolver el problema).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de la resolucion de un problema individual.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Investigacion sobre compresion de chain-of-thought: sirve como punto de comparacion dentro de la serie de checkpoints (lambda 0 a 0.5) para medir el compromiso entre precision y longitud del razonamiento en modelos pequenos.
- Estudio de tecnicas de RL aplicado a modelos de menos de 1.000 millones de parametros: el modelo permite reproducir y extender el experimento de penalizacion lexica con GRPO en entornos de un solo GPU.
- Evaluacion de metricas de concision en razonamiento: util para validar si la metrica de "relleno" basada en palabras correlaciona con la calidad percibida del razonamiento.
- Generacion de soluciones matematicas paso a paso en formato compacto: adecuado para tareas donde el coste por token importa y el problema es aritmetico de nivel escolar.
- Docencia y demostraciones sobre alineamiento con RL: el checkpoint ilustra de forma concreta como un termino de recompensa adicional modifica el estilo de la cadena de pensamiento.
- Base para experimentos de destilacion: sus razonamientos comprimidos pueden servir como datos de entrenamiento para modelos mas pequenos o para estudiar la transferencia de estilos de razonamiento.
- Pruebas de robustez de evaluadores automaticos: dado que la metrica de relleno es vulnerable a manipulacion (por ejemplo, moviendo palabras a \text{} de LaTeX), el modelo es util para auditar la solidez de dichos evaluadores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test completo de GSM8K (1.319 problemas, decodificacion greedy, maximo 768 tokens nuevos):

| Metrica | Valor |
|---|---|
| Precision | 53,1% |
| Tokens medios generados | 236 |
| Fraccion media de relleno | 0,22 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, MATH completo u otros) en la informacion disponible. No se proporcionan resultados comparativos con el modelo base ni con los demas checkpoints de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1 GB para los pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Cuantizacion a 8 bits: alrededor de 0,5 GB de pesos; a 4 bits: alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue por lotes se puede usar A100 o H100, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer y tambien en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, TGI, una vez convertido a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-caveman-lambda0.4 | 494 M | no disponible | 53,1% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| farazmoradi98/qwen2.5-0.5b-grpo-gsm8k (lambda = 0) | 494 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5 (lambda = 0.5) | 494 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparativa mas directa es con los otros checkpoints de la misma serie, que comparten arquitectura, datos y semilla, y solo difieren en el valor de lambda. No se dispone de datos de rendimiento de esos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: 0,5 mil millones de parametros, entrenado y evaluado exclusivamente en problemas matematicos de tipo word problem. No esta pensado para uso general.
- Un unico entrenamiento y una unica semilla; no se reporta variabilidad entre ejecuciones.
- La metrica de relleno es lexica y puede ser manipulada (por ejemplo, moviendo palabras a \text{} de LaTeX), lo que limita su validez como medida de calidad del razonamiento.
- Riesgo de alucinacion en problemas fuera de distribucion o de mayor complejidad que GSM8K y MATH niveles 1 a 3.
- Capacidad limitada por el tamano del modelo base: 494 millones de parametros restringen el razonamiento complejo y el conocimiento factual.
- Idioma: solo ingles segun los metadatos; no se garantiza un rendimiento correcto en castellano.
- Licencia Apache-2.0, que permite uso comercial, pero el autor advierte explicitamente que no es un modelo para uso general.
- No se documentan sesgos especificos; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base y de los datos de entrenamiento.
- No se documenta longitud de contexto en la informacion proporcionada; conviene consultar la model card del modelo base antes de usarlo con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint inicial de la serie (lambda = 0): https://huggingface.co/farazmoradi98/qwen2.5-0.5b-grpo-gsm8k
- Checkpoint lambda = 0.1: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1
- Checkpoint lambda = 0.2: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2
- Checkpoint lambda = 0.3: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3
- Checkpoint lambda = 0.5: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5
- Informe del estudio (puede requerir acceso): https://github.com/farazmoradi/small-rl-reasoning/blob/main/REPORT.md
