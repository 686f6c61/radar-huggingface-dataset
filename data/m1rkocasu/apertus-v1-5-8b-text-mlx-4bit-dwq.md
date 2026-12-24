# m1rkocasu/Apertus-v1.5-8B-text-MLX-4bit-DWQ

## Resumen

Apertus-v1.5-8B-text-MLX-4bit-DWQ es una conversion cuantizada a 4 bits (con la tecnica DWQ, *distilled weight quantization*) del modelo base `swiss-ai/Apertus-v1.5-8B`, publicada por el usuario de Hugging Face `m1rkocasu`. Se trata de la rama solo de texto del modelo Apertus 1.5 8B, el modelo abierto y multilingue desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS), empaquetado en formato MLX para ejecutarse localmente en Apple silicon.

El modelo resuelve la necesidad de desplegar un LLM de 8 mil millones de parametros en equipos Mac sin GPU dedicada: los pesos ocupan aproximadamente 4,2 GiB en memoria unificada, lo que permite ejecutarlo con comodidad en maquinas con 16 GB y, con contextos reducidos, tambien en equipos de 8 GB. A pesar de la compresion, conserva la ventana de contexto original de la familia Apertus, de hasta 262.144 tokens.

Su relevancia actual reside en la combinacion de licencia Apache 2.0, soporte multilingue, un modo de razonamiento (*deliberation*) activado por defecto y una conversion comunitaria ya listada en la guia oficial de MLX de Apertus. La conversacion de este repositorio se actualizo el 23 de diciembre de 2026 y ha acumulado 229 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Apertus, arquitectura `apertus` en LM Studio); detalles internos no disponibles |
| Parametros totales | 8.053.338.240 (segun `num_parameters` de la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun la model card; se recomienda 16K-32K en BM Studio para uso cotidiano |
| Tipos de cuantizacion | 4 bits DWQ (distilled weight quantization), formato MLX |
| Idiomas soportados | No disponibles (etiquetado como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamano del repo 4,6 GB (pesos ~4,2 GiB en memoria unificada) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de atencion, posiciones, capas) ni los datos de entrenamiento (tokens, composicion del corpus, fases de afinado como RLHF o DPO). Lo unico indicado es que se trata de la rama de texto de Apertus 1.5 8B, un modelo multilingue de la Swiss AI Initiative, y que la conversion emplea cuantizacion de 4 bits DWQ sobre los pesos originales en safetensors del modelo base.

La innovacion tecnica destacable de esta conversion es el formato: esta orientada exclusivamente a MLX, el framework de Array de Apple, y por tanto a Apple silicon. Incluye un `chat_template.jinja` que activa el modo de deliberacion (etiquetas think) por defecto, siguiendo la recomendacion upstream; la model card indica que este modo se desactiva automaticamente cuando se pasan herramientas (tool calling). La conversion es una aportacion de la comunidad, pero esta listada en la guia oficial de MLX de Apertus.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`), orientada a dialogos multi-turno.
- Modo de razonamiento (deliberation) mediante etiquetas think, activado por defecto en la plantilla de chat y desactivable con `enable_thinking=False`.
- Capacidades multilingues segun la etiqueta `multilingual` del autor, aunque la model card no detalla la lista de idiomas.
- Soporte de herramientas (tool calling) segun la model card, que menciona el desactivado automatico del modo thinking cuando se pasan herramientas en linea con la recomendacion upstream.
- Ejecucion local en Apple silicon via `mlx-lm`, LM Studio y oMLX, incluido un servidor con API compatible con OpenAI (`mlx_lm.server`).
- No tiene vision ni audio: esta build es texto exclusivamente.

## Casos de uso

- Asistente local en Mac: uso como chatbot offline en un Mac con 16 GB de memoria unificada, cargando los ~4,2 GiB de pesos en MLX y manteniendo conversaciones multi-turno con contexto de 16K-32K tokens sin conexion a servicios externos.
- Prototipado e investigacion en portatil: ejecutar pruebas de prompts y evaluaciones preliminares en Apple silicon con `mlx-lm` desde Python, sin necesidad de GPU dedicada, gracias a la API de generacion del paquete.
- Integracion en aplicaciones con API compatible con OpenAI: levantar `mlx_lm.server` y apuntar clientes existentes al endpoint local, lo que permite sustituir llamadas a la nube por un modelo Apache 2.0 en desarrollo.
- Generacion de texto multilingue en aplicaciones locales: tareas de redaccion, resumen o clasificacion en varios idiomas, aprovechando el caracter multilingue de la familia Apertus y la licencia permisiva.
- Razonamiento con modo deliberacion: problemas que requieren pasos intermedios (matematicas, logica, explicaciones) activando el modo thinking de la plantilla de chat para obtener cadenas de razonamiento antes de la respuesta.
- Agentes y flujos con herramientas: escenarios de tool calling —por ejemplo, consulta de APIs locales o automatizacion de tareas— donde la model card indica que el modo thinking se desactiva automaticamente al pasar herramientas, reduciendo la latencia.
- Analisis desatendido de documentos largos: con la ventana de hasta 262.144 tokens del modelo base, procesar documentos extensos en local (aunque en practica la memoria disponible limita el contexto util en Macs de 8-16 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan aproximadamente 4,2 GiB en memoria unificada; el repositorio completo pesa 4,6 GB.
- Apple silicon: funciona con comodidad en Macs de 16 GB y entra en Macs de 8 GB con contextos cortos, segun la model card.
- Contexto y KV cache: aunque el modelo soporta hasta 262.144 tokens, la model card recomienda configurar 16K-32K en LM Studio para mantener baja la memoria de la cache KV.
- GPUs: no aplica a hardware CUDA; el repartido es formato MLX para Apple silicon (no hay datos de compatibilidad con A100, H100 o RTX 4090 porque MLX no las soporta en esta build).
- Despliegue: LM Studio (runtime MLX), `mlx-lm` (CLI, Python y `mlx_lm.server` con API OpenAI-compatible) y oMLX. No se indican opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Plataforma | Notas |
|---|---|---|---|---|---|
| Apertus-v1.5-8B-text-MLX-4bit-DWQ | 8.053.338.240 | Hasta 262.144 tokens | Apache 2.0 | MLX 4-bit DWQ, Apple silicon | Texto exclusivamente; modo deliberacion por defecto |
| `m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ` | 8B (base) | Hasta 262.144 tokens | Apache 2.0 | MLX 4-bit DWQ, Apple silicon | Variante multimodal con torres de vision y audio |
| `swiss-ai/Apertus-v1.5-8B` (base) | 8B | Hasta 262.144 tokens | Apache 2.0 | Safetensors originales | Modelo de referencia sin cuantizar; memoria muy superior |
| Otras conversiones MLX de modelos 8B | No disponible | No disponible | Variable | MLX | No se dispone de datos verificados en la informacion proporcionada |

Rendimiento comparado: no disponible; la model card no publica benchmarks ni comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni su evaluacion; al ser un modelo entrenado por la Swiss AI Initiative, no hay en la informacion disponible analisis de sesgos publicado para esta conversion.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; como en cualquier LLM de 8B cuantizado a 4 bits, debe asumirse riesgo de respuestas incorrectas y verificar en usos criticos.
- La cuantizacion a 4 bits DWQ puede degradar la calidad respecto al modelo base; la model card no publica comparativas de perdida de calidad (perplexity o benchmarks) entre la build 4-bit y el original.
- Solo texto: no procesa imagenes ni audio; para esas modalidades existe la build multimodal enlazada.
- La lista de idiomas soportados no se detalla en la informacion proporcionada.
- Exclusivo de Apple silicon: no se puede desplegar en GPUs NVIDIA o AMD con las herramientas mencionadas (LM Studio MLX, mlx-lm, oMLX).
- La model card advierte de que LM Studio no expone todavia un interruptor de razonamiento para la arquitectura `apertus`; para desactivar el modo thinking hay que editar manualmente la plantilla Jinja.
- Licencia Apache 2.0: permisiva para uso comercial, pero al ser una conversion comunitaria conviene citar tambien el modelo base `swiss-ai/Apertus-v1.5-8B`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-4bit-DWQ
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build multimodal: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ
- Web oficial de Apertus: https://apertus-ai.org/
- Guia oficial de MLX de Apertus: https://apertus-ai.org/docs/guides/mlx/
- Paper (arXiv 2610.15542): https://arxiv.org/abs/2610.15542
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- LM Studio: https://lmstudio.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
