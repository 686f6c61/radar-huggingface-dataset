# ggufvault/Sico-GUI-4B-i1-GGUF

## Resumen

Sico-GUI-4B es un modelo vision-language orientado a la automatizacion de interfaces graficas (GUI agents) y agentes moviles Android, desarrollado por Microsoft. Este repositorio, ggufvault/Sico-GUI-4B-i1-GGUF, contiene cuantizaciones GGUF del modelo base microsoft/Sico-GUI-4B generadas con llama.cpp mediante el metodo iMatrix (perfil tensor-protected con proteccion Q8_0 en embeddings y capa de salida). El modelo cuenta con 4.205.751.296 parametros en pesos completos (etiquetado como 4.54B en la model card) y se distribuye bajo licencia MIT.

El modelo deriva de la linea Qwen3.5 y emplea la arquitectura Qwen3_5ForConditionalGeneration, con soporte multimodal para imagenes y video mediante tokens especiales de vision (vision_start, image_pad, video_pad, vision_end). Su funcion principal es interpretar capturas de pantalla y decidir acciones sobre la interfaz, lo que lo hace adecuado para agentes computer-use, automatizacion de tareas en Android y pipelines de agentes que requieren tool calling.

Es relevante en el momento actual porque la cuantizacion IQ4_XS reduce el peso del modelo a aproximadamente 2.7 GB, permitiendo su despliegue local en GPU de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, con el plantilla de chat ChatML compatible con modo thinking. En el conjunto de evaluacion AndroidWorld, la version 4B del modelo base alcanza un 54.3% de tasa de exito frente al 37.4% de Qwen3.5-4B sin ajustar (+17.0 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-language, base Qwen3.5) |
| Parametros totales | 4.205.751.296 (etiquetado como 4.54B en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected kaggle_27b_q8, embebdings y salida en Q8_0); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en otro repositorio |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); modelo base en formato original no especificado |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, derivada de Qwen/Qwen3.5-4B, con modificaciones para el manejo multimodal de capturas de pantalla y video. El chat template Jinja2 embebido en el GGUF define marcadores especificos para imagenes y video (vision_start, image_pad, vision_end, video_pad) y soporta un bloque de herramientas para function calling con la sintaxis tool_call. El modelo se ha entrenado mediante iteraciones de ajuste para tareas GUI: la grafica de tasa de exito por ronda (tsr_loop1_7) muestra mejoras progresivas en el entorno AndroidWorld.

La cuantizacion i1-GGUF de ggufvault utiliza calibracion iMatrix sobre el corpus bartowski_v6, una mezcla hibrida de chat multiturno, tool calling, razonamiento matematico y codigo, compuesta por el archivo de calibracion de Bartowski, tecnium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil aplica proteccion de tensores en embeddings y capa de salida (Q8_0). La plantilla de chat ChatML con soporte de modo thinking tiene 7.756 caracteres y se copia del modelo base. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional con plantilla ChatML y soporte de modo thinking.
- Comprension de imagenes y video mediante tokens especiales de vision (image-text-to-text).
- Automatizacion de interfaces graficas: interpretacion de capturas de pantalla para decidir acciones sobre la UI.
- Agentes moviles Android: evaluado en el entorno AndroidWorld con una tasa de exito del 54.3%.
- Soporte de tool calling y function calling mediante el bloque tools en el prompt y la sintaxis tool_call.
- Agentes multi-paso con razonamiento encadenado (loop de interaccion iterativo).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Compatible con endpoints y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Automatizacion de tareas en Android: el modelo analiza capturas de pantalla y genera acciones para completar tareas en el dispositivo; su tasa del 54.3% en AndroidWorld lo hace adecuado para prototipos de agentes moviles y automatizacion de pruebas de UI.
- Agentes computer-use en escritorio: interpreta la pantalla y decide clics, escritura o navegacion; el soporte de vision y tool calling permite integrarlo en marcos de agentes que ejecutan acciones sobre el sistema.
- Pruebas de interfaz automatizadas: genera y valida secuencias de interaccion sobre pantallas para detectar regresiones en aplicaciones moviles, sustituyendo scripts fragiles basados en coordenadas fijas.
- Asistente de accesibilidad: describe y automatiza operaciones sobre la interfaz a partir de imagenes, con salida en lenguaje natural y acciones estructuradas via tool calling.
- Razonamiento multimodal con imagenes: el modelo puede responder preguntas sobre capturas o contenido visual combinando el bloque de vision con texto; su tamano de 4.2B permite ejecucion local.
- Asistente conversacional con herramientas: mediante ChatML y el bloque tools, puede invocar funciones externas en flujos de atencion al usuario o asistentes de escritorio.
- Despliegue local con privacidad: al caber en GPU de consumo (IQ4_XS, aproximadamente 2.7 GB), permite ejecutar automatizacion de agentes sin enviar capturas a servicios en la nube.

## Benchmarks y rendimiento

Resultados del modelo base microsoft/Sico-GUI-4B en AndroidWorld (tasa de exito, copiados de la model card):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12.4 | 29.0 | +16.7 |
| Sico-GUI-2B | 12.1 | 41.1 | +29.0 |
| Sico-GUI-4B | 37.4 | 54.3 | +17.0 |
| Sico-GUI-9B | 45.4 | 61.5 | +16.1 |

No se han publicado resultados de benchmarks para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.7 GB para pesos IQ4_XS, mas la memoria del contexto y de los tensores de vision; el modelo completo en precision original pesa aproximadamente 8.4 GB (4.2B parametros a 16 bits).
- GPU recomendadas: cualquier GPU con mas de 4 GB de VRAM para IQ4_XS; RTX 4090, RTX 3090, A100 o H100 para mayor margen de contexto y throughput. El modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio tambien es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B (este, base) | 4.2B | no disponible | 54.3% | MIT | GGUF IQ4_XS y K-quants |
| Qwen3.5-4B (base sin ajustar) | no disponible | no disponible | 37.4% | no disponible | Hugging Face |
| Sico-GUI-2B | no disponible | no disponible | 41.1% | MIT (misma familia) | Hugging Face |
| Sico-GUI-9B | no disponible | no disponible | 61.5% | MIT (misma familia) | Hugging Face |

No se dispone de datos de contexto ni de cuantizaciones comparables para modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento en AndroidWorld puede introducir sesgo hacia ese entorno y no generalizar a otras plataformas.
- Riesgo de alulcinacion: no cuantificado; la cuantizacion IQ4_XS introduce perdida adicional respecto al modelo base en precision completa.
- Limitaciones de idioma: solo se declara ingles (en), lo que puede degradar el rendimiento en otras lenguas.
- Limitaciones de contexto: la longitud de contexto no esta documentada; la memoria disponible en GPU consumidora limita el contexto efectivo con imagenes.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base microsoft/Sico-GUI-4B y Qwen3.5-4B deben verificarse como fuente de la cadena de licencias.
- Caveat para produccion: los benchmarks corresponden al modelo base antes de cuantizar; no hay evaluacion publicada del impacto de IQ4_XS en la tasa de exito de AndroidWorld. El repositorio tiene 0 likes y 1066 descargas, lo que indica validacion comunitaria escasa.
- Las etiquetas de razonamiento del modo thinking no deben escribirse literalmente en los prompts salvo que el runtime las gestione; el chat template incluye manejo de imagenes y video, pero el sistema no admite imagenes en mensajes de sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Linea upstream Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks del modelo base: https://huggingface.co/microsoft/Sico-GUI-4B/resolve/main/assets/tsr_loop1_7.png
