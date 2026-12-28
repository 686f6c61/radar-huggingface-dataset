# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE es un kit de integracion para el modelo Mistral NemoChonk Nano 95B, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral. El checkpoint base dispone de 95,2 mil millones de parametros totales, de los que utiliza aproximadamente 6,7 mil millones por token, y acepta entrada de texto e imagen con una ventana de contexto de 1.048.576 tokens. La versión que nos ocupa, publicada por abliter8-ai, aplica cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 3,15 bits por peso (bpw) con una asignación de tasas mixtas de alta fidelidad.

Este repositorio no es un modelo independiente, sino un kit de integracion Hyperflare / `b12x`: incluye los shards FITQ 2.0 en formato safetensors con layout EXL3, la librería de kernels CUDA compilada para arquitecturas `sm_80..sm_121a`, parches de integración, un overlay BF16 del cabezal MTP propietario `s125` y una LoRA de rango 3 separada. Para servir el modelo con un único comando en GPU, el autor remite al pack `-BASALT` correspondiente.

La relevancia del modelo reside en su combinación de arquitectura hibrida Mamba-2 con atención DSA mediante 512 expertos enroutados por capa, contexto de más de un millón de tokens, capacidades multimodales de imagen y texto, y una cuantizacion de 3,15 bpw que, según el autor, supera a un control EXL3 a 3,16 bpw en perplejidad (1,5882 frente a 1,5896) y divergencia KL media (0,02574 frente a 0,02707).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Mamba-2 + DSA (40 bloques) con 512 expertos por capa y 1 experto compartido; selección de 10 expertos por token |
| Parametros totales | 95,2 mil millones |
| Parametros activos | Aproximadamente 6,7 mil millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 trellis a 3,1452 bpw (asignación mixta de tasas de alta fidelidad); layout compatible con EXL3 |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta generica `other`) |
| Formato de pesos | Safetensors (16 archivos grandes, 39,75 GiB; 41 archivos en total) + kernels CUDA `.so` + parches de integración + overlay BF16 `mtp-s125-bf16-overlay.safetensors` (147,04 MiB) |

## Arquitectura y entrenamiento

El modelo base, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, es una arquitectura hibrida de 40 bloques que combina Mamba-2 con atención DSA (Deep Sparse Attention) y una capa MoE con 512 expertos enroutados por capa, de los que se seleccionan 10 por token más 1 experto compartido. La ventana de contexto alcanza 1.048.576 tokens y la entrada es multimodal (texto e imagen). El checkpoint original de Mistral incluye un cabezal de prediccion multi-token (MTP) propio que redacta 3 tokens por adelantado.

Este repositorio no entrena el modelo desde cero: cuanta un checkpoint ya entrenado mediante FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con una asignación mixta de tasas que resulta en 3,1452 bpw. Según el autor, esta asignación supera al control EXL3 a 3,16 bpw en perplejidad (1,5882 frente a 1,5896), en KLD mediana (0,00406 frente a 0,00414, un -1,9%) y en KLD media (0,02574 frente a 0,02707). Además, el autor ha entrenado su propio cabezal MTP `s125`, que redacta hasta 5 tokens, y lo distribuye como overlay BF16 (147,04 MiB). También existe un drafter alternativo opcional (DFlash2) y una copia EXL3 de 8 bits del mismo.

## Capacidades

- Generacion multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generacion de texto conversacional con contexto muy largo (1.048.576 tokens).
- Razonamiento con decodificacion especulativa acelerada por cabezal MTP (`s125`, hasta 5 tokens por ronda; en la ficha del autor se reporta un MTP-2 del 56,96% con 2,14 tokens por ronda).
- Cuantizacion de alta fidelidad a 3,15 bpw mediante trellis con asignación mixta de tasas.
- Integracion Hyperflare / FlashInfer `b12x`: kernels CUDA compilados para `sm_80..sm_121a`, parches de integración y LoRA de rango 3 separada.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Mode de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Atencion al cliente automatizada sobre documentacion extensa: gracias a la ventana de 1.048.576 tokens, el modelo puede mantener conversaciones multi-turno con grandes volúmenes de contexto como manuals o contratos.
- Analisis de imagenes con descripcion y preguntas: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o fotografías junto con texto.
- Servicio de inferencia en GPUs de consumo con cuantizacion agresiva: los 3,15 bpw reducen el peso del modelo a unos 42,5 GB, lo que permite desplegarlo en estaciones de trabajo con 48 GB o en GPUs como RTX 5070 Ti o GB10 con kernels optimizados (se reportan 1.283,0 GB/s en 5070 Ti y 495,9 GB/s en Spark GB10).
- Generacion aumentada con recuperacion (RAG) sobre corpus grandes: el contexto de un millón de tokens evita trocear demasiado la información en pipelines de búsqueda y respuesta.
- Aceleracion de inferencia en producción con decodificacion especulativa: el cabezal MTP `s125` (hasta 5 tokens) permite lograr throughputs de 176,3 tokens/s con batch 16 y 1.543 pp/s en pruebas de STRATA del autor.
- Evaluación de estrategias de cuantizacion: el paquete incluye el control EXL3 a 3,16 bpw, útil para comparar perplejidad y KLD entre técnicas.
- Despliegue de agentes o pipelines de investigación que requieran contexto largo y multimodalidad, aunque el soporte de tool calling no está confirmado en la información disponible.

## Benchmarks y rendimiento

La ficha del autor y la información disponible recogen la siguiente tabla elaborada por el editor a partir de los datos reportados:

| Metrica | FITQ 2.0 3,15 bpw | EXL3 3,16 bpw (control) |
|---|---|---|
| Perplejidad (PPL) | 1,5882 | 1,5896 |
| KLD mediana | 0,00406 | 0,00414 |
| KLD media | 0,02574 | 0,02707 |
| MTP-2 | 56,96% (2,14 tok/ronda) | No disponible |
| s125 max diff | 0,0 | No disponible |

Evaluaciones adicionales reportadas por el autor: STRATA uniforme 4K 82,5% (33/40), Crucible/.faf 95,0%, STRATA-HIP 82,5% (33/40), H2H 95,1% (38/40), Crucible Wave32 y `.faf` puro 95,0% (38/40) con 32K NIAH PASS. En GPUs de consumo se reporta 33,9 / 37,3 STRATA; en Radeon 8060S (STRATA-HIP) 33,9/37,3 tok/s reales; con FITQ 2 `.faf` puro 52,5/81,0 tok/s y en batch 16 176,3 tok/s con 1.543 pp/s.

No se han publicado resultados de benchmarks estandar del tipo MMLU, HumanEval o GSM8K en la información disponible. El autor advierte ademas que no hay ejecuciones registradas de este repositorio en su propio registro, por lo que las cifras proceden de una revisión anterior de la model card.

## Requisitos de hardware

- Tamano del repositorio: 42,7 GB (39,75 GiB) en 41 archivos, 16 de ellos grandes. No se debe confundir con el tama no de los pesos individuales; la ficha del autor indica que el alcance del recuento de parametros no esta verificado.
- VRAM estimada: no disponible de forma explicita; el kit FITQ 2.0 a 3,15 bpw se describe como descargable en GPU de consumo y estaciones de trabajo.
- GPUs recomendadas por el autor: NVIDIA Blackwell (los kernels cubren `sm_80..sm_121a`), RTX 5070 Ti (1.283,0 GB/s reportados), Spark GB10 (495,9 GB/s), Radeon 8060S con STRATA-HIP (33,9/37,3 tok/s).
- Opciones de despliegue: el repositorio es un kit de integracion Hyperflare / FlashInfer `b12x` que incluye librería CUDA `.so` compilada y parches de integración. Para despliegue con un solo comando en GPU, el autor recomienda el pack `-BASALT` correspondiente. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: se reportan 176,3 tok/s en batch 16, 1.543 pp/s, y entre 33,9 y 81,0 tok/s según configuración y GPU (ver benchmarks).
- Requisitos logicos: la librería se declara como `fitq2`; el README mentiona que hay que leer `AGENTS.md` antes de la instalación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE (este) | 95,2B totales / ~6,7B activos | 1.048.576 | `mistral-5-ecosystem-open-weight-license` | FITQ 2.0 3,1452 bpw, kit Hyperflare/b12x |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B totales / ~6,7B activos | 1.048.576 | Misma licencia | Checkpoint original sin cuantizar |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw` | 95,2B totales / ~6,7B activos | 1.048.576 | Misma familia | Variante EXL3 a 8 bpw, mas grande y mas fiel |
| `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` | No disponible | No disponible | No disponible | Drafter opcional |

No se dispone de comparaciones directas frente a modelos de la misma categoria (como posibles alternativas MoE de Mistral u otros proveedores) en la información proporcionada.

## Limitaciones y advertencias

- La ficha del autor advierte que no hay ejecuciones registradas de este repositorio en su propio registro: las cifras de benchmark provienen de una revisión anterior de la model card y no se han vuelto a medir.
- El paquete es un kit de integracion Hyperflare / `b12x`, no un modelo `.flare` autocontenido ni un servidor listo para usar; para servir en GPU con un solo comando hay que usar el pack `-BASALT` correspondiente.
- La librería `fitq2` y los kernels CUDA requieren compilacion y arquitecturas de GPU compatibles (`sm_80..sm_121a`); la compatibilidad con stacks conocidos (vLLM, llama.cpp, Ollama, TGI) no esta documentada en la información disponible.
- La licencia `mistral-5-ecosystem-open-weight-license` condiciona el uso comercial: hay que revisar el enlace de licencia del modelo base antes de desplegar en producción.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado por el autor en la información disponible; extremar precauciones en aplicaciones donde la exactitud de las respuestas sea crítica.
- Para contextos de más de un millón de tokens se recomienda validar la degradación con pruebas NIAH o similares; el autor reporta NIAH PASS a 32K en la variante `.faf`, pero no a la longitud maxima.
- El cuantizado a 3,15 bpw introduce loss de fidelidad frente al modelo original; el propio autor reporta diferencias de perplejidad y KLD small pero no nulas.
- El uso del overlay MTP `s125` requiere un motor que lo soporte para aprovechar su velocidad; sin el, el rendimiento dependera del cabezal MTP nativo (3 tokens) o de un drafter externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Revision actual del repositorio: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE/tree/2dfffa3db548af3e4a3092f9f83a5a58b9ec0d15
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Arbol del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Coleccion FITQ2 · Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Overlay MTP s125: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE/blob/2dfffa3db548af3e4a3092f9f83a5a58b9ec0d15/mtp-s125-bf16-overlay.safetensors
- Script de entrenamiento del cabezal MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Fichero `card.json`: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE/blob/main/card.json
- Instrucciones de agentes (`AGENTS.md`): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE/blob/main/AGENTS.md
- Miniatura de la model card: https://artifacts.abliter8.ai/a8-github/fitq2-card-nemochonk.png
