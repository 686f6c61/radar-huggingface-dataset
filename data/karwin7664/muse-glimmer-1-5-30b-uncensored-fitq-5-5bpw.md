# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw es un checkpoint cuantizado del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, convertido y verificado por el usuario karwin7664 mediante FITQ 1.0 (Fewest-Instruction Trellis Quantization). El modelo base es un VLM de 30.000 millones de parametros orientado a tareas image-text-to-text, aunque en los metadatos del Hub figuran 2.772.159.744 parametros de pesos indexados.

La relevancia de esta ficha radica en el formato: FITQ 1.0 es un formato portable a nivel de hardware que permite ejecutar el mismo archivo `.fitq` en CUDA `sm_70+`, `sm_80+` y Apple Metal sin reconversión por arquitectura. El checkpoint está calibrado para un presupuesto de 24 GiB de VRAM con KV en `q8` y una ventana efectiva de 32k tokens, con un bitrate efectivo de 5,50 bpw (21,95 GB).

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial siempre que se respeten las atribuciones del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el formato de cuantizacion FITQ 1.0 es trellis quantization) |
| Parametros totales | 30B segun el nombre del modelo; los metadatos del Hub reportan 2.772.159.744 pesos indexados |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (configuracion de cuantizacion objetivo del checkpoint) |
| Tipos de cuantizacion | FITQ 1.0 (fewest-instruction trellis quantization), 5,50 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`.fitq`, binario; no GGUF pese al tag) + `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

Se trata de un checkpoint derivado y cuantizado, no de un entrenamiento nuevo: el autor ha aplicado FITQ 1.0 (Fewest-Instruction Trellis Quantization) sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. FITQ se describe como un esquema de cuantizacion trellis determinista y portable entre arquitecturas GPU: el mismo archivo `.fitq` se ejecuta en CUDA `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y Apple Metal sin reconversión específica por arquitectura.

El proceso de conversión se realizó en "EPYC2 FITQ Model Factory", con perfil `--quality fast`, presupuesto de 24 GiB de VRAM, KV cache en `q8` y contexto objetivo de 32k tokens. La verificación de integridad se indica como `fitq verify PASS` con un SHA-256 (`f831909d26d9ded7d85afc0b...`), disponible en `SHA256SUMS.txt`. Los datos de composición del dataset de entrenamiento, número de tokens y método de alineación (RLHF, DPO u otros) no están disponibles en la información proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado: conversational).
- Procesamiento multimodal de imagen y texto (pipeline: image-text-to-text), es decir, entrada de imagenes junto con prompt textual.
- Razonamiento y comprension de contexto de hasta 32k tokens en la configuracion cuantizada.
- Modelo "uncensored" segun el nombre del modelo base, con la caveat de que esto se refiere a un ajuste de rechazo reducido en el modelo original, no a una garantia de calidad ni seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues especificas: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia multimodal en equipos de 24 GB: el checkpoint esta calibrado para caber en una RTX 3090 (24 GiB) con KV `q8` y contexto de 32k, lo que permite ejecutar sobre imagen y texto en escritorio sin servidor dedicado.
- Prototipado de asistentes visuales en local: analisis de capturas, extraccion de informacion de imagenes y generacion de descripciones conversacionales, aprovechando la ventana de 32k para concatenar muchas imagenes o turnos previos.
- Evaluacion de cuantizacion oportuna: comprobar el impacto de 5,50 bpw sobre un modelo de 30B frente al peso original en tareas de percepcion visual, mediante `fitq verify` y comparativas de calidad.
- Despliegue multiplataforma: usar el mismo archivo `.fitq` en estaciones con Ampere, Ada, Hopper, Blackwell, Volta o Apple Metal sin reconversión, lo que simplifica el empaquetado en entornos heterogeneos.
- Integracion en entornos de desarrollo: cargar el modelo en pipelines de investigacion sobre conversacion con imagenes, usando las etiquetas de prompt del autor original.
- Generacion de descripciones y catalogado de imagenes en lote: con 32k de contexto es posible procesar lotes de descripciones dentro de un mismo prompt, reduciendo la sobrecarga de arranque de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de integridad `fitq verify PASS`, el bitrate de 5,50 bpw, el tamano de 21,95 GB y el objetivo de 24 GiB de VRAM con KV `q8`. No hay cifras de MMLU, HumanEval, GSM8K ni de tareas visuales.

## Requisitos de hardware

- VRAM estimada: 24 GiB segun el autor (perfil de referencia: RTX 3090 24 GB, `sm_86`, KV en `q8`, contexto 32k).
- GPU objetivo: NVIDIA RTX 3090 24 GB; compatible con Ampere (A100, RTX 30), Ada (RTX 40), Hopper (H100), Blackwell (RTX 50 / RTX PRO 6000), Volta (V100) y Apple Metal, segun la documentacion del formato FITQ.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090/4090 con margen ajustado, RTX 5090, RTX PRO 6000). En tarjetas de 16 GB o menos no cabe tal cual.
- Opciones de despliegue:
  - CUDAXceed (hub unificado del ecosistema Xceed, soporte `sm_61..sm_121a`).
  - Forks especificos: AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense.
  - Apple Metal para ejecucion en macOS.
  - llama.cpp, vLLM, Ollama y TGI: no disponibles (el formato `.fitq` no es GGUF ni safetensors; el tag `gguf` no corresponde al formato real).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw | 30B (2.772.159.744 pesos indexados) | 32k | FITQ 1.0, 5,50 bpw | Apache 2.0 | Hugging Face, 638 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | pesos completos | Apache 2.0 | Hugging Face (modelo base) |
| Otros VLM de 30B cuantizados en formato portable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento con alternativas de la misma categoria no puede establecerse: no hay benchmarks publicados para este checkpoint ni datos del modelo base disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad tras cuantizacion: 5,50 bpw sobre un modelo de 30B con perfil `--quality fast` puede degradar tareas de percepcion fina y razonamiento visual; no hay evaluacion cuantitativa publicada.
- Estado "uncensored": el nombre indica ajuste de rechazo del modelo base, lo que implica mayor riesgo de imagenes o texto sensible; conviene filtrar y moderar en producción.
- Riesgo de alucinacion en descripciones visuales: no hay evidencia de benchmarks que mida fidelidad visual tras el cuantizado.
- Idiomas: no disponibles en la model card; no se puede afirmar soporte multilingue.
- Licencia Apache 2.0 favorable para uso comercial, pero exige conservar la atribución y el texto de licencia del modelo base.
- Compatibilidad de formatos: solo ejecutable con FITQ/CUDAXceed y sus forks; no es un GGUF de llama.cpp ni un safetensors de transformers, pese al tag `gguf`.
- Tamaño real: los metadatos del Hub reportan 2.772.159.744 parametros indexados frente a los 30B del nombre; conviene verificar antes de planificar memoria.
- Riesgo de proliferacion de repositorios: comunidad reducida (638 descargas, 1 like) y documentación bilingüe muy extensa pero centrada en el ecosistema Xceed.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VoltaXceed / TuringXceed / AmpereXceed / AdaXceed / BlackwellXceed (full MoE + Dense): https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Foro de discusion y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
