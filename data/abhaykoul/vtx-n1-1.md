# Abhaykoul/vtx-n1.1

## Resumen

vtx-n1.1 es una actualizacion en curso del modelo VTXAI/vtx-n1, un modelo de lenguaje de aproximadamente 98,8 millones de parametros con una arquitectura hibrida basada en capas GatedDeltaNet-2 con bucles ("looped") combinadas con atencion y un vocabulario de 4160 tokens. Lo desarrolla el usuario Abhaykoul, y segun la model card se trata de un upgrade sobre el modelo base original de VTXAI.

El objetivo declarado de esta version es ampliar el soporte linguistico a hindi, hinglish, kashmiri y dogri mediante una extension de tokenizer solo aditiva (append-only), seguida de un preentrenamiento continuado (continued pretraining) sobre una mezcla de datos indicos, matematicas y ciencias, con replay de datos en ingles. Ademas, se planea un ajuste de instrucciones orientado a evaluaciones tipo IFEval y MMLU.

En el momento de la consulta, el repositorio contiene unicamente el tokenizer extendido (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`), la lista de tokens nuevos con su descomposicion en subtokens del tokenizer base (`new_tokens.json`) y los pesos en safetensors del modelo (100.378.188 parametros en metadatos del Hub, repo de 0,2 GB). El modelo figura como trabajo en progreso, sin descargas ni likes, y carece de pipeline, licencia e idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GatedDeltaNet-2 con bucles ("looped") + atencion (heredada del modelo base vtx-n1) |
| Parametros totales | 100.378.188 (metadatos del Hub); el modelo base vtx-n1 declara 98,8M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el Hub; la model card menciona hindi, hinglish, kashmiri, dogri e ingles como objetivo de la extension |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Vocabulario | 4160 tokens del modelo base, ampliado con extension append-only (tokens nuevos listados en `new_tokens.json`) |
| Codigo personalizado | si (`custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo se describe como un "looped GatedDeltaNet-2 + attention model": una arquitectura hibrida que combina capas GatedDeltaNet-2 (una familia de atencion lineal/SSM con estado recurrente) aplicadas en bucle, junto con capas de atencion clasica, y un vocabulario reducido de 4160 tokens. El modelo base VTXAI/vtx-n1 tenia 98,8M de parametros; esta version reporta 100.378.188 parametros, coherente con la ampliacion del vocabulario.

El proceso de entrenamiento previsto por el autor incluye tres fases: extension del tokenizer con nuevos tokens cuyas inicializaciones de embedding se derivan de la descomposicion en subtokens del tokenizer base (documentada en `new_tokens.json`); preentrenamiento continuado (CPT) sobre una "Hindi / Hinglish / Kashmiri / Dogri CPT mix" combinada con datos de matematicas y ciencias y replay de ingles; y ajuste de instrucciones para evaluaciones estilo IFEval y MMLU. No se proporcionan detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si se empleo RLHF o DPO. La model card no indica si las fases de CPT y ajuste de instrucciones estan ya completadas.

## Capacidades

- Generacion de texto autoregresiva con una arquitectura hibrida SSM/atencion de bajo coste computacional.
- Objetivo declarado de soporte multilingue para hindi, hinglish, kashmiri y dogri, ademas de ingles (segun la model card; no verificado en el Hub).
- Capacidad de seguir instrucciones en estilo evaluacion IFEval y responder preguntas tipo MMLU, segun el proposito declarado del ajuste de instrucciones.
- Incluye plantilla de chat (`chat_template.jinja`) para formateo conversacional.
- Razonamiento en matematicas y ciencias como parte de la mezcla de preentrenamiento continuado declarada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni un modo de razonamiento explicito; no disponible.

## Casos de uso

- Investigacion sobre arquitecturas hibridas SSM/atencion: el modelo sirve como banco de pruebas para estudiar el comportamiento de GatedDeltaNet-2 con bucles frente a transformers convencionales de tamano similar (100M).
- Procesamiento de texto en lenguas indicas minoritarias: la extension del tokenizer para kashmiri y dogri permite experimentar con generacion y clasificacion en lenguas con escasa representacion en tokenizers occidentales, reduciendo el coste en tokens por palabra.
- Prototipado de asistentes conversacionales en hinglish: la plantilla de chat y el preentrenamiento continuado sobre hinglish lo hacen apto para pruebas iniciales de interaccion conversacional en entornos con recursos limitados.
- Experimentos de ajuste fino academico: con 100M de parametros cabe en una sola GPU consumer, lo que facilita investigacion de bajo presupuesto sobre tecnicas de instruction tuning y RLHF.
- Evaluacion comparativa de tokenizers extendidos: el repositorio incluye `new_tokens.json` con las descomposiciones, util para reproducir metodologias de inicializacion de embeddings en tokenizer expansion.
- Docencia y demos de despliegues ligeros: puede ejecutarse en CPU o en GPUs de gama de entrada para ilustrar el ciclo completo de extension de vocabulario, continued pretraining y evaluacion con IFEval/MMLU.
- Generacion de contenido matematico-cientifico en ingles e hindi como aplicacion secundaria, sujeto a los resultados del CPT declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la intencion de evaluar el modelo frente a VTXAI/vtx-n1 en siete benchmarks (no especificados en el texto) mas MMLU e IFEval, pero no reporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,2 GB de pesos (100.378.188 parametros x 2 bytes), mas cache de estado; en int8 o int4 bajaría a unos 0,1 y 0,05 GB respectivamente, aunque la cuantizacion no esta documentada.
- GPU recomendadas: no disponible documentacion especifica; por tamano, cualquier GPU con 2-4 GB de VRAM es suficiente, incluyendo GTX 1650, RTX 3050, RTX 3060, RTX 4060 o superiores.
- Cabe en cualquier GPU consumer actual y en CPU (el repo pesa 0,2 GB).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, transformers con `trust_remote_code=True`; las dos primeras solo si existen conversores para GatedDeltaNet-2 (no disponible).
- Latencia y throughput: no disponibles; la arquitectura SSM hibrida en teoria ofreceria costes subcuadraticos frente a transformers, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vtx-n1.1 (este modelo) | 100,4M | no disponible | Hibrida GatedDeltaNet-2 + atencion | no disponible | safetensors, custom_code |
| VTXAI/vtx-n1 | 98,8M | no disponible | Hibrida GatedDeltaNet-2 + atencion, vocab 4160 | no disponible | safetensors |
| SmolLM2-135M (referencia de la misma clase de tamano) | 135M | 8192 | Transformer | Apache 2.0 | safetensors, GGUF, amplio ecosistema |
| Qwen2.5-0.5B (referencia ligeramente mayor) | 494M | 32768 | Transformer | Apache 2.0 | safetensors, GGUF, amplio ecosistema |

Los modelos de referencia se incluyen por tamano de parametros; no se dispone de comparaciones directas de rendimiento entre vtx-n1.1 y alternativas similares.

## Limitaciones y advertencias

- Modelo marcado como "work in progress": el repositorio solo contiene tokenizer y pesos sin confirmacion de que el CPT y el instruction tuning esten completados.
- Licencia no declarada en el Hub, lo que impide confirmar el uso comercial; se debe consultar al autor antes de cualquier despliegue productivo.
- Parametros en `custom_code`: la carga requiere `trust_remote_code=True`, con el riesgo de seguridad asociado a ejecutar codigo del repositorio.
- Tamano de 100M de parametros: capacidad de razonamiento, conocimiento del mundo y adherencia a instrucciones limitadas en comparacion con modelos de varios miles de millones; riesgo alto de alucinacion en consultas factuales.
- Vocabulario de 4160 tokens: inusualmente pequeno, con el consiguiente coste por secuencia mas elevado y probable perdida de calidad en tokenizacion de caracteres no cubiertos.
- Idiomas no declarados oficialmente en el Hub; el soporte de hindi, hinglish, kashmiri y dogri es una afirmacion de la model card sin evaluacion publicada.
- No hay datos sobre sesgos, longitud de contexto maxima, cuantizaciones disponibles ni comportamiento en tool calling; no apto para casos de uso que dependan de esas capacidades.
- Cero descargas y cero likes en el Hub: modelo sin validacion externa por la comunidad.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Abhaykoul/vtx-n1.1
- Modelo base: https://huggingface.co/VTXAI/vtx-n1
- Herramienta ML Intern (etiqueta `ml-intern`): https://hf.co/chat?mode=ml-intern
- Prompt de continuacion (CPT) sugerido por el autor: https://hf.co/chat?mode=ml-intern&prompt=Continue%20training%20Abhaykoul%2Fvtx-n1.1%20on%20the%20Hindi%20Hinglish%20Kashmiri%20Dogri%20CPT%20mix
- Prompt de comparacion sugerido por el autor: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20Abhaykoul%2Fvtx-n1.1%20against%20VTXAI%2Fvtx-n1%20on%20the%20seven%20card%20benchmarks%20plus%20MMLU%20and%20IFEval
