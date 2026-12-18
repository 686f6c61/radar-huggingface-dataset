# Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-256GB es una cuantización mixta experimental del checkpoint original de Mistral AI (mistralai/NemoChonk-Flash-422B-A24B-Preview), publicada por el usuario Hygaard en Hugging Face y optimizada específicamente para Apple Silicon con el framework MLX. El objetivo declarado por el autor es reducir el peso del modelo lo justo para dejar espacio a la caché KV en un Mac Studio de 256 GB, pasando de 240,5 GiB a 219,9 GiB mediante la conversión selectiva a 3 bits de algunos expertos enrutados que originalmente estaban en MXFP4.

El modelo base es un modelo multimodal (pipeline image-text-to-text) de arquitectura Mixture of Experts con 422B parámetros totales y 24B parámetros activos, etiquetado como Mistral 5. La cuantización mantiene sin tocar el módulo de visión ni el MTP (multi-token prediction), y solo modifica precisión en los expertos enrutados. Se trata de pesos experimentales que requieren un motor MLX personalizado no incluido en el repositorio, por lo que su uso en producción está muy limitado y orientado a pruebas tempranas en hardware Apple.

Su relevancia radica en ser una de las primeras adaptaciones prácticas de Mistral 5 a hardware de consumo de gama alta (Mac Studio 256 GB), demostrando que un modelo MoE de este tamaño puede ejecutarse localmente con cuantización mixta agresiva en expertos, a costa de una compatibilidad de motores aún en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text), con MTP |
| Parametros totales | 422B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 24B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados en MXFP4 originales y algunos convertidos a 3 bits; visión y MTP a precisión original |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repo | 236,1 GB |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con 422B parámetros totales y 24B activos por token, lo que permite una inferencia mucho más ligera que un modelo denso equivalente. La model card del derivado no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta publicación concreta es la cuantización mixta: en lugar de aplicar un esquema uniforme, el autor convirtió selectivamente algunos expertos enrutados de MXFP4 a 3 bits, manteniendo el resto (incluidos visión y MTP) a su precisión original. Esto reduce el tamaño de 240,5 GiB a 219,9 GiB, una diferencia de unos 20,6 GiB que se reserva para la caché KV en un Mac Studio de 256 GB. El autor indica que tuvo que construir un motor MLX personalizado para convertir y probar esta cuantización, y que dicho motor no se incluye en el repositorio. También menciona que el soporte de Mistral 5 en motores populares debería llegar pronto, pero que este formato mixto necesita su propio loader. Se anuncia además un futuro quant oQh de mayor calidad cuando oMLX soporte plenamente Mistral 5.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto), según el pipeline image-text-to-text.
- Procesamiento de imágenes integrado mediante el módulo de visión, que se mantiene a precisión original.
- Decodificación con multi-token prediction (MTP), también preservado a precisión original.
- Capacidades de modelo MoE con 24B parámetros activos, orientadas a inferencia eficiente.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Pruebas tempranas de Mistral 5 en Mac Studio de 256 GB: el propósito declarado del autor es permitir a desarrolladores empezar a experimentar con Mistral 5 en hardware Apple sin necesidad de un servidor con GPUs de datacenter, aprovechando la reducción a 219,9 GiB que deja margen para la caché KV.
- Investigación en cuantización mixta de MoE: el modelo sirve como caso de estudio reproducible de cómo convertir selectivamente expertos enrutados a 3 bits afecta al tamaño y al comportamiento de un MoE de 422B, útil para quienes investigan técnicas de compresión.
- Evaluación de pipelines multimodales locales: al conservar el módulo de visión a precisión original, permite probar tareas image-text-to-text en un entorno local Apple Silicon con un modelo de gran escala.
- Desarrollo de motores de inferencia MLX: dado que el formato mixto requiere un loader propio, este checkpoint es un banco de pruebas para quienes implementan soporte de Mistral 5 y cuantizaciones mixtas en MLX u otros motores.
- Experimentación con MTP en local: la preservación de la cabeza de multi-token prediction permite estudiar el impacto de la decodificación especulativa en un modelo MoE grande sobre Apple Silicon.
- Benchmarking comparativo de cuantizaciones: permite comparar el comportamiento de esta versión de 219,9 GiB frente al checkpoint original de 240,5 GiB y frente a futuros quants oQh, midiendo degradación de calidad frente a ahorro de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 236,1 GB y el autor indica que los pesos cuantizados pesan 219,9 GiB, por lo que se necesita un equipo con al menos 256 GB de memoria unificada para dejar espacio a la caché KV.
- GPU recomendadas: Apple Silicon con 256 GB de memoria unificada, específicamente Mac Studio de 256 GB, que es el objetivo declarado del autor.
- Compatibilidad con GPU consumer (NVIDIA): no aplica directamente, ya que los pesos están en formato MLX para Apple Silicon; no hay versión GGUF ni safetensors estándar publicada en esta información.
- Opciones de despliegue: MLX, con un motor MLX personalizado que el autor construyó para convertir y probar esta cuantización y que no está incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB | 422B totales / 24B activos | no disponible | MLX safetensors mixto | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 3 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | safetensors original | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint original de Mistral) |
| Futuro quant oQh de Hygaard | 422B totales / 24B activos | no disponible | MLX | mistral-5-ecosystem-open-weight-license | Anunciado, no publicado |

La comparativa se limita al checkpoint original de Mistral y al quant oQh anunciado por el propio autor, porque no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pesos experimentales: el autor los describe explícitamente como experimentales y requieren un motor MLX personalizado que no se distribuye con el repositorio.
- Compatibilidad limitada: el formato mixto (MXFP4 más expertos a 3 bits) necesita un loader específico; los motores populares aún no soportan Mistral 5 de forma generalizada según el autor.
- Riesgo de degradación de calidad: la conversión selectiva de expertos enrutados a 3 bits puede afectar a la precisión del modelo; no se han publicado benchmarks que cuantifiquen esa pérdida.
- Hardware muy específico: está pensado para Mac Studio de 256 GB; no es desplegable en GPUs NVIDIA ni en equipos con menos memoria unificada.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (other) impone condiciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Idiomas soportados no documentados: no hay información sobre cobertura lingüística en la model card.
- Contexto no documentado: no se indica la longitud de contexto del modelo base ni de esta cuantización.
- Sesgos y alucinaciones: no hay información específica publicada para este checkpoint; deben asumirse los riesgos habituales de un modelo de lenguaje de gran escala.
- Recuento de parámetros no verificado: la propia ficha de Hugging Face advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Checkpoint original (árbol de ficheros): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Licencia: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Preview-MLX-256GB/blob/main/LICENSE.md
