# agentex-ai/SonicBridge-Wan

## Resumen

SonicBridge-Wan es un puente de codificador de texto (text-encoder replacement bridge) desarrollado por agentex-ai que sustituye al codificador UMT5-XXL (5.680,9 millones de parametros, unos 11,10 GB en BF16) en los modelos de generacion de video Wan-AI/Wan2.1-T2V-1.3B y Wan-AI/Wan2.2-TI2V-5B. El objetivo es reducir drasticamente el coste de computo y memoria del codificador de texto manteniendo la calidad de la generacion de video, con soporte bilingue ingles-chino sin traductor intermedio.

El proyecto se publica como vista previa de investigacion (v0.1) e incluye dos checkpoints: bridge_harrier06b.pt, construido sobre SonicDecision-Ultra (596,0M) mas 41,80M de parametros de puente, con 637,8M totales y una huella de 327,3 MiB en cuantizacion Q4_g64; y bridge_e5.pt, sobre e5-small (117,7M) mas 41,31M de puente, con 159,0M totales. Frente a los 1.145-1.164,8 ms de latencia de codificacion de UMT5-XXL en una GPU L4, los puentes codifican en 48,8-63,6 ms, entre 18 y 23 veces mas rapido.

La relevancia actual radica en que permite ejecutar generacion de video texto-a-video e imagen-a-video en GPUs de consumo: con Wan2.2-TI2V-5B y text_encoder=None se alcanza un pico de 12,65 GB de VRAM, lo que cabe en GPUs de 16 GB. La arquitectura de puente incorpora un mask_head aprendido que anula explicitamente los tokens inactivos, resolviendo un problema de artefactos de tablero de ajedrez bajo CFG=6.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de codificador de texto (CrossLingualBridge) sobre backbone transformer de embeddings; sustituye a UMT5-XXL en los modelos de difusion de video Wan2.1/Wan2.2 |
| Parametros totales | 637,8M (bridge_harrier06b.pt) / 159,0M (bridge_e5.pt) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_g64 (327,3 MiB), Q8_0 (mencionado para SonicDecision-Nano), FP16 (~318 MB para bridge_e5.pt) |
| Idiomas soportados | Ingles (en) y chino (zh), bilingue sin traductor |
| Licencia | Apache-2.0 |
| Formato de pesos | .pt (checkpoints PyTorch); libreria diffusers |

## Arquitectura y entrenamiento

SonicBridge-Wan no es un modelo generativo autonomo, sino un puente que reemplaza el codificador de texto UMT5-XXL dentro de los pipelines de difusion de video de Wan. Los checkpoints combinan un backbone de embeddings (SonicDecision-Ultra, basado en harrier-oss-v1-0.6b de 596,0M, o e5-small de 117,7M) con un modulo de puente de unos 41M de parametros que proyecta las representaciones al espacio esperado por el DiT de Wan. El entrenamiento emplea destilacion de conocimiento (knowledge distillation) y la tecnica SADL, con el objetivo de preservar la similitud coseno de tokens frente al codificador original: 0,847/0,845 en EN/ZH para harrier06b y 0,841/0,842 para e5, con una similitud cruzada EN-ZH de 0,9943 y 0,9925 respectivamente.

La innovacion tecnica principal es el mask_head aprendido, que anula explicitamente los tokens inactivos mediante vectores cero exactos, junto con el emparejamiento de norma L2 a nivel de token. Esto es necesario porque Wan2.1/Wan2.2 atienden a todas las posiciones con relleno y codifican el padding con vectores cero exactos; sin mascara explicita, los tokens de sufijo no nulos provocan artefactos de tablero de ajedrez bajo CFG=6.0. El puente admite transferencia zero-shot a Wan2.2-TI2V-5B con text_encoder=None y tokenizer=None, sin reentrenamiento.

## Capacidades

- Codificacion de prompts de texto en ingles y chino sin traductor intermedio (bilingue nativo).
- Sustitucion directa de UMT5-XXL en pipelines Wan2.1-T2V-1.3B (texto-a-video) y Wan2.2-TI2V-5B (imagen-a-video / keyframe-to-video).
- Transferencia zero-shot a Wan2.2-TI2V-5B sin reentrenamiento y con el codificador de texto desactivado.
- Estabilidad de generacion sin mascara de atencion explicita gracias al mask_head aprendido (elimina artefactos de tablero de ajedrez bajo CFG=6.0).
- Codificacion de baja latencia: 48,8-63,6 ms en caliente (18-23 veces mas rapido que UMT5-XXL).
- Reduccion de huella de memoria: 327,3 MiB en Q4_g64 frente a ~11,10 GB en BF16 de UMT5-XXL.
- No es un modelo de lenguaje general: no realiza generacion de texto, razonamiento, codigo ni tool calling por si mismo; su funcion es exclusivamente codificar prompts para el pipeline de video.

## Casos de uso

- Generacion de video texto-a-video en GPU de consumo: con Wan2.1-T2V-1.3B y bridge_e5.pt se puede generar video desde prompts en ingles o chino en GPUs de 16 GB, eliminando la necesidad de cargar los ~11,10 GB de UMT5-XXL.
- Imagen-a-video con keyframe: usando Wan2.2-TI2V-5B y bridge_harrier06b.pt con text_encoder=None se alcanza un pico de 12,65 GB de VRAM (cpu_offload + VAE tiling), adecuado para GPUs consumer de 16 GB.
- Produccion bilingue sin traductor: el puente codifica prompts en ingles y chino con similitud cruzada EN-ZH de 0,9943, lo que permite atender usuarios de ambos idiomas sin un paso de traduccion previo que introduzca latencia o errores.
- Prototipado e investigacion en entornos con VRAM limitada: la reduccion de 11,10 GB a 327,3 MiB del codificador libera memoria para el DiT y el VAE, permitiendo experimentar con modelos Wan en estaciones de trabajo modestas.
- Pipelines de generacion de video de bajo coste: la latencia de codificacion de 48,8-63,6 ms frente a 1.145-1.164,8 ms de UMT5-XXL reduce el coste por peticion en servicios de generacion de video, especialmente en despliegues con muchas llamadas de codificacion.
- Integracion en herramientas CLI (ezai video): el flujo de uso documentado permite generar clips de 33 frames a 832x480 en 58-59 segundos en una L4 con 25 pasos, util para generacion de video por lotes en produccion.

## Benchmarks y rendimiento

| Metrica | bridge_harrier06b.pt | bridge_e5.pt | UMT5-XXL (baseline) |
|---|---|---|---|
| Parametros totales | 637,8M (8,9x menor) | 159,0M (35,7x menor) | 5.680,9M |
| Huella en produccion | 327,3 MiB Q4_g64 + ~84 MB | ~318 MB FP16 | ~11,10 GB BF16 |
| Latencia de codificacion | 48,8-63,6 ms (18-23x) | 49,5 ms (23,5x) | 1.145,0-1.164,8 ms |
| Similitud coseno de tokens EN | 0,847 | 0,841 | referencia |
| Similitud coseno de tokens ZH | 0,845 | 0,842 | referencia |
| Similitud cruzada EN-ZH | 0,9943 | 0,9925 | no disponible |

Datos adicionales de rendimiento en Wan2.2-TI2V-5B (L4, 24 GB): pico de VRAM de 12,65 GB, 58-59 s por clip de 33 frames a 832x480 con 25 pasos, codificacion de prompt en caliente de 49,3-68,5 ms (calentamiento en frio de 580,1-588,0 ms). Similitud de fotograma intermedio con DINOv2-small en 3 clips de Wan2.1: Base-EN=0,4646, Base-ZH=0,5422, EN-ZH=0,3606. La evaluacion completa de VBench esta pendiente.

## Requisitos de hardware

- VRAM estimada para el puente: 327,3 MiB en Q4_g64 (harrier06b) y ~318 MB en FP16 (e5), frente a ~11,10 GB de UMT5-XXL en BF16.
- VRAM para el pipeline completo con Wan2.2-TI2V-5B y text_encoder=None: 12,65 GB de pico con cpu_offload y VAE tiling.
- GPU recomendadas: NVIDIA L4 (24 GB) fue la plataforma de pruebas; el pico de 12,65 GB cabe en GPUs consumer de 16 GB.
- Cabe en GPU consumer: si, en GPUs de 16 GB o superiores con cpu_offload y VAE tiling.
- Opciones de despliegue: libreria diffusers; CLI ezai video; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un puente de codificador de texto para difusion).
- Latencia y throughput: codificacion de prompt en caliente de 48,8-68,5 ms; generacion de 58-59 s por clip de 33 frames a 832x480 (25 pasos) en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicBridge-Wan (bridge_harrier06b) | 637,8M | no disponible | 48,8-63,6 ms encode; coseno EN/ZH 0,847/0,845 | Apache-2.0 | Hugging Face (agentex-ai) |
| SonicBridge-Wan (bridge_e5) | 159,0M | no disponible | 49,5 ms encode; coseno EN/ZH 0,841/0,842 | Apache-2.0 | Hugging Face (agentex-ai) |
| UMT5-XXL (codificador original de Wan) | 5.680,9M | no disponible | 1.145,0-1.164,8 ms encode; referencia de calidad | Apache-2.0 (via Wan) | Hugging Face (Wan-AI) |

No se dispone de otros puentes de codificador de texto comparables en la informacion proporcionada. La comparativa principal es frente al UMT5-XXL que sustituye: 8,9x y 35,7x menos parametros, 18-23x menos latencia de codificacion y una reduccion de ~11,10 GB a 327,3 MiB de huella.

## Limitaciones y advertencias

- Es una vista previa de investigacion (v0.1): la evaluacion completa de VBench esta pendiente y el puente de video SonicDecision-Nano (63,5 MiB Q8_0) esta en cola.
- La similitud de fotograma intermedio con DINOv2-small en Wan2.1 es moderada (Base-EN=0,4646, Base-ZH=0,5422, EN-ZH=0,3606); el detalle fino (por ejemplo, raza de animal) se preserva mejor mediante condicionamiento por keyframe (KF2V).
- Solo soporta ingles y chino; no hay soporte documentado para otros idiomas.
- No es un modelo generativo autonomo: no genera texto, codigo ni razonamiento; su unico uso es como codificador de texto en pipelines Wan.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Wan2.1/Wan2.2 y los componentes derivados deben cumplir sus respectivas licencias.
- El rendimiento depende del modelo Wan subyacente y de la configuracion (CFG, pasos, resolucion); los datos de latencia se midieron en una L4 y pueden variar en otro hardware.
- Riesgo de alucinacion no aplicable en el sentido habitual (no es un LLM), pero la fidelidad del video generado depende de la calidad de la codificacion del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentex-ai/SonicBridge-Wan
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Modelo base SonicDecision-Ultra: https://huggingface.co/agentex-ai/SonicDecision-Ultra
- Modelo base multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Demo EN: https://huggingface.co/agentex-ai/SonicBridge-Wan/resolve/main/assets/demo_wan22_en.mp4
- Demo ZH: https://huggingface.co/agentex-ai/SonicBridge-Wan/resolve/main/assets/demo_wan22_zh.mp4
