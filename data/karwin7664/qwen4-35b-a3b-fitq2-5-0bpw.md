# karwin7664/Qwen4-35B-A3B-FITQ2-5.0bpw

## Resumen
Qwen4-35B-A3B-FITQ2-5.0bpw es una cuantización de la variante MoE Qwen4-35B-A3B (Qwen) realizada por karwin7664 mediante el formato FITQ 2.0 (trellis quantization) a una tasa efectiva de 5,00 bpw. El checkpoint reduce los pesos GPU a 22,03 GiB (21,11 GiB de texto, 0,32 GiB de visión y 0,61 GiB de MTP drafter), permitiendo ejecutar el modelo base en GPUs de 24-32 GB de VRAM.

Es relevante porque la model card reporta una evaluación sobre 94.347 tokens held-out con 0,02061 KL medio, 95,86 % de acuerdo top-1 y una variación relativa de PPL de -0,14 % (2,3911 a 2,3877), es decir, prácticamente sin degradación frente al BF16 original. La inferencia depende del ecosistema CUDAXceed (forks por arquitectura: VoltaXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed), no de las herramientas habituales como llama.cpp o vLLM.

El modelo base parte de Qwen/Qwen4-35B-A3B bajo licencia Apache-2.0, pipeline image-text-to-text, y el checkpoint conserva el LICENSE verbatim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B), cuantizacion trellis FITQ 2.0 (container v2) |
| Parametros totales | 28.094.055.624 (metadatos del Hub); nominales 35B en el nombre del modelo |
| Parametros activos | no disponible (nombre A3B sugiere ~3B activos, no confirmado en la info) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 trellis a 5,00 bpw; vision y MTP drafter en fq6; cabeza de salida plain8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (19 shards, formato FITQ 2.0, herramienta fitq v2.0.1) |

## Arquitectura y entrenamiento
El parámetro base es un modelo MoE de Qwen (Qwen/Qwen4-35B-A3B). Esta ficha cuantiza sus pesos mediante FITQ 2.0 (trellis quantization de 15 códigos, container v2), con redondeo trellis de dos lados H_out y verificación posterior con `fitq eval`. El checkpoint incluye tres componentes: pesos de texto, torre de visión (fq6, 0,32 GiB), drafter MTP (fq6, 0,61 GiB) y una tabla Engram de 38,15 GiB en host RAM/storage en modo `exact`.

No hay datos en la model card sobre el entrenamiento del modelo base: número de tokens, composición del dataset, RLHF/DPO ni innovaciones de atención. Tampoco se detalla la arquitectura interna del transformer ni la configuración de expertos.

## Capacidades
- Generación de texto y conversación multilingüe (capacidad heredada del base; idiomas no especificados en la card).
- Procesamiento de imagen y texto (`image-text-to-text`, torre de visión cuantizada en fq6).
- Modalidad de razonamiento y decodificación especulativa mediante el drafter MTP incluido.
- Generación de código, matemáticas y razonamiento general: no hay pruebas específicas publicadas en la card.
- Soporte de tool calling y agentes: no documentado en la información disponible.
- Modo thinking con etiquetas think: no mencionado en la información disponible.
- Compatible con los motores CUDAXceed por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).

## Casos de uso
- Despliegue en GPU de consumo de gama alta: con 22,03 GiB de pesos GPU cabe en tarjetas de 24-32 GB (RTX 4090, RTX 5090, RTX PRO 6000), emulando el comportamiento BF16 sin descargar al host.
- Servicio de visión por imagen: la torre de visión en fq6 permite pipelines image-text-to-text (descripción de imágenes, VQA, extracción de datos) con el backbone MoE cuantizado.
- Chat multimodal e interno: adecuado cuando se prioriza fidelidad (0,02 KL, 95,86 % top-1) sobre tamaño, sirviendo como reemplazo casi sin pérdida del BF16 en entornos de 24-32 GB.
- Investigación sobre cuantización trellis: útil como caso de referencia FITQ 2.0 con métricas KL, top-1 top-5 y PPL frente al original.
- Evaluación de decodificación especulativa: el drafter MTP incluido (0,61 GiB) permite experimentar con aceleración de latencia en la cadena CUDAXceed.
- Prototipado de aplicaciones MoE con requisitos de memoria contenidos: reduce la huella GPU en más de la mitad respecto al BF16 (~76,3 GiB equivalentes de tabla Engram más pesos), aunque exige 48-64 GB de RAM host.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tokens evaluados (held-out) | 94.347 |
| KL medio | 0,02061 |
| KL macro por dominio | 0,01984 |
| Acuerdo top-1 | 95,86 % |
| Acuerdo top-5 | 99,92 % |
| Tasa de flip de alta confianza | 0,015 % |
| Delta PPL relativo | -0,14 % (2,3911 -> 2,3877) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM: 22,03 GiB de pesos GPU (21,11 GiB texto + 0,32 GiB visión + 0,61 GiB MTP); RAM host mínima recomendada de 48-64 GB para la tabla Engram exacta (38,15 GiB) en modo `exact`.
- GPU recomendadas: GPUs de 24-32 GB (RTX 4090, RTX 5090, RTX PRO 6000, L40S); también H100/A100 con soporte CUDAXceed/HopperXceed o AmpereXceed.
- GPUs de consumo: cabe en RTX 4090 (24 GB) y RTX 5090 (32 GB) con overhead reducido; no cabe en tarjetas de 16 GB sin offload.
- Despliegue: motores CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); no se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Almacenamiento: repositorio de 64,7 GB (60,23 GiB) en disco.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-5.0bpw | 28,09B (metadatos Hub) | no disponible | FITQ 2.0 5,00 bpw | Apache-2.0 | Hugging Face, CUDAXceed |
| Qwen/Qwen4-35B-A3B (BF16) | mismo base | no disponible | None | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El formato FITQ 2.0 requiere los motores CUDAXceed (v1.1 en desarrollo) y no es directamente consumible por llama.cpp, vLLM, TGI u Ollama.
- Necesita 48-64 GB de RAM host para la tabla Engram `exact`; sin ella, el comportamiento puede cambiar.
- La cuantización introduce 0,015 % de flips de alta confianza y 4,14 % de desacuerdo top-1, aceptable pero no nulo.
- No hay datos de contexto máximo, idiomas soportados ni sesgos del modelo base en la información disponible.
- Riesgo de alucinación inherente al base no evaluado en la card.
- Licencia Apache-2.0: uso comercial permitido manteniendo el LICENSE; los derechos sobre el modelo base de Qwen deben verificarse en su repositorio.
- Es un checkpoint de un tercero (karwin7664), no oficial de Qwen; conviene verificar reproducibilidad y métricas antes de producción.

## Enlaces
- Checkpoint: https://huggingface.co/karwin7664/Qwen4-35B-A3B-FITQ2-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador/setup: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X del autor: https://x.com/CudaXceed
- Herramienta fitq: https://github.com/Morrowmake/fitq
- Forks: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
