# AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp

## Resumen

Babelfish-30B-A3B-AX8860-llama.cpp es una conversión y cuantización del modelo Babelfish-30B-A3B (desarrollado por Timekettle, repositorio base `timekettle/Babelfish-SimulST`), un modelo multimodal de traducción simultánea de voz a texto entre inglés y chino. AXERA-TECH publica esta variante optimizada para ejecutarse en el NPU de cuatro núcleos del chip Axera AX8860 mediante el backend `ggml-axera` integrado en `llama.cpp`.

El modelo combina un transformer MoE de 48 capas con GQA, 128 expertos y enrutamiento top-8 (aproximadamente 30.500 millones de parámetros totales, de ahí el sufijo 30B-A3B), junto con un codificador de audio de 32 capas basado en Whisper-Conv. Soporta hasta 65.536 tokens de contexto y servicio concurrente de hasta N=8 peticiones con caché de prompt por slot.

La relevancia de esta ficha radica en que demuestra el despliegue de un modelo MoE multimodal de gran tamaño en hardware edge/NPU especializado (AX8860), con pesos cuantizados en formato NVFP4 (17,4 GB) y kernels `.axmodel` compilados para el NPU, lo que permite inferencia local de traducción de voz sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas GQA, 128 expertos, top-8) + codificador de audio Whisper-Conv de 32 capas |
| Parametros totales | 30.532.665.537 (~30,5 B) |
| Parametros activos | No disponible de forma explícita (MoE top-8 sobre 128 expertos; el sufijo A3B sugiere ~3 B activos) |
| Longitud de contexto | Hasta 65.536 tokens (KV Cache BF16 paginado en bloques de 256 tokens) |
| Tipos de cuantizacion | NVFP4 (con tensores `.scale` asociados) para el LM; F16 para el `mmproj` de audio |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Babelfish-30B-A3B-NVFP4.gguf`, 17,4 GB) + `mmproj-Babelfish-30B-A3B-F16.gguf` (1,3 GB) + kernels `.axmodel` |
| Pipeline | audio-text-to-text |
| Libreria | llama.cpp (backend `ggml-axera`) |
| Hardware objetivo | Axera AX8860 (4 núcleos NPU, DDR 8533 MT/s, CMM recomendado ≥ 24 GiB) |
| Software requerido | AX8860 Linux SDK V0.9.0 o superior |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) con 48 capas, atención GQA y 128 expertos con enrutamiento top-8, complementado por un codificador de audio de 32 capas de tipo Whisper-Conv que procesa la señal de voz. El modelo está diseñado para traducción simultánea de voz a texto (SimulST), es decir, traducir mientras se habla, con soporte bidireccional inglés↔chino. Los metadatos del Hub indican un total de 30.532.665.537 parámetros, y el nombre del modelo (30B-A3B) sugiere aproximadamente 3.000 millones de parámetros activos por token, aunque el dato exacto de parámetros activos no está publicado en la información disponible.

No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los documenta y el repositorio base no se ha inspeccionado en esta ficha. La innovación técnica destacable de esta variante es la cuantización NVFP4 con escalas por tensor para el LM y la compilación de kernels específicos para el NPU de AX8860: cuatro kernels `.axmodel` cubren el codificador de audio (`audio.enc`, 32 capas), el prefill MoE reutilizable de 4096 filas, el decode de 48 capas con LM Head y un decode fusionado con batch B=8 para concurrencia. El backend `ggml-axera` ejecuta estas operaciones sobre el NPU de cuatro núcleos con un tiempo de carga de los cuatro kernels de 1,32 s.

## Capacidades

- Traducción simultánea de voz a texto bidireccional inglés↔chino (pipeline `audio-text-to-text`).
- Codificación de audio mediante el codificador Whisper-Conv de 32 capas (procesa WAV de varios segundos; el ejemplo de 4,32 s se codifica en 32,1 ms en el NPU).
- Generación de texto conversacional en inglés y chino.
- Servicio concurrente de hasta N=8 peticiones con caché de prompt por slot y KV Cache paginado.
- Soporte de contexto largo de hasta 65.536 tokens (con `-np 8 -c 32768`, 4096 tokens por slot).
- Interfaz compatible con la API de OpenAI mediante `llama-server` (endpoints `/v1`), lo que permite integrarlo en clientes existentes.
- Modo CLI multimodal (`llama-mtmd-cli`) para traducción offline de archivos WAV.
- Inferencia con temperatura configurable (el benchmark publicado usa `--temp 0`).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Traducción simultánea en dispositivos edge: el modelo puede ejecutarse en una placa AX8860 con NPU de cuatro núcleos y traducir voz inglés↔chino en tiempo real (45,52 tokens/s en decode multimodal N=1), lo que lo hace adecuado para dispositivos de traducción portátiles o kioscos sin conexión a la nube.
- Atención al cliente bilingüe automatizada: con el servidor OpenAI-compatible y N=8 concurrentes, se pueden atender hasta ocho conversaciones simultáneas con caché de prompt por slot, reduciendo el TTFT a 56,3–65,3 ms en caso de hit de caché.
- Subtitulado y transcripción-traducción de reuniones: el contexto de hasta 65.536 tokens permite mantener el hilo de una reunión larga y traducir intervenciones sucesivas sin perder contexto previo.
- Integración en pipelines de transcripción: mediante `llama-mtmd-cli` se puede procesar por lotes archivos WAV (por ejemplo, grabaciones de 4,32 s como el ejemplo `en_birds.wav`) y generar traducciones en un flujo offline reproducible.
- Servicio de traducción en entornos sin GPU: al ejecutarse sobre NPU con pesos NVFP4 de 17,4 GB y CMM ≥ 24 GiB, es una alternativa a servidores con GPU para despliegues de bajo consumo energético.
- Prototipado de aplicaciones multilingües: la compatibilidad con la API de OpenAI permite sustituir un backend en la nube por este modelo local cambiando únicamente `base_url`, útil para pruebas de concepto y entornos con requisitos de privacidad de datos.
- Evaluación de cuantización NVFP4 en NPU: investigadores pueden usar los kernels y el `manifest.json` para estudiar el rendimiento de MoE top-8 en hardware especializado y comparar con implementaciones en GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a mediciones en placa AX8860 (4 núcleos NPU, DDR 8533 MT/s):

| Escenario | Configuración | Rendimiento medido |
|---|---|---|
| Codificador de audio (`audio.enc`) | WAV de 4,32 s (65 tokens), 4 núcleos NPU | 32,1 ms |
| Decode texto N=1 (`llama-server`) | `-ngl 99 -c 16384 --temp 0` | 47,64 tokens/s (21,0 ms/token) |
| Decode multimodal audio N=1 | `en_birds.wav` + prompt de 80 tokens, `-ngl 99` | 45,52 tokens/s (22,0 ms/token) |
| Decode texto concurrente N=4 | `-ngl 99 -np 8 -c 32768 -kvu` | 149,08 tokens/s agregado (37,27 tokens/s por vía) |
| Decode texto concurrente N=8 | `-ngl 99 -np 8 -c 32768 -kvu` | 172,63 tokens/s agregado (21,58 tokens/s por vía) |
| Concurrencia mixta N=8 (4 audio + 4 texto) | `-ngl 99 -np 8 -c 32768 -kvu` | 172,68–173,79 tokens/s agregado |
| Hit de caché de prompt N=8 | Caché de prompt activada por defecto | TTFT 56,3–65,3 ms; 179,24 tokens/s agregado |
| Carga de 4 kernels `.axmodel` | `audio.enc` + prefill + decode + decode.batch | 1,32 s |
| Arranque en frío del servidor | 17,4 GB NVFP4 + 1,3 GB F16 mmproj | ~27 s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, BLEU, etc.) en la información disponible; las cifras anteriores son métricas de rendimiento de inferencia en hardware AX8860.

## Requisitos de hardware

- VRAM/CMM estimada: el modelo NVFP4 ocupa 17,4 GB y el `mmproj` F16 1,3 GB, por lo que se recomienda un CMM disponible ≥ 24 GiB en la placa AX8860 para dejar margen al KV Cache y a los kernels.
- GPU recomendadas: no aplica; el despliegue está orientado exclusivamente al NPU del Axera AX8860 (4 núcleos). No se documenta soporte para GPU NVIDIA/AMD en esta conversión.
- ¿Cabe en GPU consumer?: no disponible; esta variante está compilada para el backend `ggml-axera` y no se indica compatibilidad con CUDA, ROCm ni Metal.
- Opciones de despliegue: `llama-server` (servidor HTTP compatible con OpenAI, N=1..8), `llama-mtmd-cli` (CLI multimodal audio/texto) y `llama-completion` (CLI de texto puro), todos estáticos y sin `.so` personalizadas; también `run.sh` como script de arranque.
- Latencia y throughput estimados: 21,0 ms/token en decode N=1 de texto; 22,0 ms/token en decode multimodal N=1; agregado de 172,63 tokens/s en N=8; TTFT de 56,3–65,3 ms con hit de caché de prompt; arranque en frío ~27 s.
- Software: AX8860 Linux SDK V0.9.0 o superior; verificar con `cat /proc/ax_proc/version`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `timekettle/Babelfish-SimulST` es la única alternativa documentada directamente en los metadatos, pero no se han publicado cifras comparativas en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Babelfish-30B-A3B-AX8860-llama.cpp (esta ficha) | ~30,5 B totales (MoE top-8) | 65.536 | Apache-2.0 | GGUF NVFP4 + kernels AX8860 |
| timekettle/Babelfish-SimulST (base) | No disponible | No disponible | Apache-2.0 | Repositorio Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para otras lenguas.
- El modelo está compilado y optimizado específicamente para el NPU Axera AX8860; no es portable directamente a GPU o CPU sin recompilar el backend.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo FP16 original; no se han publicado evaluaciones de calidad (BLEU, COMET, etc.) en la información disponible.
- El `mmproj` de audio (1,3 GB) no está incluido en este repositorio y debe descargarse del repositorio upstream `timekettle/Babelfish-SimulST`; sin él, el pipeline multimodal no funciona.
- El consumo de CMM crece con `-c` (contexto); configuraciones con contexto alto o N=8 pueden exceder la memoria disponible en placas con menos de 24 GiB.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mecanismos de mitigación específicos.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los kernels `.axmodel` distribuidos.
- El repositorio tiene pocas descargas (35) y likes (2) en el momento de la consulta, lo que sugiere una adopción limitada y poca validación comunitaria.
- Los binarios de `bin/` requieren permisos de ejecución; el script `run.sh` los añade automáticamente, pero una invocación directa puede fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp
- Repositorio upstream (modelo base): https://huggingface.co/timekettle/Babelfish-SimulST
- Descarga directa del `mmproj` de audio: https://huggingface.co/timekettle/Babelfish-SimulST/blob/main/Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf
- Enlace directo de descarga (resolve): https://huggingface.co/timekettle/Babelfish-SimulST/resolve/main/Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf
