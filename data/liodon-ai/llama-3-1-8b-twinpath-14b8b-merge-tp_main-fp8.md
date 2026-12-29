# liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_main-FP8

## Resumen
Llama-3.1-8B-twinpath-14b8b-merge-tp_main-FP8 es una cuantización en FP8 del modelo vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main, publicada por Liodon AI. Se trata de un modelo de generación de texto de 8.030.261.248 parámetros derivado de la familia Llama 3.1 de Meta, sobre el que el autor original aplicó un merge con una variante twinpath (14b8b) antes de la cuantización.

La relevancia de esta versión radica en la reducción de huella de memoria: pasa de 16,1 GB en el modelo original a 9,1 GB, manteniendo una conversión numéricamente directa sin sesgo de calibración, lo que simplifica su despliegue en infraestructura con GPUs Ada/Hopper/Blackwell mediante vLLM, TGI o SGLang.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta la longitud de contexto, los idiomas ni los datos de entrenamiento del modelo base, por lo que varios apartados de esta ficha se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Llama 3.1 (familia Llama); detalles internos específicos del merge twinpath no disponibles |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinámica: pesos por canal fuera de línea, activaciones FP8 por token en inferencia; `lm_head` sin cuantizar; formato compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato compressed-tensors compatible con vLLM) |

## Arquitectura y entrenamiento
El modelo es una cuantización FP8 (esquema `FP8_DYNAMIC` de llm-compressor) del checkpoint vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main. Los pesos se convierten a FP8 E4M3 por canal de forma anticipada y las activaciones se cuantizan dinámicamente por token durante la inferencia. Como este esquema no requiere conjunto de calibración, los pesos cuantizados son una conversión directa del original, sin sesgo asociado a un dataset de calibración. La capa `lm_head` se mantiene en precisión original, práctica habitual por su tamaño reducido y su impacto desproporcionado en la calidad.

El checkpoint original es un merge identificado como twinpath-14b8b sobre Llama-3.1-8B, pero la model card no detalla la arquitectura interna resultante del merge, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización FP8 y el uso de compressed-tensors.

## Capacidades
- Generación de texto conversacional en pipeline `text-generation`.
- Compatibilidad declarada con inferencia cuantizada FP8 mediante compressed-tensors y vLLM.
- Soporte de despliegue en Text Generation Inference (TGI) y SGLang, además de vLLM.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información disponible.

## Casos de uso
- Servicio de chat conversacional en producción con vLLM: el modelo expone un pipeline de generación de texto y formato compatible con endpoints, por lo que puede desplegarse como API de chat multi-turno; la ventaja concreta es la reducción de 16,1 GB a 9,1 GB de huella de pesos, que permite alojar más instancias por GPU.
- Despliegue en GPUs Ada/Hopper con kernels nativos FP8 (L4, L40S, H100, RTX 40-series): al ejecutarse en FP8 real sin de-cuantización, se reduce el ancho de banda de memoria requerido frente a la versión BF16.
- Sustitución directa de la versión original en pipelines existentes de transformers: el checkpoint conserva la configuración de Llama 3.1 y el mismo identificador de arquitectura, por lo que la integración resulta inmediata cambiando el nombre del modelo.
- Evaluación de calidad tras cuantización: al ser una conversión directa sin calibración, permite comparar salidas frente al modelo original en el propio harness de evaluación del equipo para medir la degradación real en sus tareas.
- Prototipado de aplicaciones conversacionales en estaciones de trabajo con RTX 4090/L4: el tamaño de 9,1 GB cabe en GPUs consumer de 24 GB con margen para la caché KV, facilitando pruebas locales con vLLM o TGI.
- Inferencia de alto rendimiento con SGLang: el soporte declarado para SGLang permite aprovechar su planificador de peticiones y caché de prefijos en escenarios de carga concurrente, dado que el modelo es compatible con este servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos FP8 de aproximadamente 9,1 GB; el consumo total depende de la longitud de contexto de la caché KV, que no está documentada. Con contexto moderado, la inferencia cabe holgadamente en 16 GB.
- GPUs recomendadas: NVIDIA con compute capability ≥ 8,9 para ejecución FP8 nativa, es decir, RTX 40-series (por ejemplo RTX 4090, 24 GB), L4 y L40S, H100/H200 y Blackwell (B100/B200/GB10).
- GPUs consumer: sí, cabe en RTX 4090 (24 GB) y en tarjetas de 16 GB con contexto limitado; en GPUs anteriores a Ada, vLLM/TGI de-cuantizarán a un formato soportado y se pierde la ventaja de velocidad y memoria.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (TGI mediante imagen Docker), SGLang (`python -m sglang.launch_server`) y transformers con librería compatible con compressed-tensors.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_main-FP8 | 8.030.261.248 | No disponible | FP8 dinámica (compressed-tensors) | other | Hugging Face, 0 descargas |
| vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main | 8,03 mil millones (original) | No disponible | BF16/FP16 (16,1 GB) | other | Hugging Face (modelo base) |
| Llama-3.1-8B (modelo base de Meta) | 8 mil millones | 128 000 tokens (según la documentación pública de Llama 3.1) | BF16 | Llama 3.1 Community License | Hugging Face, amplio soporte |

Las comparativas de rendimiento numérico entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del checkpoint resultante del merge.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el riesgo típico de un modelo de 8B de la familia Llama 3.1 sin benchmarks publicados.
- Longitud de contexto e idiomas no declarados: no es posible garantizar el comportamiento multilingüe ni el rendimiento con contextos largos sin validación propia.
- Licencia `other`: no se detallan los términos; es imprescindible revisar las condiciones de la licencia heredada de Llama 3.1 antes de cualquier uso comercial.
- Requiere compute capability ≥ 8,9 para aprovechar FP8; en GPUs más antiguas el framework de-cuantiza y se pierden las ventajas de memoria y velocidad.
- El modelo deriva de un merge experimental (twinpath-14b8b) con escasa documentación pública sobre su construcción, lo que añade incertidumbre sobre su calidad frente al Llama 3.1-8B canónico.
- El repositorio tiene 0 descargas y 0 likes, y el checkpoint se publicó el 2026-12-29; no existe evidencia comunitaria de validación en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_main-FP8
- Modelo base: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main
- Perfil del autor de la cuantización: https://huggingface.co/liodon-ai
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
