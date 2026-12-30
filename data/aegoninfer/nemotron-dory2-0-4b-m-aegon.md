# AegonInfer/Nemotron-Dory2.0-4B-M-aegon

## Resumen

Nemotron-Dory2.0-4B-M-aegon es un empaquetado cuantizado en formato `.aegon` v1 del modelo `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, preparado por AegonInfer para su motor de inferencia Aegon, orientado a ejecucion on-device en Android (NPU Qualcomm Hexagon v75, GPU Adreno mediante Vulkan y CPU). El modelo base lo desarrolla NVIDIA Labs y emplea una arquitectura hibrida denominada Gated DeltaProduct (GDP) con recurrencia latente elastica, con un total de 4.000 millones de parametros.

La peculiaridad tecnica mas destacable es que el numero de loops de la recurrencia latente es configurable por token entre 1 y 4 (2 por defecto), lo que permite intercambiar calidad por velocidad de decodificacion en el propio dispositivo. El archivo `.aegon` incluido ocupa 2,28 GB y usa cuantizacion simetrica de 4 bits por grupo de 32 elementos (4,5 bits por peso), calibrada con GPTQ.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo de 4B con atencion hibrida sobre hardware movil de gama alta, sin SDK propietarios del fabricante, con velocidades de prefill superiores a 200 tokens por segundo en la NPU Hexagon y decodificacion de 13-14 tokens por segundo en configuracion por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido Gated DeltaProduct (GDP) + Attention, con recurrencia latente elastica (1-4 loops configurables por token) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_G32 simetrica (4 bits en grupo de 32, 4,5 bits/peso), escalas FP16 alineadas a 128 bytes; pesos RMSNorm en FP32; GPTQ con busqueda de escala MSE (K=2, KL 0,171 -> 0,060) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con `mmap`, tensores alineados a 128 bytes, config y tokenizer embebidos) |

## Arquitectura y entrenamiento

El modelo base, `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, utiliza un decoder hibrido que combina capas Gated DeltaProduct (GDP) con atencion y una recurrencia latente elastica: el numero de loops sobre el estado latente es configurable entre 1 y 4 por token, con 2 como valor por defecto. Esta estructura permite ajustar el coste computacional de forma dinamica, reduciendo el numero de pasos recurrentes cuando prima la latencia sobre la calidad.

El proceso de cuantizacion parte de los safetensors BF16 oficiales y aplica GPTQ con busqueda de escalas basada en MSE y calibracion KL de `K=2` por defecto (error KL reduce de 0,171 a 0,060). El resultado se empaqueta en formato `.aegon` v1 con grupos simetricos de 32 elementos en disposicion SoA, disenado para cargas directas en Hexagon HMX/HVX, Vulkan DP4A y CPU NEON sin copias intermedias. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si el modelo base recibio etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en modo base (no instruct), con el pipeline `text-generation`.
- Recurrencia latente elastica configurable: el usuario puede ejecutar entre 1 y 4 loops por token segun el equilibrio velocidad/calidad deseado.
- Inferencia on-device en Android sobre tres backends: NPU Hexagon v75 (HMX/HVX), GPU Adreno (Vulkan 1.3) y CPU.
- Arranque zero-copy mediante `mmap` gracias a la alineacion a 128 bytes de todos los tensores.
- Compatibilidad con decodificacion determinista (`--temp 0`) verificada en los benchmarks oficiales.
- Capacidades de tool calling, agentes, vision o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales offline en Android: el modelo puede ejecutarse integramente en un Galaxy S24 Ultra en la NPU Hexagon, sin conexion a red y sin SDK de fabricante, resolviendo tareas de generacion de texto con arranque instantaneo por `mmap`.
- Generacion de texto sensible a la latencia: con `K=1` se alcanzan 301,9 tok/s de prefill y ~19 tok/s de decodificacion en Hexagon, adecuado para completado rapido de frases o autocompletado on-device.
- Razonamiento de mayor calidad con coste latente controlado: con `K=4` en NPU se obtienen 8,4 tok/s de decodificacion, suficiente para tareas de analisis o explicacion generadas por lotes en el dispositivo.
- Aplicaciones de privacidad estricta (salud, legal, notas personales): al no requerir backend remoto ni SDK propietario, todos los datos del usuario permanecen en el dispositivo.
- Experimentacion con arquitecturas recurrentes hibriles: investigacion de los efectos de la recurrencia latente elastica (<think> etiquetas think no aplican aqui) comparando `K=1..4` sobre el mismo modelo y hardware.
- Prototipado de agentes on-device en entornos Android: uso de la CLI `aegon-cli` para evaluar el balance latencia/calidad en tareas como resumen, reescritura o planificacion en local antes de llevarlo a una app.

## Benchmarks y rendimiento

Mediciones oficiales en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Hexagon v75 + Adreno 750, `--temp 0`, sin SDK propietarios):

| Loops (`K`) | Hexagon HMX prefill (1.159 tok) | Hexagon decode | Vulkan prefill (740 tok) | Vulkan decode | Peak RSS (NPU / GPU) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `K=1` | 301,9 tok/s | 19,0 tok/s | 125,6 tok/s | 23,0 tok/s | 1,93 / 2,30 GiB |
| `K=2` (defecto) | 208,4 tok/s | 13,4-14,0 tok/s | 98,0 tok/s | 16,6 tok/s | 1,93 / 2,33 GiB |
| `K=3` | 161,5 tok/s | 10,1 tok/s | 64,9 tok/s | 12,8 tok/s | 1,95 / 2,33 GiB |
| `K=4` | 132,7 tok/s | 8,4 tok/s | 46,0 tok/s | 9,6 tok/s | 1,95 / 2,33 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente en memoria unificada: el archivo pesa 2,28 GB (2,13 GiB); el Peak RSS medido es de 1,93 GiB en NPU y 2,30-2,33 GiB en el backend Vulkan.
- GPU/NPU recomendadas: Qualcomm Hexagon v75 (Snapdragon 8 Gen 3) y Adreno 750 con Vulkan 1.3; el diseno apunta a otros Snapdragon modernos con soporte de HMX/HVX, aunque solo se han verificado cifras en S24 Ultra.
- Cabe en dispositivo movil de gama alta, no en GPU de escritorio (el formato `.aegon` es especifico del motor Aegon para Android).
- Opciones de despliegue: `aegon-cli` con `--backend hexagon` o `--backend vulkan`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill 132,7-301,9 tok/s en Hexagon; decodificacion 8,4-19,0 tok/s en Hexagon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Dory2.0-4B-M-aegon | 4B | No disponible | Aegon (.aegon, Android) | OpenMDW-1.1 | Hugging Face (0 descargas, 0 likes) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B | No disponible | Safetensors BF16,框架 general | OpenMDW-1.1 | Hugging Face |
| Alternativas on-device comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han facilitado datos de otros modelos de la misma categoria (por ejemplo, otros LLM de ~4B orientados a ejecucion en movil) que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo base de generacion de texto, no ajustado a instrucciones; puede requerir prompts especificos para tareas de asistencia.
- No hay datos sobre sesgos, tasa de alucinacion ni calidad linguistica en la informacion disponible.
- No se especifica la longitud de contexto soportada; el prefill medido llega a 1.159 tokens en Hexagon, pero esto no fija el contexto maximo del modelo.
- Restricciones de licencia OpenMDW-1.1: el uso comercial esta sujeto a los terminos de dicha licencia y a los del modelo base de NVIDIA; conviene revisarlos antes de produccion.
- Dependencia de un stack especifico: el archivo `.aegon` solo es utilizable con el motor Aegon; no hay conversiones a GGUF documentadas.
- Verificacion limitada a un unico dispositivo (Galaxy S24 Ultra); el rendimiento en otros SoC o versiones de Android puede diferir.
- Repositorio sin descargas ni likes y creado el 24 de diciembre de 2026: modelo muy reciente y sin comunidad que lo valide.
- Las etiquetas de razonamiento no estan documentadas en la model card; si se usan prompts de tipo think en el base model, el comportamiento no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-M-aegon
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Motor Aegon: https://aegoninfer.dev
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Manifest de checksums: `manifest.json` en el repositorio del modelo
- Benchmark detallado: `BENCHMARKS.md` (§W y §X1) en el repositorio del modelo
