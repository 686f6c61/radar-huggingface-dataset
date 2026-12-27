# ggufvault/humanizer-mini-9b-GGUF

## Resumen

humanizer-mini-9b-GGUF es el repositorio de cuantizaciones GGUF estáticas (Q6_K, Q5_K_M, Q4_K_M) generadas por ggufvault a partir del modelo multimodal ecogpt/humanizer-mini-9b, un modelo destilado orientado a escritura con voz humana ("humanizer"/"writing-voice") y con capacidad de visión. El paquete está pensado para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, e incluye el proyector multimodal mmproj en Q8_0.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML heredada del modelo base y soporte de tool calling. Hay una discrepancia relevante en los metadatos: el Hub registra 8.953.803.264 parámetros totales en los pesos completos, pero la model card cifra el modelo en 2,69B parámetros; el tamaño del repo (22,5 GB) y el de los ficheros GGUF (6,63–7,96 GB) son más coherentes con una arquitectura del orden de 9B cifrada en BF16.

Es relevante ahora por dos motivos: permite probar localmente un modelo especializado en calidad de voz escrita sin depender de servidores, y publica métricas propias de evaluación de "fidelidad mecánica" en las que el modelo destilado supera a su profesor de 122,6B. El uso en producción debe contrastarse con una licencia `other` no detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, pipeline image-text-to-text) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card declara 2,69B: discrepancia no resuelta |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estáticas); proyector multimodal mmproj en Q8_0 (los IQ4_NL, IQ4_XS, IQ3_M se publican en un repo separado) |
| Idiomas soportados | inglés (en) |
| Licencia | other (texto de licencia no disponible en la información proporcionada) |
| Formato de pesos | GGUF (llama.cpp); archivo mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo base ecogpt/humanizer-mini-9b se presenta como un modelo destilado (tag `distilled`) de un profesor denominado EcoHuman-1-FP8 de 122,6B parámetros, con arquitectura `Qwen3_5ForConditionalGeneration` y linaje ascendente Qwen/Qwen3.5-9B. Es multimodal (texto e imagen) y usa plantilla ChatML con soporte de bloque de herramientas y tool calling, además de tokens de parada `<|im_end|>` y `<|im_start|>`.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las cuantizaciones de este repositorio se generaron en dos pasadas de `llama.cpp` (primero Q8_0 y luego K-quants) y se calibraron con el corpus "bartowski_v6 – GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores de muestreo por defecto del modelo base son `temperature=0.95` y `top_p=0.96`.

## Capacidades

- Generación de texto en inglés con estilo de voz humana ("humanizer"), que es la especialidad declarada del modelo.
- Comprensión de imagen y texto (image-text-to-text) mediante el proyector mmproj incluido.
- Tool calling / function calling con el formato de bloque `tool_call` documentado en la plantilla ChatML.
- Conversación multiturno con plantilla ChatML y compatibilidad con las opciones `--jinja` de llama.cpp.
- Destilación de un profesor de 122,6B, con el objetivo de retener razonamiento y mecánica de escritura en un modelo mucho menor.
- Compatible con endpoints (tag `endpoints_compatible`).
- Cuantizaciones adicionales de tipo iMatrix/iQuant disponibles en un repositorio separado.
- No se documentan capacidades de audio, agentes autónomos ni modo de razonamiento explícito ("thinking") en la información disponible.

## Casos de uso

- Sustitución local de servicios de reescritura: el modelo puede reescribir textos generados por IA para acercarlos a una voz humana en inglés, con los cuantizados Q4_K_M/Q5_K_M ejecutándose en GPUs de consumo.
- Edición de contenido en escritura de producto: dado el sesgo del modelo hacia "titular y dar", Q4_K_M reduce el coste por token y mantiene número y fidelidad mecánica.
- Integración en busquets de escritura asistida: sirve como segundo modelo "redactor" que reescribe borradores a un registro más natural.
- Funciones de "rehacer el texto" en editores Markdown locales, usando el tool calling documentado.
- Evaluación de calidad de voz como banco de pruebas: sus métricas EcoSlop permiten comparar modelos en esta dimensión.
- Herramienta de generación de prompts y plantillas en pipelines nocturnos con llama.cpp, dado el tamaño pequeño de los cuantizados.
- Escritura de notas para imágenes en flujos de código: aunque no es su especialidad, la model card declara soporte multimodal.

## Benchmarks y rendimiento

Se recogen las cifras de la model card del modelo base (pre-cuantización). El modelo no publica resultados de MMLU, HumanEval ni GSM8K en esta información.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (BF16) | 34/64 (53,1%) | 52/64 (81,2%) | 34/64 (53,1%) | 67,2% | 32,8% | 0,998x | 0,986 |

## Requisitos de hardware

- Q4_K_M: fichero de 6,63 GB; requisito mínimo de RAM/VRAM ~8 GB según la tabla de la model card.
- Q5_K_M: fichero de 7,27 GB; mínimo ~8,9 GB.
- Q6_K: fichero de 7,96 GB; mínimo ~9,8 GB.
- Proyector mmproj Q8_0: 0,62 GB; mínimo ~1,2 GB adicional.
- Cabe en GPUs de consumo de 12 GB o más con Q4_K_M/Q5_K_M; Q6_K queda justo en 12 GB y se mueve cómodamente en 16–24 GB.
- Para configuración multimodal hay que sumar el mmproj al presupuesto de memoria.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repo está etiquetado como endpoint-compatible.
- No se publican latencias ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark de calidad de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanizer-mini-9b-GGUF | 8,95B (metadatos) / 2,69B (card) | no disponible | EcoSlop Joint 53,1%; Fidelity 67,2% (modelo base BF16) | other | GGUF en este repo |
| EcoHuman-1-FP8 (profesor) | 122,6B | no disponible | EcoSlop Joint 48,4%; Fidelity 53,1% | no disponible | no disponible |
| Otros "humanizer" abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parámetros entre los metadatos del Hub (8,95B) y la model card (2,69B); hay que validar el tamaño real antes de dimensionar hardware.
- Licencia `other` sin texto público en esta información: no se puede confirmar el uso comercial sin revisar el repositorio del modelo base.
- Solo inglés declarado: no hay soporte multilingüe documentado.
- No se documenta la ventana de contexto; no asumir contextos largos.
- Los benchmarks publicados (EcoSlop) son propios y experimentales, no equivalentes a MMLU/HumanEval/GSM8K; no permiten comparar directamente con modelos estándar.
- Es un modelo destilado de un profesor de 122,6B: puede heredar sesgos y alucinaciones del profesor, no documentados aquí.
- Las cuantizaciones están calibradas con un corpus que prioriza chat, tool calling, código y CoT; el rendimiento fuera de esos dominios puede degradarse sin aviso.
- Riesgo de sobreajuste al sesgo de estilo "voz humana": puede alterar contenido factual al reescribir.
- No se documentan restricciones de uso en el README de esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF
- Modelo base: https://huggingface.co/ecogpt/humanizer-mini-9b
- Linaje ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Cuantizaciones i1 (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/humanizer-mini-9b-i1-GGUF
- Fichero Q4_K_M: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF/resolve/main/humanizer-mini-9b-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF/resolve/main/humanizer-mini-9b-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF/resolve/main/humanizer-mini-9b-Q6_K.gguf
- Proyector multimodal: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF/resolve/main/mmproj-humanizer-mini-9b-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
