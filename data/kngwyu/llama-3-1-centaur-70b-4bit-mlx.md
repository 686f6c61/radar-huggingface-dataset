# kngwyu/Llama-3.1-Centaur-70B-4bit-MLX

## Resumen

Llama-3.1-Centaur-70B-4bit-MLX es una cuantizacion de 4 bits en formato MLX del modelo marcelbinz/Llama-3.1-Centaur-70B, un ajuste fino de Llama-3.1-70B entrenado sobre el dataset Psych-101 para predecir y simular el comportamiento humano en experimentos de psicologia conductual expresados en lenguaje natural. Lo publica el desarrollador kngwyu (autor de la libreria Rust `candle` y contribuidor del ecosistema MLX) como derivado listo para ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm. El modelo original lo desarrolla Marcel Binz y colaboradores en el marco del proyecto Centaur, presentado en el paper arXiv:2410.20268.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de investigacion poco habitual (un "modelo de cognicion humana" en lugar de un asistente general), y por otro, muestra una receta de cuantizacion reproducible con `mlx_lm.convert` que reduce el checkpoint original en bf16 (141,1 GB, 30 shards) a 39,69 GB en 8 shards, con 4,50 bits por peso y un pico de memoria de aproximadamente 39,8 GiB para cargar y generar.

Es importante subrayar que no es un modelo instruct: es un modelo de continuacion que completa elecciones del sujeto simuladas entre marcadores `<<` y `>>`. No emite EOS de forma fiable, por lo que toda generacion debe acotarse con `max_tokens` o una cadena de parada. Su uso esta restringido a investigacion en psicologia computacional, simulacion de participantes y analisis de sesgos cognitivos, no a atencion al cliente ni a generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer decoder-only), 80 capas, 8 cabezas KV |
| Parametros totales | 70.553.706.496 (70,55 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 4 bits affine, group size 64 (4,50 bits/peso); origen en bf16 |
| Idiomas soportados | no disponible (el modelo base es Llama 3.1, multilingue; la model card no declara idiomas) |
| Licencia | Llama 3.1 Community License Agreement (`license: llama3.1`), no Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (8 shards, 39,69 GB); vocabulario de 128.256 tokens |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 70B: transformer decoder-only con 80 capas, 8 cabezas KV (GQA), contexto nativo de 131.072 tokens y vocabulario de 128.256 entradas. El ajuste fino original de Marcel Binz parte de Llama-3.1-70B y se entrena sobre Psych-101, un dataset de experimentos de psicologia conductual reformulados como transcripciones en lenguaje natural donde las elecciones del participante aparecen entre `<<` y `>>`. El objetivo es que el modelo aprenda a predecir la siguiente eleccion humana condicionada por el historial del experimento.

Esta version concreta no reentrena nada: aplica una cuantizacion post-entrenamiento con `mlx_lm.convert` (mlx-lm 0.32.2, mlx 0.32.5), `--q-bits 4 --q-group-size 64`, generando 8 shards de safetensors MLX. El autor anade un `chat_template` minimo (el checkpoint base no trae ninguno) que concatena los contenidos de los mensajes e incorpora el abridor ` <<` cuando `add_generation_prompt=True`. Ese template ignora los roles, no soporta rol de sistema y tiene un defecto conocido: el espacio antes de `<<` es incondicional, de modo que una transcripcion que ya acaba en espacio produce `You press  <<`. Los valores por defecto de muestreo en `generation_config.json` son temperatura 0,6 y top_p 0,9; la decodificacion greedy es degenerada para respuestas probabilisticas porque colapsa a un punto medio neutro.

## Capacidades

- Prediccion de elecciones humanas en experimentos de psicologia conductual expresados en lenguaje natural (tareas de categorizacion, aprendizaje de reglas, juicios perceptuales).
- Simulacion de participantes sinteticos en transcripciones experimentales multi-turno, con historial de ensayos previos como contexto.
- Modelado de aprendizaje implicito dentro de la transcripcion: el modelo infiere la regla a partir de los ejemplos previos y la aplica al siguiente ensayo.
- Generacion de distribuciones de respuesta: al muestrear varias veces con temperatura 0,6 y top_p 0,9 se obtiene una aproximacion a la probabilidad de cada eleccion.
- Continuacion de texto libre en el formato del dataset Psych-101 (no es un modelo conversacional ni de instrucciones).
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; el modelo base es multilingue pero el ajuste fino se realizo sobre transcripciones en ingles.

## Casos de uso

- Simulacion de participantes en experimentos cognitivos: dado un diseno experimental en texto (por ejemplo, una tarea de aprendizaje de categorias), el modelo completa la eleccion del sujeto virtual entre `<<` y `>>`, permitiendo generar cohortes sinteticas sin reclutar participantes.
- Analisis de teorias psicologicas: comparar la distribucion de respuestas del modelo con la de humanos reales para evaluar si una hipotesis concreta (por ejemplo, sesgo de prototipo) explica los datos observados.
- Generacion de datos sinteticos para pre-registro de experimentos: estimar tamanos de efecto esperados antes de lanzar un estudio, muestreando varias veces el mismo prompt para obtener una distribucion.
- Investigacion en ciencia cognitiva computacional: usar el modelo como banco de pruebas de hipotesis sobre representaciones mentales, comparando sus predicciones con las de modelos clasicos (RL, Bayesianos) en las mismas tareas.
- Evaluacion de robustez conductual: introducir variaciones en el orden de los ensayos o en el formato de las instrucciones y medir como cambia la eleccion predicha, para estudiar sensibilidad al contexto.
- Educacion e divulgacion: generar ejemplos interactivos de tareas psicologicas (por ejemplo, aprendizaje de reglas E/K) con respuestas plausibles para demostraciones en clase, siempre etiquetando el resultado como simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y la informacion de Hugging Face no incluyen tablas comparativas de MMLU, HumanEval, GSM8K ni metricas especificas de prediccion conductual (por ejemplo, accuracy en Psych-101 frente a participantes humanos). El paper de referencia (arXiv:2410.20268) contiene las evaluaciones del modelo original en bf16, pero no se trasladan a esta ficha porque no se han proporcionado sus cifras.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 39,8 GiB para cargar y generar con la cuantizacion de 4 bits incluida en este repositorio.
- GPU recomendadas: en el ecosistema MLX, Apple Silicon con al menos 48 GB de memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 48 GB o mas); el modelo no esta pensado para CUDA tal cual, ya que los pesos estan en formato MLX.
- Cabe en GPU consumer: en el ecosistema Apple, si, en equipos con 48 GB o mas de memoria unificada; en NVIDIA consumer (RTX 4090 de 24 GB, RTX 5090 de 32 GB) no cabe directamente con esta cuantizacion, y requeriria reconvertir los pesos a GGUF o AWQ para llama.cpp/vLLM.
- Opciones de despliegue: `mlx_lm` (libreria nativa de este repositorio), `mlx-lm.server` para exponer una API compatible con OpenAI; para CUDA, habria que reconvertir el modelo base a GGUF (llama.cpp/Ollama) o a un formato compatible con vLLM/TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones. Como referencia estructural, el modelo tiene 70,55 mil millones de parametros y 80 capas, por lo que la generacion en Apple Silicon sera de pocos tokens por segundo en funcion del chip y del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| kngwyu/Llama-3.1-Centaur-70B-4bit-MLX (esta ficha) | 70,55 B | 131.072 | 4 bits MLX, group size 64 | Llama 3.1 | Simulacion de conducta humana |
| marcelbinz/Llama-3.1-Centaur-70B (original) | 70,55 B | 131.072 | bf16 (141,1 GB) | Llama 3.1 | Simulacion de conducta humana |
| Llama-3.1-70B-Instruct | 70,55 B | 131.072 | bf16, GGUF, AWQ | Llama 3.1 | Asistente general |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 | bf16, GGUF, AWQ | Llama 3.1 | Asistente general |

La comparativa relevante es frente al checkpoint original en bf16: esta version reduce el tamano de 141,1 GB a 39,69 GB (un 71,8 % menos) a cambio de una perdida de precision no cuantificada en la model card. Frente a Llama-3.1-70B-Instruct, la diferencia no es de rendimiento general sino de proposito: Centaur no responde instrucciones ni mantiene conversaciones, solo completa elecciones en transcripciones experimentales. No se dispone de datos de benchmarks que permitan comparar la calidad predictiva de Centaur frente a modelos de psicologia alternativos.

## Limitaciones y advertencias

- No es un modelo instruct: no responde a instrucciones, no soporta rol de sistema y el `chat_template` ignora los roles; solo importa el orden de los mensajes.
- No emite EOS de forma fiable (EOS = 128001, `<|end_of_text|>`, no 128009), por lo que la generacion debe acotarse siempre con `max_tokens` o una cadena de parada; de lo contrario puede divagar indefinidamente.
- `pad_token_id` es 0, que decodifica como `!`; no debe usarse para hacer padding en lotes.
- La decodificacion greedy es degenerada para respuestas probabilisticas: colapsa a un punto medio neutro. Es necesario muestrear (temperatura 0,6, top_p 0,9) y promediar varias generaciones.
- Defecto conocido del template: el espacio antes de `<<` es incondicional y produce `You press  <<` si la transcripcion ya acaba en espacio.
- Riesgo de alucinacion: el modelo puede generar elecciones plausibles pero no respaldadas por la evidencia del historial; no debe interpretarse como prediccion fiable de conducta humana real sin validacion empirica.
- Sesgos: el ajuste fino se entrena sobre Psych-101, un dataset concreto de experimentos; el modelo hereda los sesgos de composicion de ese dataset y de Llama 3.1, y no se documentan evaluaciones de sesgo para esta version cuantizada.
- Idiomas: no se declaran idiomas soportados; el ajuste fino se hizo sobre transcripciones en ingles y el rendimiento en castellano no esta documentado.
- Licencia: Llama 3.1 Community License Agreement, no Apache-2.0. El uso comercial esta sujeto a la Acceptable Use Policy de Llama 3.1 y a los requisitos de atribucion recogidos en NOTICE; conviene revisar los terminos antes de cualquier despliegue en produccion.
- La cuantizacion a 4 bits puede degradar la calidad de las predicciones probabilisticas; no se han publicado mediciones de la perdida respecto al checkpoint bf16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kngwyu/Llama-3.1-Centaur-70B-4bit-MLX
- Modelo base: https://huggingface.co/marcelbinz/Llama-3.1-Centaur-70B
- Dataset Psych-101: https://huggingface.co/datasets/marcelbinz/Psych-101
- Paper Centaur: https://arxiv.org/abs/2410.20268
- Notas de integracion (Centaur-Notes.md): https://huggingface.co/kngwyu/Llama-3.1-Centaur-70B-4bit-MLX/blob/main/Centaur-Notes.md
- Licencia del modelo: https://huggingface.co/kngwyu/Llama-3.1-Centaur-70B-4bit-MLX/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/kngwyu/Llama-3.1-Centaur-70B-4bit-MLX/blob/main/NOTICE
- Acceptable Use Policy de Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
