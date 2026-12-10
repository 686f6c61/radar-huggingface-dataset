# IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated es una cuantizacion GGUF de muy baja precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum dentro de su serie VAL-APEX. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen, con 55.518.065.792 parametros totales segun los pesos en safetensors y 35B de parametros nominales en la nomenclatura del autor (A3B indica aproximadamente 3B de parametros activos por token). Esta version concreta aplica cuantizacion agresiva de 2 bits (iq2_xs e iq2_xxs) con imatrix, lo que reduce el peso del modelo a unos 9,94 GiB en su variante de un solo shard.

El interes de esta ficha reside en dos intervenciones sobre el modelo original: por un lado, la cuantizacion extrema que permite ejecutar un MoE de gran tamano en hardware de consumo; por otro, la "abliteracion" mediante la herramienta Heretic, que modifica quirurgicamente ciertas proyecciones de atencion y MLP para reducir la tasa de rechazos (compliance de no rechazo en torno al 80%). El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla el componente de vision.

Es relevante ahora porque demuestra el estado del arte en tecnicas de cuantizacion de 2 bits aplicadas a arquitecturas MoE con atencion hibrida, y porque documenta de forma transparente el coste de la abliteracion en terminos de divergencia KL (0.1515). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (full attention y linear attention tipo DeltaNet), hiperconexiones (hc_*) y embeddings NGRAM/ple |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | A3B segun nomenclatura del autor (~3B activos por token); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | iq2_xs, iq2_xxs (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados, segun se deduce de la descripcion de la abliteracion ("all 256 routed experts"). Emplea una atencion hibrida que combina capas de atencion completa con capas de atencion lineal (linear_attn, con estados SSM tipo DeltaNet), ademas de hiperconexiones (hc_*) y embeddings NGRAM y ple. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo capacidad expresiva.

Sobre el entrenamiento del modelo base no se aporta informacion en la fuente disponible: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La intervencion de IsValorum consiste en una cuantizacion de 2 bits con matrices de importancia (imatrix) y en una abliteracion con la herramienta Heretic, que aplica un modificador residual conservador (MPOA) en precision BF16 nativa. El alcance quirurgico reportado afecta a attn.o_proj y linear_attn.out_proj con un pico de 2.07 (suelo 1.07), mientras que mlp.down_proj queda en 0.01-0.06; se preservan los 256 expertos enrutados, las hiperconexiones, los embeddings ple/NGRAM, los estados SSM de DeltaNet y los routers.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" y el pipeline declarado.
- Procesamiento image-text-to-text: el pipeline sugiere entrada de imagen y texto, aunque la model card no detalla el encoder visual.
- Razonamiento multi-paso y uso de herramientas: la model card promociona el agente V-Agent con siete servidores MCP (ficheros, comandos, busqueda web, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face), lo que implica soporte de tool calling en el ecosistema del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de no rechazo: la abliteracion reduce los rechazos practicos en torno al 80% (20,0% de aciertos de palabras clave residuales frente al 75,0% de la linea base).
- Ejecucion local en llama.cpp con backend CUDA, Vulkan o CPU, y en los motores propios del autor (Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya).

## Casos de uso

- Despliegue de un MoE de 55B en una GPU de consumo: la variante MicroPlus V3 ocupa 9,94 GiB sin NGRAM, por lo que cabe en tarjetas de 12-16 GB y permite probar un modelo de gran tamano en estaciones de trabajo modestas.
- Agente local de escritorio: integrado en V-Agent, el modelo puede orquestar los siete servidores MCP para leer ficheros, ejecutar comandos, buscar en DuckDuckGo o descargar modelos, con aprobaciones por accion y espacios de trabajo aislados.
- Asistente conversacional sin filtros para investigacion: la abliteracion al 80% de no rechazo resulta util para estudiar comportamiento del modelo en dominios sensibles, siempre con las advertencias eticas correspondientes.
- Prototipado rapido de pipelines multimodales: el pipeline image-text-to-text permite experimentar con entrada de imagen y texto antes de invertir en el modelo BF16 de 103,46 GiB.
- Evaluacion de tecnicas de cuantizacion de 2 bits: util para investigadores que comparan iq2_xs e iq2_xxs con imatrix frente a cuantizaciones de 4 u 8 bits en arquitecturas MoE.
- Educacion y divulgacion: la serie VAL-APEX documenta de forma transparente metricas de abliteracion (KL 0.1515, pico de atencion 2.07), lo que sirve para explicar el coste de modificar un modelo.
- Inferencia en CPU o Vulkan: llama.cpp con backend CPU o Vulkan permite ejecutar el modelo en equipos sin GPU dedicada, a costa de latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de abliteracion, que se recogen a continuacion:

| Metrica | Valor |
|---|---|
| No rechazo (KeywordRate) | ~80% (20,0% de aciertos residuales frente a 75,0% de linea base) |
| Divergencia KL | 0.1515 |
| Pico de atencion (attn.o_proj / linear_attn.out_proj) | 2.07 (suelo 1.07) |
| Modificacion en mlp.down_proj | 0.01-0.06 |

## Requisitos de hardware

- VRAM estimada: unos 9,94 GiB para MicroPlus V3 sin NGRAM; 20,67 GiB con NGRAM y 2 shards. La variante MiniPlus V3 ocupa 14,39 GiB (25,12 GiB con NGRAM) y NanoPlus V3 11,58 GiB (22,30 GiB con NGRAM).
- Referencia BF16: 103,46 GiB, inviable en GPU de consumo.
- GPU recomendadas: cualquier GPU con 12 GB o mas para MicroPlus V3 sin NGRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). Con NGRAM se recomienda 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con la variante MicroPlus V3 sin NGRAM.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), motores Strata/PolyStrata y Strata Rust/RustingStrata, Project Maya opcional, y V-Agent como frontend de escritorio en Windows 10/11.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated (este) | 55,5B totales, ~3B activos | no disponible | GGUF iq2_xs/iq2_xxs | Apache 2.0 | 9,94 GiB sin NGRAM; abliterado |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated | 55,5B totales | no disponible | GGUF | Apache 2.0 | 14,39 GiB sin NGRAM; misma abliteracion |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | 55,5B totales | no disponible | GGUF | Apache 2.0 | 11,58 GiB sin NGRAM; misma abliteracion |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B totales | no disponible | safetensors | Apache 2.0 | 103,46 GiB; sin abliterar |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits (iq2_xs/iq2_xxs) degrada la calidad respecto al BF16; es esperable una perdida notable en tareas de razonamiento y codigo, aunque no se aportan mediciones.
- La abliteracion reduce los rechazos en torno al 80%, lo que implica que el modelo puede generar contenido que el original rechazaria; requiere supervision y filtros adicionales en produccion.
- La divergencia KL de 0.1515 indica un cambio medible en la distribucion de salida respecto al modelo base, con posible impacto en coherencia y fidelidad.
- No se detallan los idiomas soportados ni la longitud de contexto; no se debe asumir cobertura multilingue ni ventanas largas sin verificacion.
- El pipeline image-text-to-text sugiere vision, pero la model card no describe el encoder visual ni su comportamiento tras la cuantizacion de 2 bits.
- Licencia Apache 2.0 permite uso comercial, pero la abliteracion puede incumplir politicas de uso aceptable de la plataforma o del proveedor original; revisar terminos antes de desplegar.
- Riesgo de alucinacion no cuantificado; en un modelo de 2 bits y abliterado es recomendable validacion humana en dominios facticos.
- El repo pesa 113,9 GB en total (incluye todas las variantes); descargar solo el shard necesario y verificar SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 abliterada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Variante MiniPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 abliterada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus V3 abliterada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Agente V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Apoyo al autor: https://ko-fi.com/isvalorum
