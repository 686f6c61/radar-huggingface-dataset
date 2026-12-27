# ggufvault/UI-Venus-2-9B-GGUF

## Resumen

UI-Venus-2-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal inclusionAI/UI-Venus-2-9B, publicada por el usuario ggufvault. Se trata de un modelo de imagen-texto a texto orientado a agentes de interfaz gráfica (GUI agents), capaz de interpretar capturas de pantalla y generar acciones sobre interfaces de escritorio, navegador y móvil, además de mantener conversaciones con soporte de tool calling.

El modelo base deriva de la línea Qwen3.5-9B y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con aproximadamente 8.953.803.264 parámetros según los metadatos del Hub. El repositorio ofrece cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin depender de infraestructura en la nube.

Su relevancia radica en que combina visión, razonamiento conversacional y capacidades de agente en un tamaño apto para GPU de consumo, lo que facilita prototipar automatizaciones de interfaz y flujos multi-paso en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto a texto) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card indica "1M" en el badge, dato inconsistente con los metadatos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (con archivo mmproj para la parte de visión) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto para generar texto. El pipeline declarado es `image-text-to-text` y la plantilla de chat embebida en el GGUF es ChatML de Qwen, con soporte declarado para "thinking" (etiquetas think) y para llamadas a herramientas mediante bloques `<tool_call>`. La plantilla Jinja2 incorpora tokens específicos de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), lo que indica soporte de entradas visuales múltiples.

La cuantización la realiza ggufvault mediante conversión estática K-Quant con llama.cpp. El corpus de calibración es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático y código. No se dispone de detalles sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes (capturas de pantalla, interfaces) mediante el módulo mmproj y tokens de visión.
- Soporte declarado de vídeo en la plantilla de chat (`<|video_pad|>`).
- Tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos.
- Orientación a agentes GUI: interpretación de pantallas y generación de acciones sobre escritorio, navegador y móvil, según el pipeline de tareas y trayectorias descrito en la model card del modelo base.
- Modo de razonamiento "thinking-ready" (etiquetas think) en la plantilla de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en escritorio: el modelo analiza capturas de pantalla y decide clics, escritura o navegación, integrándose en un bucle de agente que ejecuta acciones y reinyecta nuevas capturas.
- Agentes de navegador para pruebas end-to-end: interpreta la página renderizada y genera acciones sobre elementos, útil en pipelines de QA que validan flujos de usuario.
- Asistencia en aplicaciones móviles: dado que el modelo base se entrenó con trayectorias en entornos móviles, puede guiar la interacción con pantallas de apps para tareas de automatización.
- Integración en asistentes locales con tool calling: el modelo emite llamadas estructuradas `<tool_call>` que un orquestador traduce a peticiones HTTP, consultas a bases de datos o ejecución de scripts.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con Ollama o LM Studio en equipos de consumo para prototipos de agentes GUI.
- Análisis de capturas con preguntas en lenguaje natural: extracción de información de interfaces, formularios o paneles mediante preguntas de imagen-texto a texto.
- Generación asistida de código para scripting de UI: el corpus de calibración incluye instrucciones de código Python, lo que apoya tareas de generación de scripts de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio cuantizado remite a las figuras de rendimiento del modelo base inclusionAI/UI-Venus-2-9B (imágenes `performance_overview.png` y `system_overview.png`), pero no se incluyen valores numéricos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño de los pesos (8.953.803.264 parámetros) y el tamaño del repo (22,0 GB, que incluye varias cuantizaciones y el mmproj), las cuantizaciones Q4_K_M, Q5_K_M y Q6_K ocupan rangos aproximados de 5-8 GB; el dato exacto por archivo no está en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPU de consumo: no confirmada en la información proporcionada; el tamaño de las cuantizaciones sugiere viabilidad en GPUs de consumo con VRAM suficiente, pero no se aportan cifras.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (agentes GUI multimodales de ~9B).

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es necesario revisar la licencia del modelo base inclusionAI/UI-Venus-2-9B antes de cualquier uso comercial.
- La model card del repositorio cuantizado indica "1M" parámetros en el badge, en contradicción con los 8.953.803.264 de los metadatos del Hub; debe tomarse el dato de los metadatos como referencia.
- Al ser una cuantización, puede haber degradación de precisión respecto al modelo base, especialmente con Q4_K_M; no se aportan comparativas de calidad pre/post cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de agente GUI, una acción incorrecta puede tener efectos reales sobre el sistema.
- Idiomas soportados y longitud de contexto no disponibles: no se puede garantizar el comportamiento multilingüe ni el manejo de contextos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación.
- No se dispone de información sobre sesgos del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/UI-Venus-2-9B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones iMatrix separadas: https://huggingface.co/ggufvault/UI-Venus-2-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
