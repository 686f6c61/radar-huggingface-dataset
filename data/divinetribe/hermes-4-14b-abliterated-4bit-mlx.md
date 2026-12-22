# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion a 4 bits en formato MLX del modelo Babsie/Hermes-4-14B-BF16-abliterated, publicada por el usuario divinetribe. Se trata de un modelo de generacion de texto de 14.000 millones de parametros, basado en la arquitectura Qwen3 con el post-entrenamiento de la familia Hermes 4 de NousResearch, al que se ha aplicado una tecnica de "abliteration" para suprimir la direccion de rechazo en los pesos. El resultado es un modelo conversacional sin filtros de rechazo, orientado a inferencia local en Apple Silicon.

La relevancia de esta ficha radica en que empaqueta un modelo de 14B en aproximadamente 8,3 GB en disco (dos shards safetensors de 5,35 GB y 2,95 GB), lo que permite ejecutarlo en Macs de 16 GB de memoria unificada mediante la libreria mlx-lm. Hereda la ventana de contexto de 40.960 tokens del Hermes 4 14B original y la plantilla de chat y tokenizador de Qwen3, lo que facilita su integracion en pipelines existentes.

El modelo esta pensado para desarrolladores que quieren un asistente local con soporte de tool calling y salida estructurada, sin depender de APIs en la nube. La licencia Apache 2.0 se hereda de la familia upstream Hermes 4 / Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (post-entrenamiento Hermes 4), transformer denso |
| Parametros totales | 14B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4-bit affine, group size 64 (formato MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (dos shards: 5,35 GB + 2,95 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 sobre el que se ha aplicado el post-entrenamiento Hermes 4 de NousResearch. Este post-entrenamiento esta orientado a uso de herramientas, salida estructurada y seguimiento de instrucciones, y conserva el tokenizador y la plantilla de chat de Qwen3. La cuantizacion a 4 bits se realizo con mlx-lm 0.31.2 en formato affine con group size 64, lo que reduce el peso en disco a unos 8,3 GB frente a los aproximadamente 28 GB del modelo BF16 original.

Sobre los pesos BF16 se aplico abliteration, una tecnica de proyeccion de la direccion de rechazo descrita por Arditi et al. (2024, arXiv:2406.11717). Esta intervencion elimina la tendencia del modelo a rechazar peticiones benignas pero delicadas, sin anadir capacidades nuevas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de instrucciones.
- Soporte de tool calling y function calling, heredado del post-entrenamiento Hermes 4.
- Salida estructurada (formato JSON y plantillas), orientada a integracion en pipelines.
- Razonamiento multi-paso y uso como agente en flujos encadenados.
- Ventana de contexto de 40.960 tokens para conversaciones largas y documentos extensos.
- Comportamiento sin rechazos en peticiones benignas pero delicadas gracias a la abliteration.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede atender peticiones de generacion y explicacion de codigo desde un servidor MLX local compatible con la API de OpenAI, sin coste de API ni telemetria, aprovechando su soporte de tool calling para integrarse con editores.
- Automatizacion de agentes en local: con 40.960 tokens de contexto y salida estructurada, es adecuado para agentes que encadenan varias llamadas a herramientas y mantienen estado de conversacion largo.
- Atencion al cliente o soporte interno con datos sensibles: al ejecutarse en el propio equipo, permite procesar conversaciones con informacion confidencial sin enviarla a terceros.
- Generacion de documentacion tecnica y resumenes: su contexto de ~40K tokens permite resumir ficheros largos o concatenar varios documentos en una sola pasada.
- Prototipado de aplicaciones conversacionales: el servidor mlx_lm.server expone un endpoint /v1/chat/completions compatible con SDK de OpenAI, lo que acelera el desarrollo de clientes.
- Flujos de trabajo con contenido sensible o creativo sin filtros: la abliteration permite respuestas sin rechazos en tareas editoriales o de analisis de contenido delicado, siempre que el usuario asuma la moderacion.
- Integracion con Claude Code en local: el repositorio claude-code-local permite enrutar clientes de la API de Anthropic al modelo local mediante MLX_MODEL, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~8,3 GB en disco para los pesos en 4 bits; en Apple Silicon la memoria unificada debe acomodar pesos mas overhead de inferencia, por lo que 16 GB es el minimo comodo segun el autor.
- GPU recomendadas: Apple Silicon (M-series) con 16 GB o mas; el autor indica que funciona comodamente en 16 GB y con mayor holgura en 32 GB o 64+ GB, donde se pueden cargar varios modelos a la vez.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA en esta conversion, que es especifica de MLX.
- Opciones de despliegue: mlx-lm (Python) y mlx_lm.server para exponer un endpoint compatible con OpenAI; el repositorio claude-code-local ofrece scripts de arranque.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Disco | Licencia | Notas |
|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14B | 40.960 | MLX 4-bit, ~8 GB | Apache 2.0 | Enfocado en Macs de 16 GB, tool use |
| gemma-4-31b-it-abliterated-4bit-mlx (divinetribe) | 31B | no disponible | MLX 4-bit, ~16 GB | no disponible | Codigo diario en Macs de 32 GB+ |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (divinetribe) | 71B | no disponible | MLX 8-bit, ~75 GB | no disponible | Razonamiento mas exigente, Macs de 96 GB+ |
| Babsie/Hermes-4-14B-BF16-abliterated | 14B | 40.960 | BF16, ~28 GB | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La abliteration suprime la direccion de rechazo, por lo que el modelo puede responder a peticiones delicadas; la responsabilidad de moderacion recae en el usuario.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar su fiabilidad en tareas factuales.
- Soporte limitado al ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 se hereda de Hermes 4 / Qwen3, pero el uso comercial debe verificar las condiciones de los modelos upstream.
- El recuento de parametros de 14B no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad frente al BF16 original; no se han publicado comparativas.
- El formato MLX es especifico de Apple Silicon; no es directamente desplegable en vLLM, llama.cpp ni TGI sin conversion previa.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- NousResearch en Hugging Face: https://huggingface.co/NousResearch
- Qwen en Hugging Face: https://huggingface.co/Qwen
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Catalogo de modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
