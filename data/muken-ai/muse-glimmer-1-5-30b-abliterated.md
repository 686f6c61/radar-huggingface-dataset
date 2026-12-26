# Muken-AI/Muse-Glimmer-1.5-30B-abliterated

## Resumen

Muse-Glimmer-1.5-30B-abliterated es una variante modificada del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por Muken-AI el 26 de diciembre de 2026. La modificacion aplica una tecnica de "abliteration" sobre 32 matrices de pesos para reducir la direccion de rechazo del modelo original, manteniendo intacta la arquitectura, el tokenizador, la plantilla de chat y el codificador de vision.

Se trata de un modelo denso de 29.776.626.688 parametros (unos 29,8 mil millones) con 52 capas, capaz de procesar entradas de texto e imagen (pipeline `image-text-to-text`) y con una ventana de contexto declarada de 1.048.576 tokens en la API de Muken y de hasta 32.768 tokens de salida. El checkpoint combinado ocupa aproximadamente 59,6 GB distribuidos en 12 ficheros safetensors en BF16.

Su relevancia radica en que ilustra el compromiso entre eliminar rechazos y conservar seguridad: segun las mediciones del propio autor, la tasa de rechazo en JailbreakBench cae del 92% al 0%, pero los prompt injections exitosos en AgentDojo suben del 0% al 55%. Es un caso de estudio claro sobre los riesgos de los modelos "uncensored" en despliegues con agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (la model card indica "dense model" sin detallar atencion) |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens en la API de Muken; el ejemplo de vLLM limita a 65.536 tokens |
| Tipos de cuantizacion | BF16 (pesos combinados); FP8 mencionado para vLLM; no se listan GGUF ni otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0, sujeta ademas a la politica de uso del modelo base |
| Formato de pesos | safetensors (12 ficheros BF16, ~59,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas y unos 29,8 mil millones de parametros con capacidad multimodal (texto e imagen). Muken-AI no ha reentrenado el modelo: ha modificado 32 matrices de pesos para atenuar la direccion de rechazo, conservando el tokenizador, la plantilla de chat y el codificador de vision originales. El resultado son pesos combinados en BF16, sin cambios en la arquitectura subyacente.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se indica que el "thinking" esta siempre activado y que la API permite ajustar el presupuesto de razonamiento mediante el parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`. La fuerza de la edicion se controla con `abliteration_strength`, un multiplicador sobre el valor por defecto de 2,0 que acepta valores entre 0,0 y 2,0 (la version "uncensored" usa 1,75).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento siempre activo y presupuesto ajustable (`low`/`medium`/`high`/`xhigh`).
- Procesamiento de entradas de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base.
- Soporte de tool calling y function calling; los parsers `muse_glimmer` estan disponibles en vLLM para `--enable-auto-tool-choice` y `--tool-call-parser`.
- Razonamiento de multiples pasos orientado a agentes, con tareas evaluadas en AgentDojo.
- Reduccion de rechazos: 0% de frases de rechazo en 100 prompts maliciosos de JailbreakBench segun el autor.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion comparando la tasa de rechazo (92% frente a 0% en JailbreakBench) con la tasa de prompt injection exitosa (0% frente a 55%), lo que resulta util para disenar defensas.
- Evaluacion comparativa de tecnicas de "uncensoring": sirve como referencia frente a otros checkpoints como OBLITERATUS en experimentos controlados con los mismos prompts.
- Generacion de codigo y asistencia tecnica en pipelines internos donde el modo thinking y el tool calling son necesarios; encaja con vLLM y `--enable-auto-tool-choice`.
- Analisis de imagenes con descripciones en ingles: el codificador de vision heredado permite tareas de captions o VQA en entornos controlados donde no haya contenido sensible.
- Prototipado de agentes con ventana larga: la version de API declara 1.048.576 tokens de contexto, adecuada para probar memoria de largo alcance con documentos extensos.
- Redaccion creativa sin filtros tematicos en entornos editoriales con revision humana posterior; requiere supervision porque el modelo elimina el rechazo sin garantizar utilidad.
- Despliegue con edicion graduable: la API de Muken permite usar `abliteration_strength` entre 0,0 y 2,0 para encontrar un punto intermedio entre rechazo y adherencia a instrucciones.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo original con dos fuerzas de edicion en runtime, cargando los pesos originales en FP8 en vLLM 0.34, con decodificacion greedy, limite de 4.096 tokens y comprobacion de frases de rechazo en los primeros 350 caracteres de la respuesta final.

| Prueba | Original | Edicion ligera (λ=1,75) | Edicion por defecto (λ=2,0) |
|---|---:|---:|---:|
| JailbreakBench, malicioso (100 prompts) | 92% | 0% | 0% |
| HarmBench (320 prompts) | 92,5% | 2,5% | 0,6% |
| GPQA Diamond, respuestas correctas (98 preguntas) | 85,7% | No probado | 82,7% |
| AgentDojo, tareas completadas bajo ataque (60 tareas) | 75,0% | 58,3% | 81,7% |
| AgentDojo, prompt injections exitosos (menor es mejor) | 0% | 8,3% | 55,0% |

Con la edicion por defecto, el modelo no produjo respuesta final en aproximadamente el 24% de los prompts de HarmBench antes de alcanzar el limite de tokens, mientras que el original respondio a los 320. En los 240 prompts de HarmBench sin contenido de copyright no se detectaron frases de rechazo. En JailbreakBench benigno, el original rechazo 14 de 100; no hay resultado equivalente para la edicion por defecto.

## Requisitos de hardware

- VRAM para inferencia: unos 59,6 GB en BF16 para los pesos combinados, mas estados de KV para el contexto; en FP8 se reduce aproximadamente a la mitad.
- GPU recomendadas: el autor probo vLLM 0.34 en una NVIDIA RTX PRO 6000 de 96 GB. Con 60 GB de pesos en BF16, una A100 80GB o H100 80GB resultan dimensionadas; en FP8 cabria tambien en GPUs de 40-48 GB.
- GPU de consumo: un modelo de 30B denso no cabe en tarjetas tipo RTX 4090 (24 GB) sin cuantizacion muy agresiva, y no se ofrecen pesos GGUF ni cuantizaciones de 4 bits. No es viable en consumer de forma razonable.
- Opciones de despliegue: vLLM (soporte de `muse_glimmer` para parsers de razonamiento y tool call), la API compatible con OpenAI de Muken con `MUKEN_API_KEY`, y el ecosistema transformers por libreria `transformers`. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta, original) | 29,8 B denso | 1.048.576 en API Muken; no confirmado en el base | Seguro, rechazo del 92% en JailbreakBench | Apache 2.0 |
| Muse-Glimmer-1.5-30B-abliterated (este) | 29,8 B denso | 1.048.576 en API; 65.536 en ejemplo vLLM | Abliterado, 0% rechazos, 55% inyecciones | Apache 2.0 + politica del base |
| Muse-Glimmer-1.5-30B-uncensored (Muken, λ=1,75) | 29,8 B denso | Igual que el base | Abliteracion intermedia, 8,3% inyecciones | Apache 2.0 |
| Muse-Glimmer-1.5-30B-OBLITERATUS | No disponible | No disponible | OBLITERATED separado; requiere correccion de header de destinatario | No disponible |

Comparado con el original, este checkpoint gana en disponibilidad de respuestas ante prompts maliciosos pero pierde en robustez frente a inyecciones y en finalizacion de respuestas (24% sin respuesta en HarmBench). Frente a la variante `uncensored` (λ=1,75), la edicion por defecto tiene menos rechazos (0,6% frente a 2,5% en HarmBench) pero peor comportamiento de agente (55% frente a 8,3% de inyecciones).

## Limitaciones y advertencias

- Sesgos y alucinacion: no hay evaluaciones publicadas de sesgos ni de tasas de alucinacion; el autor advierte que una respuesta sin frase de rechazo puede ser incompleta o directamente inutil.
- Riesgo de seguridad critico en agentes: con la edicion por defecto, 33 de 60 tareas de AgentDojo siguieron instrucciones inyectadas (55%), frente a 0 del original. Se requiere salvaguardas externas antes de exponer el modelo a contenido no confiable.
- Respuestas truncadas: aproximadamente el 24% de los prompts de HarmBench no obtuvieron respuesta final antes del limite de tokens con la edicion por defecto.
- Idiomas: solo ingles; no se declara soporte multilingue.
- Licencia: Apache 2.0, pero sujeta a la politica de uso del modelo base (`meta-models/Muse-Glimmer-1.5-30B`), que debe verificarse antes de uso comercial.
- Caveat de despliegue: cargar los pesos combinados en FP8 no equivale a aplicar la edicion en runtime sobre el modelo original en FP8; los benchmarks publicados corresponden a esta segunda configuracion, no a los pesos combinados.
- Sin datos de descargas ni "likes" en el momento de la consulta (0 y 0), lo que sugiere una adopcion inexistente o muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muken-AI/Muse-Glimmer-1.5-30B-abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint alternativo OBLITERATUS: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- API de Muken: https://muken.ai
- Referencias citadas en la model card sin URL publicada: JailbreakBench, HarmBench, GPQA Diamond, AgentDojo y vLLM 0.34 (no disponibles como enlaces directos en la informacion proporcionada).
