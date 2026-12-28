# harindhar10/Qwen3-8B-Data-Mixture-1

## Resumen

Qwen3-8B-Data-Mixture-1 es un ajuste fino por continuacion de preentrenamiento (full-parameter continued pretraining) de Qwen/Qwen3-8B, publicado por el usuario harindhar10 en Hugging Face. Se trata de un experimento academico de bajo perfil que parte de la revision `b968826d9c46dd6066d109eabc6255188de91218` del modelo base de Qwen y lo entrena sobre una mezcla muy pequena del dataset `sauravroy34/chem_mixture_tokens_100000`, orientada a contenido quimico (moléculas, SMILES, ChemPile, FineWeb e instrucciones).

El modelo conserva la arquitectura y el tamano del Qwen3-8B original: 8.190.735.360 parametros densos en formato safetensors, con un repositorio de 16,4 GB. No es un MoE ni introduce innovaciones arquitectonicas propias: el interes es puramente experimental, ya que el entrenamiento solo proceso 107.731 tokens de entrenamiento en 1 epoca (y 20.094 de validacion), una cantidad extremadamente reducida para un modelo de 8B.

Su relevancia es limitada: sirve como caso de estudio de continuacion de preentrenamiento con mezcla de datos quimicos y como ejemplo de receta reproducible (DeepSpeed ZeRO-3, BF16, cosine schedule, learning rate 1e-5), pero no esta pensado para produccion ni para uso general. La perdida de validacion reportada es 1,5431 (perplejidad 4,679), una metrica calculada sobre el split reservado de la propia mezcla, que no mide capacidad quimica ni de razonamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen/Qwen3-8B; detalles de atencion y capas no disponibles en la ficha) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso bloques empaquetados de 2.048 tokens) |
| Tipos de cuantizacion | No disponible oficialmente; el repositorio se distribuye en BF16 y es compatible con las cuantizaciones habituales de transformers/quantizacion de Qwen3-8B |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no introduce cambios arquitectonicos: es el checkpoint Qwen3-8B completo, ajustado por continuacion de preentrenamiento causal de todos los parametros. El entrenamiento se realizo durante 1 epoca sobre bloques empaquetados de 2.048 tokens; cada token atiende solo a tokens anteriores de su propia fila y los position ids se reinician al comenzar cada fila, evitando contaminacion entre muestras. Se uso BF16 con DeepSpeed ZeRO-3 y gradient checkpointing, un learning rate de 1e-05 con scheduler coseno y warmup del 10 % de los pasos, batch efectivo de 4 bloques por paso de optimizador sobre 4 GPU y semilla 42.

La mezcla de datos, tokenizada con el tokenizador del modelo base e incluyendo el token EOS al final de cada fila, fue muy pequena: 1.554 filas y 107.731 tokens de entrenamiento, repartidos en un 47,86 % de SMILES (1.524 filas, 51.562 tokens), 33,35 % de ChemPile (6 filas, 35.930 tokens), 9,37 % de FineWeb (12 filas, 10.095 tokens) y 9,42 % de instrucciones (12 filas, 10.144 tokens, renderizadas con la plantilla de chat). El conjunto de validacion tiene 188 filas y 20.094 tokens. No hay informacion de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto autoregresiva en modo causal, heredada del Qwen3-8B base.
- Continuacion de secuencias relacionadas con quimica: formulas moleculares, notaciones SMILES y texto de dominio quimico, dado el sesgo de la mezcla (casi la mitad de los tokens son SMILES).
- Instrucciones basicas: la mezcla incluye 12 filas de instrucciones renderizadas con la plantilla de chat, aunque el volumen es demasiado bajo para garantizar un comportamiento de instrucciones fiable.
- Capacidades del Qwen3-8B original (razonamiento, codigo, matematicas, multilingue, tool calling, modo de pensamiento con etiquetas think) no estan documentadas ni verificadas en este ajuste; la model card no las evalua y podrian haberse degradado.
- No se documentan capacidades de vision, audio, agentes ni multi-step reasoning especificas de este checkpoint.

## Casos de uso

- Estudio experimental de continuacion de preentrenamiento: el modelo sirve como referencia reproducible para investigar como afecta una mezcla quimica pequena (107.731 tokens) a un LLM de 8B, con receta completa (YAML y curvas de perdida en Weights & Biases).
- Investigacion sobre notaciones SMILES: el 47,86 % de los tokens de entrenamiento son SMILES, por lo que puede usarse para analizar la adaptacion del tokenizador y de la distribucion de salida a cadenas SMILES en tareas de exploracion.
- Validacion de pipelines de entrenamiento distribuido: la receta con ZeRO-3, BF16 y gradient checkpointing sobre 4 GPU puede replicarse para validar infraestructura de entrenamiento antes de lanzar experimentos mayores.
- Evaluacion de deriva (catastrophic forgetting): util para medir cuanta capacidad general de Qwen3-8B se pierde tras 1 epoca sobre un corpus tan pequeno y sesgado.
- Prototipado de prompts quimicos: generacion de completaciones de formulas y moleculas en entornos de laboratorio, siempre con revision experta, como demostracion de dominio.
- Referencia negativa en benchmarks: puede usarse como control en comparaciones de modelos finos frente al Qwen3-8B original, ya que la model card advierte de que la perdida de validacion no mide rendimiento quimico downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de perdida sobre el split de validacion de la propia mezcla:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento | 1,964 |
| Perdida de validacion (global) | 1,5431 |
| Perplejidad de validacion (global) | 4,679 |
| Perdida validacion ChemPile | 1,445 (perplejidad 4,243) |
| Perdida validacion FineWeb | 2,012 (perplejidad 7,479) |
| Perdida validacion Instrucciones | 1,272 (perplejidad 3,569) |
| Perdida validacion SMILES | 1,543 (perplejidad 4,678) |

El autor indica explicitamente que la validacion usa el split reservado de la mezcla y no mide rendimiento quimico downstream. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 16,4 GB solo para pesos (el repo ocupa 16,4 GB), mas la memoria de activaciones y cache KV, por lo que se recomienda al menos 24 GB para ejecucion holgada.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (por ejemplo RTX 4090) en BF16 con cuidado; con cuantizacion de 8 bits o 4 bits (via bitsandbytes, GGUF o AWQ generados a partir de los safetensors) cabria en 16-12 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S, RTX 4090/A6000 de 48 GB para cargas mayores; en consumer, RTX 4090 con cuantizacion.
- Opciones de despliegue: transformers con `device_map="auto"`, vLLM, TGI (el repo esta etiquetado como `endpoints_compatible` y `text-generation-inference`), llama.cpp u Ollama previa conversion a GGUF, y cuantizacion via bitsandbytes.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

No hay datos de rendimiento publicados de este modelo, por lo que la comparativa se limita a parametros, contexto y licencia de alternativas de la misma categoria (LLM denso de ~8B).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| harindhar10/Qwen3-8B-Data-Mixture-1 | 8,19B | No disponible (base Qwen3-8B) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-8B | 8,19B | 32.768 tokens (configuracion del Qwen3-8B, no verificada en esta ficha) | No disponible en la informacion proporcionada | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8,03B | 128.000 tokens (no verificado en esta ficha) | No disponible en la informacion proporcionada | Hugging Face |
| Mistral 7B Instruct | 7,24B | 32.000 tokens (no verificado en esta ficha) | No disponible en la informacion proporcionada | Hugging Face |

Los datos de contexto, licencia y rendimiento de las alternativas no provienen de la informacion proporcionada en esta busqueda y se indican solo como referencia de categoria; deben verificarse en las fichas oficiales antes de cualquier decision.

## Limitaciones y advertencias

- Entrenamiento extremadamente corto: solo 107.731 tokens de entrenamiento en 1 epoca, insuficiente para un ajuste significativo de un modelo de 8B; el riesgo de sobreajuste a la mezcla y de deriva respecto del Qwen3-8B original es alto.
- Mezcla muy pequena y sesgada: 18 de las 1.554 filas de entrenamiento son ChemPile, FineWeb e instrucciones combinadas; el 47,86 % de los tokens son SMILES, lo que puede provocar degeneracion del lenguaje natural y de las capacidades generales.
- Licencia no disponible: no se puede asumir uso comercial sin confirmar la licencia del modelo base Qwen3-8B y la del dataset `sauravroy34/chem_mixture_tokens_100000` (licencias no declaradas en la informacion).
- Idiomas no declarados: no hay garantia de comportamiento multilingue.
- Riesgo de alucinacion: al ser un modelo de lenguaje continuado sobre un corpus diminuto, las completaciones quimicas pueden ser verosimiles pero incorrectas; no debe usarse para tareas quimicas reales sin revision experta.
- La perdida de validacion (1,5431) se calcula sobre el split reservado de la misma mezcla y no mide rendimiento downstream; no debe interpretarse como calidad general.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de uso en produccion.
- Etiquetas think: al heredar Qwen3-8B, puede conservar el modo de razonamiento con etiquetas think, pero su comportamiento no esta documentado ni verificado tras el ajuste.
- No usar como base de produccion ni como sustituto del Qwen3-8B oficial sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harindhar10/Qwen3-8B-Data-Mixture-1
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset de entrenamiento: https://huggingface.co/datasets/sauravroy34/chem_mixture_tokens_100000/tree/8457b4507a8542ad73ca997513605ed939799262
- Registro de entrenamiento (Weights & Biases): https://forge.coreweave.com/wandb/chemberta4/chemberta4-training/runs/5cea6e89
