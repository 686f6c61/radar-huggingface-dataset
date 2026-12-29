# karwin7664/VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g

## Resumen

VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g es una cuantización GGUF v3 del modelo multimodal NemoChonk-Flash-422B-A24B-Preview-Uncensored, convertida por `karwin7664` mediante la herramienta VTQ 1.0 (esquema de cuantización vectorial/retículo sin calibración). El modelo base procede de una línea derivada de Mistral (etiquetas de Mistral 5, MoE y Pixtral) y ha sido sometido a un proceso de *uncensoring* (eliminación de filtros de seguridad en el ajuste) y a una poda de neuronas muertas con empaquetado irregular de expertos (`pad128`, *ragged-MoE*).

La pieza es relevante porque permite ejecutar un MoE multimodal de gran tamaño (el sufijo indica 422B totales y 24B activos, aunque el recuento de parámetros no está verificado en la metadata de Hugging Face) sobre GPUs Volta y Turing (`sm_70`/`sm_75`) a través del runtime CUDAXceed y sus forks (VoltaXceed para V100/Titan V, TuringXceed para T4/2080 Ti/Quadro RTX). Se distribuye en 11 archivos GGUF con un total de 165,63 GB (154,26 GiB), incluyendo sidecars separados para visión BF16 y drafter MTP nativo para decodificación especulativa.

Es un modelo de investigación orientado a usuarios con hardware Volta/Turing que quieren inferir un MoE cuantizado de gama alta; no está pensado para producción directa y su licencia es *other* con el nombre `mistral-5-ecosystem-open-weight-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer de Mistral/Pixtral, con módulos de visión; *ragged-MoE* con poda por experto) |
| Parametros totales | 422B (según nombre y repo; recuento no verificado en HF) |
| Parametros activos | 24B (según nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 esquema `mixed-160g` (cuantización vectorial/retículo GGUF v3, sin calibración), más sidecar de visión en BF16 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | `other` (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF v3, 11 archivos (9 shards del modelo base, 1 sidecar de visión, 1 drafter MTP) |
| Libreria | cudaxceed |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 165,6 GB (154,26 GiB) |
| Modelos base | mistralai/NemoChonk-Flash-422B-A24B-Preview y Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored |
| Descargas | 1.770 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con arquitectura Mixtral/Pixtral (señalada por las etiquetas `mistral5`, `moe` y `pixtral`) y un módulo de visión separado que aquí se serializa como `NemoChonk-Flash-422B-Uncensored-Vision-BF16.gguf` (3,16 GiB). La variante publicada por `karwin7664` aplica una receta concreta de conversión:

```
convert_mistral5_flash_vtq.py --tiers mixed-160g --target-vram-gib 136 --ragged-dead-prune --stream-layers --no-auto-rebalance
```

La conversión incluye un paso de poda de neuronas muertas con desempacado irregular (`--ragged-dead-prune`), orientada a reducir el peso de expertos mediante estructura `pad128` irregular sin reequilibrar automáticamente. El drafter MTP nativo (`NemoChonk-Flash-422B-Uncensored-MTP-VTQ-mixed-160g.gguf`, 4,70 GiB) permite decodificación especulativa nativa.

No hay información publicada en la model card sobre el corpus de entrenamiento, número de tokens, mezcla del dataset, ni sobre si el modelo original usó RLHF, DPO o un ajuste específico de *uncensoring*. Tampoco hay detalles numéricos sobre cabezas de atención, dimensión de las capas o layout exacto de expertos; la integridad del GGUF se verificó con comprobaciones independientes de cabecera, alineación y *block-scales* finitos no nulos, además de `SHA256SUMS.txt` (layout check: OK).

## Capacidades

- Generación de texto multimodal: acepta imagen + texto (pipeline `image-text-to-text`, módulo de visión Pixtral).
- Razonamiento, matemáticas y generación de código: implícitos en un MoE de 422B/24B activos, aunque no hay benchmarks que lo confirmen.
- Capacidad multilingüe: inglés, coreano, chino y japonés.
- Decodificación especulativa con drafter MTP nativo (`MTP` sidecar).
- Modelo *uncensored*: no aplica restricciones de rechazo del ajuste del modelo base.
- Tool calling y function calling: no documentado de forma explícita en la información disponible.
- Modo *thinking*: no documentado.
- Soporte de audio: no disponible.

## Casos de uso

- Investigación sobre cuantización GGUF sobre GPUs Volta/Turing: el modelo permite evaluar la calidad de una cuantización VTQ 1.0 `mixed-160g` de un MoE de gran escala sobre V100 o T4, llenando un hueco que otros formatos (AWQ, EXL2) no cubren en `sm_70`/`sm_75`.
- Experimentos de decodificación especulativa: el drafter MTP nativo incluido permite medir el speedup frente a decodificación autoregresiva sin el sidecar, útil para investigar *speculative decoding* en MoEs cuantizados.
- Evaluación académica de modelos *uncensored*: se presta para comparar la tasa de rechazo, la coherencia y el sesgo de un modelo sin RLHF de seguridad frente a su versión original de Mistral, principalmente en tareas de clasificación y redacción sin filtros.
- Procesamiento de imagen + texto en investigación (VQA, descripción, OCR razonado): con el sidecar BF16 de visión, permite plantear experimentos de percepción visual en lenguajes no ingleses (ko, zh, ja).
- Prototipado de sistemas RAG con modalidad mixta: si bien no hay contexto documentado, el tamaño del modelo permite estudiar cómo escala una tubería de RAG con índice multimodal cuando la GPU es limitada por VRAM (el objetivo de conversión es 136 GiB de VRAM total, típico de un nodo con varias V100 de 32 GB).
- Punto de partida para *ablation* de MoE podado: la combinación `ragged-dead-prune` + `pad128` sirve para investigar cuántos parámetros activos pueden recortarse sin degradación significativa, comparando contra el modelo base sin podar.
- Generación de código en entornos aislados sin red: al ser completamente local (GGUF), permite experimentar con un MoE de gran tamaño en laboratorios con GPUs antiguas y sin acceso a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el objetivo de conversión de la receta es 136 GiB de VRAM total. El repo ocupa 165,63 GB en disco (154,26 GiB); con el *streaming* de capas (`--stream-layers`) activado, la memoria en runtime puede reducirse por debajo de ese objetivo a costa de mayor latencia.
- GPUs objetivo: Volta (V100, Titan V, `sm_70`) y Turing (T4, 2080 Ti, Quadro RTX 6000/8000, `sm_75`). También son compatibles los forks para Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- Cabe en consumer GPU: no de forma habitual. Los modelos MoE 422B/24B activos, incluso en VTQ `mixed-160g`, exigen un nodo multi-GPU. En una RTX 4090 (24 GB) o 3090 (24 GB) solo cabría con `--stream-layers` muy agresivo, con caída drástica de throughput; no está cuantificado por el autor.
- Opciones de despliegue: runtime propietario CUDAXceed (y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) más la herramienta VTQ para conversión. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card menciona ejecución "a velocidad nativa de Tensor Core" con CUDAXceed v1.1.0, pero no aporta cifras de tokens/s.
- Almacenamiento: 165,63 GB en disco solo para los GGUF (sin contar duplicados de descarga). Se necesita al menos 200 GB de disco SSD para un único modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g | 422B / 24B activos (no verificado) | no disponible | sin benchmarks publicados | `other` (mistral-5-ecosystem-open-weight-license) | GGUF 165,6 GB, 1.770 descargas, 0 likes |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (modelo base) | 422B / 24B activos (no verificado) | no disponible | sin benchmarks publicados | misma familia (`other`) | pesos originales del modelo base |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos (no verificado) | no disponible | sin benchmarks publicados | Mistral (no especificada) | repositorio oficial del modelo base |

Nota: no se dispone de modelos comparables con especificaciones detalladas en la información proporcionada. La comparación se limita a la jerarquía base/elemento derivado de este mismo linaje; no hay alternativas documentadas de la misma familia y escala con las que contrastar números.

## Limitaciones y advertencias

- Modelo *uncensored*: la eliminación de filtros de seguridad implica mayor riesgo de generar contenido sensible o dañino. No se recomienda su uso en aplicaciones orientadas al usuario sin moderación posterior.
- Recuento de parámetros sin verificar: Hugging Face advierte explícitamente que no se infiera el tamaño de pesos ni la VRAM a partir del recuento mostrado. Cualquier planificación de hardware debe basarse en el tamaño del repositorio (154,26 GiB / 165,63 GB) y el objetivo de VRAM de la receta (136 GiB).
- Riesgo de alucinación: los modelos MoE de gran escala y sin datos de benchmarks publicados no permiten cuantificar su fiabilidad.
- Idiomas: la model card solo declara en, ko, zh y ja. No hay evidencia de rendimiento en español ni de otros idiomas; su uso en español no está garantizado.
- Contexto: no documentado. La ausencia de la longitud de ventana en la metadata impide planificar aplicaciones que dependan de contexto largo.
- Licencia `other` con nombre `mistral-5-ecosystem-open-weight-license`: restricciones comerciales no verificadas en la información disponible; hay que leer `LICENSE.md` (`mistral-5-ecosystem-open-weight-license`) antes de cualquier uso en producción.
- Runtime propietario: la única vía documentada de ejecución es CUDAXceed (o sus forks), lo que ata el despliegue al mantenimiento de un proyecto independiente. La interoperabilidad con runtimes estándar (llama.cpp, vLLM, TGI) no está documentada.
- Formato VTQ 1.0 `mixed-160g`: es un esquema de cuantización poco extendido y sin comparativa publicada frente a Q4_K_M, EXL2 o AWQ en calidad de tarea.
- Sidecar de visión BF16 (3,16 GiB): añade VRAM y disco adicionales que deben tenerse en cuenta al planificar el nodo.
- Cero likes y fecha de creación muy reciente (26-12-2026): no hay historial de la comunidad que valide la integridad de las comprobaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g
- Repositorio base Xylolabs (uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Repositorio base Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura GPU: https://github.com/wjsghk7664/VoltaXceed (sm_70), https://github.com/wjsghk7664/TuringXceed (sm_75), https://github.com/wjsghk7664/AmpereXceed (sm_80/86), https://github.com/wjsghk7664/AdaXceed (sm_89), https://github.com/wjsghk7664/HopperXceed (sm_90a), https://github.com/wjsghk7664/BlackwellXceed (sm_100a/121a)
- Herramienta de cuantización VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Simulador y configuración interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del runtime: https://github.com/wjsghk7664/CUDAXceed/discussions
- Red social del autor del runtime: https://x.com/CudaXceed
- Sponsorship del proyecto: https://github.com/sponsors/wjsghk7664
