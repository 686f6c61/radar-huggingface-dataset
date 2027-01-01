# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw es una conversión cuantizada en formato GGUF v3 (receta VTQ 1.0 a 3,1 bits por peso) del modelo multimodal Hy4.1-flash en su variante "Abliterated", publicada por el usuario karwin7664 a partir del modelo base mazinb/Hy4.1-flash-Abliterated y del original tencent/Hy4.1-flash. El modelo procesa entradas de imagen y texto y genera texto conversacional en inglés, coreano, chino y japonés.

Se trata de un modelo de mezcla de expertos (MoE) multimodal con 155.577.737.805 parámetros totales según los metadatos del Hub. La cuantización VTQ 1.0 reduce el peso del repositorio a 66,4 GB repartidos en cuatro shards GGUF, con el backbone MLA/denso en Q8_0 y las capas de embedding y cabeza de salida en BF16. La conversión es "calibration-free" (sin calibración) y está diseñada para ejecutarse con los motores CUDAXceed y VoltaXceed del mismo autor.

La relevancia actual radica en que permite desplegar un modelo multimodal MoE de más de 155.000 millones de parámetros en GPUs NVIDIA de arquitecturas desde Volta (V100, sm_70) hasta Blackwell (sm_121a), con un peso en disco de 61,84 GiB, gracias a las cuantizaciones de muy baja precisión y a los forks de inferencia específicos por arquitectura. La variante "Abliterated" elimina las capas de rechazo del modelo original, orientándolo a casos de uso sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (MLA/dense backbone en Q8_0, embd/head en BF16) |
| Parametros totales | 155.577.737.805 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 3,1 bpw (Q8_0 backbone MLA/dense, BF16 embd/head) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | GGUF v3 (4 shards, 66,40 GB / 61,84 GiB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal de 155,58 mil millones de parámetros totales, según los metadatos del Hub. El backbone utiliza atención multi-cabeza latente (MLA) y capas densas, cuantizadas en Q8_0, mientras que las capas de embedding y la cabeza de salida se mantienen en BF16. El pipeline declarado es image-text-to-text, con soporte para entradas de imagen y texto.

No se dispone de información en la documentación proporcionada sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF/DPO o innovaciones técnicas concretas. La model card indica únicamente que se trata de una conversión cuantizada mediante la receta `convert_hy41_abliterated_vtq.py --mode tiers --tiers 3.1bpw` sobre `mazinb/Hy4.1-flash-Abliterated`, con verificación de integridad del encabezado GGUF v3, alineación y escalas de bloque no nulas, más sumas SHA-256. La variante "Abliterated" procede del modelo base y no de esta conversión; no se detalla el procedimiento de abliteración aplicado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano, chino y japonés.
- Comprensión de imágenes combinada con texto (image-text-to-text), apta para descripciones y preguntas sobre imágenes.
- Razonamiento y respuesta general mediante un modelo MoE multimodal de gran tamaño.
- Ejecución en GPUs NVIDIA de arquitecturas Volta, Turing, Ampere, Ada, Hopper y Blackwell a través de los motores CUDAXceed y VoltaXceed.
- Variante "uncensored" (abliterated): las capas de rechazo del modelo original han sido eliminadas según las etiquetas del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito ("thinking") o capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo cubre inglés, coreano, chino y japonés, lo que permite gestionar conversaciones con usuarios de esos mercados sin cambiar de modelo.
- Descripción y análisis de imágenes en aplicación web: al ser un modelo image-text-to-text, puede recibir una imagen junto con una pregunta y devolver una respuesta textual, integrado en un frontend con el motor CUDAXceed.
- Generación de contenido sin filtros de rechazo: la variante abliterated evita las capas de negativa del modelo original, útil en escenarios de escritura creativa donde se requiere libertad de salida (con cautela legal descrita más abajo).
- Despliegue en infraestructura de gama alta con GPUs Volta ya existentes: los forks VoltaXceed están diseñados expresamente para V100 y Titan V (sm_70), lo que permite reutilizar hardware de data centers sin actualizar a Hopper.
- Evaluación de cuantización a 3,1 bpw: el repositorio incluye sumas SHA-256 y comprobaciones de integridad GGUF, siendo útil como referencia para comparar fidelidad de pruebas VTQ frente al modelo original.
- Prototipado de aplicaciones multimodales en entornos con una sola GPU de gran memoria: el peso en disco de 61,84 GiB en cuatro shards permite cargar el modelo shard a shard en GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso en disco es de 66,40 GB (61,84 GiB) repartido en cuatro shards GGUF. Como orientación, los pesos en cuantización de 3,1 bpw requieren una capacidad de GPU cercana a la suma de los pesos más el KV cache, y no se especifica la longitud de contexto.
- GPUs recomendadas: el ecosistema CUDAXceed cubre desde Volta (V100, sm_70) hasta Blackwell (B200, B300, RTX PRO 6000, DGX Spark), pasando por Turing (T4, 2080 Ti), Ampere (A100, RTX 30), Ada (L40S, RTX 40) y Hopper (H100, H200, GH200).
- Cabe en GPU consumer: no confirmado; la cuantización de 3,1 bpw con un peso de 61,84 GiB no cabe en GPUs consumer de 24 GB o 48 GB de forma holgada, y el autor no especifica requisitos de consumo.
- Opciones de despliegue: CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed (forks del mismo autor). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la documentación disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (MoE multimodal cuantizado) ni datos de rendimiento que permitan una tabla comparativa.

## Limitaciones y advertencias

- Variante "abliterated" (uncensored): las capas de rechazo han sido eliminadas; el uso en producción puede exponer a la generación de contenido que el modelo original filtraba, lo que requiere revisión propia y cumplimiento legal por parte del operador.
- Licencia `tencent-hy-license` (license: other): es necesario revisar los términos del archivo `LICENSE` (13.942 bytes, SHA-256 52755a6786f2f4b83b48cd7246aa9e34f7aac98563e4e60808ab02390799fdbd) antes de cualquier uso comercial; no se traslada automáticamente permiso de uso comercial.
- Cuantización a 3,1 bpw: es una precisión muy baja por parámetro; se recomienda validar la pérdida de calidad frente al modelo base `mazinb/Hy4.1-flash-Abliterated` antes de uso productivo.
- Contexto e idiomas: la longitud de contexto no está publicada; el soporte idiomático se limita a en, ko, zh, ja.
- Riesgo de alucinación: no hay datos específicos publicados para esta cuantización; por el tamaño del modelo y la cuantización agresiva debe tratarse con precaución.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Despliegue: depende de motores propietarios del mismo autor (CUDAXceed y forks); no se confirma interoperabilidad con runtime estándar como vLLM, llama.cpp, Ollama o TGI.
- Compatibilidad de hardware: los motores requieren arquitecturas NVIDIA; no hay soporte documentado para GPU AMD u otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw
- Modelo base (abliterated): https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Reposititorio de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuenta en X (Twitter): https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Plantilla en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Hy4.1-flash-Abliterated-VTQ-3.1bpw
- RunPod: https://runpod.io?ref=f5b5tjov
