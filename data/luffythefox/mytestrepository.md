# LuffyTheFox/MyTestRepository

## Resumen
Genesis es una reconstruccion del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario LuffyTheFox bajo licencia Apache 2.0 y se distribuye principalmente en formato GGUF, con soporte para llama.cpp, LM Studio y koboldcpp. El pipeline declarado es image-text-to-text, por lo que acepta entradas de texto e imagen.

La propuesta del autor no es un reentrenamiento ni una nueva destilacion, sino una intervencion numerica sobre los pesos: el algoritmo Genesis, descrito como una tecnica de reconstruccion de datos basada en estadistica matematica, corrige bloques corruptos, ajusta escalas y estabiliza el espectro de pesos tensoriales para mejorar la fidelidad con la que el modelo sigue las instrucciones del system prompt. El autor afirma que el conocimiento del modelo se preserva y que solo se "repara la pureza de la senal entre tensores".

La relevancia del modelo es doble: por un lado, ofrece una arquitectura hibrida moderna (Gated DeltaNet con attention lineal combinada con softmax attention en proporcion 3:1) con 262K de contexto nativo y capacidades multimodales; por otro, plantea una metodologia de posprocesado de pesos poco convencional y sin validacion publica independiente, lo que exige cautela antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: Gated DeltaNet (attention lineal) + full softmax attention, ratio 3:1; 40 capas con patron 10 x (3 x DeltaNet-MoE + 1 x Attention-MoE) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por forward pass (MoE, 256 expertos, 8 enrutados + 1 compartido por token) |
| Longitud de contexto | 262K nativo, extensible a 1M con YaRN |
| Tipos de cuantizacion | GGUF (recomendada MXFP4); safetensors disponible; imatrix |
| Idiomas soportados | en, zh, multilingual (la model card cita 201 idiomas y vocabulario de 248K) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura hibrida de 40 capas que alterna bloques de Gated DeltaNet (mecanismo de attention lineal con estado recurrente) y bloques de attention softmax completa en una proporcion 3:1. Cada bloque es a su vez un MoE con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido por token, lo que da lugar a unos 3.000 millones de parametros activos sobre un total de 34.660 millones. El vocabulario es de 248K tokens y el modelo es nativamente multimodal, aceptando texto, imagen y video.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO; esos datos no aparecen en la informacion proporcionada. La innovacion declarada por el autor de esta publicacion no reside en el entrenamiento sino en el posprocesado: Genesis actua sobre los bytes de los pesos para corregir saturacion de activaciones, desajustes de escala entre capas, deriva de medias y bloques cero no dispersos, con el objetivo de estabilizar las operaciones matriciales durante la inferencia. El autor indica que no introduce conocimiento nuevo y que recomienda la cuantizacion MXFP4 junto con el archivo mmproj para habilitar vision.

## Capacidades
- Generacion de texto conversacional multirrol con seguimiento de instrucciones de system prompt, segun el autor.
- Razonamiento en modo thinking y no-thinking; la model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento.
- Procesamiento multimodal: entrada de imagen y video junto con texto (pipeline image-text-to-text).
- Capacidades multilingues amplias: la model card cita 201 idiomas, con enfasis en ingles y chino.
- Soporte de contexto largo de hasta 262K tokens nativos, ampliable a 1M mediante YaRN.
- Compatibilidad con runtimes GGUF estandar (llama.cpp, LM Studio, koboldcpp) y uso de plantilla de chat Jinja.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documentan capacidades de audio.

## Casos de uso
- Roleplay y generacion creativa sin filtros: el modelo se presenta como "uncensored" y el autor incluye plantillas de system prompt orientadas a personajes, por lo que encaja en aplicaciones de narrativa interactiva y compania conversacional.
- Asistencia conversacional con contexto largo: con 262K tokens nativos puede mantener hilos de conversacion extensos o procesar documentos largos en una sola ventana sin truncar.
- Analisis de imagenes y video en local: gracias al soporte multimodal y al archivo mmproj, puede describir o razonar sobre capturas, fotos o fotogramas en despliegues de escritorio.
- Prototipado en hardware de consumo: con cuantizacion MXFP4 y offload parcial de expertos MoE a CPU, el autor lo plantea para una RTX 3060 de 12 GB, lo que facilita pruebas de concepto sin infraestructura de datacenter.
- Investigacion sobre posprocesado de pesos: util para quienes quieran reproducir o auditar la metodologia Genesis comparando el modelo base con esta reconstruccion.
- Traduccion y generacion multilingue: con vocabulario de 248K y cobertura declarada de 201 idiomas, sirve para tareas de traduccion y redaccion en varios idiomas.
- Generacion de codigo y matematicas: al heredar las capacidades del linaje Qwen, es plausible su uso en tareas de programacion, aunque no hay benchmarks publicados que lo confirmen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el autor indica que la cuantizacion MXFP4 funciona en una RTX 3060 de 12 GB, forzando el maximo de capas MoE a CPU y el maximo de offload GPU. Para el modelo completo en precision alta se requiere bastante mas memoria, dado el tamano de repo de 58,4 GB.
- GPU recomendadas: RTX 3060 12 GB como minimo documentado por el autor; para inferencia comoda sin offload se necesitarian GPU con 24 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, segun el autor, en RTX 3060 12 GB con MXFP4 y offload de expertos a CPU.
- Despliegue: llama.cpp (con flag --jinja), LM Studio, koboldcpp y otros runtimes compatibles con GGUF. El archivo mmproj es necesario para vision.
- Ajustes recomendados por el autor: seed 42, MoE Expert Cache 4096, temperatura 0.75, top_p 0.75, top_k 20, min_p 0.01, sin presence ni repeat penalty en modo no-thinking.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Genesis (este modelo) | ~35B | ~3B | 262K (1M con YaRN) | Apache 2.0 | MoE hibrida con DeltaNet, multimodal, posprocesado Genesis |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~35B | ~3B | no disponible en la informacion | no disponible | Modelo base sin el posprocesado Genesis |
| Qwen3-30B-A3B (referencia de linaje) | ~30B | ~3B | 128K-256K segun variante | Apache 2.0 | MoE estandar de la familia Qwen; sin las modificaciones de HauhauCS ni Genesis |

## Limitaciones y advertencias
- El modelo se declara "uncensored": no incorpora los filtros de seguridad habituales, lo que implica riesgo de generar contenido ofensivo, ilegal o danino y traslada al desplegador la responsabilidad de moderacion.
- La metodologia Genesis no cuenta con validacion independiente ni benchmarks publicados; las afirmaciones sobre mejora en el seguimiento de instrucciones son del autor y no estan contrastadas.
- La intervencion sobre los pesos podria degradar capacidades no medidas (razonamiento, codigo, matematicas) sin que existan evaluaciones que lo descarten.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de datos de evaluacion.
- La cobertura real de los 201 idiomas declarados no esta verificada; el enfasis documentado es ingles y chino.
- Aunque el contexto nativo es de 262K, el autor recomienda mantener al menos 128K para conservar el modo thinking, lo que sugiere posible degradacion en ventanas extremas.
- El autor no documenta soporte de tool calling, lo que limita su uso en pipelines de agentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas en la informacion disponible.
- El repositorio incluye direcciones de criptomonedas y contacto personal; no constituyen garantia de soporte ni mantenimiento del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/LuffyTheFox/MyTestRepository
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Perfil del autor del base: https://huggingface.co/HauhauCS
- Repositorio GGUF del autor: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Plantilla de chat recomendada: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates/raw/main/chat_template.jinja
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del proyecto: https://discord.gg/SZ5vacTXYf
