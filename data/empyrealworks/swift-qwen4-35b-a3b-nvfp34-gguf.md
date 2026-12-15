# empyrealworks/Swift-Qwen4-35B-A3B-NVFP34-GGUF

## Resumen

Swift-Qwen4-35B-A3B-NVFP34-GGUF es una cuantización GGUF de precisión mixta (NVFP4/NVFP3) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario empyrealworks. Se trata de un "trunk" de 40 capas pensado para ejecutarse en GPU, que combina 30 capas en NVFP4 con rotación Hadamard y 10 capas en NVFP3 mediante cuantización Hessian-LDLQ, junto con proyecciones densas en Q8_0 y Hyper-Connections de 4 flujos en BF16. El modelo base tiene 35.037.637.760 parámetros (arquitectura MoE, indicada por el sufijo A3B del nombre) y una ventana de contexto que no se especifica en la información disponible.

La relevancia de esta publicación radica en su enfoque de despliegue: es un archivo único de 19,07 GiB (20.471.678.048 bytes) con huella GPU de 18,55 GiB, diseñado para emparejarse con shards externos (embeddings por capa, proyector multimodal y un módulo de decodificación especulativa DFlash2) en lugar de duplicar el shard de embeddings de 21,76 GB. Incluye además un sidecar opcional de proyección de rechazo de rango 1 de 314 KiB. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica capacidades de visión además de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 40 capas en el trunk; cuantización mixta NVFP4 (30 capas) + NVFP3 (10 capas) con rotación Hadamard |
| Parametros totales | 35.037.637.760 (según metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (30 capas), NVFP3 (10 capas: 8, 10, 12, 14, 18, 22, 26, 36, 37, 38), Q8_0 en proyecciones densas, BF16 en Hyper-Connections de 4 flujos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 19,07 GiB / 20.471.678.048 bytes; huella GPU 18,55 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con capacidades multimodales de entrada imagen-texto. La cuantización de empyrealworks aplica un esquema de precisión mixta orientado a GPU Blackwell: 30 capas en NVFP4 con rotación Hadamard para minimizar el error de cuantización mediante MSE amplio, y 10 capas seleccionadas (índices 8, 10, 12, 14, 18, 22, 26, 36, 37 y 38) en NVFP3 mediante cuantización in-situ unbiased Hessian-LDLQ con rotación Hadamard. Las proyecciones densas se mantienen en Q8_0 y las Hyper-Connections de 4 flujos en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones de entrenamiento. A nivel de despliegue, la publicación propone el uso de decodificación especulativa mediante el módulo externo DFlash2 (dflash2-Qwen4-35B-A3B-Q8_0.gguf) y un sidecar opcional de proyección de rechazo de rango 1 (swift-qwen4-refusal-clamp.gguf, 314 KiB) para modular el comportamiento de rechazo.

## Capacidades

- Generación de texto conversacional multirronda (etiqueta `conversational` en el Hub).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con proyector multimodal externo `mmproj-BF16.gguf`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Decodificación especulativa mediante el módulo DFlash2 emparejado.
- Modulación opcional del comportamiento de rechazo mediante el sidecar de proyección de rango 1.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Inferencia multimodal en GPU Blackwell: el trunk está optimizado para NVFP4/NVFP3, por lo que su uso principal es servir Qwen4-35B-A3B en GPUs Blackwell con una huella de 18,55 GiB, emparejado con los shards externos de embeddings y el proyector multimodal.
- Asistentes conversacionales con entrada de imagen: al ser un modelo image-text-to-text, puede gestionar diálogos donde el usuario adjunta imágenes y espera respuestas en texto, usando el proyector `mmproj-BF16.gguf`.
- Despliegue con decodificación especulativa: combinado con `dflash2-Qwen4-35B-A3B-Q8_0.gguf`, permite acelerar la generación mediante un modelo borrador, reduciendo la latencia en entornos de producción con requisitos de throughput.
- Control de rechazos en producción: el sidecar `swift-qwen4-refusal-clamp.gguf` permite aplicar una proyección de rango 1 para ajustar el comportamiento de rechazo del modelo sin reentrenar pesos, útil en despliegues con políticas de contenido específicas.
- Evaluación y benchmarking de cuantizaciones: al ser una cuantización mixta reproducible (con hashes SHA-256 publicados), sirve para comparar el impacto de NVFP4/NVFP3 frente a Q8_0 o BF16 en calidad y velocidad.
- Investigación sobre cuantización Hessian-LDLQ: las 10 capas NVFP3 con cuantización in-situ unbiased Hessian-LDLQ son un caso de estudio concreto para investigar técnicas de cuantización de baja precisión en modelos MoE.
- Integración en pipelines de inferencia GGUF: al ser un archivo GGUF compatible con la librería `gguf`, puede cargarse en runtimes que soporten NVFP4/NVFP3 (siempre que el backend lo permita).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el trunk ocupa 19,07 GiB en disco y 18,55 GiB de huella GPU; a esto hay que sumar los shards externos emparejados (embeddings Q8_0, proyector BF16 y, opcionalmente, DFlash2), por lo que el total supera ampliamente los 18,55 GiB del trunk.
- GPU recomendadas: el esquema NVFP4/NVFP3 está orientado a GPUs NVIDIA Blackwell (etiqueta `blackwell`), que son las que soportan nativamente estos formatos.
- Cabe en consumer GPU: no disponible; la huella de 18,55 GiB del trunk más los shards externos excede la VRAM de GPUs de consumo habituales (24 GB o menos), salvo configuraciones con offloading.
- Opciones de despliegue: formato GGUF, por lo que es compatible con runtimes GGUF que soporten NVFP4/NVFP3; la información no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP34-GGUF | 35.037.637.760 | no disponible | NVFP4/NVFP3/Q8_0/BF16 (GGUF) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35.037.637.760 | no disponible | pesos originales | no disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | Q8_0 y otras GGUF | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La cuantización NVFP3 en 10 capas introduce pérdida de precisión respecto al modelo base; no hay benchmarks publicados que cuantifiquen el impacto en calidad.
- El trunk no es autocontenido: requiere emparejarse con shards externos (`Qwen4-35B-A3B-Q8_0-00002-of-00002.gguf`, `mmproj-BF16.gguf` y opcionalmente `dflash2-Qwen4-35B-A3B-Q8_0.gguf`), lo que complica el despliegue y la reproducibilidad si esos repos cambian.
- Dependencia de GPUs Blackwell para aprovechar NVFP4/NVFP3; en hardware sin soporte nativo el rendimiento o la compatibilidad pueden degradarse.
- El sidecar de proyección de rechazo modifica el comportamiento del modelo; su uso debe evaluarse para evitar rechazos excesivos o insuficientes.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (heredado del modelo base, sin datos específicos).
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y de los shards externos emparejados.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Fecha de creación del repositorio: 2026-12-15; actualizado el mismo día.

## Enlaces

- Hugging Face: https://huggingface.co/empyrealworks/Swift-Qwen4-35B-A3B-NVFP34-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base alternativo: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Shards GGUF emparejados: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Módulo DFlash2: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
