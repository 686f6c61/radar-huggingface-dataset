# IteraCompute/cohere-transcribe-2.0-NVFP4

## Resumen

IteraCompute/cohere-transcribe-2.0-NVFP4 es una compilación cuantizada en formato NVFP4 (W4A16) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado por Cohere. El modelo original es un sistema ASR multilingüe de 14 idiomas que combina un codificador FastConformer de 48 capas con un decodificador Transformer GQA de 8 capas y cabezas CTC duales para alineación y marcas de tiempo a nivel de palabra. Esta versión, publicada por IteraCompute, reduce el peso de los pesos de 4,00 GiB (BF16) a 1,50 GiB, lo que supone una reducción del 62,4 %, manteniendo en BF16 nativo las cabezas CTC, el front-end de submuestreo de audio, el puente codificador-decodificador y los embeddings de tokens.

La relevancia de esta ficha radica en que permite desplegar un modelo ASR de calidad en GPUs Blackwell de gama consumer (RTX 5090 y similares con 4-8 GB de VRAM), habilitando transcripción en streaming de alta concurrencia y alineación forzada en hardware modesto. La cuantización emplea NVFP4 E2M1 con group_size=16 y escalas por bloque FP8-E4M3, con una fidelidad medida de 20,446 dB de SQNR medio (mínimo 20,40 dB) sobre las 568 matrices lineales del codificador y el decodificador.

El modelo está pensado para desarrolladores que necesitan integrar transcripción multilingüe en pipelines de producción con requisitos de memoria ajustados, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La librería de referencia es vLLM, y el artefacto incluye validación estructural, sumas SHA256 y un cuaderno Colab de un clic para verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador, 48 capas) + Transformer GQA (decodificador, 8 capas) + cabezas CTC duales de alineación y marcas de tiempo |
| Parametros totales | no disponible (el autor indica que el recuento no está verificado; no debe inferirse del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16) con group_size=16 y escalas por bloque FP8-E4M3; tensores protegidos en BF16 nativo |
| Idiomas soportados | en, zh, ja, ko, vi, ar, de, el, es, fr, it, nl, pl, pt (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida CTC-attention: un codificador FastConformer de 48 capas procesa el audio submuestreado y alimenta un decodificador Transformer de 8 capas con atención GQA. Sobre esta pila se añaden cabezas CTC duales (aux_ctc.heads y aux_ctc.boundary_head) que producen marcas de tiempo a nivel de palabra con resolución de 80 ms y límites de alineación forzada. El front-end de submuestreo de audio (encoder.pre_encode) y el puente codificador-decodificador (encoder_bridge) completan la arquitectura.

La versión NVFP4 cuantiza las 568 matrices lineales del codificador y del decodificador (feed_forward1, feed_forward2, self_attn, MLP y atención del decodificador) a NVFP4, con escalas compartidas alineadas con vLLM en grupos co-fusionados (gate_proj/up_proj y q_proj/k_proj/v_proj). Se preservan byte a byte en BF16 las cabezas CTC (40,5 MiB), el front-end de audio (10,3 MiB), el puente (2,5 MiB), los embeddings de tokens atados de 16K (32,0 MiB), las convoluciones depthwise del Conformer, las BatchNorm y las RMSNorm (0,53 GiB en tensores protegidos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (europeos, APAC y árabe).
- Marcas de tiempo a nivel de palabra con resolución de 80 ms gracias a las cabezas CTC duales.
- Alineación forzada (forced alignment) para sincronizar transcripciones con audio.
- Transcripción en streaming de alta concurrencia, favorecida por la reducción de VRAM.
- Procesamiento de audio con front-end de submuestreo propio del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo ASR, no generativo de texto general).
- Capacidad de visión o audio más allá del ASR: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio multilingüe y devolver texto con marcas de tiempo por palabra, lo que permite generar actas sincronizadas y buscar fragmentos concretos en la grabación.
- Subtitulado automático de vídeo: las marcas de tiempo de 80 ms y la alineación forzada facilitan la generación de subtítulos con sincronización precisa en 14 idiomas, adecuado para plataformas de contenido.
- Atención al cliente con transcripción en vivo: al caber en GPUs de 4-8 GB, permite desplegar transcripción en streaming de alta concurrencia en servidores modestos, integrable en sistemas de análisis de llamadas.
- Pipelines de compliance y auditoría: la transcripción multilingüe con timestamps permite indexar y auditar conversaciones grabadas, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigación en lingüística y corpus: la alineación forzada y el soporte de 14 idiomas permiten construir corpus anotados a nivel de palabra para estudios fonéticos y de traducción.
- Despliegue en edge o estaciones de trabajo: gracias a los 1,50 GiB de pesos, puede ejecutarse en GPUs Blackwell consumer (RTX 5090 y similares) para transcripción local sin depender de la nube.
- Integración en herramientas de accesibilidad: transcripción en tiempo real de audio para personas con discapacidad auditiva, con la ventaja de bajo consumo de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad de cuantización: SQNR medio de 20,446 dB (mínimo 20,40 dB) sobre las 568 matrices lineales, y una reducción de peso del 62,4 % (de 4,00 GiB a 1,50 GiB). No se proporcionan cifras de WER, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,50 GiB solo de pesos; el consumo total depende del lote y de la longitud de audio, pero el autor indica que cabe en GPUs de 4 GB, 6 GB y 8 GB o más.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 y serie RTX 50) por el soporte nativo de NVFP4; el modelo original BF16 requiere 8 GB o más.
- Cabe en GPU consumer: sí, en GPUs Blackwell de 4-8 GB o superiores; en arquitecturas anteriores el soporte de NVFP4 puede no estar disponible.
- Opciones de despliegue: vLLM (librería de referencia), con formato compressed-tensors; otras opciones no disponibles en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCompute/cohere-transcribe-2.0-NVFP4 | no disponible (1,50 GiB en pesos) | no disponible | 14 | Apache 2.0 | safetensors NVFP4 |
| CohereLabs/cohere-transcribe-2.0 (BF16) | no disponible (4,00 GiB en pesos) | no disponible | 14 | Apache 2.0 | safetensors BF16 |
| IteraCompute/cohere-transcribe-2.0-MXFP4 | no disponible | no disponible | 14 | Apache 2.0 | safetensors MXFP4 |

No se dispone de datos de rendimiento (WER u otras métricas) para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.
- La cuantización NVFP4 introduce una pérdida de fidelidad medida de 20,446 dB de SQNR; aunque el autor preserva las cabezas CTC y el front-end en BF16, puede haber degradación en la transcripción respecto al modelo BF16.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs sin soporte nativo el rendimiento o la compatibilidad pueden verse comprometidos.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación en transcripción ni limitaciones de contexto o idioma más allá de la lista de 14 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base CohereLabs/cohere-transcribe-2.0.
- El modelo es exclusivamente ASR; no soporta tool calling, agentes ni generación de texto general.
- Solo 44 descargas y 0 likes en el momento de la ficha; el ecosistema de validación comunitaria es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-NVFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante MXFP4: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-MXFP4
- Toolkit y cuaderno Colab: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
