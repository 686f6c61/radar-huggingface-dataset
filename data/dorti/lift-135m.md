# dorti/LIFT-135M

## Resumen

LIFT-135M es un modelo de lenguaje de arquitectura Transformer desarrollado por Dor Tirosh, Ido Amos y Mor Geva, publicado inicialmente en el articulo arXiv:2609.38149 bajo el nombre de LIFT (Latent Information Feedback Transformer). Se trata de un modelo de 248,5 millones de parametros totales (134,3 millones no ligados a embeddings en el stack Transformer) que introduce un mecanismo de retroalimentacion de informacion latente: en cada posicion, el modelo recibe como estado la distribucion de probabilidad del siguiente token generada en la posicion anterior, truncada a los 1.024 tokens mas probables, suavizada a temperatura 1,5 y proyectada como suma ponderada de filas de embeddings. Esta senal se fusiona con el embedding del token mediante una capa de fusion entrenada.

El modelo parte del decoder de OLMo 2 (8 capas, ancho 1024, 8 cabezas de atencion, contexto de 1024 tokens, tokenizador dolma2 con vocabulario de 100.278) y se entreno durante 13.400 millones de tokens del mix de la etapa 1 de OLMo 2, equivalente a 5 veces la asignacion Chinchilla. La innovacion clave es que durante el preentrenamiento los estados provienen de un profesor de 135 millones de parametros, lo que permite entrenar de forma completamente paralela, mientras que en inferencia el modelo retroalimenta sus propios estados. Este diseno logra una perplejidad en C4 de 30,65 frente a 32,43 de un Transformer de igual numero de tokens y 31,04 de un Transformer con el mismo computo, con solo 0,54 puntos de mejora adicional frente a la destilacion clasica.

El modelo es relevante como prueba de concepto de una tecnica de entrenamiento alternativa que mejora la eficiencia de datos sin aumentar el coste computacional de preentrenamiento. No obstante, su licencia Apache 2.0, su tamano compacto y su contexto de 1024 tokens lo sitúan en una categoria experimental mas que en un uso productivo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder OLMo 2 (Transformer) + capa de fusion de estado |
| Parametros totales | 248,5 M (134,3 M no-embedding en el stack Transformer + capa de fusion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo bfloat16 documentado en la model card) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura parte del decoder de OLMo 2 con 8 capas, dimension oculta de 1024 y 8 cabezas de atencion, embeddings ligados al head de salida y tokenizador dolma2 con vocabulario de 100.278 tokens. Sobre esta base se anade una capa de fusion que integra un estado latente en cada posicion: el estado se construye a partir de la distribucion de probabilidad del siguiente token generada en la posicion anterior, truncada top-1.024, suavizada con temperatura 1,5 y proyectada como suma ponderada de las filas de la matriz de embeddings. Esta representacion continua se suma al embedding del token de entrada antes de entrar al bloque Transformer.

El entrenamiento utiliza 13.400 millones de tokens del mix `allenai/olmo-mix-1124` (etapa 1 de OLMo 2), con un horario WSD (Warmup-Stable-Decay): tasa de aprendizaje constante durante el 90% del entrenamiento y una fase de anneal del 10% en la que se activa la adaptacion autoregresiva del modelo. Durante el preentrenamiento, los estados provienen de un Transformer profesor de 135 millones de parametros entrenado con 29.600 millones de tokens (perplejidad 29,80), lo que permite mantener el calculo completamente paralelo. En inferencia, el modelo retroalimenta sus propios estados token a token con cache KV. Se ofrecen cuatro modos de operacion (`self`, `none`, `refine` y estados externos via `lift_states`), pero el modo `self` pierde el paralelismo del forward pass.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion voraz y muestreo (no soporta busqueda por haces).
- Modelado de lenguaje con perplejidad competitiva para su tamano en el benchmark C4 del articulo.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitado a ingles segun la model card.
- Capacidades especiales: retroalimentacion de estado latente (mecanismo propio), soporte de modo `refine` para fine-tuning con multiples pasadas paralelas, y construccion de estados a partir de logits de otro modelo via `lift_states_from_logits`.
- Sin capacidad de vision ni audio.

## Casos de uso

- Investigacion en arquitecturas de Transformer con retroalimentacion latente: el modelo sirve como implementacion de referencia reproducible para probar la tecnica LIFT descrita en el articulo, dado que incluye checkpoints intermedios y estados de entrenamiento completos.
- Experimentos controlados de eficiencia de datos: al comparar las revisiones `trunk-step*` (2,7B, 5,4B, 8,1B, 10,7B y 12,1B tokens) con el checkpoint final se puede trazar la curva de aprendizaje y evaluar el efecto del anneal con estados retroalimentados.
- Fine-tuning con el modo `refine`: la posibilidad de ejecutar `lift_passes` pasadas paralelas permite entrenar modelos derivados con el canal de estado activo sin la penalizacion secuencial del modo `self`, util para adaptar el modelo a dominios concretos en ingles.
- Evaluacion comparativa de tecnicas de preentrenamiento: el checkpoint final puede compararse con los baselines del articulo (Transformer con iguales tokens, Transformer con igual computo y destilacion) usando los scripts del repositorio, lo que interesa a grupos que estudian destilacion con profesor.
- Generacion de texto en ingles para entornos con recursos muy limitados: con 248,5 millones de parametros y contexto de 1024 tokens, cabe en GPU de consumo y puede servir para prototipado de aplicaciones de completado de texto o generacion de titulares en ingles donde no se requiera contexto largo.
- Docencia y cursos sobre LLMs: el codigo propio (`modeling_lift.py`) es pequeno y legible, lo que permite explicar una arquitectura Transformer con extension de estado latente y entender los pasos de fusión, tokenizacion y decodificacion autoregresiva.
- Reproducibilidad de resultados academicos: con acceso a los checkpoints completos y al codigo del repositorio, el modelo permite verificar los numeros reportados en el articulo (perplejidad C4 e benchmarks de razonamiento aritmetico que el articulo reporta).

## Benchmarks y rendimiento

La model card incluye resultados de perplejidad en un conjunto de evaluacion del articulo (971 secuencias de 1.024 tokens extraidas de la validacion C4 de OLMo 2):

| Modelo | Tokens de entrenamiento | Perplejidad C4 |
|---|---|---|
| LIFT-135M | 13,4B | 30,65 |
| LIFT sin estados (`lift_mode="none"`) | 13,4B | 32,44 |
| Transformer con iguales tokens | 13,4B | 32,43 |
| Transformer con igual computo | 19,3B | 31,04 |
| Destilacion del mismo profesor | 13,4B | 31,77 |

La model card indica que el articulo reporta ademas benchmarks downstream, aritmetica y medias de tres semillas, pero no se incluyen los valores concretos en la informacion disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (248,5 M de parametros) el modelo ocupa aproximadamente 0,5 GB de memoria, mas el cache KV y el overhead de activaciones; en la practica cabe sobradamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el ejemplo de la model card usa una GPU NVIDIA con `.cuda()`, pero el articulo no especifica modelos concretos de GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con memoria compartida suficiente.
- Opciones de despliegue: la model card solo documenta `transformers` con `trust_remote_code=True` y dependencia de OLMo 2. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, y el modo `self` (el que reproduce los numeros del articulo) requiere procesar el prompt token a token con cache KV, lo que limita la aceleracion que mejorarían los motores de inferencia con procesamiento en bloque.
- Latencia y throughput: no disponible en la informacion proporcionada. El modo `self` es secuencial en el prompt, lo que previsiblemente aumenta la latencia frente a un forward paralelo del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Perplejidad C4 | Notas |
|---|---|---|---|---|---|
| LIFT-135M | 248,5 M totales | 1024 | Apache 2.0 | 30,65 | Transformer con retroalimentacion latente |
| LIFT sin estados | 248,5 M totales | 1024 | Apache 2.0 | 32,44 | Ablacion del mismo autor |
| Transformer con iguales tokens | 135 M | no disponible | no disponible | 32,43 | Baseline del articulo |
| Transformer con igual computo | 135 M | no disponible | no disponible | 31,04 | Baseline del articulo con 19,3B tokens |
| Destilacion del mismo profesor | 135 M | no disponible | no disponible | 31,77 | Baseline de destilacion clasica |

No se han proporcionado datos para comparar con modelos publicos de tamano similar como OLMo 2 1B, SmolLM2 o Pythia, por lo que la comparativa se limita a los baselines internos del articulo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay validacion multilingue y su tokenizador dolma2 esta entrenado para ese idioma.
- Longitud de contexto de 1024 tokens, insuficiente para tareas de documentos largos o conversaciones extensas.
- El modo de inferencia principal (`self`) procesa el prompt token a token con cache KV, lo que penaliza la latencia y complica su despliegue en motores optimizados de alto rendimiento.
- No soporta busqueda por haces, porque cada haz requeriria su propio estado; tampoco se documentan tool calling ni capacidades de agente.
- Riesgo de alucinacion propio de un modelo de 135 M de parametros: la model card no reporta tasas de alucinacion ni evaluaciones de fidelidad factual.
- Sesgos conocidos no cuantificados en la informacion disponible; no se ha hecho evaluacion de sesgo de genero o etnicidad.
- El diseno depende de un profesor de 135 M cuyos estados se usaron en el preentrenamiento; el estado de inferencia se construye con la distribucion top-1.024 a temperatura 1,5, lo que introduce una decision de diseno que puede no ser optima para dominios fuera del mix de entrenamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se publica como material de investigacion con cero descargas y cero likes en el Hub, sin pruebas de produccion; para uso comercial real se recomienda validar su rendimiento en el dominio objetivo antes de integrarlo.
- El codigo requiere `trust_remote_code=True` y una version de `transformers` con soporte para OLMo 2; no se especifican versiones minimas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dorti/LIFT-135M
- Articulo: https://arxiv.org/abs/2609.38149
- Repositorio de codigo: https://github.com/dortirosh1/LIFT
- Checkpoints de entrenamiento: https://huggingface.co/dorti/LIFT-training-checkpoints
- Modelos adicionales del articulo: https://huggingface.co/dorti/LIFT-paper-models
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/olmo-mix-1124
