# 0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF es una coleccion de cuantizaciones GGUF de tercera generacion del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario 0xref. El modelo subyacente es una arquitectura hibrida que combina capas Mamba-2 (SSM) con capas Mixture-of-Experts (MoE), con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia pese al tamano del checkpoint.

La relevancia de esta release radica en que permite ejecutar un modelo de 30B en GPU consumer (RTX 3090/4090 de 24 GB, o incluso 16 GB con offload parcial de capas MoE a CPU) mediante llama.cpp estandar, sin forks personalizados. Las cuantizaciones se han generado con la herramienta FiskQ y se evaluan con divergencia KL frente al modelo original en cuatro dominios (FineWeb, WT2 out-of-distribution, codigo/matematicas y contexto largo), lo que permite elegir el nivel de cuantizacion en funcion del presupuesto de VRAM y la perdida de calidad tolerable.

El modelo esta orientado a generacion de texto conversacional, razonamiento y coding agentico, con soporte de tool calling y modo de pensamiento (thinking) segun los tags y el ejemplo de configuracion oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 (SSM) + Mixture-of-Experts (familia Nemotron H) |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3B (approx. segun nombre A3B) |
| Longitud de contexto | 32768 recomendado en 24 GB; 65536 soportado con cache cuantizada (q8_0) |
| Tipos de cuantizacion | Q5_0_XL (24,41 GB), Q5_0 (21,82 GB), IQ4_NL (18,53 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (tag del Hub: license:other) |
| Formato de pesos | GGUF (safetensors en el modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B) |

## Arquitectura y entrenamiento

El checkpoint base es un transformer hibrido que reemplaza una parte de las capas de atencion por capas Mamba-2 (state space model), combinadas con capas Mixture-of-Experts. Este diseno reduce el coste de atencion cuadratica en secuencias largas y habilita ventanas de contexto de 32-64K con memoria de cache notablemente menor que un transformer denso. El bloque MoE contiene 23 capas (denotadas por el offload de ejemplo en `blk.45/47/49/51.ffn_*_exps.weight`), con 3B parametros activos frente a los ~30B totales.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF, DPO u otras etapas de alineamiento en la informacion proporcionada. Las etiquetas de pensamiento (`think` tags) aparecen en la configuracion de sampling oficial (recomendacion de `--temp 1.0 --top-p 0.95` para evitar bucles de razonamiento), lo que indica un modo de razonamiento explicito.

Las cuantizaciones publicadas son "stock" GGUF, es decir, generadas para funcionar con llama.cpp sin modificaciones. La herramienta FiskQ (inspirada en ISTA-DASLab) se usa para producir y evaluar los tensores cuantizados.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (32K-64K tokens).
- Razonamiento explicito con etiquetas think, desactivable o controlable mediante sampling.
- Coding agentico y uso de herramientas (tags `agentic-coding`, `--jinja` para chat templates con tools).
- Razonamiento multi-paso y function calling (compatible con endpoints estandar de llama.cpp).
- Cuantizacion agresiva conservando calidad: IQ4_NL con KL medio 0,034 frente a Q5_0 con 0,020.
- Inferencia mixta GPU/CPU para offload de capas MoE en GPUs de 16 GB.
- Capacidades multimodales, de audio o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE: con Q5_0 en una RTX 4090 (24 GB) se ejecuta a 32K de contexto con `-fa on` y `--jinja`, permitiendo tool calling para editar ficheros, ejecutar tests o consultar repositorios desde el editor.
- Agentes autonomos de CI/CD: el modelo puede planificar y ejecutar pasos multi-paso (leer logs, proponer parches, invocar herramientas) gracias a su soporte de function calling y a la ventana de 32K tokens.
- Razonamiento sobre documentacion larga: con IQ4_NL y 64K de contexto (`-ctk q8_0 -ctv q8_0`) se pueden resumir o consultar manuales tecnicos extensos en una GPU de 24 GB.
- Servidor local de chat en estacion de trabajo: `llama-server` con el GGUF Q5_0 expone una API compatible con OpenAI, apta para prototipos internos sin enviar datos a terceros.
- Despliegue en portatiles o Mac: Q5_0_XL (24,41 GB) cabe en un Mac con 36+ GB de memoria unificada, manteniendo calidad casi sin perdida (KL 0,0168).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `kl_summary.json` y la curva Pareto, util para equipos que quieran reproducir el analisis de calidad por tamano antes de desplegar.
- Fine-tuning ligero o destilacion de prompts: el modelo base safetensors permite ajuste fino, y estas cuantizaciones sirven para validar el comportamiento post-ajuste en inferencia.

## Benchmarks y rendimiento

Se publican metricas de divergencia KL frente al modelo original (menor es mejor):

| Cuantizacion | Tamano | FineWeb KL | WT2 OOD KL | Code+Math KL | LongCtx KL | Mean KL |
|---|---:|---:|---:|---:|---:|---:|
| Q5_0_XL | 24,41 GB | 0,02306 | 0,02776 | 0,01400 | 0,01494 | 0,01675 |
| Q5_0 | 21,82 GB | 0,02785 | 0,03519 | 0,01439 | 0,01861 | 0,02029 |
| IQ4_NL | 18,52 GB | 0,05026 | 0,05832 | 0,02188 | 0,03049 | 0,03405 |

Throughput reportado en el ejemplo de offload (RTX 5070 Ti/4080/5080 con IQ4_NL y 4 capas MoE en CPU): 115+ tok/s frente a 17 tok/s con paginacion WDDM.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q5_0_XL ~25-27 GB (GPU de 32 GB o Mac con 36+ GB); Q5_0 ~22-24 GB; IQ4_NL ~19-21 GB (para 32K-64K de contexto, con cache KV cuantizada q8_0).
- GPUs recomendadas: RTX 3090/4090 (24 GB) con Q5_0; RTX 5070 Ti/4080/5080 (16 GB) con IQ4_NL + offload de 4 capas MoE a CPU; A100/H100 para despliegues de mayor concurrencia.
- Caben en consumer GPU: si, en tarjetas de 16 GB o superiores aplicando las recetas del autor; 16 GB requiere offload parcial.
- Despliegue: `llama-server` / `llama.cpp` (soporte nativo GGUF, `-fa on`, `--jinja`); teoricamente compatible con cualquier runtime que consuma GGUF (Ollama, LM Studio) aunque solo llama.cpp esta validado en la model card.
- Latencia/throughput: ~115+ tok/s en 16 GB con IQ4_NL y offload parcial; no disponible para Q5_0 en 24 GB.
- Almacenamiento: el repo ocupa 180,8 GB en total; descargar solo el fichero seleccionado (18-25 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-FiskQ (esta ficha) | ~31,6B | ~3B | 32K-64K | GGUF (Q5_0_XL, Q5_0, IQ4_NL) | OpenMDW-1.1 | Hugging Face, 36k+ descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | ~31,6B | ~3B | 32K-64K | safetensors | OpenMDW-1.1 | Hugging Face (oficial) |
| Modelos MoE 30B con 3B activos (p. ej. Qwen3-30B-A3B) | ~30B | ~3B | Variable | safetensors + GGUF de terceros | Apache 2.0 / otras | no disponible (no consta en la informacion) |

La comparativa formal con otras cuantizaciones o modelos similares se limita al checkpoint base y a los tres niveles FiskQ publicados, al no aportar la model card datos de terceros.

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 es un licencia custom; es necesario revisar sus terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- No se informa sobre la composicion del dataset de entrenamiento, por lo que sesgos y riesgos de alucinacion quedan sin documentar.
- El modo de razonamiento requiere ajuste de sampling: la propia model card advierte de bucles si no se usa `--temp 1.0 --top-p 0.95 --top-k 0`.
- El offload parcial de capas MoE a CPU degrada el rendimiento; no se recomienda para cargas concurrentes.
- Las cuantizaciones IQ4_NL introducen perdida perceptible (KL 0,034); si la aplicacion es sensible (razonamiento matematico o codigo critico), preferir Q5_0 o Q5_0_XL.
- El modelo es solo texto; no hay capacidades de vision, audio ni multimodal.
- La cuantizacion no garantiza comportamiento identico al checkpoint base en contextos muy largos; los datos LongCtx KL muestran mayor desviacion en IQ4_NL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Herramienta FiskQ: https://github.com/daboisadasd/fiskq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Perfil de referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab
- Fichero de evaluacion KL: `kl_summary.json` (en el repositorio)
- Curva Pareto de tamano/calidad: `assets/pareto_curve.png` (en el repositorio)
- Contacto del autor: `x_ref` en Discord (segun la model card)
