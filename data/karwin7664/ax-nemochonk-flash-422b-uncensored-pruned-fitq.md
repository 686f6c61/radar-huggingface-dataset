# karwin7664/AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ

## Resumen

AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ es un checkpoint cuantizado del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo de mezcla de expertos (MoE) de 422.000 millones de parámetros totales con 24.000 millones activos, derivado a su vez del mistralai/NemoChonk-Flash-422B-A24B-Preview. El autor, karwin7664, lo publica en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) con una tasa media de 3,35 bits por peso y un tamaño de payload de 172,15 GB (160,32 GiB), reduciendo el espacio de almacenamiento respecto a los pesos originales para hacer viable su despliegue en GPUs de alta gama.

La variante está podada (pruned), sin cuantizar el codificador visual y sin cabezal MTP, y pierde el filtrado de alineamiento del modelo base, por lo que se etiqueta como "uncensored". Su interés radica en que el formato FITQ 1.0 es determinista y agnóstico al hardware: el mismo archivo `model.fitq` se ejecuta sobre CUDA (sm_70 a sm_120) y Apple Metal mediante el runtime CUDAXceed sin reconversión específica de arquitectura, algo poco habitual en cuantizaciones de modelos de este tamaño.

El proyecto se publica bajo la licencia mistral-5-ecosystem-open-weight-license, con soporte de inglés, coreano, chino y japonés. Es una ficha de nicho, orientada a experimentación con modelos MoE extremadamente grandes en entornos con recursos limitados, no a producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, variante podada; arquitectura derivada de NemoChonk-Flash-422B-A24B-Preview |
| Parametros totales | 422.000 millones (indicado en el nombre del modelo); el checkpoint FITQ contiene 56.873 tensores |
| Parametros activos | 24.000 millones (según el sufijo A24B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 1.0 (Fewest-Instruction Trellis Quantization), precisión mixta, tasa media del tronco de 3,35 bpw, con cuantización por trellis y alignment a 128 |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | FITQ (`.fitq`), payload `model.fitq` de 172.145.477.126 bytes; verificación mediante `fitq.verify` y `SHA256SUMS.txt` |

Datos adicionales verificados por el autor: SHA-256 del `model.fitq` igual a `2676dcbbcc2f34fb9d875b3d660e1c55bc88c0431c1a07cf6d590e65cc9b174d`; `vx inspect` informa 4 claves, datos en el offset 21.460.544 y 172.123.814.422 bytes de tensores.

## Arquitectura y entrenamiento

El modelo base es un MoE de escala masiva: 422.000 millones de parámetros totales con 24.000 millones activos por token, lo que sitúa su coste de cómputo por token muy por debajo de un modelo denso de tamaño comparable. La publicación está podada (pruned) y reordenada mediante `prune_flash_422b_for_fitq.py --align 128` antes de la cuantización, con el objetivo de alinear los tensores a bloques de 128 elementos y facilitar la cuantización trellis. La cuantización se realizó con `fitq quantize --bpw 3.35 --prefer-speed --cards 2 --vision omit --mtp omit --quality fast --effort keep256`, es decir, con el codificador visual omitido y el cabezal de predicción multi-token (MTP) descartado; el checkpoint resultante es exclusivamente de generación de texto.

La innovación técnica central es el formato FITQ 1.0: una cuantización trellis (inspirada en esquemas de cuantización vectorial estructurada) que almacena los pesos en un flujo de códigos de instrucción mínima reproducible, con escalas de precisión mixta y una especificación de verificación determinista. El autor afirma que el mismo archivo `.fitq` es "hardware-portable" y que puede ejecutarse en CUDA (sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Metal a través de CUDAXceed sin reconversión por arquitectura. No se publican detalles sobre el número de tokens, la composición del dataset ni si hubo ajuste fino con RLHF o DPO, ni sobre el proceso de "uncensoring" aplicado al modelo base.

## Capacidades

- Generación de texto multi-token en inglés, coreano, chino y japonés.
- Razonamiento y conversación multi-turno (capacidades heredadas del modelo base; sin benchmarks publicados en esta ficha).
- Arquitectura MoE con 24.000 millones de parámetros activos, lo que permite cierta eficiencia de cómputo frente a un modelo denso de 422.000 millones.
- Formato de pesos portable entre arquitecturas CUDA y Apple Metal vía CUDAXceed.
- Sin modo "uncensored" aplicado: el modelo no dispone del filtrado de alineamiento del modelo original, lo que en teoría reduce los rechazos ante ciertos temas, a costa de pérdidas de seguridad no cuantificadas.
- No se especifican en la información disponible: tool calling, function calling, soporte de agentes, capacidades de visión (el codificador visual fue omitido), audio, ni etiquetas think o modo de razonamiento extendido.
- La salida es solo de texto; el checkpoint no incluye cabezal MTP ni codificador visual.

## Casos de uso

- Experimentación en cuantización: el archivo `.fitq` sirve como caso de estudio de FITQ 1.0 sobre un MoE de 422B parámetros, con 56.873 tensores y 172,15 GB de payload, para medir pérdida de calidad a 3,35 bpw frente al modelo base.
- Investigación sobre MoE a gran escala en recursos moderados: combinar el particionado de expertos (24B activos) con el loader de CUDAXceed permite ejecutar el modelo en clústeres pequeños de A100/H100 sin reconversión por arquitectura.
- Estudios de diversidad lingüística en modelos grandes: al cubrir en, ko, zh y ja, permite evaluar el rendimiento del modelo en tareas de traducción y generación en esos idiomas concretos.
- Evaluación de "uncensored": útil para auditar el comportamiento del modelo ante peticiones sensibles, midiendo tasas de rechazo y de alucinación respecto al modelo original alineado.
- Despliegue interno de generación de texto en entornos con GPUs NVIDIA de generaciones variadas (Volta, Turing, Ampere, Ada, Hopper, Blackwell): el mismo checkpoint puede servir a flotas heterogéneas siempre que se use el fork CUDAXceed correspondiente a la arquitectura.
- Prototipos sobre Apple Silicon: mediante el runtime Metal mencionado en la model card, es posible al menos experimentar con la inferencia sin disponer de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni métricas equivalentes; únicamente reporta verificaciones de integridad (SHA-256, `fitq.verify` y `vx inspect`).

## Requisitos de hardware

- Payload del checkpoint: 172.145.477.126 bytes (160,32 GiB). La VRAM necesaria para inferencia será al menos cercana a esa cifra más los buffers de activaciones y KV cache; el valor exacto no está publicado.
- GPU recomendadas: el autor indica compatibilidad nativa con A100 y CMP 170HX (Ampere), H100/H200/GH200 (Hopper), B200/B300/RTX PRO 6000 (Blackwell), V100/Titan V (Volta), Quadro RTX 6000/8000, 2080 Ti y T4 (Turing), RTX 40/L40S (Ada) y RTX 50/DGX Spark (Blackwell consumer). El reparto del peso entre varias GPUs es necesario por el tamaño del payload.
- GPU "consumer": no cabe íntegro en una GPU de consumo. La cuantización a 3,35 bpw está pensada para reparto multi-GPU o para nodos con varias tarjetas; la model card no confirma ejecución en una única RTX 4090.
- Opciones de despliegue: el formato `.fitq` requiere CUDAXceed (o el fork `*Xceed` correspondiente a la arquitectura: AmpereXceed, HopperXceed, TuringXceed, VoltaXceed, AdaXceed, BlackwellXceed). La conversión se realiza con `fitq` v1.0.2 y la verificación con `python -m fitq.verify`. No se mencionan soportes directos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ | 422B / 24B (MoE) | No disponible | FITQ 1.0, 3,35 bpw, 172,15 GB | mistral-5-ecosystem-open-weight-license | Hugging Face (147 descargas, 0 likes) |
| NemoChonk-Flash-422B-A24B-Preview (mistralai) | 422B / 24B (MoE) | No disponible | Pesos originales (no cuantizados) | No disponible | Referenciado como modelo base |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (Xylolabs) | 422B / 24B (MoE) | No disponible | Pesos originales sin filtrado de alineamiento | No disponible | Hugging Face, referenciado como base |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (hletrd) | 422B / 24B (MoE) | No disponible | Pesos originales | No disponible | Hugging Face, referenciado como base |

La comparativa con modelos externos de tamaño o tarea similares no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: se trata de la mistral-5-ecosystem-open-weight-license, con términos propios; conviene revisar `LICENSE.md` antes de cualquier uso comercial.
- Checkpoint podado y parcial: el codificador visual y el cabezal MTP fueron omitidos en la cuantización, por lo que este checkpoint no puede usarse para tareas multimodales ni de especulación de tokens del modelo base.
- "Uncensored": el modelo carece del filtrado de alineamiento aplicado en el modelo original; cabe esperar una mayor tasa de respuestas no seguras y un riesgo elevado de uso indebido. No hay métricas publicadas de la degradación de calidad asociada a este cambio.
- Riesgo de pérdida de calidad por cuantización a 3,35 bpw, sin benchmarks que la cuantifiquen.
- Idiomas limitados a en, ko, zh y ja; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Dependencia de un runtime propio (CUDAXceed y sus forks) para cargar el formato `.fitq`: no hay integración anunciada con vLLM, llama.cpp, Ollama o TGI, lo que reduce el ecosistema de herramientas disponible.
- El tamaño del payload (172,15 GB) exige infraestructura multi-GPU; no es desplegable en una sola GPU de consumo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Estado del repositorio: 147 descargas y 0 likes, lo que sugiere un modelo experimental con poca validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ
- Modelo base (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base original (mistralai): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
