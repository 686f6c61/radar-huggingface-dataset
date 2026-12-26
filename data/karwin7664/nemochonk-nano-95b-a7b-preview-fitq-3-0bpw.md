# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 el 18 de diciembre de 2026. La cuantizacion emplea el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de pesos portatil a nivel de hardware que busca reducir el modelo a 3,00 bits por peso (bpw) para que quepa en un presupuesto de 48 GiB de VRAM manteniendo una ventana de contexto de 128k.

El modelo original es un MoE de 95.000 millones de parametros totales con 7.000 millones activos (la denominacion A7B del identificador lo indica), orientado a generacion de texto. La relevancia de esta variante radica en que comprime el checkpoint hasta 38,68 GB, lo que permite ejecutar un modelo de ese tamano en GPU de 48 GB como la A6000, L40S o RTX 6000 Ada, o en configuraciones consumer de alta gama combinadas.

No obstante, conviene ser prudente: el repositorio es una conversión comunitaria con 135 descargas y 0 likes, la model card esta mayoritariamente en coreano e ingles y no incluye evaluaciones de calidad ni benchmarks. El formato FITQ requiere motores de inferencia especificos (CUDAXceed y sus forks), por lo que no es directamente compatible con vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura A7B del modelo base; detalles internos no disponibles |
| Parametros totales | 95.000 millones (95B, segun el identificador) |
| Parametros activos | 7.000 millones (7B, segun la nomenclatura A7B) |
| Longitud de contexto | 128k tokens (configuracion de referencia del checkpoint) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization a 3,00 bpw; formato propietario `.fitq` |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`), 38,68 GB en disco; no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un transformer MoE con 95B de parametros totales y 7B activos. La informacion disponible no detalla el numero de expertos, el metodo de enrutamiento, los datos de entrenamiento (tokens, composicion del dataset) ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta variante es la cuantizacion FITQ 1.0: un esquema de cuantizacion trellis determinista que asigna un presupuesto de VRAM (48 GiB), una longitud de contexto (128k) y un dtype de KV cache (bf16) para derivar la asignacion de bits por capa, resultando en una tasa efectiva de 3,00 bpw. El formato se define como hardware-neutral: el mismo archivo `.fitq` se ejecuta sin reconversion sobre CUDA `sm_70+` (Volta), `sm_80/86` (Ampere), `sm_89` (Ada), `sm_90` (Hopper), `sm_100/120/121a` (Blackwell) y Apple Metal. La conversion se realizo con la herramienta publica fitq-Volta, fork de Morrowmake/fitq (Apache-2.0), y se verifico con `fitq verify` (SHA-256 publicado en SHA256SUMS.txt).

## Capacidades

- Generacion de texto autoregresiva como tarea principal declarada (`text-generation`).
- Razonamiento y codigo: capacidades esperadas del modelo base, aunque no documentadas en la model card; no disponible como dato verificado.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio figura como no disponible.
- Capacidad destacada de la variante: portabilidad de hardware del formato `.fitq` entre Volta, Ampere, Ada, Hopper, Blackwell y Metal sin reconversion.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue en GPU de 48 GB: el checkpoint de 38,68 GB con KV cache en bf16 y contexto de 128k cabe en una L40S, RTX 6000 Ada o A6000, permitiendo servir un MoE de 95B totales en hardware de gama profesional media.
- Servicio de chat con contexto largo: la ventana de 128k permite gestionar conversaciones multi-turno extensas o analisis de documentos largos (informes, codigo fuente) en una sola pasada, con los 7B parametros activos controlando el coste computacional por token.
- Procesamiento de documentos tecnicos: resumen y extraccion de informacion en repositorios de codigo o documentacion extensa, aprovechando la ventana de 128k y la eficiencia del enrutamiento MoE.
- Experimentacion en investigacion de cuantizacion: el checkpoint sirve como caso de estudio de FITQ 1.0 para comparar calidad frente al modelo base en bf16, aunque no se publican evaluaciones al respecto.
- Inferencia en entornos con restricciones de memoria: al empaquetar 95B en menos de 39 GB, permite prototipar aplicaciones de generacion de texto en estaciones con una sola GPU de 48 GB en lugar de requerir un nodo multi-GPU.
- Validacion de portabilidad entre arquitecturas: el mismo archivo `.fitq` puede ejecutarse en V100, A100, RTX 40 y Blackwell, lo que resulta util para comparar rendimiento entre generaciones de GPU sin re-cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente el presupuesto objetivo (48 GiB VRAM, contexto 128k, KV bf16), la tasa de bits (3,00 bpw) y el tamano del checkpoint (38,68 GB); no hay evaluaciones de perplejidad ni comparativas de calidad frente al modelo base en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: 48 GiB segun la configuracion de referencia del checkpoint, con KV cache en bf16 y contexto de 128k. El peso en disco es de 38,68 GB.
- GPU recomendadas: A100 80 GB (Ampere, fork AmpereXceed), H100 (Hopper, CUDAXceed), L40S y RTX 6000 Ada (Ada, fork AdaXceed), RTX PRO 6000 y B200 (Blackwell, fork BlackwellXceed), V100 32 GB y Titan V (Volta, fork VoltaXceed), Quadro RTX 6000/8000 y 2080 Ti (Turing, fork TuringXceed).
- Cabe en consumer GPU: no de forma individual en GPUs de 24 GB; requiere 48 GiB, por lo que solo es viable en consumer con configuraciones multi-GPU o en RTX PRO 6000 (96 GB).
- Opciones de despliegue: exclusivamente el ecosistema CUDAXceed (repo unificado) o los forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed) y runtimes Apple Metal. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor de ejecucion |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw | 95B totales / 7B activos | 128k | FITQ 1.0, 3,00 bpw (38,68 GB) | mistral-5-ecosystem-open-weight-license | CUDAXceed y forks |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | bf16 original (safetensors, presumible) | mistral-5-ecosystem-open-weight-license | vLLM, TGI y otros motores estandar (presumible) |
| Otras cuantizaciones del mismo base | 95B / 7B | 128k | GGUF, AWQ, GPTQ (no disponibles en la busqueda) | heredada del base | llama.cpp, vLLM (presumible) |

El dato clave de la comparativa es que la variante FITQ reduce el espacio de almacenamiento y VRAM respecto al modelo base, a costa de limitar los motores de ejecucion a un ecosistema propio y de carecer de evaluaciones de calidad publicadas. No se dispone de comparativas de rendimiento frente al modelo base.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay medicion publicada de la degradacion de calidad por la cuantizacion a 3,00 bpw ni de perplejidad frente al modelo base.
- Ecosistema de inferencia restringido: el formato `.fitq` solo funciona con CUDAXceed y sus forks por arquitectura, que son repositorios comunitarios; no hay soporte en los motores estandar del sector.
- Licencia: mistral-5-ecosystem-open-weight-license, una licencia "other" de tipo open weight que puede imponer restricciones de uso comercial y condiciones de atribucion; debe revisarse el archivo LICENSE.md antes de cualquier uso en produccion.
- Repositorio con muy poca traccion: 135 descargas, 0 likes y una model card mayoritariamente en coreano, sin informacion sobre sesgos, idiomas soportados ni datos de entrenamiento.
- Riesgo de alucinacion: no evaluado; se desconoce el impacto de la cuantizacion trellis a 3 bpw sobre la fidelidad de las respuestas.
- Idiomas soportados no especificados: no se puede asumir un rendimiento adecuado en castellano u otros idiomas distintos del ingles sin evaluacion propia.
- Dependencia de hardware especifico: aunque el formato se declara hardware-neutral, requiere los kernels nativos de cada fork; el comportamiento y la velocidad pueden variar entre arquitecturas.
- Verificacion de integridad: existe un SHA-256 publicado en SHA256SUMS.txt, pero la confianza del checkpoint depende de un unico autor comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Proyecto original fitq: https://github.com/Morrowmake/fitq
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
