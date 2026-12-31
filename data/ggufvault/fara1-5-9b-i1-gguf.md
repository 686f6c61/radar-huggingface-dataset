# ggufvault/Fara1.5-9B-i1-GGUF

## Resumen

Fara1.5-9B-i1-GGUF es una versión cuantizada en formato GGUF con cuantización no lineal IQ4_XS del modelo microsoft/Fara1.5-9B, publicada por ggufvault el 28 de diciembre de 2026. El modelo base es un modelo visión-lenguaje (VLM) orientado a agentes de uso de ordenador (computer-use) y automatización de navegador, desarrollado por Microsoft y derivado de la arquitectura Qwen3.5-9B (clase Qwen3_5ForConditionalGeneration).

La relevancia de esta publicación es práctica: permite ejecutar localmente el modelo de 9,41B de parámetros en formatos compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, manteniendo tensores críticos (embeddings y capas de salida) en Q8_0 para preservar la calidad tras la cuantización. El perfil de cuantización está calibrado con un corpus híbrido que combina chat multi-turno, llamadas a herramientas, razonamiento matemático y código.

No es un modelo nuevo desde cero: es un reempaquetado que facilita el despliegue offline de un agente web multimodal de tamaño medio, con licencia MIT y plantilla de chat ChatML compatible con el modo de razonamiento de la familia Qwen.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal visión-lenguaje; clase de la familia Qwen3.5) |
| Parametros totales | 9,41B (metadatos del Hub: 8.953.803.264) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil iMatrix, tensores de salida/embedding en Q8_0); las K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se ofrecen en el repo hermano ggufvault/Fara1.5-9B-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 6,1 GB), plantilla de chat Jinja2 embebida (ChatML, 7.756 caracteres); compatible con --jinja |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3.5, con una clase de generación condicional multimodal (visión-lenguaje). La plantilla Jinja2 embebida en el GGUF confirma soporte explícito de entradas de imagen y vídeo mediante marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`. No se dispone en la información proporcionada del número de capas, dimensión oculta, tamaño de vocabulario, ni del volumen de tokens de entrenamiento del modelo base.

El proceso de producción de este repositorio es exclusivamente de cuantización: los datos de entrenamiento indicados corresponden al corpus de calibración de imatrix, no al entrenamiento del modelo. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de estratificar dominios (chat multi-turno, tool calling, cadena de razonamiento matemática y código). El perfil de protección de tensores se identifica como `kaggle_27b_q8`. No hay información disponible sobre si el modelo base empleó RLHF, DPO u otras etapas de ajuste por preferencias.

## Capacidades

- Generación de texto condicionada en multimodalidad: entradas de imagen y vídeo según la plantilla de chat embebida (etiquetas de visión `<|vision_start|>`/`<|image_pad|>`/`<|vision_end|>`).
- Agentic computer-use: operar interfaces gráficas y entornos de escritorio (tags `computer-use`, `cua`).
- Automatización de navegador y tareas web (tags `web-agent`, `browser-automation`).
- Tool calling / function calling con formato explícito `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` (tag `magentic`).
- Razonamiento multi-paso en modo agente, con plantilla "Thinking-Ready" de Qwen (etiquetas think admitidas por la familia Qwen3.5).
- Generación de código (incluido en el corpus de calibración, dominio python_code_instructions).
- Razonamiento matemático (dominio gsm8k presente en la calibración).
- Conversación multi-turno (tag `conversational`, pipeline `text-generation`).
- Rutas de despliegue compatibles con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Automatización de navegador: ejecutar tareas web de varias etapas (rellenar formularios, extraer datos, navegar por flujos de compra) mediante tool calling con el formato `<tool_call>`, aprovechando las puntuaciones del base model en WebVoyager (86,6) y Online-Mind2Web (63,4).
- Agente de escritorio local (computer-use): pilotar aplicaciones con capturas de pantalla como entrada, gracias al soporte visión-lenguaje y a las etiquetas de imagen de la plantilla, sin enviar capturas a la nube.
- Asistente de refactorización de código en local: con el modelo cargado en Ollama o LM Studio, generar parches y llamadas a herramientas (`arguments` JSON) en un flujo de desarrollo offline.
- Razonamiento matemático asistido: resolver problemas de varios pasos con etiquetas think, útil para verificar cálculos en scripts de análisis, dado que gsm8k forma parte del corpus de calibración.
- Orquestador de agentes en pipelines de CI: como componente de decisión de tamaño medio (9,41B) con licencia MIT y formato GGUF, encaja en runners con una sola GPU consumer.
- Chat de atención técnica sobre documentación con imágenes: resúmenes de capturas o diagramas mediante entradas multimodales en una interfaz tipo Open WebUI.
- Prototipado de agentes web sin depender de APIs: la cuantización IQ4_XS reduce el repo a 6,1 GB, permitiendo iteración rápida en local antes de escalar a Fara1.5-27B.

## Benchmarks y rendimiento

Los datos de la model card corresponden al **modelo base antes de la cuantización** (copiados de microsoft/Fara1.5-9B); no se han publicado resultados medidos sobre este GGUF IQ4_XS.

| Modelo | WebVoyager | Online-Mind2Web | WebTailBench |
|---|---|---|---|
| Fara1.5-4B | 80,8 | 57,3 | 27,4 |
| Fara1.5-9B | 86,6 | 63,4 | 32,3 |
| Fara1.5-27B | 89,3 | 72,3 | 40,2 |

No se han publicado resultados de benchmarks del modelo cuantizado (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo pesa 6,1 GB; el archivo IQ4_XS individual ronda los 5-6 GB, por lo que la inferencia con IQ4_XS requiere aproximadamente 6-8 GB de VRAM (incluyendo overhead de KV cache, que depende del contexto, dato no disponible). Las K-quants Q4_K_M y Q5_K_M del repo hermano ocupan algo más.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_XS con contexto amplio y margen; también satisface las condiciones cualquier A100/H100 (40/80 GB) sobrado, útil en despliegues con múltiples peticiones.
- Cabe en GPU consumer: sí. En tarjetas de 8 GB (RTX 3070/4060) entra con IQ4_XS a contexto moderado; en tarjetas de 12 GB (RTX 3060 12GB, RTX 4070) con mayor holgura. Para contextos muy largos convendría GGUF K-quant Q4_K_M o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (runtime de referencia del repo), Ollama, LM Studio, Jan, Open WebUI, y cualquier cliente compatible con GGUF y `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebVoyager | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara1.5-9B (base) | 9,41B | no disponible | 86,6 | MIT | Hugging Face (microsoft/Fara1.5-9B) |
| Fara1.5-4B | no disponible | no disponible | 80,8 | MIT | Hugging Face (según model card) |
| Fara1.5-27B | no disponible | no disponible | 89,3 | MIT | Hugging Face (según model card) |
| Fara1.5-9B-i1-GGUF (esta ficha) | 9,41B | no disponible | no medida (86,6 en base) | MIT | Hugging Face (ggufvault/Fara1.5-9B-i1-GGUF) |
| Fara1.5-9B-GGUF (K-quants estándar) | 9,41B | no disponible | no medida | MIT | Hugging Face (ggufvault/Fara1.5-9B-GGUF) |

## Limitaciones y advertencias

- Idioma: solo inglés declarado (`language: en`); el rendimiento en castellano no está verificado.
- Sesgos: no hay información sobre sesgos evaluados en la información proporcionada.
- Alucinación: riesgo presente en cualquier cuantización de 4 bits; la cuantización IQ4_XS con Q8_0 en embeddings/salida mitiga pero no elimina la pérdida de precisión.
- Mediciones: los benchmarks publicados (86,6 / 63,4 / 32,3) corresponden al modelo base sin cuantizar; no hay validación del GGUF.
- Contexto y latencia: sin datos publicados de longitud de contexto, throughput ni memoria KV; los requisitos de VRAM son estimaciones basadas en el tamaño del repo.
- Licencia MIT: permite uso comercial sin restricciones de copyleft, pero conviene revisar las condiciones del modelo base (microsoft/Fara1.5-9B) para confirmar compatibilidad total en producción.
- La plantilla Jinja2 requiere `--jinja` en llama.cpp para un renderizado fiel, incluido el modo thinking y los bloques `<tool_call>`.
- No es un modelo de propósito general puro: su rendimiento está optimizado para tareas de agente web y computer-use; en otras tareas no hay benchmarks disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Fara1.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Fara1.5-9B
- Repo hermano K-quants: https://huggingface.co/ggufvault/Fara1.5-9B-GGUF
- Linaje upstream Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- WebVoyager (benchmark): https://github.com/MinorJerry/WebVoyager
- Online-Mind2Web (dataset): https://huggingface.co/datasets/osunlp/Online-Mind2Web
- WebTailBench (dataset): https://huggingface.co/datasets/microsoft/WebTailBench
