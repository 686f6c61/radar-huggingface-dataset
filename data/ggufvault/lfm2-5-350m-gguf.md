# ggufvault/LFM2.5-350M-GGUF

## Resumen

LFM2.5-350M es un modelo de lenguaje de 354 millones de parámetros desarrollado por LiquidAI, optimizado para despliegue en dispositivos edge gracias a su bajo coste computacional. Esta ficha se centra en la versión cuantizada en formato GGUF publicada por ggufvault, que facilita su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU dedicada. La arquitectura `Lfm2ForCausalLM` soporta una ventana de contexto de 128.000 tokens, lo que resulta inusual en modelos de este tamaño y lo habiita para tareas conversacionales de contexto largo en entornos con recursos limitados.

La relevancia de este modelo radica en su combinación de tamaño mínimo (354M parámetros, repositorio GGUF de 0,8 GB) con capacidades de tool calling, razonamiento multiturno y soporte para ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español). En comparación con modelos similares de 350M de parámetros, los datos del autor muestran mejoras notables en benchmarks de instrucciones (IFEval, IFBench, Multi-IF) y de uso de herramientas (BFCLv3, BFCLv4), lo que lo posiciona como una opción viable para agentes ligeros en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer, no MoE) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (quants estáticos K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `ggufvault/LFM2.5-350M-i1-GGUF` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other (licencia personalizada de LiquidAI; consultar términos de uso comercial) |
| Formato de pesos | GGUF (safetensors del modelo base disponible en `LiquidAI/LFM2.5-350M`) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `Lfm2ForCausalLM`, propia de la familia LFM2 de LiquidAI, un transformer causal de 354 millones de parámetros con una ventana de contexto de 128.000 tokens. La plantilla de chat es ChatML al estilo Qwen, con las etiquetas think listas para el modo de razonamiento (`--jinja` compatible). El modelo base es `LiquidAI/LFM2.5-350M`, derivado a su vez de `LiquidAI/LFM2.5-350M-Base`. No se han publicado en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

Esta versión GGUF se ha cuantizado mediante el método K-Quant estático de llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M) sobre un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado del calibrado es equilibrar chat multiturno, tool calling, razonamiento matemático y código, lo que se traduce en un mejor comportamiento en esos dominios tras la cuantización.

## Capacidades

- Generación de texto conversacional y razonamiento multiturno.
- Soporte de tool calling / function calling con plantilla específica (`<tools>`, `<tool_call>`).
- Razonamiento multi-paso parcialmente soportado (ChatML con etiquetas think listas, si el modelo base las emplea).
- Capacidades multiligües en inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Instrucciones complejas y seguimiento de formato (IFEval, IFBench, Multi-IF).
- Razonamiento matemático básico (evaluado en GPQA Diamond y MMLU-Pro).
- Integración con agentes ligeros en entornos de tool use (BFCLv3, BFCLv4, τ²-Bench Telecom y Retail).
- Contexto largo de hasta 128.000 tokens, poco habitual en modelos de 350M.
- No se han descrito capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- **Asistentes locales en navegador o escritorio:** su reducido tamaño (0,8 GB en Q4_K_M) permite ejecutarlo en un portátil sin GPU dedicada mediante llama.cpp u Ollama, con tiempos de arranque bajos y consumo de memoria inferior a 1 GB.
- **Atención al cliente automatizada en dispositivos edge:** con 128.000 tokens de contexto puede gestionar conversaciones multiturno extensas y mantener el historial sin recortar, útil en kioscos o terminales locales.
- **Agentes ligeros con tool calling:** el soporte BFCLv3 (44,11) y BFCLv4 (21,86) lo hace viable para orquestación de funciones simples en pipelines de automatización con pocos recursos, como recogida de datos estructurados o validación de formularios.
- **Generación de código asistida en IDE local:** para autocompletado y sugerencias cortas en entornos sin acceso a API externa; el calibrado incluye instrucciones de código Python, aunque el tamaño impone límites en tareas complejas.
- **Procesamiento de documentos largos en local:** la ventana de 128K permite resumir, extraer información o responder preguntas sobre contratos, actas o artículos sin segmentación previa, siempre que la calidad en tareas de comprensión profunda se valide empíricamente.
- **Razonamiento matemático y educativo:** útil en aplicaciones educativas offline (resolución de problemas aritméticos sencillos, explicaciones paso a paso) gracias a la inclusión de GSM8K en el calibrado de cuantización.
- **Clasificación y enrutado en pipelines de datos:** como modelo pequeño, puede actuar como clasificador previo (intención, idioma, tema) en arquitecturas multi-modelo donde el modelo grande recibe solo las peticiones que requieren mayor capacidad.
- **Despliegue multilingüe embebido:** con ocho idiomas soportados, es adecuado para interfaces de usuario en aplicaciones IoT o embebidas con requisitos de privacidad (procesamiento 100% local).

## Benchmarks y rendimiento

Datos copiados desde la model card del modelo base `LiquidAI/LFM2.5-350M` (cifras previas a la cuantización; no se han publicado métricas adicionales específicas para la versión GGUF):

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-350M | 30,64 | 20,01 | 76,96 | 40,69 | 44,92 |
| LFM2-350M | 27,58 | 19,29 | 64,96 | 18,20 | 32,92 |
| Granite 4.0-H-350M | 22,32 | 13,14 | 61,27 | 17,22 | 28,70 |
| Granite 4.0-350M | 25,91 | 12,84 | 53,48 | 15,98 | 24,21 |
| Qwen3.5-0.8B (Instruct) | 27,41 | 37,42 | 59,94 | 22,87 | 41,68 |
| Qwen3.5-0.8B (Thinking) | 19,29 | no disponible | 32,93 | 22,00 | 26,44 |
| Gemma 3 1B IT | 23,89 | 14,04 | 63,49 | 20,33 | 44,25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | τ²-Bench Telecom | τ²-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-350M | 32,45 | 44,11 | 21,86 | 18,86 | 17,84 |
| LFM2-350M | 11,67 | 22,95 | 12,29 | 10,82 | 5,56 |
| Granite 4.0-H-350M | 12,44 | 43,07 | 13,28 | 13,74 | 6,14 |
| Granite 4.0-350M | 0,84 | 39,58 | 13,73 | 2,92 | 6,14 |
| Qwen3.5-0.8B (Instruct) | 13,83 | 35,08 | 18,70 | 12,57 | 6,14 |
| Qwen3.5-0.8B (Thinking) | 0,39 | 39,64 | 25,39 | 14,33 | 7,02 |
| Gemma 3 1B IT | 2,28 | 16,61 | 7,17 | 9,36 | 6,43 |

No se han publicado resultados de benchmarks específicos para la versión GGUF cuantizada en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** inferior a 1 GB para todas las cuantizaciones disponibles (el repositorio completo pesa 0,8 GB; Q4_K_M ocupa aproximadamente 200-250 MB, Q6_K en torno a 300 MB, Q5_K_M entre ambos).
- **GPU recomendadas:** al tratarse de un modelo edge, no requiere GPU; funciona en CPU moderna (x86 o ARM) con buen rendimiento. Puede acelerarse con GPUs de gama baja (GTX 1650, iGPU integradas, Apple Silicon).
- **Consumer GPU:** cabe holgadamente en cualquier GPU consumer, incluidas las integradas y móviles.
- **Opciones de despliegue:** llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI. Compatible con el endpoint `transformers` con `--jinja` para la plantilla de chat.
- **Latencia y throughput estimados:** no disponible en la información proporcionada. Por el tamaño del modelo (354M), se espera inferencia en tiempo real en CPU moderna y muy superior en Apple Silicon o GPUs de gama media, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-350M (este) | 354M | 128.000 | other | HF (base + GGUF via ggufvault) | Mejor IFEval/IFBench/BFCLv3 de la comparativa |
| LFM2-350M | ~350M | no disponible | other | HF | Versión previa; peor en herramientas y agentes |
| Granite 4.0-H-350M | ~350M | no disponible | Apache 2.0 (IBM) | HF | Más permisiva en licencia, pero peor en IFEval e IFBench |
| Qwen3.5-0.8B (Instruct) | ~800M | no disponible | Apache 2.0 (Alibaba) | HF | Superior en MMLU-Pro (37,42 vs 20,01) y Multi-IF |
| Gemma 3 1B IT | ~1B | no disponible | Gemma license | HF | Mayor tamaño, rendimiento similar en IFEval |

En términos prácticos, LFM2.5-350M destaca por su contexto de 128K y sus métricas de instruction-following y tool use frente a modelos de tamaño comparable (LFM2-350M, Granite 4.0-350M), y solo es superado claramente por Qwen3.5-0.8B Instruct en conocimiento general (MMLU-Pro), a costa de duplicar los parámetros.

## Limitaciones y advertencias

- **Alucinación:** al ser un modelo de 354M, el riesgo de alucinación en tareas de conocimiento factual es alto (GPQA Diamond 30,64 y MMLU-Pro 20,01 son cifras bajas). No debe usarse como fuente de verdad sin verificación externa.
- **Licencia:** la licencia es "other"; antes de utilizarlo comercialmente hay que revisar los términos publicados por LiquidAI en el repo base, ya que pueden imponer restricciones.
- **Idioma:** aunque declara ocho idiomas, la cobertura y calidad fuera del inglés no están cuantificadas en la información disponible; conviene validar empíricamente el rendimiento en español.
- **Cuantización:** las métricas de benchmark corresponden al modelo base en precisión completa; las versiones Q4_K_M y Q5_K_M introducen pérdidas que no se han medido en esta ficha.
- **Contexto largo:** aunque la ventana es de 128K, en modelos pequeños el rendimiento en posiciones lejanas del contexto suele degradarse; no hay mediciones tipo "needle in a haystack" disponibles.
- **Tool calling:** el soporte existe y se ha evaluado (BFCLv3 = 44,11), pero la fiabilidad en producción con esquemas JSON complejos debe validarse; el modelo puede generar argumentos incorrectos o incompletos.
- **No multimodal:** no dispone de visión ni audio, por lo que casos de uso que requieran esas modalidades deben descartarse.
- **Reproducibilidad del calibrado:** el corpus de calibración es de ggufvault, no oficial de LiquidAI; los resultados de las cuantizaciones pueden diferir de otras publicaciones.

## Enlaces

- Repositorio GGUF (esta versión): https://huggingface.co/ggufvault/LFM2.5-350M-GGUF
- Repositorio iQuant alternativo: https://huggingface.co/ggufvault/LFM2.5-350M-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
