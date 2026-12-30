# asf0/LFM2.5-24B-A2B-GSQ-W4A16

## Resumen

LFM2.5-24B-A2B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo LiquidAI/LFM2.5-24B-A2B, publicada por el usuario asf0 el 25 de diciembre de 2026. El modelo base es un transformer hibrido de 40 capas que combina convolucion corta y atencion, con arquitectura MoE de 64 expertos enrutados, disenado por Liquid AI para generacion de texto.

El problema que resuelve esta ficha concreta es el de llevar un modelo MoE de gran tamano a hardware de consumo y a GPUs unificadas sin necesidad de kernels personalizados. El autor aplica un esquema propio llamado GSQ-RCO v4.5 en formato `compressed-tensors` `pack-quantized`, con los expertos enrutados en W4A16-g32 y el backbone denso en W8A16-g128, dejando el repositorio en 45,6 GB y los pesos operativos en 14,8 GiB en disco. El resultado arranca de serie en vLLM upstream sobre NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada.

Es relevante ahora porque demuestra una ruta de cuantizacion mixta con verificacion cuantitativa de degradacion (KLD y GSM8K emparejado) que permite servir un MoE con ventana de 131072 tokens en un AMD Strix Halo, con throughput medido y sin operadores a medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 40 capas (convolucion corta + atencion) con MoE de 64 expertos enrutados |
| Parametros totales | 24B (segun denominacion del modelo base); recuento de parametros sin verificar |
| Parametros activos | 2B (segun denominacion A2B del modelo base); no disponible como dato verificado |
| Longitud de contexto | 131072 tokens (`--max-model-len 131072` en el ejemplo de despliegue) |
| Tipos de cuantizacion | W4A16-g32 en expertos enrutados, W8A16-g128 en backbone denso; formato `compressed-tensors` `pack-quantized` |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato `compressed-tensors` `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 40 capas que alterna convolucion corta y atencion, con 64 expertos enrutados. La cuantizacion se realiza en tres etapas segun la model card: primero un GPTQ con calibracion de 512 secuencias de 1024 tokens, `--intra-actorder`, `--cd-passes 3` y `--swiglu-w-balance`; despues una normalizacion de varianza (RCO) que promueve las seis capas MoE con mayores valores atipicos a W8A16-g128; por ultimo un ajuste QAD de 160 pasos sobre escalas de expertos `[E,N,G]`, escalas densas y RMSNorms, con un objetivo de cola KL de 65 bins, alcanzando un `val_kl` de 0,05184.

La verificacion se hizo en vLLM V1 con WikiText-2 reservado a profundidad 2048, GSM8K emparejado con n=250 y modo thinking desactivado. No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matematicas: evaluado en GSM8K con 179/250 aciertos en modo sin etiquetas think y 194/250 con etiquetas think.
- Modo thinking, que se puede desactivar mediante `--strip-think`.
- Soporte de contexto largo hasta 131072 tokens.
- Compatibilidad con vLLM upstream en NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada, sin operadores ni kernels personalizados.
- Decodificacion especulativa DSpark en el entorno libstrix.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso en agentes: no disponible como dato explicito en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131072 tokens de contexto, lo que permite mantener historiales largos e instrucciones de negocio extensas sin truncado.
- Generacion de codigo y asistencia tecnica: al ser un modelo de generacion de texto con modo thinking desactivable, puede usarse en tareas de autocompletado y explicacion de codigo con latencia controlada; el soporte de tool calling no esta documentado.
- Procesamiento de documentos largos: el contexto de 131072 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o expedientes completos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU unificada: con 14,8 GiB de pesos en disco y soporte de ROCm, es adecuado para servir inferencia local en equipos AMD Strix Halo con 81,2 GiB de KV cache y 5,31 millones de tokens disponibles.
- Inferencia de alto rendimiento en servidores: en vLLM con Marlin, el formato `pack-quantized` reduce el coste de memoria del MoE sin requerir kernels propios, lo que facilita integraciones en pipelines existentes.
- Evaluacion comparativa de cuantizaciones: los datos de KLD sobre WikiText-2 y GSM8K emparejado permiten usar este checkpoint como referencia para medir la degradacion de otras cuantizaciones del mismo modelo base.
- Generacion aumentada por recuperacion (RAG) a escala: la ventana larga combinada con un MoE de 2B activos permite insertar muchos fragmentos recuperados manteniendo un coste de computo relativamente bajo por token.

## Benchmarks y rendimiento

Evaluados en vLLM V1 sobre WikiText-2 reservado, `depth=2048` con BOS, y GSM8K emparejado con n=250 y thinking desactivado:

| Metrica | Valor |
|---|---|
| `libstrix` BOS-KLD @ 2k | 0,06759 (p95 = 0,2424, 88,76 % top-1, top20_mass Δ = -0,0024) |
| Stock vLLM BOS-KLD @ 2k (`STRIX_DISABLE=all`) | 0,07219 (p95 = 0,2468, 88,25 % top-1, top20_mass Δ = -0,0032) |
| GSM8K emparejado (n=250, `--strip-think`) | 179/250 frente a 183/250 de BF16, McNemar p = 0,6835 (PASS) |
| GSM8K emparejado (n=250, raw) | 194/250 |

Rendimiento medido en AMD Strix Halo con libstrix y decodificacion especulativa DSpark:

| Escenario | Valor |
|---|---|
| Decodificacion especulativa DSpark, n=1 | 70,3 tok/s (3,18 tok/step) |
| Decodificacion especulativa DSpark, n=4 | 125,2 tok/s |
| Prefill sin especulacion | 5,8-6,2k tok/s |
| Pesos en memoria | 16,08 GiB |
| KV cache | 81,2 GiB / 5,31M tokens |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en el recetario de Strix Halo ocupan 16,08 GiB en memoria; el repositorio en disco ocupa 45,6 GB, por lo que el espacio en disco necesario supera la VRAM.
- GPU recomendadas: NVIDIA con soporte Marlin, AMD ROCm y GPUs de memoria unificada. No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible como dato explicito; el consumo de 16,08 GiB en memoria es compatible con GPUs de 24 GB, pero no esta verificado en la documentacion.
- Opciones de despliegue: vLLM upstream mediante `vllm serve asf0/LFM2.5-24B-A2B-GSQ-W4A16 --max-model-len 131072`, con soporte para NVIDIA Marlin y AMD ROCm; recetario Docker `docker/recipes/lfm2.5-24b-gsq-ds.yaml` y `smoke.py` en el entorno libstrix. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70,3 tok/s con n=1 y 125,2 tok/s con n=4 usando decodificacion especulativa DSpark en Strix Halo; prefill de 5,8-6,2k tok/s.
- Memoria KV: 81,2 GiB para 5,31 millones de tokens en el recetario citado, lo que implica contexto largo con un consumo de memoria elevado en GPUs discretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-GSQ-W4A16 | 24B / 2B (segun denominacion) | 131072 | W4A16-g32 + W8A16-g128 | other | Hugging Face, 128 descargas |
| LiquidAI/LFM2.5-24B-A2B | 24B / 2B (segun denominacion) | no disponible | BF16 de referencia | no disponible | Hugging Face, modelo base |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion disponible es el modelo base sin cuantizar. Frente a el, el checkpoint cuantizado reporta 179/250 en GSM8K sin etiquetas think frente a 183/250 en BF16 (p = 0,6835), lo que indica una degradacion no estadisticamente significativa en esa evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; no se documenta una evaluacion especifica de fidelidad o alucinacion.
- Limitaciones de contexto o idioma: la ventana es de 131072 tokens, pero los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia es `other`, heredada del modelo base; no se especifican en la ficha los terminos exactos, por lo que debe revisarse la licencia de LiquidAI/LFM2.5-24B-A2B antes de cualquier uso comercial.
- El recuento de parametros totales y activos es el indicado en la denominacion del modelo y no esta verificado.
- La cuantizacion es de tipo post-entrenamiento con ajuste QAD de 160 pasos, lo que puede afectar a tareas distintas de las evaluadas (solo se reportan KLD sobre WikiText-2 y GSM8K).
- El soporte de tool calling, function calling y uso en agentes no esta documentado en la informacion disponible; validar antes de disenar flujos de agentes.
- Los resultados de rendimiento proceden de un entorno concreto (AMD Strix Halo con libstrix y decodificacion especulativa DSpark); no son extrapolables a GPUs discretas NVIDIA o AMD sin medir.
- El checkpoint tiene 128 descargas y 0 likes en el momento de la consulta, lo que limita el historial de validacion por parte de la comunidad.
- Necesita vLLM upstream con soporte `compressed-tensors`; otros runtimes (llama.cpp, Ollama, TGI) no estan confirmados.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/asf0/LFM2.5-24B-A2B-GSQ-W4A16
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
