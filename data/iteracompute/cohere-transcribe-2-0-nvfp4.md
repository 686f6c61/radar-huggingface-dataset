# IteraCompute/cohere-transcribe-2.0-NVFP4

## Resumen

IteraCompute/cohere-transcribe-2.0-NVFP4 es una compilación cuantizada en NVFP4 (W4A16) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado por Cohere y redistribuido por IteraCompute. El modelo original resuelve la transcripción de audio a texto en 14 idiomas combinando un codificador FastConformer de 48 capas con un decodificador Transformer GQA de 8 capas y cabezas CTC duales para alineación y marcas de tiempo a nivel de palabra. Esta versión reduce el peso de los pesos de 4,00 GiB a 1,50 GiB (un 62,4 % menos) manteniendo en BF16 nativo las partes críticas para la precisión temporal.

La relevancia de esta build es que hace viable la transcripción de alta concurrencia y la alineación forzada en GPUs de consumo con 4-8 GB de VRAM, algo imposible con el checkpoint BF16 original. Está pensada específicamente para hardware NVIDIA Blackwell (RTX 5090 y superiores) y se distribuye en formato `compressed-tensors` para su uso con vLLM. El modelo base tiene 2.147.302.279 parámetros y licencia Apache 2.0.

Es una ficha de interés para desarrolladores que despliegan ASR en producción con restricciones de memoria y necesitan marcas de tiempo precisas, no solo transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 48 capas) + Transformer GQA (decoder, 8 capas) con cabezas CTC duales de alineación |
| Parametros totales | 2.147.302.279 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16), group_size=16, escalas por bloque FP8-E4M3; tensores protegidos en BF16 nativo |
| Idiomas soportados | en, zh, ja, ko, vi, ar, de, el, es, fr, it, nl, pl, pt (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 2.963 tensores |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida encoder-decoder: un codificador FastConformer de 48 capas procesa el audio con un front-end de subsampling acústico, y un decodificador Transformer de 8 capas con atención GQA genera el texto. Incluye dos cabezas CTC auxiliares (`aux_ctc.heads.*` y `aux_ctc.boundary_head.*`, 40,5 MiB) que producen marcas de tiempo a nivel de palabra de 80 ms y límites de alineación forzada. Los embeddings de tokens están atados (16K entradas, 32,0 MiB).

Esta build concreta no reentrena el modelo: cuantiza 568 matrices lineales del encoder y el decodificador a NVFP4, pero preserva byte a byte en BF16 nativo las cabezas CTC, el front-end de audio, el puente encoder-decoder, los embeddings, las convoluciones depthwise, las BatchNorm y las RMSNorm (0,53 GiB en total). La cuantización usa escalas compartidas alineadas con vLLM en grupos cofusionados `(gate_proj, up_proj)` y `(q_proj, k_proj, v_proj)`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: inglés, chino, japonés, coreano, vietnamita, árabe, alemán, griego, español, francés, italiano, neerlandés, polaco y portugués.
- Marcas de tiempo a nivel de palabra con resolución de 80 ms mediante cabezas CTC duales.
- Alineación forzada (forced alignment) para obtener límites de segmentos precisos.
- Transcripción de audio en streaming y por lotes de alta concurrencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multimodales: únicamente audio a texto; no hay visión ni audio generativo.
- Modo thinking: no disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo genera marcas de tiempo por palabra que permiten segmentar intervenciones y atribuir frases a hablantes en pipelines posteriores, con un peso de solo 1,50 GiB que deja VRAM libre para el resto del stack.
- Subtitulado automático de vídeo: las marcas de 80 ms y la alineación forzada facilitan la sincronización de subtítulos en 14 idiomas, incluidos español, francés, alemán e italiano.
- Atención al cliente por voz: transcripción en tiempo real de llamadas multilingües en GPUs de 4-8 GB, con despliegue en vLLM para servir múltiples flujos concurrentes.
- Indexación y búsqueda de archivos de audio: transcripción masiva de podcasts o archivos históricos con marcas de tiempo para búsqueda por fragmentos.
- Subtitulado y transcripción en el borde (edge): al caber en 4 GB de VRAM en Blackwell, permite desplegar ASR en estaciones de trabajo o servidores pequeños sin GPUs de datacenter.
- Generación de datasets de voz para entrenamiento: transcripción de corpus de audio con alineación forzada para producir pares audio-texto etiquetados con tiempos.
- Accesibilidad: transcripción en vivo de clases o eventos en varios idiomas con latencia reducida gracias a la menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. Los únicos datos medidos que aporta la model card son de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 20,446 dB |
| SQNR mínimo | 20,40 dB |
| Reduccion de pesos vs BF16 | 62,4 % |
| Tamano safetensors | 1,50 GiB (1,61 GB) vs 4,00 GiB (4,29 GB) BF16 |
| Tensores cuantizados NVFP4 | 0,98 GiB |
| Tensores protegidos BF16 | 0,53 GiB |
| Numero de tensores totales | 2.963 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB de pesos más overhead de activaciones y KV cache; la model card indica que encaja en GPUs de 4 GB, 6 GB y 8 GB o más.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 y superiores) por el soporte nativo de NVFP4; requiere kernels compatibles con `compressed-tensors` NVFP4.
- Cabe en GPU de consumo: sí, en Blackwell de 4-8 GB; para arquitecturas anteriores (RTX 30/40, Hopper) la model card remite a la build hermana MXFP4, que soporta Marlin y ROCm.
- Opciones de despliegue: vLLM (librería declarada); no se mencionan llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/cohere-transcribe-2.0-NVFP4 | 2,147 mil M | No disponible | NVFP4 W4A16 (1,50 GiB) | Apache 2.0 | NVIDIA Blackwell 4-8 GB+ |
| CohereLabs/cohere-transcribe-2.0 (BF16) | 2,147 mil M | No disponible | BF16 (4,00 GiB) | Apache 2.0 | GPU 8 GB+ |
| IteraCompute/cohere-transcribe-2.0-MXFP4 | 2,147 mil M | No disponible | MXFP4 (~1,5 GiB) | Apache 2.0 | Blackwell, RTX 30-40, Hopper Marlin, ROCm |

No se dispone de datos de rendimiento (WER) para comparar la calidad de transcripción entre estas variantes ni frente a otros modelos ASR de la misma categoría.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión en las matrices lineales (SQNR medio de 20,446 dB); no se han publicado mediciones de WER que cuantifiquen el impacto real en transcripción.
- Requiere hardware NVIDIA Blackwell y kernels compatibles con NVFP4; en GPUs anteriores hay que usar la build MXFP4.
- Dependencia de vLLM: no se documentan rutas de despliegue alternativas para esta build.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo ASR multilingüe es esperable un rendimiento desigual entre idiomas, pero no hay datos que lo confirmen.
- Riesgo de alucinación: no documentado para este modelo; en ASR, los errores se manifiestan como sustituciones u omisiones de palabras, no como texto inventado, aunque no hay mediciones disponibles.
- Cobertura de 14 idiomas; no se especifica el rendimiento por idioma ni el soporte de acentos o dialectos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los kernels NVFP4 utilizados.
- Para producción, validar la calidad de transcripción con un conjunto propio antes de desplegar, dado que no hay benchmarks publicados.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/cohere-transcribe-2.0-NVFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build hermana MXFP4: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-MXFP4
- Toolkit de cuantización (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/
