# huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-GGUF es una cuantización oficial de Huawei-CSL (laboratorio de investigación de Huawei) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen. La ficha corresponde concretamente a la variante cuantizada con la técnica MACaQ-R, publicada en formato GGUF para su uso directo con llama.cpp sin runtime adicional.

El modelo base es un MoE multilingüe orientado a generación de texto y conversación. El repositorio ofrece tres packs de cuantización (Q4_K_M de 35,18 GB, 3-bit de 24,98 GB y 2,75-bit de 23,85 GB), lo que permite desplegar un modelo de 56.376.690.560 parámetros totales en hardware de consumo o en servidores con VRAM limitada. Según la model card, los packs 3-bit y 2,75-bit alcanzan aceleraciones de prefill de hasta 4,09× y de decode de hasta 1,50× respecto a BF16.

Su relevancia ahora radica en que demuestra la viabilidad de cuantizar un MoE grande con precisión media de 2,75 bits manteniendo compatibilidad con el ecosistema llama.cpp y una licencia Apache 2.0 permisiva para uso comercial. El repositorio acumula 17.522 descargas y 9 likes desde su publicación el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | No disponible (la denominación "35B-A3B" sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Q4_K_M (35,18 GB), 3-bit (24,98 GB), 2,75-bit (23,85 GB) |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye n-gram embeddings y pesos MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 56.376.690.560 parámetros totales. La nomenclatura "35B-A3B" indica que se activan aproximadamente 3 mil millones de parámetros por token, aunque este dato no se detalla en la model card. Los GGUFs incluyen además n-gram embeddings y pesos MTP (multi-token prediction).

La cuantización MACaQ-R (Model Agnostic Calibrated Quantization, con variante "R") es una técnica de cuantización calibrada, agnóstica al modelo, para pesos y activaciones en baja precisión, descrita en el paper arXiv:2611.10649 del equipo Huawei-CSL. No se dispone de información en la documentación proporcionada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo pasó por RLHF o DPO. La cuantización es compatible con llama.cpp estándar con soporte para Qwen4, y no requiere un runtime específico de MACaQ.

## Capacidades

- Generación de texto y conversación multilingüe (pipeline text-generation, tag conversational).
- Razonamiento y generación de código inherentes al modelo base Qwen4, si bien no se detallan capacidades concretas en la model card.
- Predicción multi-token (pesos MTP incluidos en el GGUF), lo que habilita decodificación especulativa en llama.cpp.
- Uso con llama-cli y llama-server (API HTTP compatible con endpoints).
- Compatibilidad con cuantizaciones de muy baja precisión (hasta 2,75 bits de media en los pesos del decodificador) manteniendo la calidad mediante calibración.
- No se documentan en la ficha capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Despliegue en servidores con VRAM limitada: los packs de 3-bit (24,98 GB) y 2,75-bit (23,85 GB) permiten ejecutar un MoE de ~56B parámetros en una sola GPU de 24-32 GB, algo inviable con el modelo en BF16.
- Inferencia local en estaciones de trabajo: con llama.cpp y el pack Q4_K_M (35,18 GB) se puede servir el modelo en una RTX 4090 con descarga parcial de capas a CPU, útil para prototipado y pruebas sin infraestructura cloud.
- Servicio de chat multilingüe con API HTTP: llama-server expone un endpoint compatible con OpenAI, adecuado para integrar el modelo en aplicaciones conversacionales multi-turno.
- Aceleración de prefill en entornos de producción: la ganancia de hasta 4,09× en prefill respecto a BF16 reduce la latencia en prompts largos, útil en resúmenes o procesamiento de documentos extensos.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir degradación de calidad entre Q4, 3-bit y 2,75-bit sobre el mismo modelo base, útil para investigadores que estudian técnicas de cuantización.
- Investigación en cuantización de MoE: MACaQ-R es una técnica general; este modelo sirve como referencia reproducible para validar el método presentado en arXiv:2611.10649.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta datos de velocidad relativos a BF16:

| Modelo | Prefill speedup | Decode speedup |
|---|---:|---:|
| BF16 | 1,00× | 1,00× |
| MACaQ-R 2,75-bit | 4,09× | 1,50× |
| MACaQ-R 3-bit | 3,99× | 1,48× |

## Requisitos de hardware

- VRAM mínima estimada: ~24 GB para el pack 2,75-bit, ~25 GB para 3-bit y ~35 GB para Q4_K_M, más el overhead del contexto (por ejemplo, 8192 tokens).
- GPU de datacenter recomendadas: A100 40/80 GB, H100, L40S para cargar el Q4_K_M completo en GPU.
- GPU de consumo: una RTX 3090/4090 (24 GB) puede cargar los packs 2,75-bit y 3-bit en GPU; el Q4_K_M requiere offload parcial a CPU.
- Despliegue: llama.cpp (llama-cli, llama-server), compatible con el ecosistema GGUF; no requiere runtime MACaQ.
- Throughput y latencia absolutos: no disponibles en la ficha; solo se ofrecen aceleraciones relativas frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-GGUF (este) | ~56,4B totales (MoE) | No disponible (ejemplo con 8192) | Apache 2.0 | GGUF (Q4, 3-bit, 2,75-bit) |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales (MoE) | No disponible | A determinar por el autor | Safetensors (BF16) |
| Alternativas de terceros | No disponibles en la información proporcionada | — | — | — |

El único comparable directo documentado es el modelo base sin cuantizar; no se han proporcionado referencias a otros modelos de la misma categoría.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo Qwen, se recomienda aplicarle los estándares habituales de validación.
- Las cuantizaciones de 3-bit y 2,75-bit implican pérdida de precisión respecto a BF16, aunque MACaQ-R está calibrado; la degradación de calidad no se cuantifica en la ficha.
- La ventana de contexto no se especifica; el ejemplo usa 8192 tokens, no asumas un contexto mayor sin verificar el modelo base.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar la licencia del modelo base Qwen4-35B-A3B antes de producción, ya que podría incluir condiciones propias.
- La lista de idiomas soportados es "multilingual" sin detalle; el rendimiento por idioma no está garantizado.
- El soporte de Qwen4 en llama.cpp requiere una versión actualizada; versiones antiguas no cargarán el GGUF.
- El tamaño del repositorio (84 GB) y el de cada pack (hasta 35 GB) condiciona el almacenamiento y el ancho de banda de descarga.

## Enlaces

- [Hugging Face: huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF](https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio MACaQ en GitHub](https://github.com/huawei-csl/MACaQ)
- [Paper MACaQ (arXiv:2611.10649)](https://arxiv.org/abs/2611.10649)
- [Colección MACaQ en Hugging Face](https://huggingface.co/collections/huawei-csl/macaq)
- [Sitio web de Huawei-CSL](https://huawei-csl.com)
- [Llama.cpp (ggml-org)](https://github.com/ggml-org/llama.cpp#quick-start)
- [CLI de Hugging Face](https://huggingface.co/docs/huggingface_hub/guides/cli)
