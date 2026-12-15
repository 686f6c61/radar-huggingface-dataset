# gabrielfior/Ministral-3-8B-Reasoning-Concise

## Resumen

Ministral-3-8B-Reasoning-Concise es un ajuste fino (fine-tune) del modelo mistralai/Ministral-3-8B-Reasoning-2512, desarrollado por el usuario gabrielfior para la competición White Circle Halo (pista `ft-mistral`). El objetivo es reducir la verbosidad del razonamiento: el modelo base tiende a seguir razonando después de haber llegado ya a la respuesta correcta, y este ajuste consigue respuestas iguales o mejores con muchas menos fichas de razonamiento, sin necesidad de instruirle explícitamente para que sea breve.

El modelo mantiene la arquitectura y el tamaño del base (8B parámetros, familia Mistral 3, multimodal image-text-to-text) y se distribuye bajo licencia Apache-2.0. Su relevancia radica en que demuestra una receta reproducible de destilación online y DPO para comprimir cadenas de razonamiento, reduciendo el consumo de contexto y la tasa de respuestas truncadas por límite de ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun tag `mistral3`); multimodal image-text-to-text |
| Parametros totales | 8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; evaluado con contexto de 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Reasoning-2512` y conserva su arquitectura transformer multimodal. El ajuste se realizo con LoRA de rango 64 aplicado unicamente a las proyecciones de atencion del modelo de lenguaje, fusionando los pesos tras cada etapa. Se siguio la receta publicada de Caveling 2 Mini, reconstruida sobre la herramienta Halo.

El entrenamiento consta de dos fases. Primero, destilacion online (SDPG de Halo, 4x H200): el modelo muestrea su propio razonamiento sobre 7.981 prompts faciles y medios (MATH niveles 1 a 4, GSM8K, seguimiento de instrucciones, ARC) y cada token se atrae hacia la misma salida del modelo con una instruccion de "pensar eficientemente", con un ancla KL respecto al base; se publica el checkpoint 10. Segundo, DPO sobre pares verificados (1x H200): el modelo de la fase 1 respondio cuatro veces a cada prompt graduable, y en 2.616 prompts con dos o mas respuestas correctas se formo un par prefiriendo la respuesta correcta mas corta sobre la mas larga, de modo que el par ensena longitud y nunca correccion. Se entreno una epoca a 1e-6 y se publica el checkpoint 80. Todos los datos de entrenamiento se generaron con el propio modelo a partir de splits publicos de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) y salida final separada.
- Razonamiento matematico (MATH, GSM8K) con cadenas de razonamiento mucho mas cortas que el modelo base.
- Seguimiento de instrucciones (evaluado con IFEval).
- Conocimiento de opcion multiple (evaluado con MMLU-Pro).
- Capacidad multimodal image-text-to-text heredada del modelo base, aunque no evaluada en este ajuste.
- Soporte de plantilla de chat identica al modelo base, con muestreo recomendado de temperatura 0,7 y top-p 0,95.
- Tool calling y uso de agentes: no evaluados segun la model card.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de MATH y GSM8K con cadenas de razonamiento muy reducidas (966 y 222 tokens de media frente a 2.793 y 1.705 del base), lo que abarata la inferencia y reduce la latencia en pipelines de resolucion automatica.
- Sistemas con limite de contexto ajustado: al generar menos tokens de razonamiento, disminuye la proporcion de respuestas truncadas (4,4% frente al 11,3% del base en MATH), lo que resulta adecuado para entornos con ventanas de contexto limitadas.
- Evaluacion de modelos de razonamiento: sirve como referencia para medir el efecto de tecnicas de compresion de cadenas de pensamiento (destilacion online + DPO) frente al modelo base.
- Asistentes conversacionales con presupuesto de tokens: el menor consumo de tokens de razonamiento permite atender mas conversaciones por GPU en despliegues con vLLM.
- Generacion de codigo asistida: aunque no se evaluo tool calling, el modelo conserva las capacidades del base y puede integrarse en pipelines de generacion de codigo con plantilla de chat estandar.
- Tareas de opcion multiple y conocimiento general: con MMLU-Pro de 0,686 frente a 0,671 del base y menos de la mitad de tokens de razonamiento, es util para clasificacion y QA de conocimiento.
- Investigacion sobre eficiencia de inferencia: la receta reproducible (LoRA rango 64, SDPG y DPO con pares verificados) permite replicar el ajuste en otros modelos de la familia Mistral.

## Benchmarks y rendimiento

Evaluacion en problemas de test reservados (971 de MATH y 1.068 de GSM8K), una muestra por problema a temperatura 0,7 y top-p 0,95, semillas 0, 1 y 2, contexto de 16.384 tokens en una H200. El recuento de tokens de razonamiento se realiza sobre los 1.537 problemas que el base resolvio en las tres semillas.

| Modelo | Precision MATH | Razonamiento MATH (tokens) | Precision GSM8K | Razonamiento GSM8K (tokens) |
|---|---|---|---|---|
| Base | 0,812 | 2.793 | 0,859 | 1.705 |
| Base con instruccion de pensar eficientemente | 0,828 | 1.947 | 0,870 | 1.231 |
| Este modelo | 0,862 | 966 | 0,903 | 222 |

Comprobacion general (semilla 0, una muestra por item):

| Benchmark | Base | Este modelo |
|---|---|---|
| IFEval (prompt-level strict accuracy) | 0,706 | 0,775 |
| MMLU-Pro (1.000 preguntas de test) | 0,671 | 0,686 |
| Razonamiento en IFEval (tokens) | 1.941 | 852 |
| Razonamiento en MMLU-Pro (tokens) | 4.446 | 2.125 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 8B parametros y el repositorio ocupa 17,9 GB en safetensors. En precision completa (fp16/bf16) se situaria en torno a 16 GB de VRAM; con cuantizacion de 8 bits o 4 bits cabria en GPUs de consumo, aunque no se publican datos de cuantizacion.
- GPU recomendadas: el autor evaluo con una H200 y entreno con 4x H200 (fase 1) y 1x H200 (fase 2).
- Cabe en GPU de consumo: no confirmado por el autor; por tamano (8B) seria viable en GPUs con 16 GB o mas en cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: vLLM, con el comando `vllm serve gabrielfior/Ministral-3-8B-Reasoning-Concise --tokenizer-mode hf --config-format hf --load-format hf`. Tambien es compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ministral-3-8B-Reasoning-Concise (este) | 8B | no disponible (evaluado a 16.384) | 0,862 | 0,903 | Apache-2.0 | Hugging Face |
| Ministral-3-8B-Reasoning-2512 (base) | 8B | no disponible (evaluado a 16.384) | 0,812 | 0,859 | Apache-2.0 | Hugging Face |
| Base con instruccion de pensar eficientemente | 8B | no disponible (evaluado a 16.384) | 0,828 | 0,870 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado solo en matematicas, seguimiento de instrucciones y conocimiento de opcion multiple; tool use y tareas de contexto largo no se probaron.
- La seleccion de checkpoints uso MATH-500 y 250 problemas de test de GSM8K, excluidos de los resultados presentados.
- Una unica ejecucion en H200 por semilla; la comprobacion general es de una sola semilla.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, por lo que permite uso comercial.
- La capacidad multimodal heredada del base no fue evaluada en este ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/gabrielfior/Ministral-3-8B-Reasoning-Concise
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/gabrielfior/ministral3-concise-reasoning-train
- Dataset de evaluacion: https://huggingface.co/datasets/gabrielfior/ministral3-concise-reasoning-eval
- Repositorio Halo: https://github.com/whitecircle/halo
