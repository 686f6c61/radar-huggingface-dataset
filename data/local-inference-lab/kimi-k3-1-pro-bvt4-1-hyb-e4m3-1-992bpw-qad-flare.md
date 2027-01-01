# local-inference-lab/Kimi-K3.1-Pro-BVT4.1-HYB-E4M3-1.992bpw-QAD-FLARE

## Resumen

Kimi-K3.1-Pro-BVT4.1-HYB-E4M3-1.992bpw-QAD-FLARE es una cuantización extrema de Kimi-K3.1-Pro, un modelo multimodal de tipo Latent-MoE con 2,72 billones de parámetros y 896 expertos, desarrollado originalmente por Moonshot AI y preparada aquí por el laboratorio Local Inference Lab. El objetivo de esta versión es reducir el peso del modelo a unos 1,992 bits por peso (E4M3 híbrido, formato BVT v4.1) para que el modelo completo quepa y se ejecute en un único nodo de 8 GPU RTX PRO 6000 Blackwell de 96 GB, con 725 GiB en disco.

La versión emplea cuantización consciente de cuantización (QAD) con Symmetric-KL v2.2 sobre 65,54 millones de tokens, decodificación especulativa DSpark con k=7, un megakernel de decodificación MoE para SM120 y soporte de visión de 65.536 parches con MoonViT. El contexto máximo de clave-valor es de 1.048.576 tokens, repartidos en 990K en VRAM y 58K en RAM. Es relevante porque permite desplegar un modelo de escala fronteriza en hardware de estación de trabajo Blackwell con una fidelidad de distribución de 0,0608 KL y velocidades declaradas de hasta 335,3 tokens/s en concurrencia 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent-MoE multimodal (896 expertos) |
| Parametros totales | 2,72 T (2,72 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens KV (990K VRAM + 58K RAM) |
| Tipos de cuantizacion | BVT v4.1 HYB-E4M3, 1,992 bpw |
| Idiomas soportados | no disponibles |
| Licencia | kimi-k3.1-pro (other) |
| Formato de pesos | nativo FLARE (no compatible con safetensors, GGUF, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Latent-MoE multimodal con 896 expertos y capacidad de entrada de imagen y texto. Esta versión de Local Inference Lab aplica cuantización agresiva BVT v4.1 en modo HYB-E4M3 a 1,992 bits por peso, calibrándose mediante QAD (quantization-aware distillation) con la métrica Symmetric-KL v2.2 sobre 65,54 millones de tokens. La cuantización se valida midiendo la divergencia de distribución frente al maestro (0,0608 KL en FLARE en vivo, 0,0579 en bruto) y una preservación top-1 del 94,73 %.

Los datos técnicos destacables incluyen la decodificación especulativa DSpark con k=7 de Inferact, el megakernel de decodificación MoE Bvt33KimiDecodeMoE en una sola lanzada para SM120 (tarjetas GB202, RTX PRO 6000 Blackwell), el módulo de visión MoonViT aceptando hasta 65.536 parches con hasta 4 imágenes concurrentes, y un esquema de paralelismo tensor TP=8 con DCP=8. No se dispone de información sobre el conjunto de datos de entrenamiento del modelo base original (composición del dataset, número de tokens, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Conversión de imágenes y texto a descripciones y análisis con hasta 4 imágenes concurrentes y 65.536 parches de visión.
- Contexto largo de 1.048.576 tokens KV, adecuado para documentos extensos y código de gran volumen.
- Decodificación especulativa DSpark con k=7, orientada a reducir latencia.
- Inferencia de agentes y razonamiento de múltiples pasos, esperable por su escala y arquitectura, aunque la model card no lo detalla explícitamente.
- Tool calling y function calling: no disponible (no declarado en la model card).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en estación de trabajo Blackwell: el modelo permite ejecutar el 2,72T completo en 8× RTX PRO 6000 Blackwell de 96 GB con 54 grafos de servicio y sin parches de runtime, ideal para laboratorios que no tienen acceso a clúster de mayor tamaño.
- Analítica de documentos extensos: los 1,05M de tokens KV permiten cargar manuales técnicos, expedientes legales o bases de código enteras sin segmentación.
- Visión e inspección industrial: el modo imagen-texto con MoonViT y 65.536 parches soporta inspección visual y transcripción de planos, con hasta 4 imágenes simultáneas.
- Generación de código en entornos sensibles: ejecución local sin dependencia de la nube, útil si la política de seguridad prohíbe inferencia remota.
- Experimentación con decodificación especulativa: la integración DSpark k=7 sirve para medir latencia y comparar frente a decodificación vanilla en cargas interactivas.
- Investigación en cuantización de modelos MoE: la combinación BVT v4.1 + QAD + Symmetric-KL permite estudiar degradaciones de fidelidad en modelos fronterizos con datos concretos (KL = 0,0608, top-1 = 94,73 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K ni similares en la información disponible. Los datos de rendimiento proporcionados son exclusivamente de sistema:

| Metrica | Valor |
|---|---|
| Throughput en C=1 | 128,3 tok/s (pico 167,7) |
| Throughput en C=4 | 335,3 tok/s (+39,2 %) |
| Prefill | 2,80 K |
| Divergencia de distribución | 0,0608 KL (0,0579 en bruto) |
| Preservación top-1 | 94,73 % |
| Dominios validados | 11/17 |
| Contexto KV | 1.048.576 tokens (990K VRAM + 58K RAM) |
| Espacio en disco | 725 GiB |
| Uso por GPU | 91,54 GiB fijo / 92,15 GiB cargado |

## Requisitos de hardware

- VRAM estimada: ~91,5–92,2 GiB por GPU en 8 tarjetas (configuración TP=8). Requiere ~740 GiB de VRAM total.
- GPU recomendadas: 8× RTX PRO 6000 Blackwell (96 GB, SM120 / GB202). Es el único hardware soportido oficialmente (tag gb202, sm120).
- Consumer GPU: no cabe en ninguna GPU de consumo individual ni en configuraciones de varias RTX 4090 de 24 GB a menos que se sumen superficies equivalentes, y el runtime no soporta esos targets.
- Recomendaciones de host: ≥ 96 GiB de RAM para almacenamiento de embedding en RAM y caché de prefijo del host.
- Despliegue: exclusivamente runtime FLARE v0.8.0+ en Rust. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput conocidos: 128,3 tok/s en concurrencia 1 (pico 167,7) y 335,3 tok/s en concurrencia 4; prefill de 2,80 K.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer comparaciones rigurosas con modelos de la misma categoría en la información proporcionada. A continuación se compara con el modelo base original y la variante DSpark, los únicos referentes directos:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware minimo |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-BVT4.1-HYB-E4M3-1.992bpw-QAD-FLARE (este) | 2,72 T (cuantizado a 1,992 bpw) | 1.048.576 | FLARE | kimi-k3.1-pro | 8× RTX PRO 6000 96 GB |
| moonshotai/Kimi-K3.1-Pro (base) | 2,72 T | no disponible | safetensors (previsible) | kimi-k3.1-pro | no disponible |
| Inferact/Kimi-K3.1-Pro-DSpark | 2,72 T con DSpark | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se ejecuta con FLARE v0.8.0+ en Rust; no es cargable en Transformers, vLLM, SGLang ni llama.cpp, lo que limita su integración en pipelines estándar.
- Requiere hardware muy específico: 8× RTX PRO 6000 Blackwell 96 GB; no funciona en A100, H100 ni GPUs de consumo.
- Cuantización a 1,992 bpw: la preservación top-1 del 94,73 % implica que ~5,3 % de las distribuciones cambian la primera opción; esperable degradación en dominios fuera de los 11/17 validados.
- Riesgo de alucinación intrínseco a modelos de gran escala; no hay datos de evaluación estándar (MMLU, HumanEval, GSM8K) publicados para esta cuantización.
- Idiomas soportados no documentados; la pérdida de fidelidad de cuantización puede afectar más a idiomas poco representados en los 65,54M de tokens de calibración.
- Licencia "other" (kimi-k3.1-pro): los términos de uso comercial no están claramente detallados en la información proporcionada; conviene revisar el archivo LICENSE antes de uso productivo.
- Sesgos: no documentados; el uso de QAD con un conjunto calibrado de tamaño medio puede no capturar sesgos matizados del modelo base.
- Uso en producción: la model card indica 0 errores de servidor y 54 grafos de servicio, pero no certifica cumplimiento regulatorio ni estándares de la UE.
- Mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción muy temprana y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/Kimi-K3.1-Pro-BVT4.1-HYB-E4M3-1.992bpw-QAD-FLARE
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo base DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark (referenciado; no se ha verificado la URL en la información)
- FLARE Launchpad: https://flare.local-inference-lab.ai/?model=kimi-k3.1-pro-bvt41-hyb-e4m3-1.992bpw
- Release notes del runtime FLARE: https://flare.local-inference-lab.ai/releases
- Discord del laboratorio: https://discord.com/invite/localinferencelab
