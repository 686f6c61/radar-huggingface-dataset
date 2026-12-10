# IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum dentro de su serie de cuantizaciones VAL-APEX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), orientado a tareas multimodales de imagen-texto a texto. Esta version concreta aplica una cuantizacion agresiva con imatrix (NanoPlus V3) y un proceso de "abliteration" mediante la herramienta Heretic para reducir los rechazos del modelo.

La relevancia de esta publicacion radica en que comprime el modelo base BF16 (103,46 GiB) hasta unos 11,58 GiB en su variante sin NGRAM, lo que lo hace desplegable en hardware de consumo con llama.cpp. Ademas, el proceso de abliteration reportado por el autor reduce los rechazos practicos en torno al 80% (de una tasa de coincidencia de palabras clave del 75,0% en el modelo base al 20,0% en esta variante), con una divergencia KL de 0,1515 respecto al original. El repositorio acumula mas de 23.000 descargas, lo que indica un interes considerable de la comunidad.

El modelo conserva la licencia Apache 2.0 del modelo original y se distribuye en formato GGUF compatible con llama.cpp y con la aplicacion V-Agent del mismo autor. Es importante senalar que los datos de parametros reales en safetensors (55.518.065.792) no coinciden con la denominacion comercial "35B-A3B", lo que sugiere que la cifra de 35B corresponde a los parametros activos o a una convencion de nombrado del modelo base, mientras que el total real almacenado es de aproximadamente 55.500 millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion lineal (linear_attn), DeltaNet SSM, hyperconnections (hc_*) y embeddings PLE/NGRAM |
| Parametros totales | 55.518.065.792 (dato real en safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (segun el sufijo A3B); no confirmado explicitamente en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; variantes NanoPlus V3 (11,58 GiB sin NGRAM / 22,30 GiB con 2 shards), MiniPlus V3 (14,39 / 25,12 GiB), MicroPlus V3 (9,94 / 20,67 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe referencia BF16 en otro repositorio del autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos enrutados, combinando mecanismos de atencion estandar (attn.o_proj) con atencion lineal (linear_attn.out_proj), estados SSM de tipo DeltaNet, hyperconnections (hc_*) y embeddings PLE y NGRAM. Esta mezcla de atencion tradicional, atencion lineal y componentes de espacio de estados sugiere un diseno hibrido orientado a eficiencia en contexto largo. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el proceso de alineacion (RLHF/DPO) del modelo base no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es el proceso de abliteration realizado con la herramienta Heretic, que aplica un modificador quirurgico del flujo residual (MPOA conservative) en precision BF16 nativa. Segun el autor, el alcance quirurgico se limita a attn.o_proj y linear_attn.out_proj (pico 2,07, suelo 1,07) y a mlp.down_proj (0,01-0,06), dejando intactos los 256 expertos enrutados, las hyperconnections, los embeddings PLE/NGRAM, los estados SSM DeltaNet y los routers. La cuantizacion se realiza con matrices de importancia (imatrix) para preservar la calidad en las variantes de menor tamano.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes y texto combinados (multimodal entrada imagen-texto, salida texto).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4 (no verificado en la informacion disponible).
- Capacidades matematicas del modelo base (no verificadas en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: el autor lo integra en su aplicacion V-Agent con siete servidores MCP, lo que sugiere uso agentico, aunque la capacidad nativa del modelo no se detalla.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (thinking): no confirmado; la model card no menciona etiquetas think.
- Comportamiento con rechazos reducidos: aproximadamente 80% de no-rechazo segun la metrica KeywordRate del autor.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo cabe en GPUs de consumo en su variante NanoPlus V3 (11,58 GiB) y puede ejecutarse con llama.cpp o con V-Agent para conversaciones multi-turno sin conexion, manteniendo la privacidad de los datos.
- Procesamiento de documentos con imagenes: gracias a su pipeline image-text-to-text, puede extraer y describir contenido de capturas, diagramas o documentos escaneados en flujos de digitalizacion.
- Agente autonomo con herramientas locales: integrado en V-Agent con servidores MCP para busqueda web, lectura de paginas, comandos y gestion de archivos, permite automatizar tareas de escritorio con aprobaciones por accion.
- Generacion de codigo en entornos con restricciones de red: al ser un GGUF local, se puede usar en estaciones de trabajo aisladas para autocompletado y explicacion de codigo sin enviar codigo a la nube.
- Investigacion sobre alineacion y rechazos: la variante abliterated permite estudiar el comportamiento del modelo con rechazos reducidos y comparar con el modelo base para analisis de sesgos y seguridad.
- Despliegue en hardware modesto con cuantizacion MicroPlus V3: con 9,94 GiB sin NGRAM, es viable en GPUs de 12 GB o en configuraciones con offload parcial a CPU para tareas de generacion de texto de baja latencia.
- Prototipado de aplicaciones multimodales: sirve como backend local para demos de vision-lenguaje sin coste de API, util en fases de validacion de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas del proceso de abliteration: tasa de no-rechazo de aproximadamente 80% (20,0% de coincidencias de palabras clave frente al 75,0% del modelo base), divergencia KL de 0,1515 y pico de atencion de 2,07 en las capas modificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,58 GiB en la variante NanoPlus V3 sin NGRAM; 22,30 GiB con dos shards y NGRAM; 9,94 GiB en MicroPlus V3 sin NGRAM; 14,39 GiB en MiniPlus V3 sin NGRAM.
- GPU recomendadas: RTX 4090 (24 GB) para la variante NanoPlus V3 completa; RTX 3090 o RTX 4080 para variantes MicroPlus; A100 o H100 para despliegues de mayor concurrencia o con contexto extendido.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas para MicroPlus V3 y de 16 GB o mas para NanoPlus V3; con offload parcial a CPU puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion de escritorio del autor con cuatro motores locales), y potencialmente otros runners compatibles con GGUF como Ollama o LM Studio (no confirmado explicitamente en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated (este) | 55.518.065.792 totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Abliterated, cuantizado imatrix, ~11,58 GiB |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 totales, ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin abliteration, 103,46 GiB en BF16 |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated | mismo base | no disponible | Apache 2.0 | GGUF | Variante de mayor tamano (14,39 GiB sin NGRAM), presumiblemente mayor fidelidad |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | mismo base | no disponible | Apache 2.0 | GGUF | Variante mas pequena (9,94 GiB sin NGRAM), mayor compresion |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con modelos de otras familias; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- El proceso de abliteration reduce los rechazos en torno al 80%, lo que implica que el modelo puede generar contenido que el modelo base rechazaria; esto conlleva riesgos de seguridad y requiere filtros adicionales en produccion.
- La divergencia KL de 0,1515 respecto al modelo base indica una degradacion medible en la distribucion de salida; la calidad puede verse afectada en tareas sensibles.
- La cuantizacion agresiva (NanoPlus y MicroPlus) puede degradar el rendimiento en razonamiento complejo, matematicas y codigo en comparacion con BF16.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad independientes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; el uso en produccion requiere evaluacion propia.
- Los datos de parametros son inconsistentes entre la denominacion comercial (35B-A3B) y el recuento real en safetensors (55.518.065.792), lo que puede complicar la planificacion de recursos.
- El modelo depende de la aplicacion V-Agent del autor para algunas funciones agenticas; la integracion con otros runners GGUF no esta documentada en detalle.
- No hay informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Variante MiniPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Aplicacion V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
