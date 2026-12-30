# ggufvault/humanizer-mini-9b-i1-GGUF

## Resumen

`ggufvault/humanizer-mini-9b-i1-GGUF` es una cuantización GGUF en formato `IQ4_XS` del modelo `ecogpt/humanizer-mini-9b`, publicada por el usuario ggufvault el 27 de diciembre de 2026. El modelo base es un derivado destilado ("distilled") de la línea de Qwen3.5 —la model card cita como linaje `Qwen/Qwen3.5-9B`— y está especializado en "humanización" de texto: producir prosa con voz de escritura más natural, orientada a conversación en inglés.

El paquete emplea cuantización no lineal iMatrix (`i1-GGUF`) con protección de tensores de salida y embedding en `Q8_0`, calibrada sobre un corpus híbrido de chat, tool calling, código y cadena de pensamiento (`bartowski_v6`). La model card declara 2,69B parámetros activos frente a los 8.953.803.264 parámetros totales que reflejan los metadatos del Hub, dato inconsistente que conviene tratar con cautela.

Su relevancia práctica es la de un modelo local de ~9B en una sola pieza GGUF de 6,31 GB, ejecutable en GPU de consumo con llama.cpp, Ollama o LM Studio, y diseñado específicamente para reescritura de voz y estilo en inglés más que para tareas generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer decoder-only, según metadatos de la model card) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card indica "Params 2.69B" como parámetros activos |
| Parametros activos | 2,69B (no confirmado si se trata realmente de un MoE) |
| Longitud de contexto | No disponible; el ejemplo de arranque con llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | `IQ4_XS` (iMatrix, ~4,25 bpw, salida/embedding en `Q8_0`). Los K-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en el repo separado `ggufvault/humanizer-mini-9b-GGUF` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (no se detallan los términos en la información disponible) |
| Formato de pesos | GGUF (`humanizer-mini-9b.i1-IQ4_XS.gguf`, 6,31 GB) |

Otros datos técnicos: plantilla de chat ChatML (copiada de `ecogpt/humanizer-mini-9b`, 207 caracteres, compatible con `--jinja`); tokens de parada y EOS `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo `temperature=0.95`, `top_p=0.96`; tamaño total del repositorio 6,3 GB; 667 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen3.5, e integra capacidades de generación condicional (la clase sugiere multimodidad o entradas condicionadas, pero la model card no detalla las modalidades). El empaquetado GGUF preserva la plantilla Jinja2 de ChatML y los tokens especiales de Qwen, de modo que el comportamiento conversacional y el formato de tool calling se mantienen tras la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre el dataset del modelo base. La model card solo describe el corpus de calibración de la cuantización: `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, concebida para cubrir chat multiturno, function/tool calling, matemáticas con cadena de pensamiento y fragmentos de código. La cuantización usa protección de tensores (`sota_protect`) y contextos de iMatrix, un esquema no lineal que concentra bits en las capas más sensibles. La model card etiqueta el modelo base como "distilled", pero no aporta detalles del proceso de destilación ni del profesor utilizado.

## Capacidades

- Generación de texto conversacional en inglés con estilo de escritura "humanizado" (voz de escritura, según los tags `humanizer`, `writing-voice`).
- Soporte de tool calling / function calling: la plantilla documentada incluye bloque `# Tools` y salida `<tool_call>` con argumentos en JSON.
- Conversación multiturno con historial mediante ChatML.
- Capacidad de razonamiento matemático y de código heredada del profesor (la calibración incluye GSM8K y código Python), sin garantías cuantificadas en el paquete GGUF.
- Compatible con servidores OpenAI-like: llama.cpp serve, Ollama, LM Studio, Jan y Open WebUI.
- Decodificación con `--jinja` para aplicar la plantilla de chat embebida en el GGUF.
- No se documentan capacidades de visión, audio, ni modo de pensamiento explícito.

## Casos de uso

- Reescritura de textos generados por IA para reducir marcas estilísticas típicas de LLM (muletillas, estructuras rígidas) en inglés, usando el IQ4_XS en local con Ollama o LM Studio y muestreo por defecto `temperature=0.95`, `top_p=0.96`.
- Generación de contenido editorial y copys con voz humana para blogs o newsletters, encadenando plantillas de sistema ChatML con instrucciones de tono.
- Simulación de personajes en aplicaciones conversacionales: la plantilla ChatML y los tokens de parada estándar permiten integrarlo en backends tipo Open WebUI o servidores compatibles con la API de OpenAI.
- Asistente de escritura en mesa de ayuda con tool calling: el formato `<tool_call>` documentado permite invocar funciones (búsqueda, consulta de CRM) desde el propio modelo.
- Procesamiento por lotes en una sola GPU de consumo (6,31 GB de peso, ~7,7 GB de RAM/VRAM mínima documentada) para normalizar o parafrasear textos en inglés en pipelines de edición.
- Prototipado de agentes ligeros en llama.cpp con `--jinja` y capacidad de contexto de al menos 8192 tokens en el ejemplo oficial.
- Evaluación comparativa de calidad de cuantización IQ4_XS frente a los K-quants estándar del repositorio hermano, útil para investigar degradación de modelos destilados.

## Benchmarks y rendimiento

La model card reproduce las cifras del modelo base `ecogpt/humanizer-mini-9b` previas a la cuantización, evaluadas con las métricas propias del autor del modelo base (no son benchmarks estándar ni están medidas sobre el GGUF):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher `EcoHuman-1-FP8` (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (BF16) | 34/64 (53,1%) | 52/64 (81,2%) | 34/64 (53,1%) | 67,2% | 32,8% | 0,998x | 0,986 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este GGUF ni para el modelo base en la información disponible, y las cifras anteriores corresponden a pesos BF16, no a la cuantización IQ4_XS.

## Requisitos de hardware

- VRAM/RAM mínima documentada: ~7,7 GB para IQ4_XS (fichero de 6,31 GB, ~4,25 bpw).
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM, como RTX 3060 Ti, RTX 3080, RTX 4070 o superiores; con `-ngl 99` el modelo puede volcarse completo en GPU.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más; en Apple Silicon con memoria unificada de 8 GB o superior.
- Despliegue: llama.cpp (`llama serve` o `llama-cli`), Ollama, LM Studio, Jan, Open WebUI.
- Ejemplo oficial de arranque: `llama serve -hf ggufvault/humanizer-mini-9b-i1-GGUF:IQ4_XS -ngl 99 -fa auto --jinja --temp 0.95 --top-p 0.96`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/humanizer-mini-9b-i1-GGUF` (este) | 8,95B totales (2,69B activos según model card) | No disponible (ejemplo con 8192) | `other` | GGUF IQ4_XS | Especializado en voz y estilo en inglés |
| `ecogpt/humanizer-mini-9b` | 8,95B | No disponible | `other` | BF16 / safetensors (según fuente) | Modelo base sin cuantizar |
| `ggufvault/humanizer-mini-9b-GGUF` | 8,95B | No disponible | `other` | GGUF K-quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Mismo modelo, cuantizaciones estáticas |
| `Qwen/Qwen3.5-9B` | ~9B | No disponible | No disponible | safetensors | Linaje citado, uso generalista |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara multilingüismo.
- La licencia es `other` y no se detallan términos de uso comercial: es imprescindible consultar la licencia del modelo base `ecogpt/humanizer-mini-9b` antes de producción.
- Inconsistencia de parámetros entre metadatos (8,95B totales) y model card (2,69B activos): si no es un MoE, podría haber erratas; verificar contra el modelo base.
- Riesgo de alucinación no cuantificado para esta cuantización; no hay benchmarks estándar del GGUF.
- La cuantización IQ4_XS (~4,25 bpw) puede degradar las métricas de fidelidad de voz del modelo base; no se publican cifras post-cuantización.
- La longitud de contexto no está documentada; el ejemplo emplea 8192 tokens, no asuma más sin probar.
- Tamaño de muestra de descargas reducido (667 descargas, 0 likes) y fecha de creación muy reciente: comunidad e historial de uso escasos.
- La model card original fue truncada en el ejemplo de arranque (`--top`): verificar argumentos completos en el repositorio.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/ggufvault/humanizer-mini-9b-i1-GGUF
- Modelo base: https://huggingface.co/ecogpt/humanizer-mini-9b
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF
- Linaje citado: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero IQ4_XS: https://huggingface.co/ggufvault/humanizer-mini-9b-i1-GGUF/resolve/main/humanizer-mini-9b.i1-IQ4_XS.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
