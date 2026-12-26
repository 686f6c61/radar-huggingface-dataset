# karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw

## Resumen

G4-MeroMero-v2-31B-FITQ-3.25bpw es un checkpoint cuantizado del modelo de lenguaje zerofata/G4-MeroMero-v2-31B (31.000 millones de parametros), publicado por el usuario karwin7664 el 12 de diciembre de 2026. La cuantizacion emplea FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de pesos de 3,25 bits por peso (bpw) disenado para ser portatil entre arquitecturas de GPU, con un presupuesto objetivo de 18 GiB de VRAM y KV cache en q8.

El modelo resuelve el problema de desplegar un LLM de 31B en GPUs de consumo o de gama media sin perder la portabilidad del artefacto: el mismo fichero `.fitq` se ejecuta en GPUs CUDA `sm_70+` y en Apple Metal sin reconversion especifica por arquitectura. El repositorio ocupa 15,4 GB y esta pensado para generacion de texto y conversacion.

Su relevancia actual es limitada pero tecnica: es un ejemplo de cuantizacion sub-4-bit con verificacion de integridad (fitq verify PASS) y de un ecosistema de motores de inferencia propio (CUDAXceed) que cubre desde Volta hasta Blackwell. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, transformer; inferido por el tag `gemma4`) |
| Parametros totales | 31B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (contexto objetivo declarado en la conversion) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 3,25 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0, hardware-neutral; ~15,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base zerofata/G4-MeroMero-v2-31B ni sobre sus datos de entrenamiento: la model card del checkpoint cuantizado no describe capas, atencion, datos, tokens de entrenamiento ni etapas de ajuste (RLHF/DPO). Por los tags (`gemma4`) se infiere que el modelo base deriva de una arquitectura de la familia Gemma 4 de 31B, pero no hay confirmacion tecnica en la informacion proporcionada.

La innovacion tecnica documentada es la cuantizacion FITQ 1.0: un esquema trellis de 3,25 bpw que produce checkpoints deterministas y neutrales en hardware. Segun la model card, el mismo `.fitq` se ejecuta en CUDA `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120` y en Apple Metal sin reconvertir; la asignacion de cuantizacion se determina solo por el presupuesto de VRAM (18 GiB), el contexto (128k) y el tipo de KV (`q8`). El checkpoint se genero en "EPYC2 FITQ Model Factory" con perfil `--quality fast` y se verifico con `fitq verify PASS` (SHA-256 parcial `cc26aa9693899f3c3691763b...`).

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tags `conversational`).
- Contexto largo de hasta 128k tokens, segun la conversion declarada.
- Capacidad de razonamiento, codigo o matematicas: no disponible (no documentadas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Modo de descarga CPU/RAM offload automatico disponible a 3,25 bpw.

## Casos de uso

- Inferencia local en GPUs de gama media: al ocupar 18 GiB de VRAM con KV `q8`, el modelo encaja en tarjetas como RTX 4090 (24 GB), RTX 3090 (24 GB) o L40S (48 GB), permitiendo generar texto de 31B en una unica GPU consumer.
- Equipos con memoria heterogenea: el modo auto offload CPU/RAM a 3,25 bpw permite cargar el modelo en estaciones sin GPU de 24 GB, sacrificando throughput.
- Portabilidad entre entornos CUDA y Apple Silicon: un mismo fichero `.fitq` se sirve en un servidor con A100/H100 y en un Mac con Metal, sin pipeline de re-cuantizacion, lo que simplifica la distribucion interna de checkpoints.
- Trabajos de evaluacion de cuantizacion: sirve como referencia reproducible para medir el coste de calidad de 3,25 bpw frente a pesos FP16/BF16 o a otras tecnicas de cuantizacion.
- Prototipado de chat conversacional con contexto amplio: los 128k tokens permiten mantener historiales largos o pasadas de documentos extensos en aplicaciones de demostracion.
- Integracion con el ecosistema CUDAXceed: los motores y forks (AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense) permiten ejecutar el modelo con atencion nativa a Tensor Cores en las distintas generaciones de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de integridad (`fitq verify PASS`) y el presupuesto de memoria, sin metricas de perplejidad, MMLU, HumanEval ni comparaciones de calidad frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: 18 GiB con KV cache en `q8` y contexto objetivo de 128k, segun la especificacion del autor.
- Tamano en disco del repositorio: 15,4 GB; fichero cuantizado de 15,36 GB a 3,25 bpw.
- GPUs recomendadas: NVIDIA con `sm_70` o superior; los forks nativos cubren Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (RTX 30, A100, CMP 170HX), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (RTX 50, RTX PRO 6000, DGX Spark).
- Compatibilidad con GPU consumer: cabe en GPUs de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090); en tarjetas de 16 GB no cabe el checkpoint completo y dependeria del modo de offload CPU/RAM.
- Opciones de despliegue: los motores del ecosistema CUDAXceed (hub y forks por arquitectura) y el cuantizador/verificador `fitq-Volta`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con el formato `.fitq`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw | 31B | 128k | FITQ 1.0, 3,25 bpw, 18 GiB VRAM | Apache 2.0 | Checkpoint cuantizado, 54 descargas, 0 likes |
| zerofata/G4-MeroMero-v2-31B | 31B | no disponible | pesos originales (presumiblemente BF16/FP16) | Apache 2.0 | Modelo base del que deriva este checkpoint |
| Alternativas cuantizadas de otros modelos 30B de la familia Gemma | no disponible | no disponible | GGUF, EXL2, AWQ, etc. | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No hay documentacion sobre sesgos del modelo base; al tratarse de un checkpoint comunitario derivado de otro modelo comunitario, no se han publicado evaluaciones de alineacion ni de seguridad.
- Riesgo de alucinacion: no evaluado; la cuantizacion a 3,25 bpw con perfil `--quality fast` puede degradar la fidelidad frente a los pesos originales, pero no se aportan datos de perplejidad ni comparativas.
- Idiomas soportados no declarados, por lo que no se puede garantizar un rendimiento multilingue concreto.
- Restriccion de licencia: Apache 2.0 heredada del modelo base, apta para uso comercial con las obligaciones de atribucion y aviso habituales; conviene verificar los terminos exactos en la model card del modelo base.
- Dependencia de un ecosistema propietario: el formato `.fitq` requiere los motores CUDAXceed y no es directamente compatible con los runners estandar (vLLM, llama.cpp, Ollama), lo que limita su integracion en produccion.
- Contexto de 128k declarado como objetivo de la conversion; la precision real a contexto maximo no se ha verificado en la informacion disponible.
- Repositorio con muy poca traccion (54 descargas, 0 likes) y con un fichero SHA-256 solo parcialmente mostrado en la card; conviene contrastar la integridad con `SHA256SUMS.txt` antes de usar en produccion.
- Los nombres de parametros y arquitectura del modelo base no estan documentados en la card; la identificacion con Gemma 4 se deduce solo del tag, no de una descripcion tecnica explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de instalacion en GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks MoE y Dense completos (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed): https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Sumas de verificacion: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw/blob/main/SHA256SUMS.txt
