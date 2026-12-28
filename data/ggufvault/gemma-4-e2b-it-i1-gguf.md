# ggufvault/gemma-4-E2B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-i1-GGUF` es una coleccion de repositorio con cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) del modelo multimodal `google/gemma-4-E2B-it`, generadas por el usuario ggufvault con llama.cpp. El modelo base es un modelo de generacion de texto e imagen de Google de la familia Gemma 4, con arquitectura `Gemma4ForConditionalGeneration` y un total de 5,12 mil millones de parametros segun la model card (4.647.450.147 parametros reportados en los metadatos del Hub). El pipeline declarado es `image-text-to-text`, con soporte `any-to-any` y plantilla de chat propia de Gemma 4 con soporte de tool calling y pensamiento.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de ~5B en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con cuantizaciones protegidas por seleccion iMatrix para preservar los tensores mas sensibles a la perdida de calidad. La cuantizacion i1 emplea una matriz de importancia (imatrix) construida sobre un corpus calibrado que mezcla chat, tool calling, codigo y razonamiento cadena de pensamiento.

El repositorio ocupa 11,8 GB e incluye ficheros `mmproj` para la parte de vision, lo que confirma que el flujo multimodal se mantiene tras la cuantizacion. La licencia declarada es Apache 2.0. No se publican datos de benchmarks en la informacion disponible, mas alla del corpus de calibracion y los parametros de generacion por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=64`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformers, multimodal imagen-texto) |
| Parametros totales | 5,12B segun la model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (iMatrix / imatrix); la model card remite a `ggufvault/gemma-4-E2B-it-GGUF` para quants K estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para vision; el base model esta en formato transformers |

Otros datos del repositorio: tamano 11,8 GB, 6.042 descargas, 1 like, creado el 2026-12-14 y actualizado el 2026-12-28. Plantilla de chat `Gemma 4 Turn Format` copiada de `google/gemma-4-E2B-it` (18.566 caracteres, compatible con `--jinja`). Tokens de parada/EOS: `<turn|>` y `<eos>`.

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` pertenece a la familia Gemma 4 de Google y se encuadra en la arquitectura `Gemma4ForConditionalGeneration`, un modelo multimodal de texto e imagen con pipeline `image-text-to-text`. La model card de la cuantizacion no detalla el numero de capas, dimensiones, tipo de atencion ni la longitud maxima de contexto, por lo que esos datos quedan como no disponibles. Se trata de un modelo de tipo instruction-tuned (`-it`), con plantilla conversacional propia de Gemma 4 que incluye marcado de turnos de sistema, usuario y modelo, y con soporte declarado para tool calling y contenido de razonamiento dentro de la plantilla.

El proceso de cuantizacion se realizo con llama.cpp siguiendo el perfil `sota_protect`, con proteccion selectiva de tensores. La calibracion se construyo sobre el corpus `bartowski_v6` (descrito como "GGUFVault v6 Hybrid Chat + Tool + Code + CoT"), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se pasaron `--chunks 40` con `--chunk 512`, unos 20.480 tokens de calibracion. No se mencionan fases de RLHF o DPO del modelo base en la informacion disponible; dicha informacion corresponderia a la model card de Google, no a este repositorio.

## Capacidades

- Generacion de texto en formato conversacional multimodal (`image-text-to-text`, `any-to-any`), con plantilla de turnos Gemma 4.
- Procesamiento de imagenes junto con texto mediante ficheros `mmproj` cuantizados, lo que permite mantener vision en despliegue GGUF.
- Tool calling y function calling: la plantilla Jinja embebida incluye macros para formatear parametros de herramientas (`properties`, `required`, `enum`, arrays anidados) y la model card cita correccion de bucles de llamadas a herramientas.
- Contenido de razonamiento integrado en la plantilla (ordenacion de contenido tipo "thinking"); las etiquetas equivalentes al modo de pensamiento se emiten conforme al formato Gemma 4.
- Generacion de codigo y resolucion de problemas matematicos incluidos en el corpus de calibracion, lo que sugiere capacidad razonable en ambas tareas.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Capacidades de audio o video: no disponibles; el tag `any-to-any` sugiere multimodalidad amplia, pero no se detallan modos adicionales.

## Casos de uso

- Asistente local de vision: uso en escritorio con llama.cpp, LM Studio u Ollama para consultas sobre imagenes (capturas, documentos escaneados) conservando el `mmproj` cuantizado, lo que evita depender de APIs externas y mantiene la privacidad de los datos.
- Atencion al cliente con contexto conversacional: la plantilla de turnos Gemma 4 y el soporte de tool calling permiten construir agentes que consultan APIs internas (pedidos, estado de cuenta) y devuelven respuestas formateadas, ejecutables en infraestructura propia.
- Automatizacion de agentes con function calling: el formato de parametros en la plantilla Jinja (`required`, `enum`, objetos anidados) facilita la generacion de llamadas validas a funciones, integrable en orquestadores compatibles con --jinja en llama.cpp.
- Generacion de codigo asistida en editor local: el corpus de calibracion incluye `python_code_instructions_18k_alpaca`, lo que indica cobertura de instrucciones de codigo; la cuantizacion IQ4_NL/XS reduce la huella para usar en portatiles con GPU de consumo.
- Razonamiento matematico de paso a paso: el mix de calibracion incorpora `openai/gsm8k` y contenido CoT, adecuado para tutorias o resolucion de problemas con traza de razonamiento en modo local.
- Prototipado rapido en entornos sin GPU dedicada: las versiones IQ3_M de ~5B permiten ejecutar inferencia en CPU con llama.cpp o en GPU integradas, util para evaluacion de prompts antes de pasar a produccion.
- Despliegue compatible con `endpoints_compatible`: puede servirse detras de endpoints compatibles con la API de chat, util para integrar en Open WebUI o Jan como backend de un asistente interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona la etiqueta `eval-results` y detalla el corpus de calibracion (`bartowski_v6`, ~20.480 tokens), pero no aporta puntuaciones de MMLU, HumanEval, GSM8K ni similares para el modelo cuantizado ni para el base.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~5B en IQ4_XS o IQ4_NL, el peso ronda los 3-4 GB incluyendo los tensores de vision (`mmproj`); IQ3_M baja la huella por debajo de los 3 GB. La ventana de contexto activa añade cache KV adicional, cuyo tamano exacto no se detalla.
- GPU recomendadas: cabe con holgura en RTX 4070/4080/4090 (12-24 GB) y en GPUs de 8 GB; en 6 GB es ajustado con intervalo de contexto largo. A100/H100 no son necesarias para este tamano, pero sirven para servicio multi-usuario.
- Si cabe en consumer GPU: si, en cualquier GPU de 8 GB o mas; tambien en Apple Silicon (M1/M2/M3 con 8 GB unificados) y CPU+RAM si se cuantiza con IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con `endpoints_compatible`. Se requieren ficheros `mmproj` para usar vision. La plantilla Jinja embebida requiere soporte `--jinja` para tool calling.
- Latencia y throughput estimados: no disponibles; no se incluyen cifras de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-i1-GGUF (este) | 5,12B (card) / 4,65B (Hub) | no disponible | `IQ4_NL`, `IQ4_XS`, `IQ3_M` | Si (`mmproj`) | Apache 2.0 | Hugging Face |
| ggufvault/gemma-4-E2B-it-GGUF | Igual al base | no disponible | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` | Si | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | 5,12B (card) | no disponible | No (formato transformers) | Si | Apache 2.0 | Hugging Face |

Alternativas comparables en la misma categoria (modelos multimodales de 4-6B en GGUF) no se han documentado en la informacion proporcionada, por lo que no se incluyen datos que no esten verificados.

## Limitaciones y advertencias

- La cuantizacion IQ3_M introduce una perdida de calidad mayor que IQ4_XS o IQ4_NL; para tareas sensibles (tool calling estricto, matematicas) conviene priorizar las variantes de 4 bits.
- Los benchmarks cuantizados no han sido publicados: no hay evidencia cuantitativa del impacto de cada nivel de cuantizacion sobre el rendimiento del modelo base.
- La longitud de contexto no esta documentada en la model card de la cuantizacion; planificar ventanas largas exige consultar la model card del base `google/gemma-4-E2B-it`.
- Idiomas soportados no disponibles: en despliegue multilingue debe validarse manualmente la calidad por idioma.
- Riesgo de alucinacion estandar en modelos de 5B, especialmente en tareas de conocimiento factual y en razonamiento de multiples pasos.
- El soporte de tool calling depende de que el runtime respete la plantilla Jinja (`--jinja`); runtimes antiguos pueden romper el formato de llamadas.
- La cuantizacion iMatrix esta calibrada sobre un corpus mayoritariamente ingles (`OpenHermes-2.5`, `gsm8k`, `python_code_instructions`), lo que puede sesgar la preservacion de calidad hacia el ingles.
- La licencia Apache 2.0 permite uso comercial del repo cuantizado, pero se recomienda verificar los terminos del modelo base `google/gemma-4-E2B-it` antes de distribuir en produccion.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linea ascendente: https://huggingface.co/google/gemma-4-E2B
- Quants K estandar del mismo autor: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets citados en la calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5 , https://huggingface.co/datasets/openai/gsm8k , https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
