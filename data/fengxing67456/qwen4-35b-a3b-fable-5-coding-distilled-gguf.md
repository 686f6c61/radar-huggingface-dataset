# FENGXING67456/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una destilación de estilo de programación y depuración orientada al ajuste fino (fine-tune) del modelo MoE Qwen4-35B-A3B, publicada por el usuario FENGXING67456. Se construye mediante un LoRA nativo en BF16 (1 epoch) sobre el conjunto de datos DSFFGFG456/fable-5-coding-and-debugging-traces, fusionado en FP32 sobre los shards BF16 del modelo base y exportado a siete cuantizaciones GGUF listas para ejecutar, además del adaptador LoRA crudo.

El modelo conserva la arquitectura mixture-of-experts de Qwen4-35B-A3B (35.896 millones de parámetros totales, unos 3B activos por token), lo que permite ejecutarlo con llama.cpp distribuyendo expertos en RAM del sistema (`--n-cpu-moe`) y manteniendo la atención en GPU. Es relevante porque traslada el flujo de razonamiento y depuración de Fable 5 a un entorno local con tool calling nativo en formato `<tool_call>`, compatible con clientes OpenAI-compatibles.

Un detalle crítico es que los GGUF publicados omiten la tabla de embeddings n-gram por capa (engram / PLE, `per_layer_token_embd.weight`) de Qwen4-35B-A3B, por lo que es necesario descargarla por separado y pasarla con `--ple`; sin ella `llama.cpp` no arranca. El repositorio ocupa 157,6 GB en total, con cuantizaciones que van de 13,7 GB a 39,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en Qwen4-35B-A3B |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete cuantizaciones) + adaptador LoRA BF16 (`adapter_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura mixture-of-experts de 35.896 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Sobre él se aplicó un LoRA nativo en BF16 durante 1 epoch, entrenado con el conjunto de datos DSFFGFG456/fable-5-coding-and-debugging-traces, que destila las trayectorias de programación y depuración de Fable 5 (leer problema, razonar, corregir, explicar). El adaptador se fusionó en FP32 sobre los shards BF16 del modelo base y se exportó a GGUF; también se incluye el LoRA BF16 crudo para permitir reutilizarlo sobre otras construcciones del base.

Qwen4-35B-A3B incorpora una tabla de embeddings n-gram por capa (engram / PLE, `per_layer_token_embd.weight`) con 20.500 millones de valores. Como el fine-tune no modifica esta tabla, los GGUFs publicados la omiten y el usuario debe descargarla aparte y cargarla con `--ple`. La cuantización se realizó con imatrix y se cubren rangos desde Q8_0 (39,6 GB) hasta IQ2_XXS (13,7 GB).

## Capacidades

- Generación de texto orientada a programación y depuración, con un flujo habitual de razonamiento seguido de corrección y explicación.
- Tool calling nativo usando el formato `<tool_call>` de Qwen4, soportado por `llama-server --jinja` y clientes OpenAI-compatibles (OpenCode, Cline, Roo).
- Capacidades de razonamiento y multi-step reasoning derivadas de Qwen4-35B-A3B.
- Integración con pipelines agénticos y clientes de código.
- Capacidad conversacional (`conversational` en tags).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de depuración local en portátil con GPU de 8 GB: usando Q4_K_M con `--n-cpu-moe 99`, los expertos residen en RAM (necesita 48 GB+ de RAM del sistema) y la atención en GPU, permitiendo depurar código sin conexión.
- Autocompletado y generación de código en el editor: integrar con clientes tipo Cline o Roo vía `llama-server --jinja` para aprovechar el tool calling nativo y producir parches y explicaciones.
- Explicación de código y refactorización: el modelo es capaz de razonar sobre un fragmento, proponer una corrección y justificar el cambio, útil para revisión asistida de pull requests.
- Generación de pruebas unitarias: a partir de una función y un contexto, generar casos de prueba y explicar los fallos detectados en la ejecución local.
- Automatización en CI/CD: uso como agente que recibe trazas de error, ejecuta pasos de depuración y produce recomendaciones; el formato `<tool_call>` facilita la orquestación.
- Entornos sin conexión o con datos sensibles: al ser ejecutable en local con llama.cpp, permite mantener el código dentro de la infraestructura sin enviar datos a servicios externos.
- Creación de modelos derivados: el adaptador LoRA BF16 incluido (`adapter_bf16.safetensors`) permite fusionar el destilado sobre construcciones propias de Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q8_0 (39,6 GB) para máquinas con 48 GB+ de VRAM.
  - Q6_K (30,5 GB) para ~32 GB de VRAM.
  - Q4_K_M (22,0 GB) para ~24 GB de VRAM.
  - IQ4_XS (19,7 GB) para ~20 GB de VRAM.
  - Q3_K_M (17,4 GB) + `--n-cpu-moe 8` para ~16 GB de VRAM.
  - IQ2_XS (14,7 GB) / IQ2_XXS (13,7 GB) para 12–16 GB de VRAM o CPU-only.
  - 8 GB de VRAM (portátil): Q4_K_M + `--n-cpu-moe 99` y al menos 48 GB de RAM del sistema.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo card orienta la elección por VRAM (48 GB+, 32 GB, 24 GB, 20 GB, 16 GB, 12–16 GB, 8 GB).
- RAM adicional obligatoria: 21,8 GB para la tabla engram Q8_0 o 11,5 GB para la tabla IQ4_NL (se aloja en RAM con `-ot per_layer_token_embd=CPU`).
- Despliegue: llama.cpp (`llama-server` con `--jinja` y la opción `--ple`), con soporte para clientes OpenAI-compatibles; no se menciona soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,896B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | GGUF en HF; requiere tabla engram aparte |
| Qwen/Qwen4-35B-A3B (base) | 35,896B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | En HF |
| Qwen4-35B-A3B-PLE-Q8_0-GGUF (tabla engram) | no disponible | no disponible | no disponible | no disponible | En HF; solo tabla engram |
| unsloth/Qwen4-35B-A3B-GGUF | basado en Qwen4-35B-A3B | no disponible | no disponible | no disponible | GGUF en HF; incluye tabla engram IQ4_NL |

## Limitaciones y advertencias

- Los GGUF omiten la tabla engram / PLE; sin descargarla y pasar `--ple`, llama.cpp no inicia. Hay que presupuestar 21,8 GB de RAM (Q8_0) o 11,5 GB (IQ4_NL) adicionales.
- La longitud de contexto no está especificada; no debe asumirse un valor concreto.
- No se han publicado resultados de benchmarks; el rendimiento real no está verificado de forma independiente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos generativos; no consta evaluación específica para este fine-tune.
- El autor declara 0 descargas y 0 likes; el repositorio es muy reciente y no cuenta con validación comunitaria.
- Licencia Apache 2.0 según la model card y los metadatos; verificable antes de uso comercial.
- El repo ocupa 157,6 GB, lo que requiere planificar el almacenamiento de las cuantizaciones deseadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FENGXING67456/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conjunto de datos: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Tabla engram IQ4_NL (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
