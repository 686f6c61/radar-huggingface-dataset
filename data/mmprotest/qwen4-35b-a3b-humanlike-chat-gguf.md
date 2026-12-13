# mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF

## Resumen

Qwen4-35B-A3B-Humanlike-Chat es un ajuste fino del modelo Qwen4-35B-A3B-Uncensored de OpenUncensored, orientado a conversacion casual, roleplay y chat de personajes. Lo publica el usuario mmprotest en formato GGUF, con el objetivo explicito de reducir el "ruido de asistente" tipico de los modelos alineados para tareas y producir respuestas cortas y naturales en conversaciones informales. La arquitectura subyacente es la del Qwen4-35B-A3B de Qwen, un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B activos por token.

El modelo se ha destilado a partir de las respuestas de Humanlike Chat 2.0 de LessThanThreeAI para ensenar un registro conversacional mas coloquial, con turnos medios de unas 5 palabras y una tasa de preguntas de en torno al 11% en las pruebas del autor. Se distribuye exclusivamente en cuantizaciones GGUF para llama.cpp, con variantes desde IQ3_XXS hasta BF16, e incluye un proyector de vision separado, lo que sugiere que el modelo base conserva capacidades multimodales.

Es relevante para desarrolladores que necesitan un modelo de chat con personalidad y respuestas concisas que quepa en hardware de consumo: la cuantizacion IQ4_XS ocupa unos 28,31 GB y, segun el autor, se ejecuta en una RTX 5090 con un consumo de unos 16,5 GiB de VRAM para modelo y contexto de 4.096 tokens. La licencia es no comercial para esta release, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 55.518.065.792 (segun safetensors del repo) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | No especificada en la model card; el ejemplo de llama.cpp usa 4.096 tokens |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Other (see-license-and-notice); uso no comercial para investigacion |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F32; BF16 en safetensors disponible en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 55.518.065.792 parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. Sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored se aplico un ajuste fino por destilacion de las respuestas de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0, orientado a modificar el registro conversacional mas que las capacidades cognitivas. El autor publica tambien el adaptador LoRA combinado en F32 para cargarlo sobre el GGUF del modelo base con fuerza 1.0.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset de destilacion ni si hubo etapas de RLHF o DPO adicionales. La model card menciona un uso de "thinking" desactivable mediante `--reasoning off` en llama.cpp, lo que implica que el modelo base incorpora etiquetas think, aunque el ajuste esta pensado para operar con razonamiento desactivado. Se incluye una matriz de importancia (imatrix) para las cuantizaciones IQ y un proyector de vision BF16 separado (mmproj), lo que apunta a que el modelo base es multimodal.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas deliberadamente breves (media de 4,97 palabras por turno en 432 turnos de prueba).
- Roleplay y chat de personajes, con integracion documentada en SillyTavern mediante API compatible con OpenAI.
- Estilo conversacional casual: menor frecuencia de formulacion de preguntas (10,9% de los turnos) y menor distancia estilistica respecto a la referencia de destilacion (reduccion del 91,8% frente al base).
- Capacidad multimodal potencial a traves del proyector de vision incluido (mmproj-BF16.gguf), aunque la model card no documenta casos de uso de vision.
- Modo de razonamiento desactivable: con thinking activado tiende a respuestas mas largas y convencionales.
- No se documenta soporte explicito de tool calling, function calling ni flujos de agentes multi-paso.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Chat de compania y conversacion casual: el modelo esta ajustado para responder en pocas palabras y sin formulas de asistente, lo que encaja en aplicaciones de bienestar digital o acompanamiento conversacional donde la brevedad se percibe como naturalidad.
- Roleplay y ficcion interactiva: con plantillas de personaje en SillyTavern o frontends compatibles, el registro coloquial y la baja tasa de preguntas reducen la sensacion de interrogatorio y favorecen el desarrollo de escenas.
- Prototipado de personajes para videojuegos o narrativa ramificada: al ejecutarse en llama.cpp con cuantizacion IQ4_XS en una GPU de consumo, permite iterar localmente sobre guiones y personalidades sin coste de API.
- Generacion de dialogos para guiones y contenido creativo: la salida corta y coloquial sirve como borrador de lineas de dialogo que luego se editan, reduciendo el trabajo de recorte de respuestas excesivamente formales.
- Investigacion sobre estilo conversacional y destilacion: el repositorio publica el LoRA combinado, la imatrix y mediciones de estilo, lo que lo hace util como caso de estudio reproducible de ajuste de registro sin reentrenamiento completo.
- Despliegue local en estaciones de trabajo con GPU de gama alta: el ejemplo del autor con RTX 5090 y 4.096 tokens de contexto sirve para entornos de demostracion o pruebas internas de experiencia conversacional.
- Evaluacion comparativa de modelos "uncensored" en entornos controlados: al derivar de un base sin censura, permite estudiar comportamiento en dominios sensibles siempre que se respete la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de estilo conversacional:

| Metrica | Humanlike Chat | Referencia (Humanlike Chat 2.0) |
|---|---|---|
| Longitud media de respuesta (palabras, 432 turnos) | 4,97 | 4,07 |
| Turnos con signo de interrogacion | 10,9% | 7,2% |
| Distancia estilistica superficial frente a la referencia | Reduccion del 91,8% respecto al base | No aplica |

## Requisitos de hardware

- VRAM estimada: IQ3_XXS (26,80 GB) requiere aproximadamente 28-30 GB con contexto corto; IQ4_XS (28,31 GB) unos 16,5 GiB en el ejemplo del autor con 4.096 tokens, gracias a que parte de la tabla n-grama reside en memoria host y disco; Q4_K_M (35,52 GB) en torno a 37-39 GB; Q5_K_M (40,39 GB) unos 42-44 GB; Q6_K (50,60 GB) y Q8_0 (59,08 GB) requieren GPUs de 48-80 GB o reparto entre GPU y CPU.
- GPU recomendadas: RTX 5090 (32 GB) para IQ4_XS segun el autor; A100 80 GB o H100 para Q6_K, Q8_0 y BF16; RTX 4090 (24 GB) no admite IQ4_XS completo con contexto amplio y obliga a offload parcial a CPU.
- Cabe en GPU de consumo: IQ3_XXS e IQ4_XS en RTX 5090; en RTX 4090 solo con offload parcial o cuantizaciones mas agresivas de las publicadas.
- Opciones de despliegue: llama.cpp (build b12973 o superior con soporte Qwen4exp), llama-server con `--jinja --reasoning off`, y cualquier frontend compatible con API OpenAI como SillyTavern. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor solo indica que IQ4_XS se ejecuta en RTX 5090 con 4.096 tokens de contexto y unos 16,5 GiB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Humanlike-Chat (este) | 55,5B totales, ~3B activos | No especificado (ejemplo a 4.096) | No comercial (see-license-and-notice) | GGUF en HF | Ajuste de estilo conversacional sobre base uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5B totales, ~3B activos | No disponible | No disponible | GGUF y safetensors en HF | Modelo base sin ajuste de estilo; respuestas mas de asistente |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | 27B (aproximado por el nombre) | No disponible | No disponible | HF | Referencia de destilacion; registro conversacional similar |
| Qwen/Qwen4-35B-A3B | 55,5B totales, ~3B activos | No disponible | Apache 2.0 (upstream) | HF | Modelo original de Qwen; alineado para tareas y asistencia |

## Limitaciones y advertencias

- Licencia no comercial: la release se declara para investigacion no comercial, aunque los componentes upstream sean Apache 2.0. Cualquier uso en producto requiere contactar con el autor.
- Solo ingles: no se declaran capacidades multilingues, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el ajuste prioriza estilo sobre precision, y la propia model card advierte que un prompt de asistente puede recuperar formulas genericas.
- Comportamiento "uncensored": el modelo base carece de filtros de seguridad, lo que implica riesgo de generar contenido inapropiado y exige moderacion externa en cualquier despliegue con usuarios.
- Contexto limitado en la practica: el ejemplo oficial usa 4.096 tokens; no se documenta la ventana nativa del modelo base ni su comportamiento con contextos largos.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling fiable.
- Dependencia de builds recientes de llama.cpp (b12973 o superior con Qwen4exp); versiones antiguas pueden no cargar el modelo correctamente.
- El uso de la tabla n-grama en memoria host y disco anade requisitos de almacenamiento y puede afectar la latencia en funcion del hardware.
- Las metricas de estilo del autor son mediciones nativas del modelo y no equivalen a evaluaciones de calidad objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF
- Version BF16 en safetensors: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF del modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Referencia de destilacion: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF/blob/main/NOTICE
- Configuracion de SillyTavern: https://docs.sillytavern.app/usage/api-connections/openai/
- Contacto del autor: simon@latentport.com
