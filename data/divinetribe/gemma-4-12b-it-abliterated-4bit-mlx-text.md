# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

Este repositorio contiene una versión 4-bit en formato MLX de Gemma 4 12B IT abliterated, preparada exclusivamente para generación de texto. El autor, divinetribe, parte del checkpoint multimodal `google/gemma-4-12B-it` (publicado por Google con el tipo `gemma4_unified`, que integra texto, visión y audio), aplica la versión abliterated de OpenYourMind y elimina las torres de visión y audio, dejando únicamente los tensores del modelo de lenguaje.

El problema que resuelve es doble: por un lado, la abliteración retira los mecanismos de rechazo del modelo afinado, permitiendo respuestas sin censura; por otro, el tipo `gemma4_unified` no está soportado por la versión estable de `mlx-lm` en PyPI (0.31.3), de modo que las builds estándar de 12B fallan al cargar. Al reetiquetar el modelo como `gemma4` y conservar los pesos 4-bit sin re-cuantizar, carga directamente con `mlx_lm` en Apple Silicon. Es relevante para谁 trabaja con LLM locales en Mac: ocupa unos 11 GB y funciona con holgura en un Mac de 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (familia Gemma 4), torre de texto únicamente |
| Parametros totales | 11.907.350.320 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (pesos preservados byte a byte, sin re-cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (Google Gemma license) |
| Formato de pesos | safetensors (cuantizados, libreria MLX) |

## Arquitectura y entrenamiento

El modelo derive de Gemma 4 12B IT, un transformer decodificador que Google publica como checkpoint unificado con torres de texto, vision y audio (`model_type: gemma4_unified`). Este repositorio elimina los modulos multimodales (`vision_embedder`, `embed_vision`, `embed_audio`, etc.) y conserva solo los tensores `language_model.*`, reetiquetando el tipo como `gemma4` para que el cargador existente de `mlx_lm` lo acepte sin parches.

Sobre este checkpoint, la version abliterated de OpenYourMind aplica tecnicas de abliteracion que neutralizan las direcciones de rechazo en el espacio de activaciones, eliminando el comportamiento de censura sin reentrenar. La cuantizacion 4-bit se realizo en la build previa (`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx`) y aqui se preserva intacta. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO mas alla de lo publicado por Google para el modelo base; no disponible en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation)
- Razonamiento general y redaccion, heredado del afinado de instrucciones de Gemma 4 12B IT
- Respuestas sin censura gracias a la abliteracion (etiquetas uncensored/abliterated)
- Soporte nativo de MLX en Apple Silicon (inferencia en GPU de memoria unificada)
- Carga directa con `mlx_lm` (funciones `load` y `generate`) y con servidores MLX via variable `MLX_MODEL`
- No soporta vision ni audio: los tensores multimodales han sido eliminados (text-only)
- No hay informacion disponible sobre tool calling, function calling ni capacidades de agentes en la model card, aunque el autor lo emplea como uno de los modelos agenticos del proyecto Claude Code Local

## Casos de uso

- **Chatbot local sin censura en Mac:** ejecutar un asistente conversacional 100% en dispositivo en un Mac de 32 GB, sin enviar datos a servicios externos y sin los rechazos del modelo original.
- **Asistente de codigo local con Claude Code Local:** el modelo se integra en el proyecto Claude Code Local, que ejecuta agentes de programacion en Apple Silicon a traves de un servidor MLX con API compatible con Anthropic.
- **Prototipado de agentes en memoria unificada:** probar flujos agenticos multi-paso sin GPU dedicada, aprovechando la inferencia MLX nativa y la comparativa del leaderboard Agent-12 del autor.
- **Investigacion sobre abliteracion:** estudiar como la abliteracion afecta al comportamiento del modelo comparando respuestas con el checkpoint oficial de Google.
- **Procesamiento de texto sensible en local:** resumir, reescribir o clasificar documentos privados sin que salgan del equipo, gracias a la ejecucion on-device.
- **Despliegue ligero en servidores Apple Silicon:** montar un endpoint de texto con el servidor MLX apuntando al repositorio via `MLX_MODEL`, adecuado para equipos de desarrollo que ya disponen de hardware Mac.
- **Generacion creativa sin filtros:** escritura de ficcion o brainstorming donde los rechazos del modelo estandar resultan obstructivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: unos 11 GB de pesos 4-bit (repo de 11,0 GB); la model card indica que funciona con holgura en un Mac de 32 GB y menciona "11 GB, 24 GB Mac" como objetivo minimo
- No requiere GPU dedicada: usa la GPU integrada de Apple Silicon (M1/M2/M3/M4) con memoria unificada
- Compatible con Macs de consumo con 24-32 GB de memoria unificada; no aplicable a GPUs NVIDIA/AMD ni a configuraciones CUDA
- Despliegue: `mlx-lm` (Python, `pip install mlx-lm`) para carga y generation; servidores MLX via variable de entorno `MLX_MODEL`; integracion con Claude Code Local como servidor de API compatible con Anthropic
- Latencia y throughput: no disponible

## Comparativa con modelos similares

| Aspecto | Este modelo (divinetribe 12B 4-bit MLX text) | mlx-community Gemma 4 12B (4/8-bit, bf16) | divinetribe Gemma 4 31B IT abliterated 4-bit MLX |
|---|---|---|---|
| Parametros | 11,9B (torre de texto) | 12B (checkpoint unificado) | 31B |
| Carga en mlx-lm 0.31.3 (PyPI) | Si | No (error `gemma4_unified not supported`) | Si |
| Multimodal | No (text-only) | Si (vision y audio, inutilizable en texto puro) | No |
| Abliterated | Si | No | Si |
| Tamano | 11 GB | no disponible | no disponible |
| Licencia | Gemma | Gemma | Gemma |

Nota: segun el autor, el PR #1349 de mlx-lm (fusionado en main en junio de 2026) remapea `gemma4_unified` al cargador `gemma4`; cuando llegue a PyPI, las builds estandar de mlx-community tambien cargaran y la ventaja diferencial de este repo sera solo la abliteracion.

## Limitaciones y advertencias

- Al ser un modelo abliterated, elimina los mecanismos de seguridad del afinado original: puede generar contenido ofensivo, peligroso o inapropiado sin rechazarlo. Su uso conlleva responsabilidad legal y etica directa del operador.
- Riesgo de alucinacion: no disponible en la model card; asume el riesgo tipico de los LLM generativos (el abliteration puede aumentar la falta de fiabilidad en temas sensibles).
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Multimodalidad eliminada: no acepta imagenes ni audio aunque el checkpoint base los soportara.
- Licencia Gemma: impone terminos de uso de Google (incluidas restricciones y aceptacion de la licencia) que deben revisarse antes de cualquier despliegue comercial.
- Dependencia de version: diseñado para mlx-lm 0.31.3 de PyPI; cuando una release incluya el PR #1349, podra usarse tambien el checkpoint estandar, pero este repo seguira siendo la opcion abliterated.
- Verificado solo en Apple Silicon; no hay soporte documentado para otras plataformas.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base abliterated: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo base de Google: https://huggingface.co/google/gemma-4-12B-it
- Build previa del mismo autor: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Gemma 4 31B abliterated MLX (referenciada): https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Claude Code Local (GitHub): https://github.com/nicedreamzapp/claude-code-local
- PR de mlx-lm que corrige `gemma4_unified`: https://github.com/ml-explore/mlx-lm/pull/1349
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor: https://github.com/nicedreamzapp
