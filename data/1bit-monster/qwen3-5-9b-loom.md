# 1bit-MONSTER/qwen3.5-9b-loom

## Resumen

`1bit-MONSTER/qwen3.5-9b-loom` es un paquete de despliegue para el motor Loom (ecosistema HRX/ROCm) construido sobre el checkpoint GGUF `Qwen3.5-9B-Q5_K_M.gguf` de Qwen3.5-9B, publicado por Unsloth. No es un modelo nuevo: es un empaquetado optimizado (programas `.loom` y un `model.json`) del GGUF sin modificar, generado en un AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el flujo de trabajo loom-skills. Incluye decodificacion especulativa DFlash con un drafter derivado del mismo checkpoint base.

Su relevancia es de infraestructura mas que de modelado: documenta una seleccion de cuantizacion guiada por una barra objetiva de fidelidad (95 % de coincidencia en el top-1 frente a la referencia BF16, medida con `llama-perplexity --kl-divergence` sobre wikitext-2-raw) y publica mediciones reproducibles de rendimiento frente a llama.cpp ROCm en el mismo hardware. El paquete resultante es multimodal (pipeline `image-text-to-text`) y esta distribuido con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.5-9B; no se detalla en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; se miden escenarios de prefill y decode hasta 32k tokens |
| Tipos de cuantizacion | GGUF: BF16, Q8_0, Q6_K, Q5_K_M (paquete de esta ficha), UD-Q4_K_XL, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato `.loom` para el motor Loom) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de empaquetado y validacion de la cuantizacion: se parte de `unsloth/Qwen3.5-9B-GGUF` en BF16 (17,92 GB, PPL 9,1043 ± 0,37701) como referencia de logits y se mide la divergencia KL media y la coincidencia de token top-1 de cada cuantizacion sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU con `-ngl 0 -t 4`.

La regla de seleccion aplicada es "la cuantizacion medida mas pequena que supera el 95 % de coincidencia top-1". Con los datos publicados, Q5_K_M alcanza 95,81 ± 0,31 % (KLD 0,0126) y UD-Q4_K_XL se queda en 94,90 ± 0,34 % (KLD 0,0160), por debajo de la barra; Q3_K_M cae a 88,87 ± 0,49 %. El paquete incorpora ademas decodificacion especulativa DFlash con profundidad 3, usando un drafter derivado del mismo checkpoint base.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con `/v1/chat/completions`.
- Modo de razonamiento opcional, controlable mediante `chat_template_kwargs` (`enable_thinking`); en el ejemplo de la model card se desactiva.
- Capacidades de vision e imagen-texto, segun el pipeline declarado `image-text-to-text` y la etiqueta `vision`.
- Decodificacion especulativa integrada (DFlash, profundidad 3) para acelerar la generacion en el motor Loom.
- Servicio concurrente: se miden escenarios de 4 streams en paralelo.
- Contexto largo: se reportan mediciones de decode tras prompts de ~2k y ~32k tokens, y prefill de documentos de hasta 32k.
- Soporte de tool calling, agentes y multilingueismo: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta generado y medido especificamente para el Ryzen AI Max+ 395 (gfx1151), con un preset `chat` listo para servir mediante `loom-serve`, lo que evita ajustar manualmente flags de offload y contexto.
- Asistentes conversacionales con razonamiento conmutable: el control `enable_thinking` permite activar o desactivar el modo de razonamiento por peticion, util para alternar entre respuestas rapidas y analisis mas profundo en el mismo servicio.
- Procesamiento de documentos largos: con prefill medido de ~1.300-1.570 tok/s hasta 32k tokens, es adecuado para resumir o consultar documentos extensos en local sin depender de la nube.
- Servicio multiusuario ligero: los 134,9 tok/s agregados en 4 streams permiten atender varias sesiones concurrentes en una unica maquina con GPU integrada.
- Evaluacion de cuantizaciones en pipelines de investigacion: la tabla de KLD y coincidencia top-1 frente a BF16 sirve como metodologia reproducible para decidir que cuantizacion desplegar segun la tolerancia a perdida de fidelidad.
- Despliegue multimodal en el borde: al declarar pipeline `image-text-to-text`, el paquete puede servir cargas de imagen y texto en un entorno local con memoria unificada.
- Integracion en herramientas de desarrollo: el endpoint HTTP compatible con la API de chat de OpenAI permite conectarlo a clientes y frameworks existentes sin adaptadores propios.

## Benchmarks y rendimiento

Rendimiento medido en el paquete Q5_K_M (2026-12-16, loom-benchmark `perf.py`, Ryzen AI Max+ 395, hrx-loom 0.3.0, preset `chat`):

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q5_K_M (esta ficha) | drafted (DFlash, profundidad 3) | 49,88 | 47,26 | 1546,6 | 1569,1 |
| Q5_K_M (esta ficha) | undrafted (draft_depth 0) | 34,48 | 29,90 | 1608,2 | 1565,1 |
| UD-Q4_K_XL (paquete anterior) | drafted | 55,91 | 49,86 | 1503,1 | 1544,1 |
| UD-Q4_K_XL (paquete anterior) | undrafted | 34,85 | 34,68 | 1399,7 | 1370,1 |

Comparativa Loom frente a llama.cpp ROCm (b1395) medida sobre el paquete anterior UD-Q4_K_XL, no re-medida en Q5_K_M:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 36,1 | 58,3 | +61 % |
| Decode tok/s, contexto 2k | 34,2 | 53,2 | +56 % |
| Decode tok/s, contexto 32k | 29,9 | 43,2 | +44 % |
| Prefill tok/s, documento 1k | 998,3 | 1494,5 | +50 % |
| Prefill tok/s, documento 8k | 989,6 | 1516,5 | +53 % |
| Prefill tok/s, documento 32k | 811,5 | 1309,5 | +61 % |
| 4 streams, decode agregado tok/s | 111,3 | 134,9 | +21 % |

Fidelidad de cuantizacion frente a BF16 (16 ventanas x 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3.5-9B-BF16.gguf (referencia) | 17,92 GB | 0,0000 | 100,00 % |
| Qwen3.5-9B-Q8_0.gguf | 9,53 GB | 0,0014 | 98,68 ± 0,18 % |
| Qwen3.5-9B-Q6_K.gguf | 7,46 GB | 0,0077 | 96,52 ± 0,29 % |
| Qwen3.5-9B-Q5_K_M.gguf (esta ficha) | 6,58 GB | 0,0126 | 95,81 ± 0,31 % |
| Qwen3.5-9B-UD-Q4_K_XL.gguf | 5,97 GB | 0,0160 | 94,90 ± 0,34 % |
| Qwen3.5-9B-Q3_K_M.gguf | 4,67 GB | 0,0737 | 88,87 ± 0,49 % |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso del paquete Q5_K_M: 6,58 GB en disco; el BF16 de referencia ocupa 17,92 GB.
- VRAM/memoria necesaria para inferencia: no disponible como cifra explicita; por el tamano del GGUF, el paquete Q5_K_M cabe en GPUs con 8 GB o mas de memoria, y las cuantizaciones Q4_K_XL (5,97 GB) y Q3_K_M (4,67 GB) en GPUs de 6-8 GB.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; las mediciones se hicieron con `--device=amdgpu://`.
- Compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090): no disponible; el paquete y sus mediciones son especificos del ecosistema ROCm/Loom.
- Opciones de despliegue: `loom-serve` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch`), con flags `--pool_backing=fixed` y `completion_spin_ns=4294967295` para espera activa. El GGUF subyacente es compatible con llama.cpp, pero el rendimiento publicado corresponde a Loom.
- Latencia y throughput: decode de 34,48 tok/s sin drafting y 49,88 tok/s con DFlash profundidad 3 (prompt corto); prefill de ~1.550-1.570 tok/s en documentos de 1k-2k tokens; 134,9 tok/s agregados en 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3.5-9b-loom (Q5_K_M) | 9B | no disponible (medido hasta 32k) | 49,88 tok/s decode con DFlash; 95,81 % top-1 vs BF16 | Apache 2.0 | Hugging Face, formato `.loom` + GGUF |
| unsloth/Qwen3.5-9B-GGUF (Q5_K_M) | 9B | no disponible | Mismo checkpoint sin empaquetar; sin mediciones Loom | Apache 2.0 (heredada) | Hugging Face, GGUF |
| Qwen3.5-9B-UD-Q4_K_XL (paquete anterior) | 9B | no disponible | 55,91 tok/s decode con drafting; 94,90 % top-1 (bajo la barra del 95 %) | Apache 2.0 | Hugging Face, GGUF |

La comparativa se limita a variantes del mismo checkpoint base; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta optimizado y medido exclusivamente para AMD Strix Halo (gfx1151) con el motor Loom; el rendimiento en otras GPUs o con llama.cpp no esta documentado para esta version.
- La comparativa frente a llama.cpp se realizo sobre el paquete anterior UD-Q4_K_XL, no sobre el Q5_K_M de esta ficha, y con decisiones de drafting distintas en cada motor (DFlash en Loom, sin drafting en llama.cpp), lo que favorece a Loom en las filas de un solo stream.
- Las mediciones son la mediana de una sola sesion; no se reporta variabilidad ni repeticiones para las cifras de rendimiento.
- El paquete Q5_K_M tiene peor throughput que el Q4_K_XL anterior (49,88 frente a 55,91 tok/s con drafting) a cambio de mayor fidelidad; es un compromiso explicito, no una mejora de velocidad.
- La cuantizacion Q3_K_M pierde un 11 % de coincidencia top-1 frente a BF16 y no deberia usarse en tareas sensibles a fidelidad.
- Riesgo de alucinacion, sesgos conocidos y limitaciones idiomaticas del modelo base: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter proceden de unsloth/Qwen3.5-9B-GGUF; conviene verificar las condiciones de ese repositorio antes de redistribuir.
- El numero de descargas (163) y likes (0) indica un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-9b-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
