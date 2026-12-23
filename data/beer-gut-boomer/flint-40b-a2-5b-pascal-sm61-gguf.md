# Beer-Gut-Boomer/Flint-40B-A2.5B-Pascal-sm61-GGUF

## Resumen
Flint-40B-A2.5B-Pascal-sm61-GGUF es una cuantizacion GGUF del modelo base `dima6312/Flint-40B-A2.5B-abliterated`, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". El objetivo no es crear un modelo nuevo, sino producir pesos GGUF de alta fidelidad optimizados especificamente para GPUs NVIDIA Pascal (`sm_61`: GT 1030, GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000) y hosts x86 antiguos con AVX1/F16C.

El modelo base tiene 40 000 millones de parametros totales con 2 500 millones activos (arquitectura MoE, segun la nomenclatura "40B-A2.5B"), y esta marcado como "abliterated", es decir, con las capas de rechazo eliminadas mediante un proceso de abliteracion. La cuantizacion se distribuye en dos ficheros (`Q4_K` de 21,07 GiB y `Q6_K` de 30,61 GiB) con licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta un flujo de cuantizacion orientado a hardware antiguo, con tecnicas de QAT-LoRA, calibracion imatrix en BF16 y uso de instrucciones `dp4a` (INT8x4) para acelerar la inferencia en Pascal, un segmento que normalmente queda fuera de las optimizaciones modernas de la industria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura 40B-A2.5B; no detallada en la model card) |
| Parametros totales | 40 000 millones (segun el nombre del modelo; no verificado) |
| Parametros activos | 2 500 millones (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (21,07 GiB), Q6_K (30,61 GiB); el proceso menciona tambien Q8_0, Q4_1 y F32 para tensores sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos base); el tooling de Pascal Factory es AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 (estandar upstream, sin formatos propietarios) |

## Arquitectura y entrenamiento
La model card no describe en detalle la arquitectura del modelo base, mas alla de que se trata de un modelo MoE de 40B parametros totales con 2,5B activos. El proceso de cuantizacion documentado por el autor consta de cuatro etapas:

1. **Upcast sin perdida a BF16 master**: descompresion de pesos NVFP4/MXFP4/FP8 usando escalas en FP64 (`double`) con `NVIDIA_TF32_OVERRIDE=0` y `allow_tf32=False`, evitando exponentes de 5 bits en F16.
2. **Adaptacion QAT-LoRA con STE `fake-Q4_K`**: LoRA con Straight-Through Estimator que inyecta ruido de cuantizacion grupo-32 durante 40-64 pasos de SFT sobre datos de codigo y razonamiento, fusionado en FP64 sobre el master BF16. Si no hay VRAM suficiente, se omite y se usa solo imatrix en BF16.
3. **Calibracion `llama-imatrix` en BF16**: calibracion sobre un corpus de tres dominios (codigo, Python y general) usando el master sin cuantizar.
4. **Cuantizacion lineal single-pass para `sm_61`**: cuantizadores de ancho de bit par (`Q4_K`, `Q6_K`, `Q8_0`), con fallback a `Q4_1`/`Q8_0` cuando `ne[0] % 256 != 0 && ne[0] % 32 == 0`. Norms, routers, estados SSM y matrices `ffn_down` sensibles se mantienen en F32 o Q8_0.

El autor afirma que este flujo iguala o supera la fidelidad de cuantizaciones comprimidas upstream como `IQ4_NL` o `NVFP4`/`MXFP4`, y cita como evidencia que `IQ4_NL` degrada la divergencia KL 3,2 veces mas que `Q8_0` en un benchmark propio de ggml-org sobre `Inkling-2-Mini` (0,0095 frente a 0,0030). No se aportan datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades
- Generacion de texto conversacional en instrucciones generales (etiqueta "conversational").
- Asistencia de programacion y generacion de codigo (mencionado en "Suggested Uses").
- Tool calling / function calling (mencionado explicitamente).
- Razonamiento multi-paso y agentes (sugerido por "tool-calling" y "long-context chat").
- Chat de contexto largo (segun la model card, aunque no se especifica la longitud exacta).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo "thinking": no disponible.
- Al ser una version "abliterated" del modelo base, se espera que las respuestas no incluyan rechazos por contenido, aunque la model card no lo detalla.

## Casos de uso
- **Asistencia de programacion local en hardware Pascal**: el modelo puede ejecutarse en una GTX 1080 Ti, Tesla P40 o Quadro P6000 con el fichero `Q4_K` (21,07 GiB), ofreciendo asistencia de codigo y tool calling sin depender de la nube ni de GPUs Ampere o superiores.
- **Chat conversacional de contexto largo en estaciones de trabajo legacy**: con 40B parametros totales y 2,5B activos, el coste por token es bajo y permite mantener conversaciones multi-turno en equipos x86 con AVX1/F16C, aprovechando el formato GGUF v3 estandar.
- **Agentes y pipelines de tool calling en entornos aislados**: la combinacion de tool calling y licencia Apache 2.0 facilita desplegar agentes en infraestructura on-premise con requisitos de soberania de datos.
- **Evaluacion y benchmarking de tecnicas de cuantizacion**: el repositorio sirve como caso de estudio reproducible del pipeline de Pascal Factory (QAT-LoRA con STE, imatrix en BF16, cuantizacion lineal con `dp4a`), util para investigadores que estudien fidelidad de cuantizacion en hardware antiguo.
- **Prototipado de aplicaciones MoE en investigacion academica**: la naturaleza MoE (40B totales / 2,5B activos) permite experimentar con routing y activaciones dispersas a un coste computacional inferior al de un modelo denso de 40B.
- **Inferencia en granjas de Tesla P40**: el fichero `Q6_K` (30,61 GiB) esta pensado para configuraciones duales (dos P40 o dos P6000, 48 GB), adecuado para despliegues con requisitos de mayor fidelidad numerica.
- **Integracion con Ollama, llama.cpp y LM Studio**: al ser GGUF v3 estandar, el modelo se puede servir con `ollama run hf.co/Beer-Gut-Boomer/Flint-40B-A2.5B-Pascal-sm61-GGUF` o `llama-cli -m flint-40b-a2.5b-PF-Q4_K.gguf -ngl 99`, lo que facilita su adopcion en flujos existentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de rendimiento orientativas de `60-130+ tok/s` en GPUs Pascal de 120-300 USD (GTX 1080 Ti, P40, P6000) con el fichero `Q4_K`, pero no aporta mediciones detalladas por tarea ni comparaciones con modelos de referencia.

## Requisitos de hardware
- **VRAM estimada para inferencia**:
  - `Q4_K` (21,07 GiB): cabe en una Tesla P40 o Quadro P6000 de 24 GB, o en dos GTX 1080 Ti (22 GB) con contexto corto.
  - `Q6_K` (30,61 GiB): requiere dos Tesla P40 o dos Quadro P6000 (48 GB).
- **GPU recomendadas**: NVIDIA Pascal `sm_61` — GT 1030, GTX 1050 Ti, GTX 1060, GTX 1070, GTX 1080, GTX 1080 Ti (single y dual), Tesla P40, Quadro P6000. El autor indica que el modelo cabe en GPUs de 120-300 USD.
- **Cabe en consumer GPU**: si, en GTX 1080 Ti (single con `Q4_K` y contexto corto; dual con tensor-split `-sm row -ts 1,1`). No cabe en GTX 1050 Ti, 1060 o 1070 individuales por VRAM insuficiente (21 GiB).
- **Opciones de despliegue**: `pf-engine` / `strata-poly` (Pascal Factory), Ollama, llama.cpp, LM Studio. El autor indica compatibilidad total con GGUF v3 estandar.
- **Latencia y throughput estimados**: 60-130+ tok/s en GTX 1080 Ti, Tesla P40 y Quadro P6000 con `Q4_K` (segun el autor). No se aportan cifras para `Q6_K` ni para configuraciones duales.
- **Requisitos de CPU**: hosts x86 con AVX1 y F16C. El autor menciona que el proceso de cuantizacion se ejecuto en un Intel Xeon a 2,20 GHz con AVX2 y GPU `sm_75`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-40B-A2.5B-Pascal-sm61-GGUF | 40B totales / 2,5B activos (MoE, no verificado) | no disponible | 60-130+ tok/s en Pascal (segun autor) | Apache 2.0 (pesos), AGPL-3.0-or-later (tooling) | Hugging Face |
| dima6312/Flint-40B-A2.5B-abliterated | 40B totales / 2,5B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Inkling-2-Mini (mencionado en la model card) | no disponible | no disponible | KL 0,0095 con IQ4_NL / 0,0030 con Q8_0 | no disponible | no disponible |

La comparativa con modelos de la misma categoria (MoE de ~40B totales con ~2,5B activos) no esta disponible en la informacion proporcionada. El unico modelo comparable documentado es el propio modelo base sin cuantizar, del que este repositorio es una derivacion.

## Limitaciones y advertencias
- **Sesgos conocidos**: no se documentan en la model card. Al ser una version "abliterated", se espera una menor tendencia a rechazar peticiones, lo que puede aumentar el riesgo de generar contenido inapropiado o danino.
- **Riesgo de alucinacion**: no cuantificado. Los modelos MoE con 2,5B parametros activos suelen tener menor capacidad de razonamiento que modelos densos del mismo tamano total, pero no hay datos para confirmarlo en este caso.
- **Limitaciones de contexto o idioma**: la longitud de contexto no esta documentada. Los idiomas soportados no estan disponibles; la model card esta redactada en ingles y no menciona capacidades multilingues.
- **Restricciones de licencia**: los pesos base son Apache 2.0, permisiva para uso comercial. Sin embargo, el tooling de Pascal Factory (`pf-engine` / `strata-poly`) es AGPL-3.0-or-later, lo que puede afectar a despliegues que integren esas herramientas en productos propietarios. El uso de los GGUF con Ollama, llama.cpp o LM Studio no deberia estar afectado por la AGPL del tooling.
- **Caveats para produccion**:
  - El autor indica que el proceso de cuantizacion se ejecuto en una GPU `sm_75` (Ampere/Turing) y no en Pascal; la validacion en `sm_61` es inferida por el autor.
  - El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
  - El alcance del recuento de parametros no esta verificado; los 40B/2,5B provienen solo del nombre del modelo.
  - El proceso de cuantizacion usa tecnicas no estandar (QAT-LoRA con STE, imatrix en FP64) cuya reproducibilidad y fidelidad no han sido verificadas de forma independiente.
  - El autor afirma que la fidelidad "iguala o supera" a cuantizaciones upstream, pero no se aportan benchmarks propios del modelo Flint, solo de `Inkling-2-Mini`.
  - La licencia del tooling AGPL-3.0-or-later puede no ser compatible con algunos usos corporativos.
  - No se especifica el pipeline de inferencia ni el formato de prompt esperado; se asume compatibilidad con plantillas estandar de GGUF.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Flint-40B-A2.5B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/dima6312/Flint-40B-A2.5B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
