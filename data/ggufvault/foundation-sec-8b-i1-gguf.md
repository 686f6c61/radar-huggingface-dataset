# ggufvault/Foundation-Sec-8B-i1-GGUF

## Resumen

Foundation-Sec-8B-i1-GGUF es una cuantización en formato GGUF del modelo Foundation-Sec-8B de fdtn-ai, un modelo de lenguaje de 8.030 millones de parámetros especializado en ciberseguridad y tareas de inteligencia sobre amenazas (CTI). La cuantización la ha realizado el usuario ggufvault mediante llama.cpp con el método iMatrix (perfil de cuantización no lineal IQ4_NL e IQ4_XS), orientada a despliegue local en Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de la arquitectura Llama 3.1 8B (LlamaForCausalLM) con una ventana de contexto máxima de 131.072 tokens y licencia Apache 2.0. Su relevancia radica en que ofrece un modelo de 8B afinado para análisis de amenazas, con rendimiento en benchmarks CTI superior a Llama 3.1 8B y cercano a Llama 3.1 70B en CTI-RCM, en un paquete cuantizado de 4,94-5,15 GB que cabe en GPU de consumo.

Esta ficha se centra en la versión cuantizada; las capacidades y el entrenamiento descritos corresponden al modelo base fdtn-ai/Foundation-Sec-8B, del que no se dispone de información detallada de entrenamiento en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, linaje Llama 3.1 8B) |
| Parametros totales | 8.031.309.888 (8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 5,15 GB) e IQ4_XS (~4,25 bpw, 4,94 GB); cuantizaciones K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en otro repositorio del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura LlamaForCausalLM, un transformer decoder-only denso de 8,03B parámetros derivado de meta-llama/Llama-3.1-8B. La versión cuantizada utiliza cuantización no lineal iMatrix con protección de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`), lo que preserva la precisión de las capas más sensibles. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, un mix estratificado multidominio de conversación multi-turno, llamadas a funciones, razonamiento matemático y código.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni el uso de RLHF/DPO en el modelo base. La especialización en ciberseguridad se refleja en los benchmarks CTI del modelo base, pero los detalles del proceso de afinado no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés orientada a ciberseguridad y análisis de inteligencia sobre amenazas (CTI).
- Razonamiento y respuesta a preguntas de opción múltiple en el dominio CTI (benchmark CTI-MCQA).
- Razonamiento sobre informes y casos de ciberseguridad (benchmark CTI-RCM).
- Capacidad de conversación multi-turno y chain-of-thought, según el corpus de calibración empleado (chat + tool + code + CoT).
- Soporte de llamadas a herramientas/funciones (tool calling) implícito en el formato de calibración; no se documenta explícitamente en la model card.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de informes de amenazas (CTI): el modelo puede resumir, clasificar y responder preguntas sobre informes de inteligencia de amenazas, aprovechando su afinado específico en el dominio y su rendimiento en CTI-MCQA y CTI-RCM.
- Asistente de triaje de alertas SOC: con 128K tokens de contexto, puede procesar lotes de alertas y registros extensos en una sola ventana para priorizar incidentes.
- Clasificación y enriquecimiento de indicadores de compromiso (IoC): generación de explicaciones y contexto sobre IPs, hashes o dominios sospechosos en pipelines de seguridad.
- Despliegue local en estaciones de trabajo de analistas: las cuantizaciones IQ4_XS (4,94 GB) e IQ4_NL (5,15 GB) permiten ejecutar el modelo en GPU de consumo con ~6 GB de VRAM mediante Ollama o LM Studio, sin enviar datos sensibles a la nube.
- Generación y revisión de código relacionado con seguridad: el corpus de calibración incluye código Python, lo que facilita tareas de scripting y revisión de código en pipelines de CI/CD.
- Integración en asistentes conversacionales internos: mediante llama-server con API compatible con OpenAI, el modelo puede servir como backend de un chatbot interno de consultas de seguridad.

## Benchmarks y rendimiento

Datos del modelo base antes de la cuantización, copiados de fdtn-ai/Foundation-Sec-8B:

| Benchmark | Foundation-Sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---|---|---|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

No se han publicado resultados de benchmarks específicos de las versiones cuantizadas IQ4_NL e IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada: ~6,0 GB para IQ4_XS y ~6,2 GB para IQ4_NL, según la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para carga completa; RTX 3060 12GB, RTX 4070, RTX 4090, A100 y H100 son válidas (no se especifican cifras de rendimiento por GPU).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070).
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. Se recomienda `-ngl 99` (offload completo a GPU) y Flash Attention (`-fa auto`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-MCQA | CTI-RCM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Foundation-Sec-8B (base) | 8,03B | 128K | 67,39 | 75,26 | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8B | 128K | 64,14 | 66,43 | Llama 3.1 Community | Hugging Face |
| Llama 3.1 70B | 70B | 128K | 68,23 | 72,66 | Llama 3.1 Community | Hugging Face |

Foundation-Sec-8B supera a Llama 3.1 8B en ambos benchmarks CTI y se acerca a Llama 3.1 70B en CTI-RCM con una décima parte de parámetros. No se dispone de comparativas con otros modelos especializados en ciberseguridad en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de 8B, es esperable en tareas abiertas, especialmente fuera de su dominio de especialización.
- Limitaciones de contexto e idioma: el modelo solo soporta inglés; el contexto máximo es de 128K tokens, aunque las configuraciones de ejemplo usan ventanas de 16K-32K.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se mantengan los avisos de licencia.
- Caveats para producción: las cuantizaciones IQ4_NL e IQ4_XS introducen pérdida de precisión respecto al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar y no garantizan el mismo rendimiento tras la cuantización. No se han publicado evaluaciones de la versión cuantizada.
- La model card no documenta explícitamente soporte de tool calling ni de agentes; debe validarse antes de usar en pipelines que dependan de estas capacidades.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Cuantizaciones K-quant estándar del mismo autor: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Llama 3.1 8B (linaje upstream): https://huggingface.co/meta-llama/Llama-3.1-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
