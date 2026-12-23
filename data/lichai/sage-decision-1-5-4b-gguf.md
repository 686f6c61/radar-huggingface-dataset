# Lichai/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal internlm/Sage-Decision-1.5-4B, publicado por el usuario Lichai (el proceso de cuantización se atribuye a ggufvault). El modelo base pertenece a la familia Sage-Decision-1.5 de InternLM y está especializado en toma de decisiones estructurada y predicción estructurada, con capacidad de visión (entrada imagen-texto). Su linaje arquitectónico se remonta a Qwen/Qwen3.5-4B, y la arquitectura declarada es `Qwen3_5ForConditionalGeneration`.

El modelo cuenta con 4.205.751.296 parámetros según los metadatos del Hub (la model card indica 4,54B), lo que lo sitúa en la categoría de modelos compactos desplegables en hardware de consumo. La versión GGUF incluye cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp, orientadas a ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia radica en ofrecer capacidades de decisión estructurada y visión en un tamaño de 4B con licencia Apache 2.0, lo que facilita su integración en pipelines de agentes y sistemas de decisión automatizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-texto) |
| Parámetros totales | 4.205.751.296 (metadatos Hub) / 4,54B (model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); repo base en transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo imagen-texto derivado del linaje Qwen3.5-4B y ajustado por InternLM como Sage-Decision-1.5-4B. El pipeline es `image-text-to-text`, con soporte de visión mediante proyector multimodal (`mmproj`) y plantilla de chat ChatML con preparación para modo thinking (etiquetas think). La plantilla Jinja2 embebida en el GGUF gestiona contenido de imagen y vídeo mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La información disponible sobre calibración corresponde únicamente al proceso de cuantización: corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar capacidades multiturno, function calling, razonamiento matemático y código tras la cuantización.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y soporte de modo thinking (etiquetas think).
- Razonamiento y toma de decisiones estructurada (decision-making, structured-prediction), especialidad declarada del modelo.
- Capacidad de visión: entrada de imágenes en conversaciones (pipeline image-text-to-text), con soporte de vídeo en la plantilla de chat.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidades de agente y razonamiento multi-paso orientadas a decisión.
- Generación de código y matemáticas (el corpus de calibración incluye GSM8K y Python code instructions).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Compatible con endpoints y despliegue local vía Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Sistemas de decisión automatizada: el modelo está especializado en structured prediction y decision-making, por lo que puede clasificar y emitir decisiones estructuradas en flujos de negocio (priorización de tickets, enrutamiento de solicitudes) con salida JSON controlada.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multiturno donde el usuario adjunta capturas o fotos (por ejemplo, incidencias de producto) y el modelo decide la acción siguiente.
- Agentes con tool calling: su soporte de function calling permite integrarlo en orquestadores de agentes que invocan APIs externas, con el modelo decidiendo qué herramienta llamar y con qué argumentos.
- Análisis de documentos e imágenes en local: al ser GGUF cuantizado, puede desplegarse en estaciones de trabajo sin GPU dedicada para extraer información de imágenes y emitir decisiones estructuradas.
- Automatización de revisión de código y soporte técnico: el corpus de calibración incluye código y CoT matemático, lo que lo hace adecuado para asistencia técnica con razonamiento paso a paso.
- Despliegue en entornos con privacidad estricta: la ejecución local con llama.cpp/Ollama permite procesar datos sensibles (imágenes médicas, documentos internos) sin salida a la nube.
- Evaluación de decisiones en pipelines de CI: puede integrarse como componente de verificación que decide si un cambio cumple criterios definidos, emitiendo predicciones estructuradas.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del modelo base (internlm/Sage-Decision-1.5-4B), copiados en la model card como referencia previa a la cuantización. No hay benchmarks específicos de la versión GGUF.

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47.34 | 59.89 | 31.34 | 51.06 | 49.37 | 68.05 | 37.13 |
| Microsoft Decision 1.1 | 60.78 | 68.71 | 50.32 | 63.51 | 65.28 | 75.90 | 44.07 |
| Gemini Decision 1 | 60.82 | 73.34 | 51.06 | 63.50 | 65.93 | 75.87 | 41.37 |
| Jev 1.14 | 60.70 | 74.08 | 57.12 | 61.18 | 63.53 | 73.78 | 39.16 |
| Intern-Decision-0.8B | 8.45 | 38.82 | 6.87 | 9.92 | 1.56 | 16.67 | 7.48 |
| Intern-Decision-2B | 14.99 | 53.40 | 11.50 | 18.98 | 10.81 | 19.33 | 14.17 |
| Intern-Decision-4B | 25.48 | 61.83 | 22.94 | 36.29 | 11.43 | 28.15 | 27.35 |
| Sage-Decision-1.5-0.8B | 50.82 | 58.71 | 26.50 | 53.51 | 66.14 | 71.82 | 37.64 |
| Sage-Decision-1.5-2B | 59.18 | 68.62 | 35.42 | 61.96 | 69.75 | 82.26 | 50.05 |
| **Sage-Decision-1.5-4B** | **68.63** | **75.61** | **51.59** | **71.58** | **74.28** | **88.20** | **58.00** |
| Sage-Decision-1.5-9B | 70.60 | 76.24 | 55.79 | 73.39 | 75.26 | 88.29 | 60.04 |
| Sage-Decision-1.5-27B | 73.76 | 79.35 | 62.99 | 76.03 | 76.14 | 89.01 | 63.11 |

## Requisitos de hardware

- VRAM estimada para inferencia (4,2-4,5B parámetros): Q8_0 ~4,5-5 GB; Q6_K ~3,5-4 GB; Q5_K_M ~3-3,5 GB; Q4_K_M ~2,5-3 GB, más el proyector multimodal (mmproj) y el contexto KV cache.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4070 o superiores para Q6/Q8 con contexto amplio. En servidor, A100/H100 no son necesarias por el tamaño del modelo, aunque permiten mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (Q4_K_M) y 6-8 GB para Q6_K/Q8_0 con contexto moderado. También es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags incluyen `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.3 | Vision Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (base de este GGUF) | 4,54B | no disponible | 68.63 | 75.61 | Apache 2.0 | Hugging Face |
| Sage-Decision-1.5-2B | ~2B | no disponible | 59.18 | 68.62 | Apache 2.0 | Hugging Face |
| Sage-Decision-1.5-9B | ~9B | no disponible | 70.60 | 76.24 | Apache 2.0 | Hugging Face |
| Intern-Decision-4B | ~4B | no disponible | 25.48 | 61.83 | no disponible | Hugging Face |

La versión 4B de Sage-Decision-1.5 supera claramente a Intern-Decision-4B en todas las métricas publicadas (por ejemplo, 68.63 frente a 25.48 en Decision Index) y queda cerca del modelo de 9B (70.60), con una diferencia de ~2 puntos, lo que la convierte en la opción más equilibrada de la familia por tamaño y rendimiento.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo ni sobre evaluación de seguridad.
- Riesgo de alucinación: no cuantificado en la documentación; en tareas de decisión estructurada conviene validar las salidas con esquemas y reglas deterministas.
- Longitud de contexto no especificada; no se puede garantizar el rendimiento en conversaciones muy largas.
- Idiomas soportados no especificados; no hay garantía de calidad multilingüe fuera del inglés (el corpus de calibración es mayoritariamente en inglés).
- La cuantización K-Quant introduce degradación respecto al modelo base; los benchmarks mostrados son del modelo base, no de los GGUF.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base internlm/Sage-Decision-1.5-4B y del linaje Qwen3.5-4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- El proceso de cuantización se atribuye a ggufvault pero el repositorio lo publica Lichai; verificar procedencia antes de uso en producción.
- Soporte de vídeo declarado en la plantilla de chat, pero sin documentación sobre calidad o requisitos de procesamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lichai/Sage-Decision-1.5-4B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes iMatrix: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
