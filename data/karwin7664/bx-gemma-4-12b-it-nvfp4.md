# karwin7664/BX-Gemma-4-12B-it-NVFP4

## Resumen

BX-Gemma-4-12B-it-NVFP4 es una cuantizacion nativa en NVFP4 de google/gemma-4-12B-it publicada por el usuario karwin7664 (ecosistema BlackwellXceed). El artefacto empaqueta los pesos del modelo base en formato GGUF con precision FP4 (E2M1) y micro-escalas FP8 (E4M3), pensado para ejecutarse con el motor propietario `bxd` (BlackwellXceed-Dense) sobre GPU Blackwell y arquitecturas compatibles mediante puentes NVFP4 a FP8.

Incluye, ademas del modelo principal de 6,25 GiB, un borrador de decodificacion especulativa (z-lab/gemma4-12B-it-DFlash, 5 capas, bloque de 16 tokens) de 390 MiB, con el que el autor reporta una eficiencia especulativa E[tau] de 8,50 en codigo y 10,20 en tareas estructuradas. El modelo base tiene 11.907.350.649 parametros segun los metadatos del Hub, es de arquitectura densa y se distribuye bajo licencia Gemma. Su relevancia actual reside en que reduce el peso a 6,25 GiB para caber integro en VRAM de GPU consumer de 12-16 GB sin recurrir a offloading.

La cuantizacion se restringe al ecosistema CUDAXceed: no es un GGUF estandar de llama.cpp y requiere compilaciones especificas por arquitectura (Blackwell, Ada, Hopper) o el hub unificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (BlackwellXceed-Dense `bxd`); etiqueta del repo: dense |
| Parametros totales | 11.907.350.649 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `--ctx 32768`) |
| Tipos de cuantizacion | NVFP4 nativo: FP4 E2M1 con micro-escalas FP8 E4M3; puente NVFP4->FP8 (QMMA) en Ada y W4A8-FP8 (WGMMA) en Hopper |
| Idiomas soportados | No disponibles en metadatos; la model card solo verifica generacion en ingles y coreano |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizado; 6,25 GiB principal + 390 MiB borrador DFlash) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-12B-it, es un transformer denso de 11,9 mil millones de parametros con ajuste de instrucciones (sufijo IT). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni el uso de RLHF o DPO, porque la informacion proporcionada no los incluye. Esta variante no reentrena el modelo: convierte los pesos oficiales a NVFP4.

Los elementos tecnicos destacables son la cuantizacion FP4 nativa con micro-escalas FP8 y la decodificacion especulativa con un borrador DFlash de 5 capas y bloque de 16 tokens (z-lab/gemma4-12B-it-DFlash), empaquetado en el mismo repo. Los repositorios del ecosistema indican rutas de ejecucion por arquitectura: `sm_120a` nativo para RTX 50 y B200/B300; FP8 QMMA en Ada Lovelace (`sm_89`); y W4A8-FP8 WGMMA en Hopper (`sm_90a`). El autor afirma verificacion en GPU fisica de generacion coherente en ingles y coreano y de verificacion especulativa sin perdida, con sumas de comprobacion en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto y ajuste de instrucciones heredados de gemma-4-12B-it.
- Razonamiento y respuesta conversacional multi-turno, con contexto configurable (el ejemplo usa 32.768 tokens).
- Generacion de codigo y de salida estructurada: el autor reporta velocidad especulativa elevada en ambos escenarios.
- Decodificacion especulativa sin perdida con el borrador DFlash incluido.
- Ejecucion con endpoints compatibles segun la etiqueta `endpoints_compatible`.
- Capacidades de *function calling*, uso de agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo de desarrollador: con 6,25 GiB de pesos cabe completo en una RTX 5070 de 12 GB o una RTX 5060 Ti de 16 GB, lo que permite servir el modelo en local sin cuantizacion adicional.
- Asistentes de codigo en GPU consumer: el borrador DFlash, verificado con E[tau] de 8,50 en codigo, eleva el throughput de generacion en tareas de autocompletado y explicacion de codigo dentro de IDE.
- Extraccion y generacion de JSON o tablas: el escenario estructurado reporta E[tau] de 10,20, adecuado para pipelines que transforman texto libre en campos tipados.
- Servicio tras API local: `bxd serve --port 8080` expone un endpoint compat con clientes HTTP para prototipos de back-end y pruebas de integracion.
- Evaluacion de despliegue FP4 en Blackwell: util para equipos que quieren medir el rendimiento real de NVFP4 frente a FP8/INT8 antes de migrar cargas de produccion.
- Pruebas de decodificacion especulativa: el par modelo+borrador sirve de referencia reproducible para validar implementaciones de speculative decoding en CUDA.
- Entornos multilingues EN-KO: la verificacion oficial cubre ingles y coreano, lo que lo hace apto para aplicaciones en esos dos idiomas.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---:|---|---|
| Blackwell sm_120a, NVFP4 nativo + DFlash | sparkDash EN y sparkDash-KO, best-of-3 | 0,0 / 0,7 | No disponible | Full-VRAM 6,25 GiB + 391 MiB DFlash; E[tau] = 8,50 (codigo) y 10,20 (estructurado), verificado en V100 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el autor solo reporta metricas de velocidad especulativa y verificacion de coherencia.

## Requisitos de hardware

- VRAM principal: 6,25 GiB para los pesos NVFP4; anadir 390 MiB del borrador DFlash si se usa decodificacion especulativa.
- VRAM efectiva con contexto: no disponible; el ejemplo usa 32.768 tokens, que suma memoria de cache KV no cuantificada.
- GPU recomendadas: Blackwell nativo (B200, B300 Ultra, RTX PRO 6000, DGX Spark, sm_100a/103a/120a/121a); Hopper (H100 SXM5/PCIe/NVL, H200, GH200, sm_90a) via W4A8-FP8; Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, sm_89) via puente NVFP4->FP8 QMMA.
- GPU consumer: si cabe integro en una RTX 5060 Ti de 16 GB, RTX 5070 de 12 GB, RTX 5080 y RTX 5090. En RTX 40 solo mediante la ruta FP8 del fork AdaXceed-Dense.
- Despliegue: `bxd` (BlackwellXceed-Dense) o los forks CUDAXceed/AdaXceed/HopperXceed; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput absolutos en tok/s: no disponibles; solo se publica la eficiencia especulativa E[tau].

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Observaciones |
|---|---|---:|---|---|---|
| BX-Gemma-4-12B-it-NVFP4 | 11,9 B | GGUF NVFP4 (6,25 GiB) | No disponible (ejemplo 32.768) | Gemma | Requiere motores CUDAXceed; borrador DFlash incluido |
| google/gemma-4-12B-it | No disponible | Safetensors oficial | No disponible | Gemma | Modelo base sin cuantizar; sin borrador especulativo |
| z-lab/gemma4-12B-it-DFlash | Borrador de 5 capas | NVFP4 (390 MiB) | No disponible | No disponible | Componente auxiliar, no un modelo completo |

No se dispone de informacion sobre alternativas cuantizadas en NVFP4 de la misma categoria para comparar rendimiento.

## Limitaciones y advertencias

- Compatibilidad restringida: el GGUF usa cuantizacion NVFP4 propietaria del ecosistema Xceed; no se garantiza carga en llama.cpp, Ollama o vLLM sin la ruta FP8/FP4 de los forks especificos.
- Dependencia de arquitectura CUDA: en Hopper y Ada el rendimiento dependera de los puentes QMMA/WGMMA y de que el build de CUDA soporte `sm_89`/`sm_90a`.
- La model card documenta verificacion de coherencia solo en ingles y coreano; el comportamiento en castellano no esta contrastado.
- La decodificacion especulativa aqui reportada se verifico en V100, no en todas las GPU Blackwell listadas como destino.
- Riesgo de alucinacion propio del modelo base, no cuantificado por el autor.
- Licencia Gemma: revisar las condiciones de uso comercial y los terminos de redistribucion antes de producción.
- Ausencia de benchmarks de calidad y de datos de entrenamiento: no es posible evaluar degradacion por cuantizacion frente al modelo oficial.
- Repositorio de autor individual con 0 likes y 2007 descargas; nuevo (creado el 21 de diciembre de 2026), sin historial de mantenimiento amplio.
- La licencia del borrador z-lab/gemma4-12B-it-DFlash no se indica en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Borrador especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
