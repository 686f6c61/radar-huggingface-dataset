# Nanthasit/sakthai-context-3b-tools-sft-v3

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v3 es un adaptador LoRA de la familia SakThai desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su objetivo es especializar un modelo de 3.000 millones de parametros en la tarea de tool calling (seleccion y generacion de llamadas a funciones) mediante fine-tuning supervisado con QLoRA de 4 bits.

La ficha corresponde a un adaptador experimental (Ep3) que prueba si aumentar de 2 a 3 epocas de entrenamiento mejora la precision de los argumentos en un modelo de 3B. El autor lo marca como obsoleto y recomienda usar versiones posteriores (3b-tools-sft-v6 o 3b-merged-v8.1). Ademas, una correccion del 25 de diciembre de 2026 advierte de que este adaptador no supera a su modelo base en BFCL v3 cuando el base se evalua con su propia plantilla de chat.

El modelo solo soporta ingles, se distribuye como adaptador PEFT (repo de 0,1 GB) y su licencia Qwen Research License restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA; entrenado con QLoRA (NF4, r=16) |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (secuencia de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (durante el entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | en |
| Licencia | Qwen Research License (other), solo uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (con variantes rslora y qlora en los tags) montado sobre Qwen/Qwen2.5-3B-Instruct, un transformer de 3.000 millones de parametros. El fine-tuning se realizo con TRL (SFT) usando QLoRA de 4 bits en formato NF4 con rango 16, sobre una GPU Kaggle T4. Se entrenaron 3 epocas, con tamano de batch 1x16, longitud de secuencia 1024 y tasa de aprendizaje 2e-4. El dataset empleado fue Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), solo en ingles y con la propiedad declarada de "zero-leak" (sin fuga de datos).

La innovacion principal del experimento es metodologica: comparar 3 epocas frente a las 2 de la version v2 para medir si el entrenamiento adicional mejora la exactitud de los argumentos en modelos de 3B. No se documentan en la informacion disponible otros detalles de composicion del dataset, ni RLHF, ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation).
- Tool calling y function calling: seleccion de herramientas y generacion de llamadas con argumentos.
- Ajuste especifico para contexto de herramientas (tag sakthai-context), orientado a escenarios con definiciones de funciones.
- Capacidad de seleccion de herramienta correcta en preguntas de tipo no-call (no llamar a funcion cuando corresponde), segun los datos de la familia.
- No se documentan capacidades de vision, audio, matematicas avanzadas, agentes multi-paso o modo de razonamiento explicito en la informacion disponible.
- Multilingue: limitado a ingles.

## Casos de uso

- Asistentes de API con catalogo de funciones: el modelo elige la funcion adecuada y genera los argumentos a partir de una lista de herramientas; su puntuacion de seleccion del 94,44% en BFCL v3 Non-Live lo hace adecuado para enrutamiento de herramientas en prototipos.
- Prototipado academico de tool calling: util para investigar el efecto de epocas y hiperparametros en modelos de 3B sobre un modelo base conocido.
- Chatbots de dominio acotado en ingles: al heredar el comportamiento instructivo de Qwen2.5-3B-Instruct, puede gestionar conversaciones sencillas con llamadas a funciones internas.
- Validacion de pipelines de evaluacion: el adaptador sirve como punto de calibracion frente a BFCL v3 y SakThai Bench v2 en laboratorios de investigacion.
- Integracion en entornos de bajo coste: al ser un adaptador de 0,1 GB sobre un base de 3B, permite experimentar en GPUs modestas (p. ej., T4) sin entrenar desde cero.
- Generacion de esqueletos de llamadas para herramientas internas: util en desarrollo offline para construir datasets sinteticos de funcionamiento de agentes, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,6 |
| SakThai Bench v2 | Overall Strict | 34,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 Official (n=1240) | Non-Live Selection | 94,44 |
| BFCL v3 Official (n=1240) | Non-Live AST | 74,31 |
| BFCL v3 Official (n=1240) | Overall AST | 73,39 |

Correccion del autor (25 de diciembre de 2026): el modelo base Qwen2.5-3B-Instruct, evaluado con su propia plantilla de chat, alcanza un 84,1% AST en BFCL v3, frente al 74,3% de este adaptador. Es decir, este adaptador no supera a su base en tool calling con BFCL v3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de un adaptador sobre un base de 3B, se requiere cargar el modelo base Qwen2.5-3B-Instruct (estimacion no confirmada: en torno a 6-8 GB en FP16/BF16; no se indica cuantizacion de inferencia).
- GPU recomendadas: no disponible. El entrenamiento se realizo en Kaggle T4.
- Compatibilidad con consumer GPU: por el tamano del base (3B), previsiblemente compatible con GPUs consumer de 8 GB o mas, aunque no esta confirmado en la documentacion.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse sobre el modelo base con la libreria `peft` de Hugging Face; no se indican opciones de vLLM, llama.cpp, Ollama o TGI ni versiones GGUF de este adaptador (si existen GGUF de modelos merged de la familia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa dentro de la misma familia SakThai, segun los datos de la model card:

| Modelo | Tamano | Tipo | Estado | BFCL v3 AST | bench-v2 selection |
|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos + GGUF | Flagship | 86,5% | 86,0% |
| 3b-merged-v6 | 3B | Pesos completos + GGUF | Previo | 77,3% | 89,4% |
| 3b-tools-sft-v6 | 3B | Adaptador LoRA | Previo | 77,3% | 89,4% |
| 1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | Equilibrado | 65,6% | 90,6% |
| 0.5b-merged-v8 | 0,5B | Pesos completos | Edge | 47,6% | 84,4% |
| 3b-tools-sft-v3 (este modelo) | 3B | Adaptador LoRA | Obsoleto | 74,3% | 88,6% |

Frente al modelo base Qwen2.5-3B-Instruct: 74,3% AST (adaptador) frente a 84,1% AST (base, con su plantilla de chat). Las 2B y 3B de otros autores (p. ej., modelos de la familia Functionary o Hermes) no se comparan en la informacion disponible: no disponible.

## Limitaciones y advertencias

- Licencia Qwen Research License: solo uso no comercial. El autor corrige que una version anterior de la card indicaba incorrectamente Apache 2.0.
- Modelo base modificado: es un adaptador sobre Qwen2.5-3B-Instruct, por lo que hereda las limitaciones y obligaciones de licencia del base.
- Rendimiento inferior al base en BFCL v3 con la evaluacion calibrada (74,3% frente a 84,1%), segun la correccion del 25 de diciembre de 2026.
- Estado marcado como obsoleto/superado por el autor; se recomienda usar 3b-tools-sft-v6 o 3b-merged-v8.1.
- Solo ingles; no se ha documentado soporte multilingue.
- Riesgo de alucinacion: no se documentan tasas; en tool calling con "Overall Strict" del 34,7% en SakThai Bench v2, la precision de argumentos y llamadas estrictas es baja.
- Longitud de contexto maxima no documentada de forma especifica para este adaptador.
- No se han publicado datos sobre sesgos, seguridad o evaluaciones humanas.
- La evaluacion se realizo sobre datasets del propio autor (sakthai-bench-v2) y BFCL v3 con la plantilla del autor; la correccion indica que el prompt empleado penaliza al modelo base en torno a 16 puntos, por lo que las cifras comparativas deben interpretarse con cautela.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark del autor: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- BFCL (Berkeley Function Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Resultados de calibracion BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
