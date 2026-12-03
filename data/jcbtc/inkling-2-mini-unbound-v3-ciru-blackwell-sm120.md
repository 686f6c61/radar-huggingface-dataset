# jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Blackwell-sm120

## Resumen

Inkling-2-Mini-Unbound-v3-CIRU-Blackwell-sm120 es un paquete de despliegue y una cuantizacion precompilada del modelo multimodal `nokeepai/Inkling-2-Mini-Unbound` (version v3, con el complemento anti-overthinking "Prime"), cuyo origen ultimo es `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario jcbtc bajo licencia Apache 2.0 y esta especificamente optimizado para GPUs NVIDIA con arquitectura Blackwell y compute capability `sm_120`, en particular la GeForce RTX 5090 de 32 GiB. El modelo pesa 26.388.647.472 parametros (unos 26,4 mil millones) y sigue una arquitectura MoE segun las etiquetas del repositorio, con capacidades de vision e imagen-a-texto.

El problema que resuelve es el de servir un modelo de gran contexto (hasta 1M de tokens) con vision y decodificacion especulativa en una unica GPU de consumo. Para ello el autor aplica una cuantizacion NVFP4 (E4M3-optimal en las capas L20-23) sobre los pesos originales, reduciendo el peso a 17,615 GB (1,911 GB menos que el MXFP8 de origen) y dejando el modelo cargado en unos 14,83 GiB de VRAM. El paquete incluye ademas un overlay completo de vLLM para `sm_120`, Dockerfile, scripts de servicio, herramientas de cuantizacion y manifiestos de integridad.

Es relevante ahora porque demuestra que un modelo de 26B con contexto de 512K-1M y vision puede ejecutarse de forma integra en memoria GDDR7 de una RTX 5090, con velocidades de decodificacion de un solo flujo cercanas a 458 tok/s y agregadas de hasta 5.805 tok/s en C64, ademas de una fidelidad logit cercana al BF16 de referencia. La variante "Unbound" implica que se han eliminado los mecanismos de rechazo (abliterated/uncensored), lo que la orienta a investigacion local, red-teaming y flujos agenticos controlados por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiquetas del repositorio); transformer multimodal con vision |
| Parametros totales | 26.388.647.472 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K con Vision + DFlash 2 (532.982 tokens KV); 1M completo (1.060.917 tokens KV) |
| Tipos de cuantizacion | NVFP4 (E4M3-optimal en capas L20-23), INT8, FP8, MXFP8 de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,3 GB); pesos objetivo cargados 14,83 GiB |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, del que no se detallan en la informacion disponible ni la composicion del dataset ni el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Las etiquetas del repositorio indican arquitectura MoE, capacidad multimodal (vision, image-text-to-text) y soporte de contexto largo. La variante `nokeepai/Inkling-2-Mini-Unbound` v3 incorpora el complemento "Prime" orientado a mitigar el sobrepensamiento (anti-overthinking) y elimina los mecanismos de rechazo de los pesos originales.

La contribucion tecnica de este checkpoint es la capa de cuantizacion y despliegue: cuantizacion NVFP4 con seleccion E4M3-optimal en las capas L20-23, un overlay de 20 ficheros para vLLM compilado para `sm_120`, decodificacion especulativa DFlash 2 (descrita como probabilisticamente sin perdida) y gestion de KV cache que permite mantener 512K tokens con vision o 1M sin vision en 32 GiB de GDDR7. Se incluyen scripts de cuantizacion (`quantize_coda_nvfp4.py`) y manifiestos SHA256 para verificar integridad de pesos y paquete.

## Capacidades

- Generacion de texto y razonamiento de proposito general, incluyendo prompts de codigo (Python, C++20) y pruebas de matematicas formales segun los benchmarks del autor.
- Vision e imagen-a-texto: pipeline `image-text-to-text`, con recuperacion verificada sobre entradas de imagen (`image:4`, exact_match = True).
- Contexto largo: recuperacion exacta tipo needle verificada a 93K y 186,5K tokens, con soporte declarado hasta 512K con vision y 1M sin vision.
- Tool calling nativo (`inkling` tool calling) segun la model card.
- Flujos agenticos y razonamiento multi-paso, con el complemento Prime para reducir sobrepensamiento.
- Decodificacion especulativa DFlash 2 integrada para acelerar la generacion.
- Modo sin censura (abliterated/unbound): pesos sin mecanismos de rechazo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos y recuperacion de informacion: con 512K-1M tokens de contexto y recuperacion exacta verificada a 93K y 186,5K, el modelo puede ingerir manuales, expedientes o bases de codigo completas y responder consultas concretas sin trocear el material.
- Procesamiento de imagenes en flujos locales: al soportar image-text-to-text con vision verificada, sirve para describir capturas, extraer datos de graficos o auditar interfaces a partir de imagenes en una unica GPU de consumo.
- Red-teaming y evaluacion de seguridad: la variante Unbound, sin guardarrailes, es adecuada para probar la robustez de filtros, estudiar comportamientos de rechazo y generar casos adversarios en entornos controlados.
- Asistencia a la programacion en local: los benchmarks de HumanEval+ (150/164, 91,46% pass@1) y las pruebas con Python y C++20 indican uso viable como copiloto de codigo en una RTX 5090, con tool calling para integrarse en pipelines.
- Agentes autonomos de multiples pasos: el soporte de tool calling nativo y el modo anti-overthinking permiten construir agentes que planifican, invocan herramientas y razonan sobre resultados con latencia baja (458 tok/s en un solo flujo).
- Servicio de inferencia de alta concurrencia: con rendimiento agregado de 928/1.601/2.356/2.800 tok/s en C4/C8/C16/C32, es apto para desplegar un endpoint interno que atienda a varios usuarios simultaneos en una sola GPU.
- Generacion de ficcion y contenido creativo sin restricciones: orientado explicitamente por el autor a ficcion y escritura creativa controlada por el usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en la misma RTX 5090 de 32 GiB:

| Metrica | Strata 0.1.71 (SQv2-20 + DFlash 2) | Unbound v3 CIRU Blackwell | Official CIRU Blackwell |
|---|---:|---:|---:|
| B=1 prompts reales, media (T=0.0) | 330,8 tok/s (pico 361,9) | 457,8 tok/s (pico 605,5) | 406,8 tok/s (pico 443,9) |
| B=1 prompts reales, media (T=0,6) | 202,7 tok/s (pico 258,2) | 458,7 tok/s (pico 631,3) | 400,0 tok/s (pico 527,0) |
| HumanEval+ 164 tareas (low effort) | 88,22 s; 152/164 (92,68%) | 22,49 s; 150/164 (91,46%) (C32) | 17,75 s; 152/164 (92,68%) (C64) |
| Decodificacion concurrente corta C4/C8/C16/C32 (T=0.0) | 483/797/732/1.067 tok/s | 928/1.601/2.356/2.800 tok/s (512K) | 902/1.601/2.562/3.952 (C64: 5.805) |
| Fidelidad Gold BF16-KV (1.174 pos.) | no disponible | KL 0,01393; 97,96% Top-1 | KL 0,01304; 97,61% Top-1 (+0,18% PPL) |
| VRAM objetivo cargada | 18,04 GB (fichero .strata) | 14,83 GiB (−2,81 GiB objetivo; −3,18 GiB con DF2) | 14,83 GiB |
| Recuperacion needle 93K y 186,5K | no disponible | HIT = True (296,6 / 282,8 tok/s TG) | Verificado |
| Vision en vivo (image:4) + DFlash 2 | no disponible | exact_match = True; 558,2 tok/s | Verificado |
| Contexto maximo en 32 GiB | offload de KV a host en C32/C64 | 512K Vision+DF2 (532.982 t) / 1M (1.060.917 t) | 512K Vision+DF2 / 1M (1.060.917 t) |

Decodificacion B=1 por prompt (Unbound v3 / Official / Strata), T=0.0 y T=0.6:

| Prompt | T=0.0 | T=0.6 |
|---|---:|---:|
| Codigo corto | 472,0 / 421,1 / 361,9 tok/s | 401,3 / 397,2 / 197,3 tok/s |
| Python Tarjan SCC | 393,5 / 397,3 / 285,3 tok/s | 392,0 / 343,3 / 195,7 tok/s |
| C++20 Lock-Free RingBuf | 360,1 / 364,9 / 318,1 tok/s | 410,2 / 332,4 / 159,4 tok/s |
| Prueba matematica formal | 605,5 / 443,9 / 357,7 tok/s | 631,3 / 527,0 / 258,2 tok/s |
| Media de 4 prompts | 457,8 / 406,8 / 330,8 tok/s | 458,7 / 400,0 / 202,7 tok/s |

## Requisitos de hardware

- VRAM estimada: 14,83 GiB de pesos objetivo cargados; el paquete completo ocupa 17,615 GB en disco y el repositorio 18,3 GB. Con KV cache de 512K y vision se mantiene dentro de los 32 GiB de la RTX 5090; el contexto de 1M requiere prescindir de vision segun la configuracion del autor.
- GPU recomendada: NVIDIA GeForce RTX 5090 (32 GiB GDDR7, `sm_120`). El overlay esta compilado especificamente para `sm_120`; no se garantiza funcionamiento en otras arquitecturas sin recompilar.
- Cabe en GPU de consumo: si, en RTX 5090. No hay datos para otras GPU de consumo.
- Opciones de despliegue: vLLM con overlay `sm_120` incluido, Dockerfile y `serve.sh` con presets; cuantizacion preparada para NVFP4/INT8/FP8. No se mencionan llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 458,7 tok/s de media en un solo flujo (pico 631,3); 928/1.601/2.356/2.800 tok/s en C4/C8/C16/C32; 5.805 tok/s en C64 con la version oficial; HumanEval+ completo en 22,49 s (C32) o 17,75 s (C64, oficial).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-CIRU-Blackwell-sm120 | 26,4B (MoE) | 512K con vision / 1M sin vision | 458,7 tok/s B=1; HumanEval+ 91,46% pass@1 | Apache 2.0 | Hugging Face (122 descargas) |
| Inkling-2-Mini-CIRU-512K-1M-NVFP4-KV (oficial, mismo autor) | 26,4B (MoE) | 512K con vision / 1M sin vision | 400,0 tok/s B=1; HumanEval+ 92,68% pass@1; mejor fidelidad KL 0,01304 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Unbound-v3-CIRU-Halo-Agent-gfx1151 (AMD) | 26,4B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Strata 0.1.71 (SQv2-20 + DFlash 2) | no disponible | no disponible | 202,7 tok/s B=1; HumanEval+ 92,68% en 88,22 s | no disponible | no disponible |

No se dispone de datos de modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/unbound): los pesos han eliminado los mecanismos de rechazo y no se han vuelto a aplicar guardarrailes. No es apto para uso comercial orientado al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de veracidad; como todo modelo generativo, puede producir contenido incorrecto con aparente seguridad.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Dependencia de hardware: el overlay vLLM esta compilado para `sm_120` (RTX 5090); en otras GPU requiere recompilacion y puede no funcionar directamente.
- Limitaciones de contexto: el contexto de 1M no admite vision simultaneamente en 32 GiB; el uso de 512K con vision reduce el margen de KV cache.
- Fidelidad de cuantizacion: aunque la fidelidad es alta (KL 0,01393, 97,96% Top-1 frente a BF16), existe una desviacion residual respecto a los pesos originales; max KL alcanza 1,126 en posiciones aisladas.
- Madurez: el modelo se publico el 28 de noviembre de 2026 y cuenta con 122 descargas y 2 likes, por lo que la validacion por parte de la comunidad es todavia escasa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de guardarrailes traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Blackwell-sm120
- Modelo base (Unbound v3): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version oficial Blackwell v3 (alineada): https://huggingface.co/jcbtc/Inkling-2-Mini-CIRU-512K-1M-NVFP4-KV
- Version AMD Strix Halo (`gfx1151`): https://huggingface.co/jcbtc/Inkling-2-Mini-Unbound-v3-CIRU-Halo-Agent-gfx1151
- Informe de benchmarks interactivo: https://llm.ciru.ai/research/inkling-2-mini-blackwell/
