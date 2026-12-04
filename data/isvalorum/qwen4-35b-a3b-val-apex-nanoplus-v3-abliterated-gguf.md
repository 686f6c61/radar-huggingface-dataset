# IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum dentro de su serie VAL-APEX. No se trata de un modelo entrenado desde cero, sino de una conversion a formatos cuantizados para llama.cpp, acompanada de una modificacion del comportamiento de rechazo (abliteration) realizada con la herramienta Heretic. El resultado es un artefacto orientado a inferencia local en equipos de consumo, con un peso de repositorio de 25,6 GB y un tamano declarado de 22,13 GiB para la variante NanoPlus V3.

El modelo hereda del Qwen4-35B-A3B su naturaleza de mezcla de expertos (MoE): el dato real de parametros totales asciende a 55.518.065.792 (~55,5 mil millones), aunque la nomenclatura comercial del autor lo etiqueta como "35B-A3B", lo que sugiere del orden de 3 mil millones de parametros activos por token. La model card menciona explicitamente componentes poco habituales en la literatura publica: 256 expertos enrutados, hiperconexiones `hc_*`, embeddings `ple`/NGRAM, estados SSM de DeltaNet y proyecciones `linear_attn`, lo que apunta a una arquitectura hibrida con atencion lineal y mecanismos de memoria.

La relevancia de esta ficha es doble. Por un lado, documenta una practica creciente en el ecosistema open source: la redistribucion de modelos con cuantizaciones agresivas y modificaciones de alineamiento por parte de terceros. Por otro, permite evaluar con rigor los riesgos de adoptar artefactos de este tipo en produccion, dado que el autor no publica resultados de benchmarks, el numero de descargas es cero y la validacion independiente es inexistente en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal (DeltaNet SSM), 256 expertos enrutados, hiperconexiones y embeddings NGRAM/ple (inferido de la model card) |
| Parametros totales | 55.518.065.792 (~55,5 B) |
| Parametros activos | No disponible de forma explicita; la nomenclatura "A3B" sugiere ~3 B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no detallados); variantes MiniPlus V3 (24,90 GiB) y NanoPlus V3 (22,13 GiB); referencia BF16 (103,46 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp); existe BF16 de referencia en safetensors en el repo del modelo base |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Metodo de cuantizacion | imatrix (segun tags) |
| Modificacion de alineamiento | Abliteration con Heretic (MPOA, residual-stream) |
| Tamano del repositorio | 25,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados y aproximadamente 55,5 mil millones de parametros totales. La model card del cuantizador menciona componentes especificos que diferencian este modelo de un transformer denso clasico: proyecciones de atencion lineal (`linear_attn.out_proj`), estados SSM de DeltaNet, hiperconexiones (`hc_*`), embeddings `ple` y NGRAM, y enrutadores MoE. Esta combinacion sugiere una arquitectura hibrida que mezcla atencion tradicional con mecanismos de estado recurrente y memoria asociativa, aunque no se dispone de documentacion tecnica oficial en la informacion proporcionada.

El proceso de cuantizacion emplea matrices de importancia (imatrix) para preservar las capas mas sensibles, y se ofrece en dos niveles: NanoPlus V3 (22,13 GiB) y MiniPlus V3 (24,90 GiB). Sobre el modelo cuantizado se aplico una abliteration con la herramienta Heretic en su variante MPOA (modificador quirurgico del flujo residual), partiendo de una version BF16 ya ablacionada. Segun el autor, la intervencion se limita a `attn.o_proj` y `linear_attn.out_proj` (pico 2,07, suelo 1,07) y a `mlp.down_proj` (0,01-0,06), dejando intactos los 256 expertos, las hiperconexiones, los embeddings `ple`/NGRAM, los estados SSM y los enrutadores. No se detallan los datos de entrenamiento originales (numero de tokens, composicion del dataset, fases de RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y el pipeline `image-text-to-text`.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que implica capacidades multimodales de entrada.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Qwen4, aunque no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; el ecosistema V-Agent del autor sugiere integracion con flujos de agentes, pero no se documenta el soporte nativo.
- Flujos de agente multi-paso: el autor promociona V-Agent con siete servidores MCP, aunque esto es una herramienta externa, no una capacidad verificada del modelo.
- Multilingue: no disponible; el modelo base Qwen suele ser multilingue, pero no se confirma en esta ficha.
- Modo de razonamiento explicito (thinking): no disponible.
- Comportamiento de no rechazo incrementado (~80 % de cumplimiento segun el autor), consecuencia directa de la abliteration.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la variante NanoPlus V3 (22,13 GiB) permite ejecutar un MoE de ~55 B en equipos con 24 GB de VRAM mediante offloading parcial o cuantizacion adicional, algo inviable con el BF16 de referencia (103,46 GiB).
- Prototipado de asistentes conversacionales sin restricciones de contenido: la abliteration reduce los rechazos, lo que resulta util en entornos de investigacion sobre seguridad y alineamiento donde se necesita estudiar respuestas sin filtros previos.
- Evaluacion comparativa de cuantizaciones: al existir variantes MiniPlus y NanoPlus, ademas de BF16, se puede medir la degradacion de calidad entre niveles en tareas concretas.
- Investigacion sobre arquitecturas hibridas MoE-SSM: la presencia de DeltaNet, hiperconexiones y embeddings NGRAM permite estudiar el comportamiento de estos mecanismos en inferencia local.
- Integracion en pipelines de agentes con V-Agent: el autor distribuye un cliente de escritorio Windows con motores llama.cpp, Vulkan y CPU, orientado a flujos con herramientas MCP (ficheros, comandos, busqueda web, navegador).
- Generacion de codigo asistida en local: si el modelo base conserva las capacidades de Qwen4, podria usarse en autocompletado y refactorizacion sin enviar codigo a la nube, aunque no hay benchmarks que lo confirmen.
- Analisis de documentos e imagenes: el pipeline `image-text-to-text` habilita tareas de descripcion de imagenes o extraccion de informacion de capturas, siempre que el proyector multimodal se conserve en la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del proceso de abliteration: KeywordRate de no rechazo ~80 % (20,0 % de coincidencias residuales frente al 75,0 % de linea base), divergencia KL de 0,1515 y pico de atencion de 2,07. No se ofrecen datos de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: ~22-23 GB para NanoPlus V3 en carga completa; ~25-26 GB para MiniPlus V3; el BF16 de referencia requiere ~104 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para NanoPlus V3 con offloading parcial; A100 40/80 GB y H100 para carga completa sin offload; multiples GPU para BF16.
- GPU de consumo: si, en RTX 4090/5090 con cuantizacion y offloading; en GPUs de 16 GB requeriria offloading parcial a RAM y perdida de velocidad.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent del autor, y cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa para este tipo de arquitectura hibrida sin conversion.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | ~55,5 B totales (~3 B activos) | No disponible | Apache 2.0 | GGUF | Abliterado, cuantizado con imatrix |
| Qwen4-35B-A3B (base) | ~55,5 B totales (~3 B activos) | No disponible | Apache 2.0 | Safetensors BF16 | Modelo original, sin modificar |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | ~55,5 B totales (~3 B activos) | No disponible | Apache 2.0 | GGUF | Cuantizacion menos agresiva (24,90 GiB) |
| Qwen4-35B-A3B VAL-Abliterated BF16 | ~55,5 B totales (~3 B activos) | No disponible | Apache 2.0 | BF16 | Version ablacionada sin cuantizar (103,46 GiB) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration altera el comportamiento de rechazo de forma deliberada; el modelo puede generar contenido que el modelo base rechazaria, con implicaciones legales y eticas en produccion.
- La divergencia KL de 0,1515 respecto al modelo original indica una desviacion no trivial en la distribucion de salidas; puede degradar tareas que dependian del alineamiento original.
- No hay benchmarks publicados ni validacion independiente; el numero de descargas es cero y el modelo fue creado y actualizado el mismo dia (2026-12-04), lo que impide evaluar su calidad real.
- El autor es un particular, no el equipo de Qwen; la licencia Apache 2.0 del modelo base se mantiene, pero la modificacion de alineamiento no esta avalada por el desarrollador original.
- Riesgo elevado de alucinacion y de respuestas inseguras, agravado por la ausencia de evaluaciones de seguridad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado en esta cuantizacion.
- Longitud de contexto no disponible; no se puede garantizar el soporte de ventanas largas en la version GGUF.
- La arquitectura hibrida con DeltaNet, hiperexiones y embeddings NGRAM puede no estar completamente soportada por todas las versiones de llama.cpp; conviene verificar la compatibilidad del motor antes de desplegar.
- El repositorio incluye promocion de herramientas y donaciones del autor; no debe confundirse con documentacion tecnica oficial.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 ablacionada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Variante MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 (sin abliterar): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Cliente V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Pagina de apoyo del autor: https://ko-fi.com/isvalorum
