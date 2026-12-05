# Kausp11/querylm-dclm-1.4b-sft-search

## Resumen
QueryLM 1.4B (DCLM-Edu), search fine-tuned, es un modelo de lenguaje causal desarrollado por el usuario Kausp11. Se trata de la version de chat del modelo base `Kausp11/querylm-dclm-1.4b`, afinada durante una epoca sobre conversaciones usuario-asistente, parte de las cuales incluyen bloques de busqueda. La particularidad del modelo es que ha sido preentrenado desde cero sobre texto con bloques de busqueda en linea, de modo que aprende a escribir consultas y a leer pasajes recuperados como parte de la generacion de texto ordinaria.

Arquitectonicamente sigue el estilo nanochat: un decoder transformer de 24 capas, anchura 2.048, 16 cabezas, feed-forward de 8.192 y dimension de cabeza 128, con una longitud de contexto de 4.095 tokens. El modelo reporta 1.409,6 millones de parametros, aunque el repositorio almacena 2.619,1 millones incluyendo los value embeddings. El tokenizador es el de SmolLM2 ampliado con cuatro tokens especiales para los bloques de busqueda, alcanzando un vocabulario de 49.156 entradas.

Su relevancia actual radica en que integra el mecanismo de busqueda directamente en el flujo generativo mediante tokens especiales, sin depender de un orquestador externo ni de plantillas de chat. El llamador controla el recuperador, inserta el pasaje y el modelo continua la respuesta. Esta disenado exclusivamente para ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo nanochat (24 capas, anchura 2.048, 16 cabezas, FFN 8.192, head dim 128) |
| Parametros totales | 1.409,6M reportados (2.619,1M almacenados, incluyendo value embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` con `modeling_nanochat.py`) |

## Arquitectura y entrenamiento
El modelo emplea un decoder transformer denso de estilo nanochat con 24 capas, anchura de 2.048, 16 cabezas de atencion de dimension 128 y capas feed-forward de 8.192. El tokenizador parte del de SmolLM2 y anade cuatro tokens especiales: `<WEB_QUERY>` (id 49152), `</WEB_QUERY>` (49153), `<WEB_RESPONSE>` (49154) y `</WEB_RESPONSE>` (49155). El preentrenamiento se realizo desde cero sobre DCLM-Edu, anotado con bloques de busqueda por un modelo anotador (Gemma 4 E4B-it con adaptador LoRA). El anotador marca posiciones donde una busqueda ayudaria (probabilidad de insercion de al menos 0,05 y separacion minima de 40 caracteres) y redacta una consulta de como maximo 24 tokens. Los pasajes provienen de recuperacion BM25 sobre el corpus web publico Sphere y se acortan mediante limpieza extractiva; una insercion se conserva solo si el pasaje solapa el texto posterior del documento (ROUGE-1 F1 de al menos 0,1 contra los siguientes 260 caracteres).

El ajuste fino se realizo durante una epoca sobre aproximadamente 53.000 conversaciones usuario-asistente: un 64% ensenan habilidades generales de chat (subconjuntos de SmolTalk), un 15% tool calling (subconjuntos de SmolTalk2) sin busqueda y un 21% son conversaciones de SmolTalk cuyos turnos del asistente fueron anotados con bloques de busqueda por el mismo pipeline del preentrenamiento (38.436 bloques en 9.713 conversaciones). El total son 35,2 millones de tokens empaquetados en secuencias de 4.096 tokens, con perdida sobre el texto del asistente, las consultas y el fin de turno. En el preentrenamiento se uso el optimizador Muon para los pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con lotes de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualizacion) y un calendario de 40 pasos de calentamiento, constante y luego decaimiento lineal hasta el 5% del pico.

## Capacidades
- Generacion de texto causal en ingles, utilizable como modelo de lenguaje convencional sin busqueda.
- Generacion de consultas de busqueda en linea mediante el bloque `<WEB_QUERY>...</WEB_QUERY>`, con consultas de hasta 24 tokens.
- Lectura e integracion de pasajes recuperados insertados por el llamador en bloques `<WEB_RESPONSE>...</WEB_RESPONSE>`.
- Conversacion multi-turno en formato de texto plano con prefijos `System:`, `User:` y `Assistant:`, sin plantilla de chat.
- Tool calling y function calling (entrenado con subconjuntos de SmolTalk2).
- Habilidades generales de chat e instrucciones (subconjuntos de SmolTalk).
- No genera pasajes: la perdida no cubre el contenido de la respuesta, por lo que el recuperador externo es obligatorio para el contenido recuperado.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso
- Busqueda aumentada controlada por el desarrollador: el modelo escribe la consulta, el sistema ejecuta su propio recuperador (BM25, API web, indice vectorial) e inserta el pasaje; despues el modelo responde. Adecuado porque el mecanismo de busqueda esta integrado en el flujo generativo y no requiere orquestacion compleja.
- Asistentes de preguntas y respuestas sobre dominios actualizados: al delegar la recuperacion en un indice propio, se pueden responder preguntas sobre datos recientes sin reentrenar el modelo, usando el bloque de busqueda para cada consulta.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en formato de texto plano y puede emitir consultas a una base de conocimiento interna para fundamentar respuestas, con contexto de 4.095 tokens.
- Integracion en pipelines de agentes: el soporte de tool calling permite encadenar llamadas a funciones y busquedas en flujos de varios pasos, con el recuperador como herramienta externa.
- Prototipado e investigacion sobre busqueda integrada: al ser un modelo pequeno (1.409,6M parametros reportados) y de licencia Apache 2.0, es adecuado para experimentar con arquitecturas de retrieval-augmented generation donde el propio modelo decide cuando buscar.
- Generacion de consultas para motores de busqueda: el modelo puede usarse exclusivamente para producir consultas cortas (maximo 24 tokens) a partir de una pregunta, reutilizables en cualquier motor externo.
- Despliegue en entornos con recursos limitados: su tamano y la disponibilidad de pesos en safetensors permiten ejecucion en CPU en bfloat16, como demuestra el ejemplo de la model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 2.619,1M parametros almacenados, en bfloat16 (2 bytes por parametro) se requieren aproximadamente 5,2 GB solo para pesos, mas memoria para activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs consumer con al menos 8 GB de VRAM en bfloat16, y en GPUs profesionales tipo A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM en bfloat16; en cuantizaciones de 8 o 4 bits el requisito se reduce, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el archivo `modeling_nanochat.py` del repositorio). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y el uso de codigo remoto puede limitar su compatibilidad con esos motores.
- Latencia y throughput estimados: no disponibles. El autor documenta una ejecucion en CPU en bfloat16 con torch 2.8.0 y transformers 4.56.0, sin cifras de latencia.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor. Como referencias de la misma categoria (modelos pequenos de generacion de texto con licencia permisiva) pueden citarse alternativas, aunque sin datos de rendimiento comparables en la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Busqueda integrada |
|---|---|---|---|---|
| QueryLM 1.4B (DCLM-Edu) search | 1.409,6M reportados (2.619,1M almacenados) | 4.095 | Apache 2.0 | Si, mediante tokens especiales |
| SmolLM2 (referencia del tokenizador) | no disponible en esta ficha | no disponible | no disponible | No |
| Gemma 4 E4B-it (usado como anotador) | no disponible en esta ficha | no disponible | no disponible | No |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible.

## Limitaciones y advertencias
- El modelo solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinacion: aunque integra busqueda, el autor advierte que el ejemplo de la model card demuestra la mecanica, no la precision del modelo; la respuesta de ejemplo contiene imprecisiones factuales.
- El modelo no genera pasajes: depende de un recuperador externo y de que el llamador inserte el contenido en `<WEB_RESPONSE>`; sin recuperador, la busqueda no aporta informacion nueva.
- Longitud de contexto limitada a 4.095 tokens, inferior a la de muchos modelos actuales, lo que restringe conversaciones largas y pasajes extensos.
- No hay plantilla de chat: el formato es texto plano con prefijos `System:`, `User:` y `Assistant:`, por lo que `apply_chat_template` no es aplicable y la integracion requiere gestion manual del formato.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`modeling_nanochat.py`); el autor recomienda fijar `revision=` a un commit revisado.
- No se publican pesos cuantizados ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- El modelo tiene pocas descargas (152) y ningun like en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces
- Hugging Face: https://huggingface.co/Kausp11/querylm-dclm-1.4b-sft-search
- Modelo base: https://huggingface.co/Kausp11/querylm-dclm-1.4b
- Dataset de preentrenamiento DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Corpus web Sphere: https://github.com/facebookresearch/Sphere
- Paper referenciado (arxiv:2611.26809): https://arxiv.org/abs/2611.26809
