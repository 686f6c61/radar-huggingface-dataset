# ggufvault/humanizer-mini-9b-i1-GGUF

## Resumen

`ggufvault/humanizer-mini-9b-i1-GGUF` es la publicacion en formato GGUF con cuantizacion de tipo iMatrix (`IQ4_XS`) del modelo `ecogpt/humanizer-mini-9b`, un modelo de generacion de texto orientado a "humanizar" escritura y reproducir voz conversacional natural. Lo produce el usuario `ggufvault`, un tercero que cuantiza modelos para su uso local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base procede de la familia Qwen3.5 (`Qwen/Qwen3.5-9B`) y su arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con un total de 8.953.803.264 parametros en los metadatos del Hub (la model card indica 2,69B en la insignia, dato inconsistente que conviene verificar).

El modelo base es un destilado (tag `distilled`) del profesor `EcoHuman-1-FP8` de 122,6B, pensado para tareas de reescritura con fidelidad factual y "voz" humana. La relevancia de esta publicacion concreta es que ofrece el modelo en 6,31 GB en un unico archivo GGUF, ejecutable en GPU de consumo con unos 7,7 GB de RAM/VRAM, lo que permite desplegarlo localmente sin infraestructura de servidor. No hay datos publicados de contexto maximo, cuantizaciones multiples ni benchmarks de la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, familia Qwen3.5) |
| Parametros totales | 8.953.803.264 segun metadatos del Hub (la model card indica 2,69B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | `IQ4_XS` (iMatrix, ~4,25 bpw, ~6,31 GB); cuantizaciones K estaticas (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en otro repositorio |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (no especificada) |
| Formato de pesos | GGUF (safetensors del modelo base en `ecogpt/humanizer-mini-9b`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, la clase de generacion de la familia Qwen3.5, lo que apunta a un transformer denso con plantilla de chat ChatML (copy de `ecogpt/humanizer-mini-9b`, 207 caracteres, compatible con `--jinja`). El modelo base aparece etiquetado como `distilled`, `bf16` y con lineaje `Qwen/Qwen3.5-9B`; el profesor de referencia es `EcoHuman-1-FP8`, de 122,6B parametros, lo que sugiere destilacion desde un modelo de mucha mayor escala hacia esta variante "mini 9B". No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion destacable no esta en la arquitectura sino en el proceso de cuantizacion: se usa un corpus de calibracion estratificado llamado `bartowski_v6` (combinacion de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`) para cubrir chat multiturno, tool calling, razonamiento matematico y codigo. Los tensores de salida y embedding se protegen en `Q8_0` (`sota_protect`), lo que reduce la degradacion tipica del 4-bit en tareas sensibles al formato. El modelo conserva plantilla ChatML con tokens de parada `<|im_start|>` y `<|im_end|>` y soporte explicito de `# Tools` / `<tool_call>`.

## Capacidades

- Generacion de texto y reescritura con foco en "humanizar" la voz de escritura y la naturalidad conversacional.
- Conversacion multiturno con plantilla ChatML y prompt de sistema configurable.
- Tool calling / function calling mediante bloques `<tools>` y `<tool_call>` en la plantilla.
- Modo conversacional (tag `conversational`).
- Capacidades de razonamiento matematico y codigo heredadas del corpus de calibracion y del lineaje Qwen3.5.
- Soporte multilingue: solo ingles declarado.
- Capacidades de vision o audio: no disponibles (el pipeline declarado es `text-generation`).

## Casos de uso

- Reescritura de textos para eliminar marcas de "texto generado por IA": dado el objetivo del modelo, se le pasa un borrador y devuelve una version con ritmo, longitud de frase y vocabulario mas naturales; util en newsletters o documentacion de producto.
- Generacion de respuestas de atencion al cliente con tono humano: la plantilla ChatML y el soporte de prompt de sistema permiten fijar persona y politicas de la empresa en cada conversacion.
- Edicion editorial asistida en un estudio de contenidos: con `temperature=0.95` y `top_p=0.96` (valores del `generation_config.json`) el modelo mantiene variabilidad suficiente para producir alternativas de redaccion sin repetirse.
- Asistentes personales locales sobre Ollama o LM Studio: al ocupar 6,31 GB, cabe en un portatil con GPU de 8 GB y permite escribir sin enviar datos a la nube.
- Pipelines de IA agéntica ligera con function calling: el formato `<tool_call>` permite conectar el modelo a buscadores o APIs internas para tareas de consulta y resumen en un solo bucle.
- Prototipado de aplicaciones de generacion de texto con OpenAI Server de llama.cpp: la etiqueta `endpoints_compatible` y el lanzamiento `llama serve` permiten integrarlo en un cliente compatible con la API de OpenAI sin infraestructura adicional.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del modelo base sin cuantizar, copiados de su model card:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher `EcoHuman-1-FP8` (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (`BF16`) | 34/64 (53,1%) | 52/64 (81,2%) | 34/64 (53,1%) | 67,2% | 32,8% | 0,998x | 0,986 |

No se han publicado resultados de benchmarks de la version cuantizada IQ4_XS ni datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM minima estimada: ~7,7 GB para `IQ4_XS` (6,31 GB de archivo) fracaso; con overhead de contexto `-c 8192` sube a varios GB adicionales segun backend.
- GPU recomendadas: RTX 3080 10 GB, RTX 4070 12 GB, RTX 4090 24 GB; en soluciones profesionales A100/H100 sobran recursos, pero no son necesarias para este tamano.
- Cabe en GPU de consumo: si, con 8 GB de VRAM ajustando el contexto; con 12 GB o mas, holgado.
- Opciones de despliegue: llama.cpp (`llama serve` / `llama-cli`), Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Compatibilidad de plantilla: requiere `--jinja` en llama.cpp para aplicar la plantilla embebida y los parametros por defecto (`--temp 0.95 --top-p 0.96`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/humanizer-mini-9b-i1-GGUF` (este) | 8,95B (Hub) / 2,69B (card) | no disponible | Humanizacion de texto, destilado de EcoHuman-1-FP8 | other | GGUF local, IQ4_XS |
| `Qwen/Qwen3.5-9B` | 9B (lineaje declarado) | no disponible | Modelo generalista de la familia Qwen3.5 | no disponible | Hugging Face |
| `ecogpt/humanizer-mini-9b` | 8,95B | no disponible | Modelo base no cuantizado (safetensors, bf16) | other | Hugging Face |
| `ggufvault/humanizer-mini-9b-GGUF` | mismo modelo | no disponible | Cuantizaciones K estaticas (`Q8_0` a `Q4_K_M`) | other | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes ni frente a modelos de cuantizacion de otros autores.

## Limitaciones y advertencias

- Datos inconsistentes entre fuentes: los metadatos del Hub indican 8,95B parametros, mientras la insignia de la model card indica 2,69B; verifique el tamano real antes de dimensionar VRAM.
- Idioma: solo ingles declarado; el comportamiento en castellano no esta documentado ni validado.
- Licencia `other` sin texto especifico en la informacion disponible: no esta claro si permite uso comercial; consulte el repositorio del modelo base `ecogpt/humanizer-mini-9b`.
- Contexto maximo no publicado: el ejemplo usa 8192 tokens, pero no es un limite garantizado.
- Riesgo de alucinacion inherente a un modelo destilado de 9B; los benchmarks `EcoSlop` miden fidelidad mecanica y de retencion, no correccion factual general.
- La cuantizacion IQ4_XS introduce degradacion adicional frente al BF16; las cifras de benchmark presentadas son del modelo base sin cuantizar y no trasladables directamente.
- Contexto de despliegue: requiere `--jinja` y respetar los tokens de parada `<|im_start|>` y `<|im_end|>`, o el modelo puede generar respuestas descontroladas.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria que confirme la calidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/humanizer-mini-9b-i1-GGUF
- Archivo recomendado (6,31 GB): https://huggingface.co/ggufvault/humanizer-mini-9b-i1-GGUF/resolve/main/humanizer-mini-9b.i1-IQ4_XS.gguf
- Modelo base: https://huggingface.co/ecogpt/humanizer-mini-9b
- Cuantizaciones K estaticas: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF
- Lineaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion (componente): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus de calibracion (componente): https://huggingface.co/datasets/openai/gsm8k
- Corpus de calibracion (componente): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
