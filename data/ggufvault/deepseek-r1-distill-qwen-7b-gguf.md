# ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-GGUF es la versión cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-7B, publicada por el usuario ggufvault. Se trata de un modelo de 7,62 mil millones de parámetros derivado por destilación del razonamiento de DeepSeek-R1 sobre la base Qwen2 (Qwen2ForCausalLM), orientado a generación de texto con capacidades de razonamiento encadenado (chain-of-thought) y matemáticas. Su relevancia reside en que permite ejecutar localmente un modelo de razonamiento de gama media en hardware de consumo, mediante cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listas para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece únicamente los pesos cuantizados en GGUF; no incluye información sobre el dataset de entrenamiento original, idiomas soportados ni detalles de la destilación, que deben consultarse en el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. La ventana de contexto declarada en la model card es de 131.072 tokens y la licencia es MIT, lo que facilita el uso comercial sin restricciones conocidas.

Con 3.000 descargas y publicación el 21 de diciembre de 2026, el repositorio está pensado para despliegue inmediato en entornos locales con plantilla de chat ChatML compatible con el modo de razonamiento (etiquetas think) heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); versiones iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con transformers, llama.cpp, Ollama, LM Studio) |

Datos adicionales de la model card: plantilla de chat ChatML (Qwen / Thinking-Ready, 2.090 caracteres, compatible con `--jinja`); configuración de muestreo por defecto `temperature=0.6`, `top_p=0.95`; tamaño del repositorio 25,5 GB; etiqueta de pipeline `text-generation` y `conversational`.

## Arquitectura y entrenamiento

El modelo cuantizado conserva la arquitectura del modelo base: un transformer decoder-only Qwen2ForCausalLM de 7,62 B de parámetros. El repositorio no documenta el proceso de destilación ni los datos de entrenamiento originales; la model card indica que las cifras de referencia proceden del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B antes de la cuantización. Por tanto, la información sobre número de tokens de entrenamiento, composición del dataset o uso de RLHF/DPO no está disponible en la documentación proporcionada.

La cuantización se realizó mediante conversión estática K-Quant con llama.cpp, calibrada con un corpus denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, código y chain-of-thought). La composición del corpus de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar el rendimiento en conversación multi-turno, llamadas a herramientas, razonamiento matemático y fragmentos de código. La plantilla de chat ChatML copiada del modelo base está preparada para el modo de razonamiento con etiquetas think.

## Capacidades

- Generación de texto conversacional en formato multi-turno con plantilla ChatML.
- Razonamiento explícito encadenado (chain-of-thought) mediante etiquetas think heredadas del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento matemático y resolución de problemas, según las cifras de referencia del modelo base.
- Generación y asistencia en código, con ejemplos de calibración de instrucciones Python.
- Soporte de function/tool calling en la calibración del corpus (la model card menciona "Tool" en el corpus híbrido).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad de visión o audio: no disponible.
- Compatibilidad con despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con el flag `--jinja` de llama.cpp para plantillas de chat.

## Casos de uso

- Asistencia matemática en local: el modelo puede resolver problemas de matemáticas paso a paso usando el modo de razonamiento con etiquetas think, adecuado para entornos educativos o de análisis sin conexión a la nube.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y contexto de 131.072 tokens, puede integrarse en flujos de CI/CD o asistentes de editor para completar y revisar código.
- Chat multi-turno en atención al cliente: la ventana de contexto de 131.072 tokens permite mantener conversaciones largas con historial extenso sin truncar el contexto.
- Razonamiento offline en estaciones de trabajo: al ejecutarse con llama.cpp, Ollama o LM Studio, permite procesar consultas complejas sin enviar datos a servicios externos.
- Análisis de documentos extensos: con 131.072 tokens de contexto puede ingerir informes, contratos o documentación técnica completos y responder preguntas sobre ellos.
- Prototipado de agentes locales: la combinación de tool calling, modo de razonamiento y formato GGUF facilita construir agentes multi-paso en máquinas de consumo mediante Ollama o Open WebUI.
- Evaluación de modelos en investigación: las cuantizaciones Q8_0 a Q4_K_M permiten comparar el impacto de la cuantización en tareas de matemáticas y código con el modelo base.
- Despliegue en entornos con recursos limitados: las variantes Q5_K_M y Q4_K_M reducen el uso de memoria para ejecución en CPU o GPU de gama media.

## Benchmarks y rendimiento

La model card incluye las cifras de referencia del modelo base DeepSeek-R1-Distill-Qwen-7B y de DeepSeek-R1 (modelo completo), pero no proporciona resultados específicos del modelo cuantizado. Las tablas publicadas comparan DeepSeek R1, DeepSeek V3, Claude-3.5-Sonnet-1022, GPT-4o 0513 y OpenAI o1-mini/o1-1217; no se muestran resultados del modelo destilado de 7B en esas tablas.

| Benchmark | DeepSeek R1 (referencia) |
|---|---|
| MMLU (Pass@1) | 90,8 |
| MMLU-Pro (EM) | 84,0 |
| DROP (3-shot F1) | 92,2 |
| GPQA-Diamond (Pass@1) | 71,5 |
| LiveCodeBench (Pass@1-COT) | 65,9 |
| Codeforces (Percentil) | 96,3 |
| AIME 2024 (Pass@1) | 79,8 |
| MATH-500 (Pass@1) | 97,3 |
| ArenaHard (GPT-4-1106) | 92,3 |

No se han publicado resultados de benchmarks específicos del modelo cuantizado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo GGUF; el repo ocupa 25,5 GB en total con todas las cuantizaciones): Q8_0 aproximadamente 8,1 GB, Q6_K aproximadamente 6,3 GB, Q5_K_M aproximadamente 5,4 GB, Q4_K_M aproximadamente 4,7 GB. Cifras orientativas basadas en el tamaño de los pesos; no disponibles de forma explícita en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabe en GPU de consumo de 8-12 GB con Q4_K_M/Q5_K_M, y en GPU profesionales (A100, H100) con cualquier cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para Q4_K_M; para Q8_0 se recomiendan 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF | 7,62 B | 131.072 | MIT | GGUF | Repositorio HF, 3.000 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,62 B | 131.072 (según repo) | MIT | Safetensors (modelo base) | Repositorio HF oficial de DeepSeek |
| DeepSeek R1 | 671 B totales, 37 B activos (MoE) | no disponible en la información | MIT (según la información del repositorio) | no disponible | Modelo completo, no ejecutable en hardware de consumo |

No se han proporcionado datos de otros modelos de 7B para comparar rendimiento; los benchmarks del modelo destilado de 7B no aparecen en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo de razonamiento destilado, se recomienda validar sus salidas en tareas críticas.
- Limitaciones de contexto o idioma: el contexto declarado es de 131.072 tokens, pero los idiomas soportados no están documentados; no se garantiza cobertura más allá de los datos del modelo base.
- Restricciones de licencia: licencia MIT, sin restricciones comerciales conocidas según la model card.
- Caveats de cuantización: las cuantizaciones K-Quant pueden degradar el rendimiento en tareas de matemáticas y código respecto al modelo base en precisión completa; la model card no publica métricas del impacto de la cuantización.
- Datos ausentes: el repositorio no documenta el proceso de destilación, los datos de entrenamiento ni los idiomas; deben consultarse en el modelo base.
- Repositorio de terceros: la cuantización está realizada por ggufvault, no por DeepSeek; la autoría y reproducibilidad del proceso de cuantización no están verificadas por el autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de iQuants (cuantizaciones alternativas): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Figuras de benchmark del repositorio base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B/resolve/main/figures/benchmark.jpg
- Logo de DeepSeek-V2 (referencia visual): https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg?raw=true
- Badge de DeepSeek-V2: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/badge.svg?raw=true
