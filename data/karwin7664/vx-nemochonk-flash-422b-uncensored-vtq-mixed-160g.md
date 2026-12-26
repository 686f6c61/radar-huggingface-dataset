# karwin7664/VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g

## Resumen

VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g es una conversión cuantizada en GGUF v3 del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo Mixture-of-Experts (MoE) derivado de la familia Mistral 5 con arquitectura híbrida texto-imagen (Pixtral) y 422B parámetros nominales con 24B activos por token. El autor, karwin7664, lo publica con la receta de cuantización propietaria VTQ 1.0 (perfil `mixed-160g`), orientada a GPUs VoltaXceed (sm_70/sm_75) y con un tamaño total de repo de 165,6 GB distribuido en 11 ficheros GGUF.

La conversión aplica poda lossless de neuronas muertas por experto con alineamiento `pad128` ("ragged MoE"), streaming por capas y sin rebalanceo automático (`--no-auto-rebalance`), además de un objetivo de VRAM de 136 GiB. Incluye sidecars separados para la torre de visión (BF16, 3,16 GiB) y para el drafter MTP nativo (4,70 GiB) para decodificación especulativa, junto con manifiesto de verificación y sumas SHA-256.

Su relevancia es limitada pero concreta: es una de las primeras cuantizaciones publicadas en el formato VTQ 1.0 para una variante "uncensored" del 422B de Mistral 5, lo que permite experimentar con el modelo en hardware Turing/Volta (V100, T4, RTX 20xx) usando la librería `cudaxceed` en lugar de herramientas GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disfrazada "ragged" con torre de visión Pixtral; variante Mistral 5; decodificación especulativa MTP nativa |
| Parametros totales | 422B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 24B por token aproximadamente (según nombre "A24B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 perfil `mixed-160g` (cuantización mixta por experto), vision BF16 sidecar, MTP drafter VTQ-mixed-160g |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada; `license: other`, `LICENSE.md`) |
| Formato de pesos | GGUF v3 dividido en 9 shards + 2 sidecars + manifiestos; repo total 165,6 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de tipo "ragged" (poda de neuronas muertas con alineamiento por bloques `pad128` a nivel de experto) construido sobre la arquitectura Mistral 5 y con torre de visión Pixtral, lo que habilita tareas de imagen-texto. Se acompaña de un drafter MTP (multi-token prediction) nativo empaquetado como sidecar GGUF para decodificación especulativa.

Esta ficha en particular es una conversión realizada con la receta `convert_mistral5_flash_vtq.py --tiers mixed-160g --target-vram-gib 136 --ragged-dead-prune --stream-layers --no-auto-rebalance`. Aplica poda lossless por experto de neuronas muertas, streaming de capas durante la conversión y verificación de integridad (cabeceras GGUF v3, alineamiento, escalas de bloque finitas y no nulas, `SHA256SUMS.txt`). Detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no disponibles.

## Capacidades

- Generación de texto e imagen-texto (pipeline `image-text-to-text`, torre de visión Pixtral en sidecar BF16).
- Razonamiento multi-paso y conversación multi-turno (según el modelo base; no verificable en esta conversión).
- Capacidades de agente y tool calling: no disponibles de forma explícita en la información proporcionada.
- Multilingüe: inglés, coreano, chino y japonés.
- Modo "uncensored": variante afinada para eliminar filtros de rechazo, heredada de Xylolabs.
- Decodificación especulativa mediante MTP nativo (sidecar dedicado).
- Ejecución en GPUs Volta (sm_70) y Turing (sm_75) gracias a la librería `cudaxceed`.

## Casos de uso

- Investigación sobre MoE cuantizados en hardware antiguo: cargar el modelo en V100 o T4 con VTQ 1.0 y comparar perplejidad frente a conversiones GGUF clásicas (Q4_K_M, EXL2) para validar la calidad de la cuantización mixta.
- Experimentación con decodificación especulativa: usar el sidecar MTP junto al core para medir speedups de tokens/s frente a generación autoregresiva estándar en Turing/Volta.
- Análisis de sesgos sin censura: el ajuste "uncensored" lo hace útil para estudiar cómo se comportan los modelos cuando no se han aplicado capas de RLHF/refusals, con fines de investigación de alineamiento.
- Prototipado multimodal (imagen-texto): tareas de captioning, VQA o descripción de diagramas usando la torre Pixtral BF16, en contextos donde se requiere hardware limitado y modelos locales.
- Generación de texto multilingüe en la diagonal inglés/coreano/chino/japonés: pipelines de traducción o resumen en esos cuatro idiomas en un único modelo.
- Pipeline de validación de formato GGUF: el repositorio incluye manifiesto, `SHA256SUMS.txt` y checks de alineación, útil como referencia para ingeniería de formatos y verificación reproducible en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la receta apunta a `target-vram-gib 136`, es decir, ~136 GiB de pico durante conversión/inferencia; el repo pesa 165,6 GB en disco. Sumar 3,16 GiB (vision sidecar) y 4,70 GiB (MTP drafter) si se usan ambos.
- GPU recomendadas: sistemas con 140+ GiB de VRAM combinada; p. ej. dos A100 80GB, H100 80GB, o configuraciones multi-GPU Volta/Turing para la que está optimizado `cudaxceed` (V100 32GB ×5, o mezclas de T4/RTX 20xx).
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) ni en consumer GPU de 24 GB; requeriría offload masivo a RAM/SSD.
- Opciones de despliegue: la model card muestra `vx inspect`, `vx serve` de la librería `cudaxceed` (librería declarada en el repo). Compatibilidad con llama.cpp/Ollama/vLLM no está documentada en la información proporcionada, dado que VTQ 1.0 es un formato específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g | 422B / 24B | no disponible | mistral-5-ecosystem-open-weight-license | Repo de 165,6 GB, 0 descargas al momento de escribir |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B / 24B | no disponible | mistral-5-ecosystem-open-weight-license | Upstream directo, pesos BF16 (típicamente ~800 GB) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | licencia Mistral 5 | Modelo base sin ajuste "uncensored" |

## Limitaciones y advertencias

- El recuento de parámetros (422B/24B) no está verificado por el autor; no inferir VRAM ni tamaño real de pesos a partir del nombre.
- Modelo "uncensored": elimina capas de rechazo; puede generar contenido sensible sin filtros, lo que puede incumplir políticas de uso corporativo o plataformas.
- Licencia no comercial-aparente: `mistral-5-ecosystem-open-weight-license` con `license: other`; revisar `LICENSE.md` antes de uso comercial o redistribución.
- Cuantización VTQ 1.0 propietaria: sin soporte verificable en llama.cpp, Ollama, vLLM ni TGI. Requiere la librería `cudaxceed`, lo que reduce portabilidad.
- Enfocado a sm_70/sm_75 (Volta/Turing); las GPU Ampere/Ada/Hopper podrían no aprovechar los kernels o no funcionar.
- Sin datos de benchmarks publicados; no hay evidencia cuantitativa de que la poda "lossless dead-neuron" mantenga la calidad del modelo base.
- Repositorio con 0 descargas y 0 likes: soporte comunitario y mantenimiento inciertos.
- Idiomas limitados a en/ko/zh/ja; no se declara español.
- Riesgo estándar de alucinación y sesgos de los MLLM grandes; sin mitigaciones documentadas específicas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g
- Modelo base (uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: `LICENSE.md` incluido en el repositorio (3.010 B, SHA-256 `6fe2ba6703...`).
- Librería: `cudaxceed` (declarada en tags y README).
