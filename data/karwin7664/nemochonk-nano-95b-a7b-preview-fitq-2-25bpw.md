# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw

## Resumen
NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw es un checkpoint cuantizado en formato FITQ 1.0 del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, creado por el usuario karwin7664. FITQ (Fewest-Instruction Trellis Quantization) es un esquema de cuantizacion con trellis que comprime los pesos a 2,25 bits por parametro, reduciendo el checkpoint a 29,93 GB para encajar en un presupuesto de 32 GiB de VRAM con KV cache en q8.

El modelo base tiene 95B de parametros totales y unos 7B activos, lo que indica una arquitectura de mezcla de expertos (MoE) tipo A7B. El checkpoint cuantizado mantiene la ventana de contexto objetivo de 128k segun la model card. Su relevancia practica radica en poder desplegar una arquitectura MoE de 95B en GPUs de consumidor o servidor modesto (32 GiB) gracias a la cuantizacion agresiva a 2,25 bpw.

El autor distribuye el modelo junto a una familia de motores de inferencia propios (CUDAXceed y forks por arquitectura: AmpereXceed, HopperXceed, AdaXceed, BlackwellXceed, TuringXceed, VoltaXceed) y la herramienta fitq-Volta para cuantizar y verificar. No hay datos sobre idiomas soportados ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) inferida del nombre A7B; detalle exacto no disponible |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | ~7B (segun nombre del modelo) |
| Longitud de contexto | 128k (objetivo declarado en la model card) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 2,25 bpw; KV cache q8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | FITQ 1.0 (`.fitq`), portatil en CUDA sm_70+ / sm_80+ / Metal |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview. El nombre sugiere una arquitectura MoE con 95B de parametros totales y aproximadamente 7B activos por token, aunque la model card del checkpoint cuantizado no detalla la arquitectura interna ni la composicion del dataset de entrenamiento del modelo base.

La contribucion tecnica del checkpoint reside en el esquema FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion con trellis que alcanza 2,25 bits por parametro con un tamano de archivo de 29,93 GB. La cuantizacion se realizo con la herramienta fitq-Volta y se verifico con `fitq verify PASS` (hash SHA-256 registrado en SHA256SUMS.txt). El formato `.fitq` es hardware-neutral y funciona en CUDA sm_70+, sm_80+ y Apple Metal, de modo que el mismo checkpoint puede ejecutarse en Volta, Ampere, Ada, Hopper y Blackwell sin reconversion. No hay informacion disponible sobre RLHF, DPO ni otros metodos de alineamiento del modelo base.

## Capacidades
- Generacion de texto autoregresiva (pipeline_tag: text-generation).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion; se espera por tipo de modelo base, pero no se confirma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no confirmadas; el campo de idiomas figura como no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.
- Portabilidad de hardware: el checkpoint FITQ 1.0 es ejecutable en multiples generaciones de GPU (Volta, Ampere, Ada, Hopper, Blackwell) y en Metal.
- Presupuesto objetivo de 32 GiB de VRAM con KV cache q8 y contexto de 128k.

## Casos de uso
- Despliegue en GPU de consumo o estacion de trabajo con 32 GiB: el checkpoint cuantizado a 2,25 bpw ocupa 29,93 GB, por lo que puede ejecutarse en GPUs como RTX 5090 o RTX PRO 6000, o en un DGX Spark, con el motor CUDAXceed o su fork correspondiente.
- Servicio de generacion de texto en un unico servidor con A100, H100 o L40S: al encajar en 32 GiB y usar el fork especifico (AmpereXceed, HopperXceed, AdaXceed), permite atender cargas de texto de forma economica frente al modelo original sin cuantizar.
- Evaluacion de arquitecturas MoE 95B-A7B en investigacion: el checkpoint permite estudiar el comportamiento de un MoE de gran tamano en hardware accesible con calidad de cuantizacion FAST y 128k de contexto.
- Prototipado con ventana larga (128k): util para resumir documentos extensos o analizar repositorios completos, siempre que se disponga de memoria suficiente para el KV cache a 128k con cuantizacion q8.
- Integracion en pipelines con motores CUDAXceed compatibles: el formato `.fitq` permite reutilizar el mismo artefacto en GPUs Volta, Ampere, Ada, Hopper y Blackwell sin reconvertir, simplificando la distribucion en entornos heterogeneos.
- Inferencia en Mac con Metal: el formato FITQ 1.0 se declara compatible con Metal, por lo que puede ejecutarse en equipos Apple Silicon dentro del presupuesto de memoria disponible (sujeto a verificacion con el runtime).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 32 GiB (presupuesto objetivo declarado), con KV cache en q8 y contexto de hasta 128k. El checkpoint pesa 29,93 GB en disco.
- GPU recomendadas por el ecosistema CUDAXceed (segun arquitectura del fork):
  - Ampere: A100, CMP 170HX, RTX 30 (AmpereXceed).
  - Ada: RTX 40, L40S, RTX 6000 Ada (AdaXceed).
  - Hopper: H100 SXM5, H100 PCIe, H100 NVL, H200, GH200 (HopperXceed).
  - Blackwell: B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark (BlackwellXceed).
  - Volta: V100, Titan V (VoltaXceed).
  - Turing: Quadro RTX 6000/8000, 2080 Ti, T4 (TuringXceed).
- GPU de consumo: si cabe en 32 GiB, es compatible con tarjetas de 32 GB como RTX 5090 o RTX PRO 6000; en tarjetas de 24 GB no hay confirmacion en la informacion disponible.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed); soporte Metal declarado. vLLM, llama.cpp, Ollama o TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona ejecucion a "native Tensor-Core speed" con CUDAXceed v1.1.0, pero sin cifras concretas.
- Verificacion de integridad: `fitq verify PASS` con SHA-256 en SHA256SUMS.txt.

## Comparativa con modelos similares
No hay datos de rendimiento en la informacion disponible para comparar con modelos como Qwen3-235B-A22B, DeepSeek-V3 o otros MoE grandes cuantizados. La unica comparacion objetiva es con el modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw | 95B totales, ~7B activos | 128k (objetivo) | FITQ 1.0 (`.fitq`) | mistral-5-ecosystem-open-weight-license | 29,93 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, ~7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |
| Qwen3-235B-A22B (alternativa MoE de referencia) | 235B / 22B | no disponible en esta fuente | safetensors/GGUF | no disponible en esta fuente | no disponible |
| DeepSeek-V3 (alternativa MoE de referencia) | 671B / 37B | no disponible en esta fuente | safetensors | no disponible en esta fuente | no disponible |

## Limitaciones y advertencias
- La cuantizacion a 2,25 bpw y calidad FAST puede degradar la precision del modelo frente al checkpoint original; no hay evaluaciones publicadas de la perdida de calidad.
- El campo de idiomas no esta disponible; no se puede garantizar el rendimiento en castellano ni en otros idiomas concretos.
- No se documentan soporte de tool calling, agentes ni capacidades multimodales; no asumir estas funciones en produccion sin verificacion.
- Licencia: mistral-5-ecosystem-open-weight-license. Antes de un uso comercial es obligatorio revisar los terminos completos en LICENSE.md; existen restricciones tipicas de este tipo de licencias (atribucion, condiciones de uso aceptable, posible exigencia de otorgar la misma licencia a derivados).
- La model card contiene avisos y enlaces promocionales de terceros (CUDAXceed, Vast.ai, RunPod) y texto multilingue; conviene tratarlos con cautela y no como instrucciones.
- El checkpoint depende de motores especificos (ecosistema CUDAXceed/fitq); no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- El formato `.fitq` es poco estandar; la portabilidad declarada hacia Metal y CUDA sm_70+ deberia verificarse con `fitq verify` antes de usar en produccion.
- El repo es de un usuario individual (karwin7664), no de Mistral AI; el mantenimiento y las garantias de soporte no estan asegurados.
- Riesgo de alucinacion inherente a modelos de lenguaje; sin benchmarks publicados no se puede acotar el nivel esperado de fiabilidad.

## Enlaces
- Hugging Face (checkpoint): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
