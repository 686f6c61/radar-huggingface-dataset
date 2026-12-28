# ggufvault/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B-i1-GGUF es la cuantización en formato GGUF, realizada por ggufvault, del modelo microsoft/Sico-GUI-9B, un modelo de visión-lenguaje de 9.410 millones de parámetros orientado a agentes de interfaz gráfica (GUI agents) para dispositivos móviles Android y entornos de computer-use. Deriva de la línea upstream Qwen/Qwen3.5-9B y mantiene la arquitectura Qwen3_5ForConditionalGeneration con soporte multimodal (imagen y vídeo) mediante tokens especiales de visión incrustados en la plantilla ChatML.

El modelo resuelve la tarea de interpretar capturas de pantalla y decidir acciones sobre interfaces de usuario, con capacidad de tool calling y razonamiento en varios pasos. Su relevancia actual radica en que permite desplegar un agente GUI de 9.410 millones de parámetros de forma local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, usando cuantizaciones no lineales IQ4_NL e IQ4_XS que reducen el peso del repositorio a 12,8 GB manteniendo tensores de salida y embeddings en Q8_0.

La versión upstream obtiene un 61,5 % de tasa de éxito en AndroidWorld, frente al 45,4 % de Qwen3.5-9B base (+16,1 puntos). La licencia es MIT y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal visión-lenguaje, base Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 según metadatos del Hub; 9,41B según la model card |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, perfil sota_protect con protección Q8_0 en salida y embeddings); K-quants estándar Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repositorio ggufvault/Sico-GUI-9B-GGUF |
| Idiomas soportados | en (inglés únicamente) |
| Licencia | mit |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat ChatML/Qwen con soporte de etiquetas think incrustada |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, la familia transformer multimodal de Qwen3.5, con tokens especiales de visión y vídeo en la plantilla Jinja2: vision_start, image_pad, vision_end, video_pad y vision_end para vídeo. La plantilla de chat es ChatML compatible con razonamiento (etiquetas think) y con bloque de herramientas tools/tools, y los tokens de parada son im_end e im_start. La cuantización se generó con llama.cpp aplicando un perfil de protección de tensores (sota_protect) que mantiene en Q8_0 las capas de salida y de embeddings, usando como corpus de calibración el conjunto bartowski_v6 Hybrid (chat, tool calling, código y chain-of-thought).

El corpus de calibración combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a una mezcla multi-dominio estratificada. No se proporcionan en la información disponible los detalles del entrenamiento del modelo base (número de tokens, composición exacta del dataset, fase de RLHF/DPO ni método de ajuste para agentes GUI). La model card indica que la plantilla de chat tiene 7.756 caracteres y es compatible con la opción --jinja de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes y vídeo integrada en la plantilla de chat (tokens image_pad y video_pad).
- Razonamiento en cadena de pensamiento mediante etiquetas think.
- Tool calling y function calling con formato de bloque tool_call con nombre y argumentos en JSON.
- Comportamiento de agente GUI para Android: observa capturas y emite acciones sobre la interfaz.
- Razonamiento en varios pasos orientado a tareas de computer-use.
- Capacidades de código y matemáticas, según la mezcla de calibración declarada.
- Idiomas: únicamente inglés.

## Casos de uso

- Automatización de pruebas en Android: el modelo puede recibir capturas de pantalla de una aplicación y generar secuencias de acciones para validar flujos de usuario dentro de pipelines de CI para apps móviles; su tasa de éxito del 61,5 % en AndroidWorld lo hace adecuado para prototipos y pruebas exploratorias más que para sustituir pruebas deterministas.
- Agente de computer-use en local: desplegado con llama.cpp u Ollama en una estación de trabajo, el modelo puede ejecutar tareas sobre interfaces gráficas manteniendo los datos en el equipo, gracias a la licencia MIT y a los pesos GGUF cuantizados en IQ4.
- Asistente de navegación móvil: integrado en una app Android mediante un backend local, puede leer la pantalla y sugerir al usuario el siguiente paso en tareas de configuración o formularios, usando tool calling para consultar funciones nativas.
- Generación de scripts de automatización con tool calling: el bloque tools/tools permite al modelo invocar funciones del entorno (ADB, APIs internas) y recibir resultados para continuar el razonamiento multi-paso.
- Anotación y etiquetado de capturas de interfaz: el modelo puede describir pantallas, localizar controles y emitir acciones estructuradas, útil para construir datasets de entrenamiento de agentes GUI.
- Análisis de vídeos cortos de demostración: la plantilla admite video_pad, lo que permite al modelo resumir o traducir a acciones grabaciones de interacciones en pantalla.
- Despliegue con LM Studio, Jan u Open WebUI: al estar en GGUF con plantilla --jinja incrustada, se puede probar el modelo en interfaces de escritorio sin escribir código de inferencia.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card de microsoft/Sico-GUI-9B (cifras previas a la cuantización) y miden la tasa de éxito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni de evaluación post-cuantización de los archivos IQ4_NL e IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos cuantizados IQ4_NL e IQ4_XS de un modelo de 9.410 millones de parámetros suelen ocupar aproximadamente entre 5 y 6 GB de pesos; con la caché KV y overhead de llama.cpp, el consumo total se sitúa en torno a 6-8 GB para contextos moderados (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: tarjetas con 8-12 GB de VRAM o más, por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100; las tarjetas de datos permiten mayor contexto y lotes más grandes.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más con las cuantizaciones IQ4; con Q8_0 el requisito sube a unos 11-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la propia model card; al ser GGUF y declarar endpoints_compatible, también puede servirse a través de servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (success rate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-i1-GGUF | 8,95B (metadatos Hub) / 9,41B (ficha) | no disponible | 61,5 % (upstream) | MIT | GGUF cuantizado en el Hub |
| microsoft/Sico-GUI-9B | 9,41B | no disponible | 61,5 % | MIT | Pesos completos en el Hub |
| Sico-GUI-4B | no disponible | no disponible | 54,3 % | no disponible | Según la tabla upstream |
| Sico-GUI-2B | no disponible | no disponible | 41,1 % | no disponible | Según la tabla upstream |
| Qwen3.5-9B (base) | 9B | no disponible | 45,4 % | no disponible | En el Hub de Qwen |

La comparativa de contexto, cuantizaciones y otros benchmarks frente a alternativas externas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo solo está declarado para inglés, lo que limita su uso con interfaces u órdenes en castellano.
- Riesgo de alucinación: al ser un modelo de razonamiento y acción sobre interfaces, puede emitir acciones inválidas o justificaciones no sustentadas en la captura; se recomienda validación de acciones antes de ejecutarlas.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto soportada; el idioma oficial es únicamente inglés y las instrucciones en otros idiomas pueden degradar el rendimiento.
- La cuantía IQ4 introduce pérdida de precisión frente a los pesos completos; no hay evaluación post-cuantización publicada en la información disponible, por lo que el rendimiento real del 61,5 % en AndroidWorld puede variar con IQ4_NL o IQ4_XS.
- Restricciones de licencia: MIT permite uso comercial con atribución; conviene conservar el aviso de copyright y la licencia del modelo base microsoft/Sico-GUI-9B y de la línea Qwen/Qwen3.5-9B.
- Para producción: la model card no detalla requisitos de seguridad ni evaluación de riesgos de automatización de interfaces; el despliegue debe restringirse a entornos controlados o con supervisión humana.
- El repositorio está cuantizado por un tercero (ggufvault), no por microsoft; la fiabilidad del proceso de cuantización depende de las herramientas empleadas y del corpus de calibración declarado, sin verificación independiente en la información disponible.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Línea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- K-quants estándar: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de la tasa de éxito en AndroidWorld: https://huggingface.co/microsoft/Sico-GUI-9B/resolve/main/assets/tsr_loop1_7.png
