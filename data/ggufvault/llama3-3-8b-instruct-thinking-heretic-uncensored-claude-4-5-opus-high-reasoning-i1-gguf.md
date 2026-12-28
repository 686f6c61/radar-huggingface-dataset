# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning, publicado por ggufvault el 21 de diciembre de 2026. Se trata de un Llama de 8.030 millones de parámetros (arquitectura LlamaForCausalLM) afinado con la técnica "abliterated/heretic" para eliminar mecanismos de rechazo y destilado sobre el dataset TeichAI/claude-4.5-opus-high-reasoning-250x, orientado a escritura creativa, razonamiento con etiquetas think y uso sin restricciones temáticas.

El valor de este repositorio concreto está en las cuantizaciones i1-GGUF generadas con llama.cpp y calibración iMatrix sobre el corpus bartowski_v6 (mezcla de chat, tool calling, código y cadena de pensamiento). Frente a los K-quants clásicos (disponibles en un repositorio hermano), emplea cuantizaciones no lineales compactas IQ (IQ4_NL, IQ4_XS) con protección de tensores de salida e embeddings en Q8_0, lo que reduce el tamaño sin degradación perceptible de calidad.

El modelo declara 131.072 tokens de ventana de contexto, licencia Apache 2.0 y soporte de ocho idiomas (en, fr, de, es, it, pt, zh, ja). Con 2.161 descargas es una opción práctica para despliegue local en Ollama, llama.cpp o LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 8.030.261.312 (8,03 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); K-quants Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repositorio hermano |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | abache-2.0 |
| Formato de pesos | GGUF (cuantizado); repo maestro en safetensors/transformers |

## Arquitectura y entrenamiento
Arquitectura transformer causal estándar de la familia Llama 3 (LlamaForCausalLM) con 8,03 B de parámetros densos. El modelo de acabado procede de la línea allura-forge/Llama-3.3-8B-Instruct y fue modificado por DavidAU con una técnica de tipo "heretic/abliterated" que altera direcciones internas de rechazo para reducir la negativa a responder, y después afinado con destilación sobre TeichAI/claude-4.5-opus-high-reasoning-250x, un conjunto de trazas de razonamiento de estilo Claude 4.5 Opus. No se detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset de destilación.

La contribución propia de este repositorio es la cuantización: ggufvault aplica cuantizaciones no lineales IQ* con calibración iMatrix y corpus bartowski_v6 (bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), combinando chat multi-turno, function calling, matemáticas con cadena de pensamiento y código. Se protegen los tensores de salida y de embeddings en Q8_0 bajo perfil sota_protect. La plantilla de chat es Llama 3 (stop tokens eot_id y eom_id), con soporte de tool calling vía etiquetas de entorno ipython y preparada para --jinja.

## Capacidades
- Generación de texto y conversación multi-turno con plantilla Llama 3.
- Razonamiento explícito con etiquetas think (modo "high reasoning") heredado del afinado con trazas de Claude 4.5 Opus.
- Escritura creativa sin restricciones temáticas ("uncensored/abliterated").
- Soporte de tool calling / function calling con formato ipython y stop token eom_id.
- Matemáticas y tareas de cadena de pensamiento con destino a problemas tipo GSM8K.
- Generación y comprensión de código (el corpus de calibración incluye instrucciones de código Python).
- Multilingüe en ocho idiomas (en, fr, de, es, it, pt, zh, ja).
- Compatibilidad con Ollama, llama.cpp, LM Studio, Jan y Open WebUI; generación_config con temperature 0.6 y top_p 0.9.

## Casos de uso
- Escritura creativa y narrativa: el modo thinking permite planificar tramas y el ajuste abliterated elimina rechazos en temas considerados sensibles, útil para ficción negra, terror o guiones sin filtros de contenido.
- Asistentes de chat conversacional local: con 131.072 tokens de contexto puede mantener conversaciones multi-turno con historial largo sin truncado agresivo.
- Agentes con tool calling: la plantilla integra función de herramientas mediante formato ipython y stop eom_id, adecuada para pipelines de automatización (ejecución de consultas, gestión de datos).
- Generación de código asistida: el afinado incorpora código Python y la calibración incluye python_code_instructions_18k_alpaca; puede usarse en autocompletado o generación de scripts con revisión posterior.
- Resolución de problemas matemáticos paso a paso: el modo thinking y el entrenamiento sobre gsm8k lo hacen apto para explicaciones razonadas en educación o verificación.
- Despliegue en entornos de escritorio: los GGUF IQ4 permiten ejecución en portátiles con GPU de gama media mediante Ollama o LM Studio, útil para prototipado privado sin nube.
- Traducción y localización entre los ocho idiomas soportados, con énfasis en pares que involucren inglés.
- Análisis de documentos largos: la ventana de 128K facilita el resumen y consulta sobre contratos, informes o transcripciones extensas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card referencia una imagen de benchmarks del modelo base (DavidAU) sin cifras numéricas; no se reproducen aquí. Los datos numéricos de MMLU, HumanEval o GSM8K no constan en el repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: ~5 GB para IQ4_XS, ~5,5 GB para IQ4_NL; con capas descargadas a CPU puede reducirse notablemente.
- GPU recomendadas: RTX 3060 12 GB / RTX 4060 Ti 16 GB / RTX 4090 para cuantizaciones IQ4 completas y contexto largo; A100/H100 si se desea contexto máximo 128K sin offload.
- Cabe en consumer GPU: sí, en GPUs de 8 GB o más (RTX 3060 12 GB, RTX 4070, Apple Silicon con 16 GB unificados); en 8 GB con ventana reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card); también servidores GGUF compatibles.
- Latencia y throughput estimados: no disponible; dependerá de la GPU y del contexto usado (cuanto más contexto, mayor consumo KV-cache).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Este repo (i1-GGUF, IQ4) | 8,03 B | 131.072 | Apache 2.0 | Cuantización iMatrix IQ4_NL/IQ4_XS, abliterated |
| ggufvault repositorio K-quants hermano | 8,03 B | 131.072 | Apache 2.0 | Mismos pesos, Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| DavidAU Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning (base) | 8,03 B | no disponible | Apache 2.0 | Modelo maestro sin cuantizar, requiere safetensors |
| allura-forge/Llama-3.3-8B-Instruct | 8 B aprox. | no disponible | no disponible | Linaje original previo al afinado heretic |

## Limitaciones y advertencias
- El ajuste "abliterated/heretic" elimina mecanismos de seguridad del modelo; el autor debe supervisar contenidos y no usarlo en aplicaciones de cara al público sin moderación.
- La destilación sobre trazas de razonamiento de Claude 4.5 Opus puede transmitir estilos o contenidos del modelo origen; no hay auditoría publicada del dataset.
- Riesgo de alucinación inherente en modelos de 8 B; verificar hechos y código generado.
- El repositorio solo contiene GGUF; las etiquetas de "thinking" requieren parseo correcto de las etiquetas think por parte del cliente.
- Aunque la licencia es Apache 2.0, la procedencia del ajuste (abliterated, destilado) puede plantear dudas legales o de cumplimiento en determinados contextos; consultar con el equipo jurídico antes de uso comercial.
- El modelo base no documenta ventana de contexto ni idiomas; la ficha asume 131.072 y ocho idiomas a partir de los metadatos del repositorio GGUF.
- Los idiomas distintos del inglés pueden degradarse, especialmente en razonamiento complejo.
- No hay benchmarks verificables publicados; cualquier afirmación de rendimiento debe validarse localmente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Repositorio K-quants hermano: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Linaje original: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
