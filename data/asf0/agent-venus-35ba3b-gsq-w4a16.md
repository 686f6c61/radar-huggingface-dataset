# asf0/Agent-Venus-35BA3B-GSQ-W4A16

## Resumen

Agent-Venus-35BA3B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo `inclusionAI/Agent-Venus-35BA3B`, publicada por el usuario `asf0`. Se trata de un modelo multimodal de arquitectura Qwen4-MoE (40 capas, 256 expertos enrutados mas un experto compartido, tabla PLE de n-gramas en FP8 y MTP-1 nativo preservado) con licencia Apache 2.0, orientado a tareas de imagen-texto-a-texto y casos de uso agenticos.

Su relevancia reside en el metodo de cuantizacion GSQ-RCO v4.5: combina GPTQ con descenso de coordenadas sobre una calibracion multi-dominio de 1024 secuencias de 1024 tokens, promocion de las tres capas MoE con mas valores atipicos a `W8A16-g128`, y un ajuste final (QAD) de 160 pasos con hasta 65 bins de cola KL. El resultado es un artefacto en formato `compressed-tensors` `pack-quantized` de 43,4 GiB en disco (46,6 GB de repositorio) que funciona en vLLM estandar sin nucleos personalizados, incluyendo NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada.

La cuantizacion mantiene la decodificacion especulativa MTP nativa (31 tensores `mtp.*` intactos) y el soporte de tool calling y reasoning parsing de Qwen4, lo que permite desplegarlo como backend de agentes multimodales con ventana de contexto larga (la configuracion de ejemplo usa 131 072 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-MoE multimodal (40 capas, 256 expertos enrutados + 1 experto compartido, tabla PLE de n-gramas en `float8_e4m3fn`, MTP-1 nativo) |
| Parametros totales | 35B (segun el ID del modelo; recuento no verificado por el autor segun la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 131 072 tokens en la configuracion de ejemplo de vLLM; longitud maxima nativa no disponible |
| Tipos de cuantizacion | Mixta: `W4A16-g32` en expertos enrutados, `W8A16-g128` en backbone denso, `float8_e4m3fn` en tabla PLE, pesos `mtp.*` sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` `pack-quantized` (safetensors) |

## Arquitectura y entrenamiento

El modelo base es un Transformer de mezcla de expertos de 40 capas con 256 expertos enrutados y un experto compartido por capa, acompanado de una tabla PLE (presentation/prior level embedding) de n-gramas almacenada en `float8_e4m3fn` y un modulo de prediccion multi-token (MTP-1) para decodificacion especulativa. La condicion multimodal image-text-to-text indica que acepta entradas de imagen y texto. No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo base.

La cuantizacion se desarrollo en tres etapas documentadas en la model card: Stage 1 aplica GPTQ con descenso de coordenadas (3 pasadas, `--intra-actorder`, `--swiglu-w-balance`) sobre 1024 secuencias de 1024 tokens de calibracion multi-dominio; Stage 2 promueve las tres capas MoE con mayores valores atipicos a `W8A16-g128` mediante RCO con normalizacion de varianza; Stage 3 ejecuta QAD a escala completa (65 bins de cola KL) ajustando escalas de expertos `[E,N,G]`, escalas densas y RMSNorms durante 160 pasos, con `val_kl = 0,05336`, un 20,7% inferior al baseline v4 (`0,06727`). El artefacto resultante ocupa 43,4 GiB en disco (45,05 GiB reportados en la receta de AMD).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos en tareas agenticas.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Tool calling y function calling mediante `--enable-auto-tool-choice --tool-call-parser qwen4` en vLLM.
- Modo de razonamiento con `--reasoning-parser qwen4` (etiquetas think gestionadas por el parser).
- Decodificacion especulativa MTP-1 nativa, con 31 tensores `mtp.*` preservados y un 82% de aceptacion en posicion 0.
- Generacion de codigo y resolucion de problemas matematicos verificables (GSM8K offline 239/250, 95,6%).
- Soporte de contexto largo: configuracion recomendada de 131 072 tokens.
- Compatibilidad con GPUs de memoria unificada (AMD Strix Halo / XDNA2 NPU) documentada en la receta.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo procesa capturas de pantalla o imagenes adjuntas junto con texto y mantiene conversaciones multi-turno gracias a la ventana configurable de 131 072 tokens y al parser de tool calling, lo que permite integraciones con API de tickets y CRM.
- Agentes de navegacion o automatizacion sobre interfaces graficas: acepta imagenes como entrada y puede encadenar razonamiento y llamadas a herramientas; el modo de razonamiento qwen4 ayuda a planificar pasos consecutivos.
- Asistentes de documentacion tecnica con imagenes: interpretar diagramas, capturas de errores o tablas en informes y generar explicaciones textuales o resumenes estructurados.
- resolucion de problemas matematicos y de logica verificados con pruebas: el 95,6% en GSM8K (250 problemas, thinking off) lo hace apto para pipelines de evaluacion o tutores automaticos con verificacion externa de resultados.
- Generacion de codigo asistida en entornos con vLLM: el soporte de tool calling y reasoning parser permite integrar el modelo en flujos de CI/CD, revision de cambios o interpretacion de errores de compilacion.
- Despliegue en hardware de memoria unificada (AMD Strix Halo): la receta `docker/recipes/agent-venus-35b-gsq.yaml` permite servir el modelo con NPU XDNA2 activada, util para prototipado local de agentes con hasta 3,22 millones de tokens en KV cache.
- Evaluacion comparativa de cuantizaciones: el artefacto publica metricas de paridad con `libstrix` (KL de 0,01994 a 2k) que permiten usarlo como referencia en estudios de compresion de modelos MoE.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre vLLM V1 con WikiText-2 de retencion (depth=2048, con `<bos>`), GSM8K pareado codicioso con n=250 y thinking desactivado:

| Metrica | Valor |
|---|---|
| Validacion Stage-3 (1024 secuencias) | `val_kl = 0,05336` (-20,7% frente a v4 `0,06727`) |
| Paridad stock frente a `libstrix` @ 2k | `0,01994` (`p95 = 0,0763`, `93,29%` top-1, `top20_mass Δ = -0,0002`) |
| GSM8K offline (n=250) | `239/250 (95,6%)` |
| Decodificacion especulativa MTP-1 nativa | 31 tensores `mtp.*` preservados (`82%` de aceptacion en pos-0) |
| Rendimiento AMD Strix Halo (n=1/4/8), sin especulacion | 52,4 / 105,4 / 138,2 tok/s |
| Rendimiento AMD Strix Halo (n=1/4/8), MTP-1 activado | 69,7 / 131,3 / 171,6 tok/s (1,82 tok/step) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; en disco el artefacto ocupa 43,4 GiB (45,05 GiB reportados en la receta AMD), a los que hay que anadir la KV cache. Con la configuracion `--max-model-len 131072`, la receta AMD reporta 45,72 GiB de KV cache para 3,22 millones de tokens.
- GPUs recomendadas: no especificadas por el autor. La model card indica compatibilidad con NVIDIA Marlin y AMD ROCm en vLLM estandar, ademas de GPUs de memoria unificada.
- En GPU de consumo: no disponible; con un checkpoint cuantizado de mas de 43 GiB no cabe en tarjetas consumer habituales de 24 GB sin offload adicional no documentado.
- Opciones de despliegue: vLLM (comando documentado), AMD libstrix / XDNA2 NPU mediante la receta `docker/recipes/agent-venus-35b-gsq.yaml`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en AMD Strix Halo, 52,4 tok/s (n=1) sin especulacion y 69,7 tok/s (n=1) con MTP-1; en lote de 8, 138,2 y 171,6 tok/s respectivamente. No hay cifras para NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-GSQ-W4A16 | 35B (MoE, activos no disponibles) | 131 072 configurado | GSM8K 95,6% (n=250), `val_kl` 0,05336 | Apache 2.0 | Hugging Face + vLLM |
| inclusionAI/Agent-Venus-35BA3B (base sin cuantizar) | 35B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Baseline v4 GSQ-RCO | no disponible | no disponible | `val_kl = 0,06727` | no disponible | no disponible |
| Otros MoE de ~35B cuantizados a W4A16 | no disponible | no disponible | no disponible | no disponible | no disponible |

Unicos comparables documentados en la informacion proporcionada: el modelo base sin cuantizar y el baseline v4 de la propia receta de cuantizacion, un 20,7% peor en KL de validacion. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Recuento de parametros no verificado: la ficha de Hugging Face indica explicitamente que el recuento de parametros no ha sido verificado, por lo que el tamano de 35B procede del ID del modelo y no de un calculo sobre los pesos.
- Sesgos y riesgo de alucinacion: no hay documentacion publicada sobre sesgos ni tasas de alucinacion en la informacion disponible; el evaluacion GSM8K del 95,6% se realizo con thinking desactivado y n=250, una muestra limitada.
- Longitud de contexto: los 131 072 tokens corresponden a la configuracion de ejemplo de vLLM, no a una longitud maxima nativa verificada.
- Idiomas: no se especifican los idiomas soportados, lo que impide asegurar calidad en castellano u otros idiomas distintos del entrenamiento del modelo base.
- Es un artefacto de cuantizacion de un tercero (`asf0` sobre `inclusionAI/Agent-Venus-35BA3B`); la licencia Apache 2.0 del repositorio no exime de verificar las condiciones del modelo base y de las dependencias de descarga.
- Para uso en produccion es necesario validar la equivalencia numerica frente al modelo base: las metricas publicadas se centran en KL y GSM8K, sin evaluacion de tareas agenticas, vision ni tool calling.
- El soporte de XDNA2 NPU y `libstrix` depende de recetas externas al repositorio y no esta verificado en la informacion disponible.
- Se recomienda revisar el contenido de los ficheros del repositorio de 46,6 GB y ejecutar con `--trust-remote-code` solo tras auditar el codigo remoto, ya que el comando documentado lo requiere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Agent-Venus-35BA3B-GSQ-W4A16
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- No se han proporcionado enlaces adicionales (papers, repos, demos) en la informacion disponible.
