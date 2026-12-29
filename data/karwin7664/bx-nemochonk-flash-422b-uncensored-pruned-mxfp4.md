# karwin7664/BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4

## Resumen
BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4 es una conversion cuantizada en formato GGUF v3 del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, publicada por el usuario karwin7664. Se trata de un modelo MoE multimodales (image-text-to-text) de 422B parametros nominales con 24B activos, derivado de la familia Mistral 5 y del componente visual Pixtral, en una variante "uncensored" y con poda exacta de neuronas muertas.

La conversion emplea una receta especifica para GPUs Blackwell (`sm_120a`/`sm_121a`) con cuantizacion MXFP4 en los expertos MoE y Q8_0 en las capas densas, con alineacion "ragged pad64" por experto. Se distribuye en 13 archivos GGUF que suman 207,49 GB (193,24 GiB), incluyendo un sidecar MTP para decodificacion especulativa. El modelo esta pensado para ejecutarse mediante el ecosistema CUDAXceed/BlackwellXceed del propio autor.

Su relevancia radica en que permite desplegar un MoE de gran tamano con cuantizacion 4-bit nativa en hardware Blackwell, algo poco comun en modelos de esta escala, y en la disponibilidad de checkpoints verificados con sumas SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (etiquetas: moe, pixtral, mistral5) con poda de neuronas muertas y alineacion ragged pad64 |
| Parametros totales | 422B (denominacion del modelo; recuento no verificado, segun tags y nombre) |
| Parametros activos | 24B (denominacion del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos MoE) + Q8_0 (capas densas) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name: other) |
| Formato de pesos | GGUF v3 (13 archivos, 207,49 GB / 193,24 GiB) |

## Arquitectura y entrenamiento
El modelo base es NemoChonk-Flash-422B-A24B-Preview, un MoE de la familia Mistral 5 con capacidad multimodal heredada de Pixtral (pipeline image-text-to-text). La variante publicada aplica poda exacta de neuronas muertas ("dead-neuron-pruned") y reordenacion por experto con alineacion "ragged pad64". La cuantizacion usa MXFP4 para los expertos MoE y Q8_0 para las capas densas, orientada al rendimiento nativo de Tensor Cores en Blackwell.

La receta de conversion es `convert_mistral5_flash_blackwell.py --uncensored --ragged-align 64`. Se incluye un sidecar MTP (Multi-Token Prediction) de 5,85 GiB para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La integridad se ha verificado mediante comprobaciones de cabecera GGUF v3, alineacion y escala de bloques, ademas de ficheros SHA256SUMS.txt (layout check: OK).

## Capacidades
- Generacion de texto multimodal: el pipeline es image-text-to-text, con componente visual Pixtral.
- Razonamiento y generacion en cuatro idiomas: ingles, coreano, chino y japones.
- Decodificacion especulativa mediante sidecar MTP incluido en el repositorio.
- Ejecucion nativa optimizada para Blackwell (`sm_120a`/`sm_121a`) y portable para Ampere, Ada, Hopper, Turing y Volta mediante CUDAXceed.
- Variante "uncensored": sin las capas de rechazo del modelo base, orientada a uso sin filtros de contenido.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia multimodal en produccion sobre Blackwell (B200, B300, RTX PRO 6000, RTX 50): ejecutar tareas de imagen-a-texto con un MoE de gran escala aprovechando MXFP4 y Tensor Cores nativos.
- Investigacion en modelos "uncensored": evaluar el comportamiento de modelos sin alineacion de rechazo sobre datos controlados.
- Experimentos de decodificacion especulativa: integrando el sidecar MTP para medir aceleraciones frente a decodificacion autoregresiva estandar.
- Procesamiento multilingue en en/ko/zh/ja: generacion y analisis de texto en cuatro idiomas para pipelines documentales.
- Benchmarking de cuantizacion 4-bit: comparar calidad percibida MXFP4+Q8_0 frente a los pesos originales del base en tareas selectas.
- Pruebas de memoria y throughput en clúster: desplegar en GPUs con 200 GB+ de VRAM para medir latencias reales en entornos BlackwellXceed.
- Evaluacion de poda de neuronas muertas: analizar el impacto de la poda ragged pad64 frente a variantes no podadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los pesos GGUF suman 207,49 GB (193,24 GiB) mas el sidecar MTP de 5,85 GiB, por lo que la inferencia requiere mas de 200 GB de memoria agregada.
- GPU recomendadas: Blackwell B200/B300, RTX PRO 6000 Blackwell, DGX Spark y RTX 50 Series (ejecucion nativa `sm_120a`/`sm_121a`); con ejecucion portable en Hopper (H100/H200), Ada (L40S/RTX 40), Ampere (A100/RTX 30) y Turing/Volta fuera de cuantizacion nativa.
- Consumer GPU: no cabe en consumer actuales de 24 GB; requiere al menos configuraciones multi-GPU o servidores de 200 GB+.
- Opciones de despliegue: CUDAXceed (hub principal), BlackwellXceed (build primario Blackwell) y forcos compatibles HopperXceed, AdaXceed, AmpereXceed, TuringXceed y VoltaXceed. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4 | 422B totales / 24B activos (denominacion) | no disponible | GGUF v3 / MXFP4+Q8_0 | mistral-5-ecosystem-open-weight-license | en, ko, zh, ja |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos (denominacion) | no disponible | pesos sin cuantizar | no disponible | no disponible |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (denominacion) | no disponible | pesos sin cuantizar | no disponible | no disponible |

## Limitaciones y advertencias
- La variante "uncensored" elimina las capas de rechazo del modelo base; riesgo elevado de generar contenido inapropiado o no conforme en produccion.
- Riesgo de alucinacion inherente a modelos de gran escala sin datos de evaluacion publicados.
- No hay datos sobre longitud de contexto, sesgos conocidos ni evaluacion de calidad tras la poda de neuronas muertas.
- La licencia "mistral-5-ecosystem-open-weight-license" es de tipo "other": revisar LICENSE.md antes de uso comercial.
- Idas soportados exclusivamente en/ko/zh/ja; sin japones garantizado en registros tecnicos especializados.
- No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI; la ejecucion depende del ecosistema CUDAXceed/BlacwellXceed.
- Requiere hardware Blackwell para ejecucion nativa; en otras arquitecturas se recurre a CUDA portable con posible perdida de rendimiento.
- El recuento de parametros es una denominacion no verificada; no se debe inferir tamano de pesos ni VRAM a partir de ella.
- Repositorio con 0 likes y 1187 descargas: poca validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4
- Modelo base (uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
