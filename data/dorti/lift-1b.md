# dorti/LIFT-1B

## Resumen

LIFT-1B es un modelo de lenguaje de 1.531 millones de parametros desarrollado por dorti (autor del repositorio) que implementa la arquitectura LIFT (Latent Information Feedback Transformer). Se trata de un decoder OLMo 2 al que se le anade una capa de fusion que inyecta en cada posicion un estado latente calculado a partir de la distribucion de siguiente token de la posicion anterior. El modelo se entrena sobre 107.4B tokens del mix de stage 1 de OLMo 2 y se publica bajo licencia Apache 2.0, con pesos en safetensors y codigo personalizado incluido en el repositorio.

La relevancia del modelo es fundamentalmente metodologica: propone una via para que un transformer realimente informacion entre pasos de generacion sin romper el paralelismo durante el preentrenamiento, usando las distribuciones de un profesor durante el entrenamiento y sus propios estados en inferencia. El checkpoint publicado corresponde a la configuracion de 1B de la Tabla 1 del articulo, con 16 capas, anchura 2048, 16 cabezas y 4096 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder OLMo 2 con capa de fusion de estado (LIFT) |
| Parametros totales | 1.531,1 M (1.073,7 M no-embedding en la pila Transformer, mas la capa de fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors, sin builds GGUF ni cuantizados oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repo (36,7 GB), con codigo custom en modeling_lift.py |

Otros datos tecnicos: 16 capas, anchura 2048, 16 cabezas, embeddings no atados, tokenizer dolma2 de OLMo 2 con vocabulario de 100.278 tokens. El estado latentetop-1024 tokens a temperatura 1.5.

## Arquitectura y entrenamiento

La arquitectura parte de un decoder OLMo 2 de 16 capas y 2048 de anchura, con embeddings no atados y tokenizer dolma2. Sobre esa base, LIFT introduce un mecanismo de realimentacion de informacion entre pasos: en cada posicion el modelo recibe un estado que es su propia distribucion de siguiente token de la posicion anterior, recortada a los 1024 tokens mas probables, suavizada a temperatura 1.5 y proyectada como suma ponderada de filas de la matriz de embeddings de entrada. Una capa de fusion pequena suma ese estado al embedding del token.

El punto clave del diseno esta en como se entrena: durante el preentrenamiento los estados provienen de un LM profesor preentrenado (un transformer de 1B entrenado con 222B tokens, perplejidad 18.62), lo que permite que el entrenamiento siga siendo completamente paralelo. En inferencia, el modelo se realimenta con sus propios estados. El entrenamiento cubre 107.4B tokens (5x Chinchilla) del mix de stage 1 de OLMo 2, con un schedule WSD: learning rate constante durante el 90% del entrenamiento y un 10% final de anneal que incluye la fase de adaptacion autorealimentada. No se menciona RLHF ni DPO en la informacion disponible.

Ademas del modo por defecto ("self"), el modelo soporta tres modos adicionales de realimentacion: "none" (estado placeholder aprendido en cada posicion), "refine" (varias pasadas paralelas con los estados de la pasada anterior) y la inyeccion de estados externos mediante lift_states= o model.lift_states_from_logits(teacher_logits).

## Capacidades

- Generacion de texto autorregresiva con decodificacion greedy y por muestreo (beam search no soportado, porque cada haz requeriria su propio estado).
- Razonamiento y modelado de lenguaje en ingles a perplejidad competitiva en C4 (18.81 PPL en el checkpoint final).
- Inferencia en modo autoregresivo con realimentacion de estado propio ("self") y en modo paralelo sin estados ("none").
- Modo "refine" para fine-tuning con el canal de estado activo mediante pasadas paralelas.
- Uso de estados externos derivados de los logits de otro modelo (modo profesor).
- Multilingue: no disponible mas alla del ingles declarado.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion replicable en entrenamiento de modelos de lenguaje: el modelo es una referencia de la Tabla 1 del paper, por lo que sirve para reproducir y comparar el efecto de la realimentacion de estado frente a un transformer emparejado en tokens y en computo.
- Evaluacion de tecnicas de destilacion alternativa: permite comparar LIFT contra destilacion clasica del mismo profesor (19.40 PPL frente a 18.81 en C4), un escenario util para grupos que trabajan en transferencia de conocimiento entre LMs.
- Fine-tuning con estado activo: el modo "refine" ofrece pasadas paralelas con costo controlado, adecuado para adaptar el modelo a dominios concretos en ingles sin desarrollar un pipeline de inferencia por token.
- Benchmarking de latencia y throughput en inferencia no paralela: al procesar el prompt token a token con KV cache, sirve para medir el coste real de mecanismos que rompen el paralelismo autoregresivo.
- Generacion de texto en tareas de C4 y validacion de perplejidad: el modelo tiene evaluacion publicada sobre 971 secuencias de 1024 tokens del conjunto de validacion C4 de OLMo 2, lo que facilita una linea base concreta para experimentos de modelado de lenguaje.
- Estudiante en pipelines de investigacion sobre decodificacion especulativa o feedback entre pasos: la API expone lift_states_from_logits y tres modos de realimentacion, utiles para prototipar esquemas hibridos con un profesor.
- Checkpoints intermedios para curriculum learning: las revisiones trunk-step* (de 21.5B a 96.6B tokens) permiten estudiar el efecto de la fase de anneal en tareas downstream.

## Benchmarks y rendimiento

Perplejidad en C4 sobre el conjunto de evaluacion del paper (971 secuencias de 1024 tokens del split de validacion C4 de OLMo 2):

| Modelo | Tokens | C4 PPL |
|---|---|---|
| LIFT (este checkpoint) | 107,4B | 18,81 |
| LIFT sin estados | 107,4B | 19,62 |
| Transformer emparejado en tokens | 107,4B | 19,79 |
| Transformer emparejado en computo | 152,4B | 19,17 |
| Destilacion del mismo profesor | 107,4B | 19,40 |

El paper reporta tambien benchmarks downstream, pruebas aritmeticas y medias de tres semillas, pero esos numeros no estan disponibles en la informacion proporcionada. No se han publicado en esta ficha resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB solo de pesos (1.531 M parametros); con KV cache para 4096 tokens y overhead de runtime, del orden de 4-6 GB en consumer GPU modernas.
- GPU recomendadas para el checkpoint en bfloat16: A100, H100 o cualquier GPU con soporte nativo de bf16 y al menos 8 GB de VRAM. En consumer, una RTX 4070/4080/4090 es suficiente en memoria.
- Modo "self": el prompt se procesa token a token con KV cache, por lo que la latencia depende del numero de tokens de entrada y no solo de la generacion.
- Modo "none": una pasada paralela, comparable en coste a un transformer estandar del mismo tamano.
- Modo "refine": cuesta tantas pasadas paralelas como indique lift_passes.
- Opciones de despliegue: transformers con soporte de OLMo 2 y trust_remote_code=True (modeling_lift.py del propio repositorio). No hay datos de integracion oficial con vLLM, llama.cpp, Ollama o TGI, ni builds GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C4 PPL (107,4B tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIFT-1B | 1.531,1 M | 4096 | 18,81 | Apache 2.0 | Hugging Face, safetensors + custom code |
| Transformer emparejado en tokens | no disponible | no disponible | 19,79 | no disponible | dorti/LIFT-baselines |
| Transformer emparejado en computo | no disponible | no disponible | 19,17 | no disponible | dorti/LIFT-baselines |
| Destilacion del mismo profesor | no disponible | no disponible | 19,40 | no disponible | dorti/LIFT-baselines |

Los baselines del paper estan publicados en dorti/LIFT-baselines, lo que permite comparar directamente el modelo LIFT con el transformer estandar y la destilacion del mismo profesor. No hay mas alternativas comparables detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Beam search no soportado: cada haz necesitaria su propio estado, por lo que la generacion se limita a greedy y sampling.
- El modo por defecto ("self") procesa el prompt token a token, con KV cache, lo que aumenta la latencia en prompts largos frente a un transformer estandar.
- El codigo de modelado es personalizado (modeling_lift.py), con soporte limitado a transformers con OLMo 2; requiere trust_remote_code=True, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- Riesgo de alucinacion: no dispone de evaluaciones de seguridad ni de tasas de alucinacion publicadas en la informacion disponible.
- Sesgos: no se reportan analisis de sesgo en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial y redistribucion con atribucion; conviene revisar las obligaciones del codigo custom incluido en el repositorio.
- Los resultados reportados se limitan C4 PPL en la informacion disponible; no hay benchmarks de razonamiento, codigo o matematicas publicados en esta ficha.
- El modelo mide el efecto de la realimentacion de estado en un regimen de 107.4B tokens; no hay evidencia en la informacion disponible de escalado a contextos mas largos o a modelos de mayor tamano de la misma familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dorti/LIFT-1B
- Articulo: https://arxiv.org/abs/2609.38149
- Codigo: https://github.com/dortirosh1/LIFT
- Checkpoints de entrenamiento completos: https://huggingface.co/dorti/LIFT-training-checkpoints
- Modelos del paper (otros profesores, semillas, ablaciones): https://huggingface.co/dorti/LIFT-paper-models
- Baselines (Transformer, Distillation y profesor): https://huggingface.co/dorti/LIFT-baselines
- Dataset: allenai/olmo-mix-1124
