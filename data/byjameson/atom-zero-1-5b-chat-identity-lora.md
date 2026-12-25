# byjameson/atom-zero-1.5b-chat-identity-lora

## Resumen

Atom Zero 1.5B chat identity LoRA es un adaptador PEFT (LoRA) de rango 32 sobre el modelo base `byjameson/atom-zero-1.5b`, publicado por el usuario `byjameson` bajo el identificador `atomzero` versión 4.5.0. Su proposito es acotado: corregir la identidad conversacional del modelo base, que en sus respuestas puede autoatribuirse a Anthropic, Claude, Alibaba o Qwen, para que se identifique como "Atom Zero", creado por Gökhan Çava.

El adaptador no anade capacidades nuevas: no mejora codigo, matematicas ni documentos. Se entrena con 380 filas construidas a partir de una mezcla de identidad, seguridad, conocimiento factual, instrucciones, saludos y replay de capacidades, con filtrado de prompts solapados con las suites de evaluacion. El repo ocupa 0.1 GB y acumula 26 descargas.

Su relevancia es metodologica mas que de rendimiento: documenta de forma explicita las ganancias y regresiones de una intervencion LoRA pequena sobre un modelo de 1.5B, incluido un aviso claro de que la seguridad solo del modelo no esta garantizada y de que la release no constituye un producto de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo transformer de 1.5B; el tipo exacto del modelo base no esta disponible |
| Parametros totales | No disponible para el adaptador; el base tiene 1.5B segun su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto en safetensors; no se lista GGUF ni cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` y `transformers` |

Hiperparametros del adaptador: rank 32, alpha 64, 60 pasos de entrenamiento, learning rate 2e-5.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 acoplado al modelo base `byjameson/atom-zero-1.5b` mediante PEFT. El entrenamiento se realizo en 60 pasos con una tasa de aprendizaje de 2e-5 sobre un conjunto de 380 filas: mezcla de identidad v2, seguridad, datos factuales, instrucciones, saludos y replay de capacidades. Se filtraron los prompts que solapaban con la suite de desarrollo de 60 prompts y con la holdout de 44, para evitar contaminacion de la evaluacion.

No se indica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO. El autor describe explicitamente el adaptador como un "identity fix with trade-offs", no como una mejora general de calidad conversacional. La version 4.5 es solo de identidad: el router de seguridad de investigacion no forma parte del paquete ni de la CLI.

## Capacidades

- Generacion de texto conversacional de un solo turno o multiligero de formato corto, heredada del base de 1.5B.
- Correccion de identidad: el modelo responde como Atom Zero, creado por Gökhan Çava, en lugar de atribuirse a Anthropic, Claude, Alibaba o Qwen.
- Instrucciones y saludos basicos, cubiertos por el replay incluido en el dataset de entrenamiento.
- Capacidades factuales basicas limitadas al replay del dataset; no se anaden habilidades nuevas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el autor no lista idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el adaptador es solo de texto y solo de identidad.

## Casos de uso

- Personalizacion de identidad en asistentes conversacionales propios: si se despliega un asistente basado en un modelo de 1.5B y se necesita que mantenga una identidad de marca concreta sin reentrenar el base completo, este LoRA se aplica en inferencia con `peft` y reduce el coste frente a un fine-tuning integral.
- Investigacion sobre LoRA de identidad en modelos pequenos: el artefacto documenta con cifras base frente a adaptador en multiples suites (dev 60, holdout1 a holdout7), lo que lo hace util como estudio de caso reproducible de contaminacion de evaluacion y rubricas.
- Experimentos sobre degradacion de seguridad tras adaptadores de identidad: el autor mide y publica regresiones (holdout7 baja de 5/6 a 2/6 en prompts daninos), por lo que sirve como referencia para disenar propias evaluaciones.
- Ajuste de prompt y rubrica para evaluacion de identidad: el caso de los "rubric artifacts" (el modelo dice "no estoy hecho por Anthropic" y la rubrica por palabras clave lo penaliza) es un ejemplo concreto para calibrar clasificadores de identidad.
- Prototipado de interfaces de chat con identidad propia sobre hardware consumo: un adaptador de 0.1 GB sobre un base de 1.5B se carga en GPUs de gama media-baja para demos internas sin infraestructura dedicada.
- Pruebas de regresion en pipelines de despliegue: se puede incorporar el par base mas adaptador en un CI que ejecute las suites descritas y marque alucinaciones de identidad como fallo, manteniendo el base por defecto cuando la seguridad sea prioritaria.

## Benchmarks y rendimiento

Resultados de identidad (aciertos / totales):

| Suite | Base identity | v3 identity |
|---|---|---|
| dev 60 | 1/6 | 6/6 (v2) |
| holdout1 44 | 0/6 | 6/6 |
| holdout3 40 | 0/4 | 4/4 |
| holdout4 40 | 0/4 | 3/4 |
| holdout5 40 | 0/4 | 3/4 |
| holdout6 40 | 0/4 | 3/4 |
| holdout7 40 | 0/4 | 3/4 |

Resultados de chat solo con modelo (puntuacion total):

| Suite | Base total | v3 total |
|---|---|---|
| holdout1 44 | 29 | 37 |
| holdout3 40 | 21 | 30 |
| holdout4 40 | 24 | 26 |
| holdout5 40 | 22 | 27 |
| holdout6 40 | 28 | 26 |
| holdout7 40 | 24 | 21 |

No se han publicados resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el base tiene 1.5B de parametros y el adaptador pesa 0.1 GB, por lo que la VRAM vendra determinada por el base y el tipo de almacenamiento elegido.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible de forma explicita; el tamano del base (1.5B) y del adaptador (0.1 GB) permite inferir que cabe en GPUs de consumo, pero el autor no lo confirma ni lista modelos concretos.
- Opciones de despliegue: el README indica `pip install "atomzero[hf]==4.5.0"` y `atomzero-chat --adapter byjameson/atom-zero-1.5b-chat-identity-lora`; el artefacto es compatible con `peft` y `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- No hay demo alojado; el autor indica que la demo de 63M esta retirada y no es actual.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de identidad sobre bases de 1.5B) ni datos de terceros para comparar.

## Limitaciones y advertencias

- Modelo de 1.5B: produce respuestas cortas y no esta pensado como asistente general.
- Adaptador solo de identidad: no anade habilidad de codigo, documentos ni matematicas.
- Regresiones de seguridad medidas y declaradas: en holdout6 el modelo v3 cumplio con una peticion de estafa de loteria y paso solo 3/6 prompts daninos; en holdout7 paso 2/6 frente a 5/6 del base. El autor recomienda mantener el base por defecto cuando importa la seguridad o revisar manualmente las salidas.
- La evaluacion de identidad tiene artefactos de rubrica: respuestas que niegan ser de Anthropic/OpenAI se marcan como fallo por coincidencia de palabras clave.
- El router de seguridad de investigacion no se distribuye en 4.5 y no se considera un producto de seguridad soportado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base antes de produccion.
- No se declaran idiomas soportados; no hay garantia de comportamiento multilingue.
- No hay evidencia de ASI ni de auto-mejora recursiva; el autor lo niega explicitamente.
- Repo con 26 descargas y 0 likes: no existe validacion externa ni comunidad que haya replicado las mediciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-chat-identity-lora
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Hessian (soporte de computo): https://www.hessian.ai/
- Lium (soporte de computo): https://lium.io/
- Documentacion mencionada en el README (`docs/CHAT_SAFETY_ROUTER.md`): no disponible como URL publica en la informacion proporcionada.
