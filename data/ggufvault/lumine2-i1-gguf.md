# ggufvault/Lumine2-i1-GGUF

## Resumen

Lumine2-i1-GGUF es la version cuantizada con metodo iMatrix del modelo Lumine2, desarrollado por LumineResearch y distribuida por el usuario ggufvault. Se trata de un modelo de 9.650 millones de parametros (9,197B segun los metadatos del Hub) orientado a generacion de texto y agentes generalistas, con enfasis declarado en agentes de juego mediante teclado y raton y capacidades multimodales en tiempo real. Su linaje indica que deriva de Qwen/Qwen3.5-9B, lo que explica el uso de la plantilla de chat ChatML con soporte de razonamiento.

La relevancia de esta publicacion radica en que ofrece pesos GGUF listos para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M generadas con matriz de importancia (imatrix). El repositorio ocupa 27,2 GB e incluye el fichero de calibracion imatrix.dat, lo que facilita reproducir el proceso de cuantizacion. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linaje Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (variante iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo ggufvault/Lumine2-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, mas alla de identificarlo como derivado de Qwen/Qwen3.5-9B y de indicar que la plantilla de chat es ChatML "Thinking-Ready", con etiquetas think y soporte de vision mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). El modelo base fue entrenado por LumineResearch sobre el dataset LumineResearch/Lumine2-data; no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta version concreta es una cuantizacion GGUF realizada por ggufvault con cuantizacion ponderada por matriz de importancia (imatrix), con proteccion de tensores criticos denominada "sota_protect". La calibracion se realizo con el corpus bartowski_v6 (40 chunks de 512 tokens, aproximadamente 20.480 tokens), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo. El fichero imatrix.dat se incluye en el repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo de razonamiento (etiquetas think), con prefijo no-thinking desactivado por defecto segun la plantilla Jinja incluida.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidades de agente generalista y de agente de juego con control de teclado y raton, segun las etiquetas del repositorio.
- Capacidades multimodales: la plantilla de chat contempla contenido de imagen y video, aunque no se detalla el codigo de vision en esta ficha.
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints (etiqueta endpoints_compatible) y con inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Agente de juego automatizado: el modelo esta etiquetado como game-agent con control de teclado y raton; se usaria como politica de decision que recibe el estado del juego y emite acciones, con la ventaja de poder ejecutarse en local con cuantizacion IQ4.
- Asistente conversacional local en ingles o chino: con plantilla ChatML y soporte de razonamiento, adecuado para despliegues en escritorio mediante Ollama o LM Studio sin depender de la nube.
- Automatizacion con function calling: la plantilla incluye bloques de herramientas y `<tool_call>`, lo que permite integrarlo en pipelines que invocan APIs externas desde un orquestador local.
- Generacion y asistencia de codigo: el corpus de calibracion incluye instrucciones de Python, y el modelo puede usarse en editores con extensiones compatibles con llama.cpp u OpenAI-compatible endpoints.
- Razonamiento matematico con cadena de pensamiento: el modo thinking y la calibracion con gsm8k lo hacen apto para resolver problemas paso a paso en entornos educativos o de analisis.
- Analisis de imagenes o video en local: la plantilla contempla contenido multimodal, por lo que puede emplearse en tareas de descripcion o interpretacion visual si el runtime lo soporta.
- Prototipado de agentes multi-paso: combinando tool calling y modo thinking, sirve para construir agentes que planifican y ejecutan acciones en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 27,2 GB, por lo que cada cuantizacion individual sera menor (IQ3_M e IQ4_XS son las mas ligeras, IQ4_NL la intermedia).
- GPU recomendadas: no disponible; por tamano de 9,65B, cabria esperar ejecucion en GPUs consumer de gama alta (por ejemplo RTX 4090) con cuantizaciones IQ4, aunque no se confirma en la informacion.
- Cabe en consumer GPU: probable con IQ3_M e IQ4_XS, no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumine2-i1-GGUF (este) | 9,65B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (linaje) | ~9B | no disponible | no disponible en esta ficha | Hugging Face |
| ggufvault/Lumine2-GGUF (K-Quants) | 9,65B | no disponible | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de 9,65B, es esperable en tareas abiertas.
- Limitaciones de contexto: la longitud de contexto no se indica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LumineResearch/Lumine2 y de Qwen/Qwen3.5-9B.
- Caveats para produccion: las cuantizaciones IQ3_M e IQ4_XS introducen perdida de calidad frente a los pesos originales; la calibracion imatrix se realizo con un corpus de ~20.480 tokens, lo que puede no representar todos los dominios de uso. La plantilla Jinja incluida en el GGUF debe usarse con `--jinja` en llama.cpp para el soporte correcto de herramientas y vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante K-Quants: https://huggingface.co/ggufvault/Lumine2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
