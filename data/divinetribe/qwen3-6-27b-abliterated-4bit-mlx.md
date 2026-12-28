# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversion a 4 bits en formato MLX de un modelo Qwen3.6 de 27.000 millones de parametros que ha sido sometido a "abliteration" (eliminacion de la direccion de rechazo en los pesos) por huihui-ai. El autor de esta ficha, divinetribe, se encarga unicamente de la conversion y cuantizacion para Apple Silicon, de modo que pueda ejecutarse en macOS mediante MLX sin depender de la nube ni de claves de API.

El modelo resuelve un problema muy concreto: disponer de un LLM de ~27B con respuestas sin rechazos sistematicos ejecutable en local en un Mac con 32 GB de memoria unificada. El repositorio ocupa 15,2 GB, lo que lo convierte en una opcion viable para MacBook con 32 GB o superiores mediante mlx-lm. Es relevante ahora porque la inferencia local en Apple Silicon ha madurado lo suficiente como para mover modelos de esta escala con cuantizacion agresiva, y porque el ecosistema de herramientas (claude-code-local) permite usar estos modelos como agentes locales de programacion.

La arquitectura declarada en los metadatos es Qwen3.6 (`qwen3_5`), de tipo transformer, con pipeline de text-generation y comportamiento conversacional. Los metadatos solo declaran soporte de ingles (`en`), aunque al derivar de una familia Qwen es probable que el modelo base tenga capacidades multilingues; la ficha se limita a lo declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.6 (tag interno `qwen3_5`) |
| Parametros totales | 27B (segun nombre del modelo; no verificado de forma independiente por el autor) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX, group size 64 |
| Idiomas soportados | Ingles (`en`, segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo derivado por huihui-ai parte de Qwen3.6 27B. Sobre esa base se aplica abliteration: una tecnica que identifica y suprime la direccion de activacion asociada al rechazo en el espacio de representaciones, con el objetivo de reducir las negativas del modelo ante peticiones benignas pero sensibles. Segun la model card, la abliteracion no es una mejora de capacidad: no aumenta el conocimiento ni el razonamiento, solo modifica la tendencia a rechazar.

La conversion de este repositorio concreto se realiza con `mlx-lm` y una cuantizacion a 4 bits con group size 64, que reduce el peso total hasta los 15,2 GB del repo. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, la composicion de los datos o si hubo etapas de RLHF/DPO en el modelo base, ya que esta ficha solo cubre la conversion MLX.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, en pipeline `text-generation`.
- Comportamiento "uncensored" orientado a la reduccion de rechazos, segun la descripcion del autor.
- Uso local en Apple Silicon mediante `mlx-lm`, sin API externa.
- Integracion como modelo en el stack claude-code-local, donde actua como agente local.
- No hay informacion declarada sobre tool calling, function calling, comportamiento de razonamiento multi-paso, capacidades de vision o audio, ni sobre longitudes de contexto especificas.

## Casos de uso

- Ejecucion local en MacBook: el modelo cabe en un Mac de 32 GB con margen de trabajo gracias a su tamano de 15,2 GB, lo que permite utilizarlo sin conexion a internet y sin claves de API.
- Asistente de programacion local con claude-code-local: el autor indica que basta con apuntar `MLX_MODEL` a este repo para que el modelo actue como agente de codigo en la maquina.
- Procesamiento de texto sensible sin terceros: al ejecutarse en local, el contenido no sale del equipo, lo que lo hace adecuado para tareas con datos confidenciales.
- Prototipado rapido sin coste de API: permite iterar prompts y aplicaciones de generacion de texto sin consumir creditos de servicios en la nube.
- Investigacion sobre alineacion y rechazo: el modelo permite observar el comportamiento de un 27B abliterated en entornos controlados, comparando respuestas frente a la version base.
- Aplicaciones en lote con scripts MLX: la CLI de `mlx_lm.generate` sirve para generar texto en procesos por lotes en macOS.
- Evaluacion de modelos como agentes: la model card referencia el leaderboard Agent-12 con tareas de agente juzgadas por el sistema de archivos, donde este modelo se compara con otros locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: repo de 15,2 GB; la model card indica que encaja comodamente en un Mac con 32 GB, dejando margen para el sistema y el contexto.
- Hardware objetivo declarado: Apple Silicon (Mac con al menos 32 GB; el autor menciona MacBook).
- GPUs NVIDIA/AMD: no aplicable al formato MLX nativo; no se declara conversion a GGUF.
- Despliegue: `mlx-lm` (`python -m mlx_lm.generate --model divinetribe/Qwen3.6-27B-abliterated-4bit-mlx`); integrable como backend en claude-code-local mediante la variable `MLX_MODEL`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | 27B | MLX 4-bit | Apache 2.0 | Conversion MLX para Apple Silicon del modelo abliterated |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | 27B | Safetensors (precisión original) | Apache 2.0 (segun fuente) | Abliteration sobre Qwen3.6 27B |
| Otros modelos locales de ~27B en MLX | no disponible | MLX | Variable | Comparativa no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration reduce las negativas del modelo en peticiones sensibles, pero tambien puede degradar la calidad en tareas que se benefician de ser cauteloso; la model card advierte explicitamente de que no es una mejora de capacidad.
- Riesgo de alucinacion y errores de hecho no cuantificado en la informacion disponible.
- Idiomas: los metadatos solo declaran ingles; no se garantiza buen rendimiento en castellano.
- Longitud de contexto no declarada, por lo que no se recomienda usarlo en tareas dependientes de ventanas largas sin verificacion previa.
- Uso comercial: la licencia es Apache 2.0, pero la model card recuerda que el usuario sigue sujeto a la licencia upstream de Qwen; conviene verificar los terminos exactos del modelo base.
- El modelo esta cuantizado a 4 bits, por lo que la calidad puede resentirse especialmente en razonamiento y generacion de codigo frente a la version en precision completa.
- La cuantizacion solo es compatible con MLX en Apple Silicon; en otras plataformas habria que recurrir al modelo base o a conversiones a GGUF no cubiertas por esta ficha.
- Contenido: al reducir los rechazos, el modelo puede producir respuestas que no incumplen politicas pero que requieren supervision en produccion; se recomienda filtrado adicional en casos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- Libreria MLX: https://github.com/ml-explore/mlx
- Perfil huihui-ai: https://huggingface.co/huihui-ai
- Patrocinio GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
