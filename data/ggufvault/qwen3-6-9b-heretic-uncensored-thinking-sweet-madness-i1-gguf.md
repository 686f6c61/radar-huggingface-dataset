# ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF

## Resumen
Este repositorio distribuye una cuantización GGUF de tipo IQ4_XS del modelo Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, un ajuste fino derivado de la familia Qwen 3.6 y modificado mediante técnicas de "abliteration" (eliminación de rechazos) para eliminar total o parcialmente los filtros de alineación del modelo base. La cuantización la produce el usuario ggufvault con llama.cpp y utiliza cuantización por imatrix (iMatrix) calibrada sobre un corpus híbrido de chat, tool calling, código y cadena de pensamiento.

El modelo tiene aproximadamente 9.090 millones de parámetros (8.631.101.056 según los metadatos del Hub, 9,09B según la model card) y se distribuye como un "thinking model" con etiquetas think, orientado a escritura creativa, generación de ficción y argumentos, y con soporte para llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La licencia declarada es Apache 2.0, e incluye soporte bilingüe inglés-chino y plantilla de chat ChatML compatible con tool calling.

Su relevancia principal es la distribución en 6,1 GB de un modelo de ~9B "sin censura" y con modo de razonamiento, que se puede ejecutar en hardware de consumo, aunque el origen de la ablación y las marcas de licencia heredadas deben revisarse antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; ancestro declarado de la familia Qwen 3.x) |
| Parametros totales | 9,09B (model card) / 8.631.101.056 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix, perfil tensor-protected kaggle_27b_q8); otras cuantizaciones K-quant disponibles en repositorio aparte |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Datos adicionales relevantes: modelo base DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness; linaje upstream trohrbaugh/Qwen3.6-27B-heretic-ara; plantilla de chat ChatML (Qwen / Thinking-Ready) de 7.764 caracteres, --jinja ready; tokens de parada `<|im_end|>` y `<|im_start|>`; ajustes por defecto de muestreo en generation_config.json: temperature=1.0, top_p=0.95, top_k=20; tamaño del repositorio 6,1 GB; descargas 470; likes 0; creado 2026-12-27, actualizado 2026-12-29.

## Arquitectura y entrenamiento
La arquitectura base es un transformer decoder-only de la clase denominada Qwen3_5ForConditionalGeneration, con una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con bloques de llamada a herramientas (`<tool_call>`). No se dispone de información sobre el número de capas, dimensión del modelo, tipo de atención, uso de decodificación especulativa ni mecanismos híbridos en la información proporcionada.

El proceso de entrenamiento del modelo fuente no se detalla en la model card; se sabe que deriva de un ajuste de DavidAU sobre el modelo trohrbaugh/Qwen3.6-27B-heretic-ara, con técnicas de hereticización/abliteration para retirar las respuestas de rechazo. La cuantización de este repositorio se realizó con llama.cpp usando un corpus de calibración llamado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No hay información sobre si el modelo fuente utilizó RLHF, DPO u otras etapas de alineamiento. La tabla de métricas incluida en la model card (flujos "radiating output flux", etc.) no corresponde a benchmarks de modelo y parece contenido corrupto o erróneo; no debe interpretarse como datos de rendimiento.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento explícito con etiquetas think.
- Escritura creativa y de ficción: generación de tramas, subtramas, personajes y diálogos, según los tags del repositorio.
- Soporte de tool calling y function calling según la plantilla ChatML del repositorio (bloque `<tool_call>`).
- Capacidad de conversación multi-turno con plantilla ChatML.
- No se declaran capacidades de visión ni audio (la plantilla tiene ramas para imágenes y vídeos, pero el modelo no se anuncia como multimodal y no hay datos sobre su uso).
- No se declaran capacidades específicas de matemáticas o código verificadas; la calibración incluye contenido de esos dominios, pero no hay benchmarks que lo acrediten.

## Casos de uso
- Escritura de ficción en inglés y chino: el modelo puede actuar como generador de trama, subtramas y diálogo aprovechando su orientación creativa y la eliminación de filtros de rechazo que permitiría explorar temas que el modelo base rechazaría. Adecuado para prototipos de autoría y talleres literarios.
- Generación de borradores de novelas por capítulos: por ser un modelo de ~9B cuantizado a 4 bits, se puede ejecutar localmente con llama.cpp u Ollama en equipos de consumo, permitiendo iterar sesiones largas sin costes de API.
- Prototipado de chatbots de rol con personalidad: la plantilla ChatML y el modo de razonamiento permiten controlar la respuesta y el estilo con system prompts detallados, con despliegue local en LM Studio o Open WebUI.
- Experimentación académica sobre alineación y censura: el modelo sirve para estudiar qué contenidos se eliminan y qué sesgos se amplifican tras una abliteración, así como las diferencias de comportamiento frente a los modelos Qwen originales.
- Integración básica de agentes con herramientas: al soportar `<tool_call>` en la plantilla ChatML, puede conectarse a APIs mediante un harness compatible con OpenAI-style tools, aunque sin garantías de fiabilidad para flujos críticos.
- Generación de contenido creativo sin policy filtering en entornos controlados: útil para investigación de seguridad, red-teaming y análisis de riesgos de modelos abliterados, no para atención al cliente ni aplicaciones públicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de supuestas métricas ("radiating output flux", "Temperature in surface area (mL/hr)", etc.) que no se corresponde con benchmarks estándar (MMLU, HumanEval, GSM8K) y no debe considerarse válida. No hay datos de MMLU, HumanEval, GSM8K ni de comparativas publicadas para esta cuantización IQ4_XS.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 6,1 GB en IQ4_XS; en la práctica se requiere aproximadamente esa cantidad de VRAM más overhead del contexto (estimated 7-9 GB según contexto elegido; no hay mediciones oficiales).
- GPUs recomendadas: para esta cuantización, GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores pueden ejecutar el modelo con contextos moderados; RTX 4090 (24 GB) permite contextos amplios.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más usando IQ4_XS y contextos cortos; en 6-8 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. No se mencionan vLLM ni TGI para esta cuantización GGUF.
- Latencia y throughput: no disponibles (no hay datos proporcionados).

## Comparativa con modelos similares
No hay datos comparativos publicados en la información disponible. Para contextualizar, esta cuantización procede del modelo DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, que a su vez desciende de una línea de hereticización de Qwen3.6-27B y de la familia Qwen 3.6; no se aportan mediciones frente a otros modelos de ~9B (como Llama 3.1 8B, Mistral 7B o Qwen2.5 7B) ni versión no censurada. Por tanto, no es posible comparar rendimiento, contexto o licencia real de uso comercial con alternativas.

## Limitaciones y advertencias
- El modelo se describe como "unsloth"/"abliterated"/"uncensored"; la eliminación de filtros puede aumentar respuestas inseguras, sesgadas u ofensivas.
- No hay benchmarks verificables; el rendimiento real es desconocido y la tabla de la model card no es fiable.
- No se ha documentado la longitud de contexto máxima, por lo que no debe asumirse soporte de contextos largos más allá de lo que permita la configuración de llama.cpp.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 declarada en el repositorio de cuantización, pero el modelo base proviene de una línea de "heretic" y de Qwen 3.6; conviene verificar el cumplimiento de licencias de Qwen (incluidos avisos de uso responsable) antes de un uso comercial.
- Riesgo de alucinación moderado-alto típico de modelos de 9B sin benchmarks publicados; no se recomienda para tareas críticas sin validación.
- Los datos "unsloth" en tags y el tamaño del repo (6,1 GB) no coinciden con un modelo de 9,09B en fp16; no se aclara si la cuantización IQ4_XS conserva calidad suficiente para razonamiento.
- La plantilla incluye ramas de visión/vídeo, pero el modelo no se declara multimodal; no usar con imágenes.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.6-27B-heretic-ara
- Cuantizaciones K-quant alternativas: https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
