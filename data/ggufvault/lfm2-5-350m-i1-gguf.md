# ggufvault/LFM2.5-350M-i1-GGUF

## Resumen
LFM2.5-350M-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo LiquidAI/LFM2.5-350M, publicado por ggufvault. No es un modelo entrenado de cero, sino una redistribución cuantizada en formato GGUF e IQ4_XS lista para ejecutarse en llama.cpp, Ollama, LM Studio y otros entornos locales de inferencia de texto. El modelo base, desarrollado por LiquidAI, tiene aproximadamente 354 millones de parámetros en pesos completos y está orientado a despliegue en el borde (edge), por lo que la cuantición en GGUF reduce el espacio de almacenamiento del repositorio a unos 0,2 GB.

El modelo resuelve el problema de llevar un LLM conversacional y con soporte de herramientas a hardware con recursos limitados, manteniendo una ventana de contexto declarada de hasta 128 000 tokens y una licencia de uso restringido (other). La cuantización empleada protege los tensores de salida y de embedding con Q8_0, lo que suele preservar mejor la calidad de generación en modelos pequeños. Es relevante ahora porque permite probar y desplegar un modelo de 350M con capacidades de tool calling y conversación multilingüe (inglés, árabe, chino, francés, alemán, japonés, coreano y español) en CPU o GPU de gama baja sin depender de servicios en la nube.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 354 483 968 (≈ 354M) |
| Parametros activos | no disponible (no figura información de MoE) |
| Longitud de contexto | 128 000 tokens (según el autor de la cuantización) |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); el repositorio hermano ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Lfm2ForCausalLM, declarada por el repositorio como transformer causal, con una ventana máxima de 128 000 tokens y plantilla de chat ChatML compatible con etiquetas think. Esta cuantización no modifica la arquitectura ni los datos de entrenamiento: es una conversión de pesos a GGUF realizada con llama.cpp mediante cuantización no lineal IQ* con protección de tensores de salida y embedding en Q8_0.

El proceso de cuantización utiliza un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla combina chat multiturno, llamadas a herramientas, razonamiento matemático y código, lo que orienta la calibración de los rangos IQ4_XS hacia esos dominios. No se dispone de información sobre el entrenamiento del modelo base salvo la derivación declarada a partir de LiquidAI/LFM2.5-350M y su linaje sobre LiquidAI/LFM2.5-350M-Base.

## Capacidades
- Generación de texto conversacional en plantilla ChatML.
- Razonamiento básico, matemáticas y código, reforzados en la calibración (gsm8k y python_code_instructions_18k_alpaca).
- Soporte de tool calling / function calling mediante formato `<tool_call>` con JSON, integrado en la plantilla Jinja2 incluida.
- Capacidades de agente limitadas: la plantilla y el formato de herramientas permiten encadenar llamadas, aunque el tamaño del modelo restringe el multiturno complejo.
- Capacidad multilingüe en inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Modo de razonamiento preparado con etiquetas think (ChatML "Qwen / Thinking-Ready").
- No se declaran capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso
- Atención al cliente ligera en el borde: el modelo puede gestionar conversaciones multiturno con contexto declarado de 128 000 tokens, adecuado para consultas frecuentes en dispositivos con pocos recursos.
- Asistente embebido en aplicaciones de escritorio o móviles mediante LM Studio, Ollama o llama.cpp, aprovechando el tamaño reducido del GGUF (≈0,2 GB).
- Automatización de llamadas a herramientas en flujos simples: la plantilla incluye formato de tool call con JSON, útil para ejecutar acciones concretas (consultas a APIs, cálculos) con un modelo pequeño.
- Generación y autocompletado de código en entornos locales con requisitos de privacidad, gracias a la calibración con datos de código Python.
- Razonamiento matemático elemental offline (gsm8k en la calibración) para tareas de apoyo educativo o cálculo cotidiano.
- Clasificación y resumen multilingüe en informes o correos en ocho idiomas, sin salida a red, en entornos de borde.
- Prototipado rápido de agentes conversacionales en CI/CD o entornos de pruebas con bajo consumo de memoria.

## Benchmarks y rendimiento
Datos copiados del modelo base LiquidAI/LFM2.5-350M (referencia previa a la cuantización). No se han publicado mediciones específicas de la versión IQ4_XS.

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-350M | 30.64 | 20.01 | 76.96 | 40.69 | 44.92 |
| LFM2-350M | 27.58 | 19.29 | 64.96 | 18.20 | 32.92 |
| Granite 4.0-H-350M | 22.32 | 13.14 | 61.27 | 17.22 | 28.70 |
| Granite 4.0-350M | 25.91 | 12.84 | 53.48 | 15.98 | 24.21 |
| Qwen3.5-0.8B (Instruct) | 27.41 | 37.42 | 59.94 | 22.87 | 41.68 |
| Qwen3.5-0.8B (Thinking) | 19.29 | -* | 32.93 | 22.00 | 26.44 |
| Gemma 3 1B IT | 23.89 | 14.04 | 63.49 | 20.33 | 44.25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | τ²-Bench Telecom | τ²-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-350M | 32.45 | 44.11 | 21.86 | 18.86 | 17.84 |
| LFM2-350M | 11.67 | 22.95 | 12.29 | 10.82 | 5.56 |
| Granite 4.0-H-350M | 12.44 | 43.07 | 13.28 | 13.74 | 6.14 |
| Granite 4.0-350M | 0.84 | 39.58 | 13.73 | 2.92 | 6.14 |
| Qwen3.5-0.8B (Instruct) | 13.83 | 35.08 | 18.70 | 12.57 | 6.14 |
| Qwen3.5-0.8B (Thinking) | 0.39 | 39.64 | 25.39 | 14.33 | 7.02 |
| Gemma 3 1B IT | 2.28 | 16.61 | 7.17 | 9.36 | 6.43 |

Nota: los valores corresponden al modelo base en precisión completa, no a la cuantización IQ4_XS.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en IQ4_XS (repositorio de ≈0,2 GB, más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas integradas y discretas de gama baja (GTX 1050, RTX 3050, Apple Silicon, iGPU con soporte Metal/Vulkan).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y el repositorio indica compatibilidad con transformers/GGUF y endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| LFM2.5-350M-i1-GGUF (este) | 354M | 128 000 | other | GGUF IQ4_XS, llama.cpp/Ollama/LM Studio |
| LFM2-350M | 350M | no disponible | no disponible | modelo base de generación anterior |
| Granite 4.0-H-350M | 350M | no disponible | no disponible | modelo de IBM para comparación |
| Qwen3.5-0.8B (Instruct) | 0.8B | no disponible | no disponible | referencia de rango superior |
| Gemma 3 1B IT | 1B | no disponible | no disponible | referencia de rango superior |

En los benchmarks del modelo base, LFM2.5-350M supera a LFM2-350M y Granite 4.0-H-350M en GPQA Diamond, MMLU-Pro, IFEval, IFBench, Multi-IF, CaseReportBench, BFCLv3/v4 y τ²-Bench. Qwen3.5-0.8B (Instruct) obtiene mejor MMLU-Pro (37,42 frente a 20,01), mientras que LFM2.5-350M destaca en IFEval (76,96) y CaseReportBench (32,45).

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo pequeño, es esperable sesgo en tareas abiertas, pero no se documenta.
- Riesgo de alucinación: alto en un modelo de 350M, especialmente fuera de los dominios de calibración; verificar salidas en producción.
- Limitaciones de contexto e idioma: la ventana de 128 000 tokens es nominal; el rendimiento real a contextos largos en 350M no está medido en la información disponible. El multilingüismo incluye ocho idiomas, pero no hay evaluación por idioma.
- Restricciones de licencia: licencia "other", debe consultarse el modelo base LiquidAI/LFM2.5-350M antes de uso comercial; la cuantización hereda las restricciones del upstream.
- Caveat de producción: la cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; los benchmarks mostrados no reflejan el impacto de la cuantización. La plantilla ChatML y el formato de tool call deben validarse con el runtime elegido.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-350M-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/LFM2.5-350M-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
