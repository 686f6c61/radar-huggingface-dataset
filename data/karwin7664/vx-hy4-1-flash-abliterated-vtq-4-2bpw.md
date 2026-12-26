# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (4,2 bits por peso) del modelo multimodal Hy4.1-flash, publicado por el usuario karwin7664. Se trata de una variante "abliterated" —con las direcciones de rechazo eliminadas mediante la técnica de abliteration— derivada del checkpoint mazinb/Hy4.1-flash-Abliterated, a su vez basado en tencent/Hy4.1-flash. El problema que resuelve es poder ejecutar un modelo MoE multimodal de 155.577.737.805 parámetros totales en GPUs NVIDIA de gama variada, incluida la arquitectura Volta (V100/Titan V), mediante un formato de cuantización calibración-free.

La ficha es relevante porque el repositorio pesa 85,0 GB repartidos en cinco shards GGUF, mantiene la columna vertebral MLA y las capas densas en Q8_0 con embeddings y cabeza en BF16, y está diseñado específicamente para el motor CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed). El pipeline declarado es image-text-to-text y los idiomas soportados son inglés, coreano, chino y japonés.

No se dispone de datos sobre la ventana de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks publicados en la información proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (imagen-texto-a-texto), backbone MLA y capas densas en Q8_0, embeddings y cabeza en BF16 |
| Parametros totales | 155.577.737.805 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 4,2 bits por peso (calibration-free), GGUF v3; Q8_0 en MLA/dense y BF16 en embd/head |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | GGUF v3 en 5 shards (84,98 GB / 79,14 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con mecanismo de atención MLA (Multi-head Latent Attention) y capas densas intercaladas, según la descripción del repositorio. La conversión aplica cuantización vectorial VTQ 1.0 a 4,2 bpw sobre el checkpoint abliterated de mazinb/Hy4.1-flash-Abliterated, manteniendo la columna vertebral MLA/dense en Q8_0 y los embeddings y la cabeza de salida en BF16. El proceso es calibration-free y se realizó con el script `convert_hy41_abliterated_vtq.py --mode tiers --tiers 4.2bpw --source-repo mazinb/Hy4.1-flash-Abliterated`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La técnica de abliteration del checkpoint base elimina direcciones de activación asociadas al rechazo, lo que modifica el comportamiento de seguridad del modelo original sin reentrenamiento completo. La integridad de los shards se verificó mediante comprobaciones independientes de cabecera GGUF v3, alineamiento y escalas de bloque finitas no nulas, con un fichero `SHA256SUMS.txt` asociado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano, chino y japonés.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generación de código (capacidad inferida del modelo base; sin benchmarks publicados).
- Comportamiento "uncensored" derivado de la abliteration, con menor tasa de rechazos en consultas sensibles.
- Ejecución nativa en GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_100a/120a/121a) mediante los forks de CUDAXceed.
- Compatibilidad con endpoints estándar (etiqueta endpoints_compatible del Hub).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de 155.577.737.805 parámetros en infraestructura Volta existente (V100/Titan V): el formato VTQ 4,2 bpw y el soporte nativo de VoltaXceed permiten ejecutar el modelo en GPUs que no soportan BF16 nativo completo, aprovechando la cuantización Q8_0 del backbone.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin direcciones de rechazo, comparando respuestas frente al checkpoint original tencent/Hy4.1-flash en tareas de evaluación de sesgos.
- Procesamiento de documentos con imagen y texto en entornos multilingües asiáticos (en/ko/zh/ja): el pipeline image-text-to-text permite extraer y resumir información de capturas, formularios o figuras en esos cuatro idiomas.
- Evaluación de cuantización: el repositorio incluye checksums SHA-256 y verificación de integridad GGUF, lo que lo hace adecuado como referencia para medir la pérdida de calidad de VTQ 1.0 a 4,2 bpw frente a Q8_0 o BF16.
- Inferencia en servidores con múltiples GPUs de gama media: los cinco shards de ~18 GiB permiten repartir el modelo entre varias tarjetas mediante los motores CUDAXceed/VoltaXceed.
- Integración en pipelines de generación conversacional con contenido sin filtros: útil en entornos de investigación controlados donde se requiere estudiar respuestas no censuradas, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 84,98 GB (79,14 GiB) en disco; se necesita al menos esa cantidad de VRAM sumada entre las GPUs para cargar los pesos, más overhead de contexto y buffers de activación (no cuantificado en la información disponible).
- GPU recomendadas: el modelo está diseñado para CUDAXceed y sus forks, con soporte declarado para Volta (V100, Titan V, sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, sm_89) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/120a/121a).
- No cabe en una GPU de consumo individual (el tamaño de pesos de ~79 GiB supera la VRAM de cualquier RTX 4090, 3090 o 5090); requiere reparto multi-GPU o configuraciones de servidor.
- Opciones de despliegue: VoltaXceed, CUDAXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Multimodal |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw | 155.577.737.805 | no disponible | VTQ 1.0 4,2 bpw / Q8_0 / BF16 | tencent-hy-license | Si |
| mazinb/Hy4.1-flash-Abliterated (base sin cuantizar) | no disponible | no disponible | BF16 (presumible) | no disponible | no disponible |
| tencent/Hy4.1-flash (original) | no disponible | no disponible | no disponible | tencent-hy-license | no disponible |

No se dispone de datos comparativos de rendimiento ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo del modelo original; puede producir respuestas inapropiadas o inseguras y no debe desplegarse en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es de tipo flash y la cuantización a 4,2 bpw puede degradar la fidelidad factual respecto al checkpoint BF16.
- La cuantización VTQ 1.0 es calibration-free y muy agresiva (4,2 bpw); no se han publicado evaluaciones de calidad que cuantifiquen la pérdida frente al original.
- Idiomas limitados a en, ko, zh y ja; el castellano no está declarado como soportado.
- Licencia tencent-hy-license con restricciones comerciales que deben revisarse antes de cualquier uso en producción; el texto completo está en el fichero LICENSE del repositorio.
- El modelo solo es ejecutable con los motores CUDAXceed y sus forks; no hay soporte declarado para llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La fecha de creación (2026-12-26) y el hecho de tener 0 descargas indican que es un artefacto muy reciente y sin validación comunitaria extensa.
- La longitud de contexto no está especificada, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw
- Modelo base abliterated: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
