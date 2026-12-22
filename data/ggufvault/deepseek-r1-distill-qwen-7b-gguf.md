# ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen
`ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF` es un repositorio de modelos cuantizados en formato GGUF generados a partir de `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, un modelo de 7,62B parametros basado en la arquitectura `Qwen2ForCausalLM` que destila capacidades de razonamiento de DeepSeek-R1 en un modelo denso de tamano medio. Lo publica el usuario `ggufvault`, que actua como cuantizador (no como autor del modelo original), y ofrece conversiones estaticas K-Quant listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar localmente un modelo con modo de razonamiento (etiquetas think) y ventana de contexto de 131.072 tokens sin necesidad de GPU de datacenter. Al estar cuantizado en Q8_0, Q6_K, Q5_K_M y Q4_K_M, permite ejecucion en GPUs de consumo y en CPU con llama.cpp, manteniendo el chat template ChatML con soporte de razonamiento heredado del modelo base.

Es relevante ahora porque combina una ventana de contexto muy amplia (128K), licencia MIT y un formato estandar de facto (GGUF) para inferencia local, lo que lo hace adecuado para prototipado de agentes y pipelines de razonamiento en entornos sin acceso a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Qwen2 (`Qwen2ForCausalLM`) con 7,62B parametros densos y ventana de contexto maxima de 131.072 tokens. El modelo base `DeepSeek-R1-Distill-Qwen-7B` se obtiene por destilacion de capacidades de razonamiento de DeepSeek-R1 sobre el backbone Qwen2-7B; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la destilacion.

La cuantizacion de este repositorio se realiza mediante conversion estatica K-Quant con `llama.cpp` sobre el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo de esa mezcla es estratificar dominios de chat multi-turno, tool calling, razonamiento matematico (chain-of-thought) y codigo. El chat template es ChatML (Qwen / Thinking-Ready), copiado del modelo base, de 2.090 caracteres y compatible con `--jinja`. Los valores de muestreo por defecto en `generation_config.json` son `temperature=0.6` y `top_p=0.95`.

## Capacidades
- Generacion de texto conversacional con chat template ChatML.
- Modo de razonamiento con etiquetas think heredado del modelo base, orientado a problemas de matematicas y logica.
- Razonamiento matematico y chain-of-thought (el modelo base reporta resultados en AIME 2024, MATH-500 y CNMO 2024).
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench, Codeforces en el modelo base).
- Ventana de contexto larga de hasta 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Compatibilidad con tool calling y function calling segun el calibrado del corpus y el chat template, aunque no se documentan garantias especificas en la model card.
- Soporte de agentes y razonamiento multi-paso mediante el modo de pensamiento del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base reporta benchmarks en chino, pero la ficha de este repo no declara idiomas).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Razonamiento matematico asistido en local: el modelo puede resolver problemas de algebra y calculo paso a paso activando el modo de pensamiento, util para tutoria o generacion de soluciones verificables en entornos sin API externa.
- Generacion de codigo en estaciones de trabajo sin GPU de datacenter: con cuantizacion Q4_K_M o Q5_K_M cabe en GPUs de consumo y permite autocompletado y refactorizacion asistida integrados en editores via Ollama o LM Studio.
- Analisis de documentos largos: la ventana de 131.072 tokens permite cargar contratos, informes o bases de codigo extensas y hacer preguntas sobre ellas sin troceado agresivo.
- Agentes de razonamiento multi-paso en prototipos: el modo think y el chat template ChatML permiten encadenar pasos de planificacion y ejecucion en pipelines locales de agentes.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local con licencia MIT, se puede desplegar en instalaciones on-premise sin enviar datos a terceros.
- Clasificacion y extraccion estructurada con tool calling: el modelo puede invocar funciones para extraer campos de texto libre o clasificar tickets en pipelines de automatizacion.
- Educacion y generacion de explicaciones tecnicas: util para producir explicaciones paso a paso de conceptos de programacion o matematicas con trazabilidad del razonamiento.

## Benchmarks y rendimiento
La model card incluye tablas de benchmarks del modelo base sin cuantizar (`deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`) y comparativas con modelos mucho mayores (DeepSeek V3, DeepSeek R1, Claude-3.5-Sonnet, GPT-4o, o1-mini, o1-1217). No se proporcionan resultados especificos del modelo destilado de 7B en esas tablas; las cifras siguientes corresponden al modelo base de referencia y no al GGUF cuantizado.

| Benchmark (modelo base de referencia) | GPT-4o-0513 | DeepSeek V3 | OpenAI o1-mini | DeepSeek R1 |
|---|---|---|---|---|
| AIME 2024 pass@1 | 9,3 | 39,2 | 63,6 | 79,8 |
| MATH-500 pass@1 | 74,6 | 90,2 | 90,0 | 97,3 |
| GPQA Diamond pass@1 | 49,9 | 59,1 | 60,0 | 71,5 |
| LiveCodeBench pass@1-COT | 34,2 | no disponible | 53,8 | 65,9 |
| Codeforces rating | 759 | 1134 | 1820 | 2029 |
| MMLU pass@1 | 87,2 | 88,5 | 85,2 | 90,8 |
| MMLU-Pro EM | 72,6 | 75,9 | 80,3 | 84,0 |

No se han publicado resultados de benchmarks especificos para la version cuantizada GGUF de 7B en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion (pesos de 7,62B): Q8_0 aproximadamente 8-9 GB; Q6_K aproximadamente 6,5-7 GB; Q5_K_M aproximadamente 5,5-6 GB; Q4_K_M aproximadamente 4,5-5 GB; a ello se suma la memoria del contexto KV, que crece con la ventana utilizada (hasta 131.072 tokens exige bastante mas VRAM si se usa contexto completo).
- GPU recomendadas: A100, H100 o L40S para contexto completo y throughput alto; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q5_K_M/Q6_K.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior con Q4_K_M/Q5_K_M y contexto reducido; en GPUs de 8 GB solo con cuantizaciones mas bajas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints (`endpoints_compatible`) y libreria transformers para el formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B (GGUF, este repo) | 7,62B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion estatica K-Quant; chat template ChatML con modo think |
| DeepSeek-R1-Distill-Qwen-7B (original) | 7,62B | 131.072 | MIT | safetensors | Modelo base sin cuantizar; requiere transformers/vLLM |
| DeepSeek-R1-Distill-Qwen-7B-i1-GGUF (ggufvault) | 7,62B | 131.072 | MIT | GGUF (iQuant: IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variante con iMatrix ponderada para cuantizaciones mas agresivas |
| Qwen2-7B (base) | 7,6B | 131.072 | Apache 2.0 | safetensors, GGUF | Backbone sin destilacion de razonamiento |

No se dispone de datos de rendimiento comparativo especificos del modelo cuantizado frente a las alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo cuantizado puede degradar la precision respecto al modelo base en tareas de razonamiento matematico y codigo, especialmente en cuantizaciones Q4_K_M.
- Riesgo de alucinacion inherente a modelos de 7B, agravado en tareas de conocimiento factual (SimpleQA del modelo base es bajo en comparacion con modelos mayores).
- La ventana de contexto de 131.072 tokens es nominal; el rendimiento en contextos muy largos puede degradarse y el consumo de memoria KV crece significativamente.
- Idiomas soportados no declarados en esta ficha; el modelo base muestra buen rendimiento en chino e ingles, pero no hay garantia documentada para otros idiomas.
- Licencia MIT permite uso comercial sin restricciones significativas, pero el usuario debe verificar la licencia del modelo base y de los datos de calibracion.
- El repositorio es una cuantizacion de terceros (`ggufvault`), no una publicacion oficial de DeepSeek; la calidad de la cuantizacion depende del proceso de `llama.cpp` y del corpus de calibracion.
- El modo de razonamiento con etiquetas think puede aumentar la latencia y el consumo de tokens en produccion; conviene controlar la longitud de la cadena de pensamiento.
- No se documentan garantias de tool calling ni de comportamiento de agentes en la model card; debe validarse en el caso de uso concreto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio iQuant alternativo: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: no disponible como enlace directo en la informacion proporcionada
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
