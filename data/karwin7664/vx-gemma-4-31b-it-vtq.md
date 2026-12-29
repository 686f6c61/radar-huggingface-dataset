# karwin7664/VX-Gemma-4-31B-it-VTQ

## Resumen

VX-Gemma-4-31B-it-VTQ es una cuantización de pesos en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 bajo la librería voltaxceed-dense. Se trata de un artefacto de inferencia (no de un entrenamiento nuevo) convertido directamente desde los pesos oficiales del modelo base, con 30.697.345.340 parámetros según los metadatos del Hub y un repositorio de 29,6 GB.

El objetivo del paquete es ejecutar un modelo denso de 31B en GPUs NVIDIA con memoria limitada mediante cuantización vectorial VTQ 1.0 (calibration-free, GGUF v3) y decodificación especulativa con un drafter DFlash de 5 capas y bloque 16 incluido en el repositorio. La propuesta se orienta a hardware Volta (V100), aunque el ecosistema declara compatibilidad con Turing, Ampere, Ada, Hopper y Blackwell.

Su relevancia práctica radica en la relación memoria/rendimiento: la variante T3P5 ocupa 12,05 GiB y, según los datos del autor, permite ejecución completa en una V100 de 16 GB con drafter y caché KV de 32K. Sin embargo, la información proporcionada no documenta la arquitectura interna del modelo base, la longitud de contexto oficial ni datos de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (tag voltaxceed-dense); arquitectura interna del modelo base no disponible |
| Parametros totales | 30.697.345.340 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor menciona 32K de cache KV como referencia de despliegue) |
| Tipos de cuantizacion | VTQ_T3P5 (FFN T3P5 + atencion/head T4, ~3,65 bpw) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles en metadatos; validacion del autor en ingles y coreano (EN + KO) |
| Licencia | gemma |
| Formato de pesos | GGUF v3 (libreria voltaxceed-dense) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento: los pesos se convierten desde google/gemma-4-31B-it mediante VTQ 1.0, un cuantizador vectorial de rejilla (vector/lattice) para GGUF v3 que el autor define como libre de calibracion. Se ofrecen dos niveles de precision: VTQ_T3P5, con capas FFN a T3P5 y atencion/head a T4 (~3,65 bpw, 12,05 GiB), y VTQ_T4 uniforme (~4,13 bpw, SQNR de 22,3 dB, 14,76 GiB). La arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, datos de preentrenamiento y si hubo RLHF o DPO) no se detalla en la informacion disponible.

El paquete incorpora un drafter de decodificacion especulativa DFlash (5 capas, bloque B=16, cuantizado en VTQ_T4, 756 MiB) para acelerar la generacion. El autor afirma verificacion end-to-end en GPU fisica con generacion coherente en ingles y coreano y verificacion especulativa sin perdida, con sumas de comprobacion en SHA256SUMS.txt. El runtime previsto es CUDAXceed (y sus forks por arquitectura), con motores objetivo especificos para Volta, Turing, Ampere, Ada, Hopper y Blackwell.

## Capacidades

- Generacion de texto en ingles y coreano segun la validacion declarada por el autor; otros idiomas no disponibles.
- Generacion de codigo: el autor reporta pruebas en suites de codigo (binary_search) y generacion estructurada.
- Decodificacion especulativa integrada mediante el drafter DFlash incluido.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Razonamiento de multiples pasos, tool calling, vision, audio y modo de razonamiento con etiquetas think: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en V100 de 16 GB: la variante T3P5 (12,05 GiB) permite cargar el modelo completo en VRAM junto con el drafter DFlash y una cache KV de 32K, habilitando inferencia de un modelo de 31B en GPUs Volta sin offload.
- Generacion de codigo asistida de baja latencia: con el drafter DFlash, el autor reporta 128,13 tok/s en la prueba de codigo binary_search (E[tau]=7,50), adecuado para autocompletado y generacion de funciones en editores o pipelines internos.
- Salida estructurada: la prueba Structured (1 a 200) alcanza 236,06 tok/s con E[tau]=13,42, lo que resulta adecuado para generar JSON u otros formatos en tareas de extraccion e integracion de APIs.
- Redaccion de prosa a velocidad moderada: 52,82 tok/s en la prueba Prose (hash-map), suficiente para resumenes, borradores y respuestas conversacionales en entornos con una sola V100.
- Experimentacion en investigacion con modelos cuantizados: el paquete permite comparar VTQ_T3P5 frente a VTQ_T4 (SQNR 22,3 dB) y evaluar el impacto de la decodificacion especulativa sin perder verificacion de integridad.
- Servicios self-hosted compatibles con endpoints: el tag endpoints_compatible facilita exponer el modelo mediante una API HTTP propia en infraestructura con GPUs Ampere (A100) o superiores usando los forks correspondientes de CUDAXceed.

## Benchmarks y rendimiento

Datos declarados por el autor (hardware real, best-of-3, suites sparkDash EN y sparkDash-KO):

| Configuracion | Suite | Temperatura | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---:|---|
| V100, VTQ_T3P5 (AR pura) | sparkDash EN Code | 0,0 | 30,52 | 1,00 (linea base) |
| V100, VTQ_T3P5 + DFlash | sparkDash EN Structured (1 a 200) | 0,0 | 236,06 | E[tau]=13,42, sin perdida |
| V100, VTQ_T3P5 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 128,13 | E[tau]=7,50, sin perdida |
| V100, VTQ_T3P5 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 52,82 | Sin perdida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,05 GiB para VTQ_T3P5 y 14,76 GiB para VTQ_T4, mas 756 MiB del drafter DFlash; a ello se suma la cache KV (el autor cita 32K como valor de referencia en V100 de 16 GB).
- GPU objetivo principal: Volta (V100 y Titan V, sm_70), con la variante T3P5 indicada para V100 de 16 GB y la T4 para V100 de 32 GB o RTX 3090 de 24 GB.
- Otras GPU compatibles segun el ecosistema: Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, RTX 50, RTX PRO 6000).
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con VTQ_T4 y en modelos con al menos 16 GB de VRAM con VTQ_T3P5.
- Opciones de despliegue: hub CUDAXceed y forks especificos por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). Soporte de vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: segun los datos del autor, entre 30,52 tok/s en autoregresivo puro y 236,06 tok/s con DFlash en salida estructurada sobre V100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| VX-Gemma-4-31B-it-VTQ | 30,7B densos | No disponible (referencia de 32K KV en despliegue) | VTQ_T3P5 (~3,65 bpw) y VTQ_T4 (~4,13 bpw), GGUF v3 | gemma | 30,52 a 236,06 tok/s en V100 (sparkDash) |
| google/gemma-4-31B-it | 31B (metadatos del Hub) | No disponible | Pesos originales | gemma | No disponible |
| z-lab/gemma-4-31B-it-DFlash | Drafter especulativo de 5 capas | No aplica | DFlash B=16, VTQ_T4 en este paquete | No disponible | E[tau] de 7,50 a 13,42 en las pruebas del autor |

Otras alternativas comparables de la misma categoria no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion VTQ_T3P5 a ~3,65 bpw introduce degradacion respecto a los pesos originales; la variante T4 reporta SQNR 22,3 dB, valor que debe contrastarse con evaluaciones de calidad propias.
- Solo hay validacion publicada del autor en ingles y coreano; el comportamiento multilingue, incluido el espanol, no esta verificado.
- La licencia gemma impone condiciones de uso comercial y de distribucion derivadas de los terminos de Gemma; deben revisarse antes de un despliegue en produccion.
- El formato GGUF v3 y la libreria voltaxceed-dense implican dependencia del runtime CUDAXceed y sus forks; no se confirma compatibilidad con motores estandar como vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion: inherente a un modelo de lenguaje generativo; no se han facilitado evaluaciones de fiabilidad ni tasas de alucinacion.
- Los benchmarks disponibles provienen del propio autor (best-of-3, suites propias sparkDash), sin comparacion independiente ni resultados de MMLU, HumanEval o GSM8K.
- El repositorio tiene 0 likes y 3276 descargas; no hay evidencia de adopcion amplia ni revision por terceros.
- La longitud de contexto real del modelo base no se especifica; el valor de 32K corresponde a una configuracion de cache KV, no a una especificacion confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
