# Jugan1996/LTX-2.5-22B-WarpBit-H4

## Resumen

LTX-2.5-22B-WarpBit-H4 es una cuantizacion de 4 bits del modelo LTX-2.5 de 22B parametros, un transformer de difusion (DiT) conjunto de audio y video desarrollado por Lightricks. La version cuantizada la publica el usuario Jugan1996 (Lishu Technologies) usando su runtime WarpBit v0.6, y reduce el checkpoint BF16 original de 39,13 GiB a 10,742 GiB (factor de reduccion de 3,64x) mediante cuantizacion data-free, sin calibracion ni destilacion.

El objetivo es claro: llevar un modelo insignia de generacion conjunta de audio y video de 22B a GPUs de consumo de 12-16 GB, con una perdida de calidad declarada de aproximadamente 20 dB SQNR (10,108% de RMSE ponderado). Segun las mediciones del autor, cabe residente en 9,769 GiB de VRAM y ejecuta una pasada de 768x512x49 fotogramas en menos de un segundo en una RTX 4090.

Es relevante ahora porque demuestra que la cuantizacion agresiva (4,125 bits por peso efectivos) puede hacer viables modelos de difusion audiovisual de gran escala en hardware domestico, y porque el runtime WarpBit ofrece kernels para NVIDIA (sm_80-sm_120) y AMD ROCm/HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) conjunto Audio+Video, LTX-2.5 |
| Parametros totales | 22B (21,00B en lineales; 20,54B cuantizados, 97,77%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | WarpBit v0.6 modo h4_chirp: 4,125 b/w nominal, 4,393 b/w efectivo total |
| Idiomas soportados | en, zh |
| Licencia | other (Lightricks LTX-2 Community License para pesos; runtime WarpBit AGPL-3.0 o comercial) |
| Formato de pesos | safetensors (3 shards, 10,742 GiB) |

## Arquitectura y entrenamiento

El modelo base es LTX-2.5, un transformer de difusion (DiT) de 22B parametros que genera audio y video de forma conjunta a partir de texto o condiciones multimodales. La cuantizacion WarpBit H4-Chirp actua sobre 1.442 capas lineales (20,54B de los 21,00B parametros, 97,77% de cobertura) y se aplica con un esquema data-free: no requiere conjunto de calibracion ni proceso de destilacion, lo que permite cuantizar el checkpoint original sin acceso a datos de entrenamiento.

El runtime WarpBit v0.6 incluye kernels CUDA para arquitecturas NVIDIA Ampere, Ada, Hopper y Blackwell (sm_80 a sm_120), y una compilacion HIP de fuente unica para AMD ROCm (verificado en RX 7900 XTX/W7900D gfx1100 y RX 9070 XT gfx1201). La decodificacion emplea atencion SDPA o SageAttn segun configuracion, con acumulacion en BF16 o FP16.

## Capacidades

- Generacion conjunta de audio y video (pipeline text-to-video con pista de audio sincronizada).
- Generacion condicionada por texto en ingles y chino.
- Resolucion y duracion configurables (benchmark del autor: 768x512, 49 fotogramas).
- Inferencia en GPU de consumo mediante runtime WarpBit y libreria diffusers (clase LTX2VideoTransformer3DModel).
- Compatibilidad con GPUs NVIDIA y AMD ROCm/HIP con el mismo checkpoint.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo generativo de medios, no un LLM.

## Casos de uso

- Generacion de video publicitario de bajo coste: el modelo produce clips de 768x512 con audio en una RTX 4090 en menos de un segundo por pasada, lo que permite iterar sobre guiones y variaciones visuales en un flujo de trabajo local sin depender de APIs en la nube.
- Prototipado de contenido audiovisual en estudios pequenos: con 10,7 GiB en disco y 9,8 GiB residentes, cabe en GPUs de 12 GB, de modo que un equipo de diseno puede generar borradores con audio sincronizado sin infraestructura dedicada.
- Investigacion en difusion audiovisual: la cuantizacion data-free con RMSE ponderado de 10,108% sirve como referencia para estudiar el impacto de precision reducida en DiT de gran escala, comparando contra el checkpoint BF16 original.
- Despliegue en hardware AMD: la compilacion HIP de fuente unica permite ejecutar el mismo checkpoint en RX 7900 XTX o RX 9070 XT, util en entornos donde no hay GPUs NVIDIA disponibles.
- Generacion de clips para redes sociales en chino o ingles: el soporte de ambos idiomas permite crear piezas localizadas sin cambiar de modelo.
- Integracion en pipelines de postproduccion: al cargar en diffusers (LTX2VideoTransformer3DModel) y con tiempos de carga de 4,95 s, el modelo se puede insertar en scripts automatizados que generen variantes de plano o inserts de audio.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA RTX 4090 24 GB (sm_89, CUDA 12.6, PyTorch 2.6) con 768x512x49 fotogramas Audio+Video:

| Metrica | Resultado |
|---|---|
| Tiempo de carga / lineales intercambiadas | 4,95 s (1.346 lineales, 97,77% cuantizado, 10,108% RMSE) |
| VRAM residente / pico (sin offload) | 9,769 GiB / 10,397 GiB |
| Latencia BF16-Acc + SDPA | 0,905 s/pasada |
| Full-Turbo (FP16-acc + SageAttn) | 1,059 s/pasada; coseno video 0,996451 / audio 0,999943 (0 NaN) |
| SQNR ponderado | ~20 dB |
| Reduccion de tamano | 3,64x (39,13 GiB a 10,742 GiB) |

No se han publicado resultados de benchmarks comparativos con otros modelos de generacion de video en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,769 GiB residente y 10,397 GiB pico sin offload para el modo H4-Chirp; la variante T2.5 del mismo autor ocupa 7,07 GiB en disco y 6,48 GiB residentes.
- GPU recomendadas: RTX 4090 24 GB (medido), y por tamano cabe en GPUs de 12-16 GB de consumo; el autor indica compatibilidad con Ampere, Ada, Hopper y Blackwell (sm_80 a sm_120).
- AMD: verificado en RX 7900 XTX / W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) mediante ROCm/HIP.
- Opciones de despliegue: runtime WarpBit (warpbit build o csrc/build_hip.sh) junto con diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: 0,905 s/pasada con BF16-Acc + SDPA y 1,059 s/pasada con FP16-acc + SageAttn en RTX 4090; el autor menciona 4,32 s/pasada para la variante T2.5 en una GPU de 8 GB (RTX 3060 en la imagen de benchmark referenciada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-2.5-22B-WarpBit-H4 | 22B (4,125 b/w) | 768x512x49f medido | other (LTX-2 Community + WarpBit AGPL/comercial) | Hugging Face, 10,742 GiB |
| LTX-2.5-22B-WarpBit-T2.5 | 22B (cuantizacion mas agresiva) | no disponible | other | Hugging Face, 7,07 GiB en disco |
| comfyicu/LTX-2.5 (BF16) | 22B | no disponible | other (LTX-2 Community) | Hugging Face, 39,13 GiB |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generacion de video en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: 10,108% de RMSE ponderado (~20 dB SQNR) frente al BF16 original; en produccion conviene validar la calidad visual y auditiva en el dominio concreto de uso.
- El modelo solo soporta ingles y chino; no hay soporte documentado de otros idiomas.
- La licencia de los pesos es la Lightricks LTX-2 Community License, con restricciones que deben revisarse antes de uso comercial; el runtime WarpBit es AGPL-3.0 o requiere licencia comercial (contacto: founder@lishudijun.com).
- El proyecto es una cuantizacion independiente de terceros, no afiliada ni respaldada por Lightricks.
- Las metricas de rendimiento publicadas corresponden a una unica GPU (RTX 4090) y a una resolucion concreta; el rendimiento en AMD ROCm se documenta como verificado a nivel de kernel y extremo a extremo, pero sin cifras de throughput por modelo en esta ficha.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, potencialmente amplificados por la precision reducida; no hay evaluacion cualitativa publicada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-H4
- Modelo base: https://huggingface.co/comfyicu/LTX-2.5
- Variante T2.5: https://huggingface.co/Jugan1996/LTX-2.5-22B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria de verificacion RTX 4090: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_24gb_h4_rtx4090.json
- Documentacion de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/LTX-2.5-22B-WarpBit-H4
