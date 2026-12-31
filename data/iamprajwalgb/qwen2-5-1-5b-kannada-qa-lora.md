# Iamprajwalgb/qwen2.5-1.5b-kannada-qa-lora

## Resumen

Iamprajwalgb/qwen2.5-1.5b-kannada-qa-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct para responder preguntas en kannada (idioma dravidico hablado en el estado indio de Karnataka). El autor del adaptador es el usuario de Hugging Face Iamprajwalgb, y el modelo resuelve el problema de la baja calidad de respuestas en kannada de un modelo base predominantemente ingles y chino.

El adaptador se entrena con QLoRA mediante la libreria Unsloth sobre 1500 pares de pregunta-respuesta en kannada extraidos del dataset charanhu/Kannada-Dataset-v03, lo que permite una adaptacion ligera (0,2 GB de repo) sin modificar los pesos originales de 1.5B parametros. Es relevante porque demuestra un enfoque de bajo coste (entrenamiento de 22,22 minutos en una Tesla T4) para mejorar un idioma de bajos recursos en un LLM compacto desplegable en hardware de consumo.

Al tratarse de un adaptador y no de un modelo completo, su uso requiere cargar el modelo base Qwen2.5-1.5B-Instruct junto con el adaptador mediante la libreria PEFT, y esta limitado a generacion de texto conversacional en contexto QA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 1.5B (modelo base); tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | QLoRA (cuantizacion de entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Kannada (kn), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar propio de la familia Qwen2.5. El adaptador se entrena con QLoRA combinando cuantizacion de 4 bits y low-rank adaptation (LoRA), tal y como indica el tag qlora y el uso de Unsloth como framework de entrenamiento. El entrenamiento se ejecuto en una GPU Tesla T4 con una duracion de 22,22 minutos sobre 1500 pares de pregunta-respuesta en kannada procedentes del dataset charanhu/Kannada-Dataset-v03, bajo supervision directa (SFT).

La variante evaluada en la model card se denomina exp3_higher_rank, lo que sugiere el uso de un rango LoRA elevado respecto a experimentos previos, aunque el valor concreto de rango, alpha y capas objetivo no se detalla. No se indica si se aplicaron tecnicas de RLHF, DPO u otros ajustes posteriores al SFT. El ajuste busca mejorar la fidelidad y cobertura del script kannada en las respuestas, que en el modelo base alcanza el 90,01% y tras el ajuste sube al 96,0%.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas (QA) en kannada e ingles.
- Ajuste especifico para mantener el uso del alfabeto kannada (96,0% de script kannada frente al 90,01% del base).
- Soporte de prompt conversacional heredado del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad multilingue limitada a kn y en segun la model card.
- Tool calling, function calling y razonamiento multi-paso: no disponibles de forma verificada en la informacion proporcionada (dependerian del modelo base, pero no se documenta su conservacion tras el ajuste).
- Modo de razonamiento, vision o audio: no disponibles.

## Casos de uso

- Atencion ciudadana en kannada: el adaptador puede responder preguntas frecuentes en kannada con mayor fidelidad ortografica que el base, reduciendo errores de script en un contexto de chatbot informativo.
- Sistemas de QA academico en kannada: respuestas a preguntas sobre contenidos de bachillerato o universidad usando pares del dataset Kannada-Dataset-v03 como referencia de dominio.
- Asistentes de administracion local en Karnataka: gestion de consultas sobre tramites y formularios en kannada, con el modelo cargado mediante PEFT para despliegues ligeros.
- Prototipado rapido de chatbots en idiomas de bajos recursos: el bajo coste del adaptador (0,2 GB) permite iterar sobre nuevas variantes LoRA para otros dominios en minutos y con una GPU T4.
- Fine-tuning continuado como punto de partida: sirve como base para aplicar nuevos adaptadores sobre Qwen2.5-1.5B-Instruct dirigidos a tareas especificas en kannada sin reentrenar el modelo completo.
- Evaluacion comparativa de tecnicas de adaptacion: el autor reporta metricas (chrF, Token F1, Exact Match, porcentaje de script) que permiten comparar LoRA frente a prompting few-shot en el mismo modelo base.
- Despliegue en entornos con recursos limitados: al heredar 1.5B parametros del base, puede correr en hardware de gama media con cuantizacion adicional, util para pruebas locales en desarrollo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (kannada QA):

| Modelo | chrF | Token F1 | Exact Match | Script kannada (%) |
|---|---|---|---|---|
| Base (Qwen2.5-1.5B-Instruct) | 15,86 | 6,3 | 0,0 | 90,01 |
| Prompt-Only (System + 3-shot) | 7,13 | 0,0 | 0,0 | 94,34 |
| Fine-Tuned LoRA (exp3_higher_rank) | 14,83 | 11,41 | 0,0 | 96,0 |

El adaptador mejora Token F1 (6,3 a 11,41) y el porcentaje de script kannada (90,01% a 96,0%) frente al base, mientras que chrF disminuye ligeramente (15,86 a 14,83). El enfoque prompt-only con few-shot empeora claramente frente al base en todas las metricas salvo en script. No se reportan benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; para un modelo base de 1.5B en cuantizacion 4 bits se situa en torno a 1-2 GB, y en fp16 en torno a 3-4 GB, aunque estos valores son estimaciones basadas en el tamano del modelo base y no cifras oficiales.
- GPU recomendadas: el propio entrenamiento se realizo en una Tesla T4 (16 GB); cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar el modelo en cuantizacion 4 bits.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo tipo RTX 3060, RTX 4060 y superiores en cuantizaciones bajas, aunque no se reportan mediciones oficiales.
- Opciones de despliegue: la libreria de referencia es PEFT (obligatoria para cargar el adaptador sobre Qwen2.5-1.5B-Instruct). El uso con vLLM, llama.cpp, Ollama o TGI requeriria fusionar el adaptador con el base o convertir los pesos, y no se documenta soporte oficial en la informacion proporcionada.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (22,22 minutos en Tesla T4 para 1500 ejemplos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en kannada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iamprajwalgb/qwen2.5-1.5b-kannada-qa-lora (este) | 1.5B base + LoRA | no disponible | chrF 14,83; F1 11,41; script 96,0% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | chrF 15,86; F1 6,3; script 90,01% | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA en kannada de la misma base | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

La unica comparativa cuantitativa disponible es frente al propio modelo base; no se han publicado en la informacion proporcionada datos de modelos comparables alternativos especificos para QA en kannada.

## Limitaciones y advertencias

- Al ser un adaptador LoRA, no funciona de forma autonoma: requiere cargar Qwen/Qwen2.5-1.5B-Instruct junto con el adaptador usando PEFT.
- Exact Match igual a 0,0 en todos los modelos evaluados, lo que indica que las respuestas no coinciden literalmente con las referencias y pueden diferir en formulacion.
- chrF del adaptador es inferior al del base (14,83 frente a 15,86), por lo que la mejora no es uniforme en todas las metricas.
- El conjunto de entrenamiento es pequeno (1500 pares), lo que limita la generalizacion a dominios no cubiertos en charanhu/Kannada-Dataset-v03.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; al heredar el comportamiento del base, es esperable en preguntas fuera del dominio de entrenamiento.
- No se documenta conservacion de capacidades del base como tool calling o razonamiento multi-paso tras el ajuste.
- Uso comercial permitido por la licencia Apache 2.0, pero deben respetarse las condiciones heredadas de Qwen2.5-1.5B-Instruct y del dataset charanhu/Kannada-Dataset-v03.
- No se han publicado configuraciones detalladas de LoRA (rango, alpha, modulos objetivo) ni hiperparametros de entrenamiento, lo que dificulta reproducir el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Iamprajwalgb/qwen2.5-1.5b-kannada-qa-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/charanhu/Kannada-Dataset-v03
- Pagina de Unsloth: https://huggingface.co/unsloth (no enlazada en la model card, referencia del framework citado)
- Pagina de PEFT: https://huggingface.co/docs/peft (no enlazada en la model card, libreria de carga del adaptador)
