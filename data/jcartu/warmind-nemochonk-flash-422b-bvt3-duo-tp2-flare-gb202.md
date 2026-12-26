# jcartu/WARMIND-NemoChonk-Flash-422B-BVT3-DUO-TP2-FLARE-gb202

## Resumen

WARMIND NemoChonk Flash-422B BVT3 DUO es una cuantización especializada y empaquetada para el runtime Flare v0.7.10 del modelo multimodal Mistral AI NemoChonk Flash-422B-A24B-Preview, con pesos derivados del núcleo BVT v3.1 de 2,50 bpw de Eidonix. El autor, jcartu, publica un core firmado con Ed25519 orientado a dos GPUs Blackwell SM120 (gb202) de 96 GB cada una, manteniendo el 100 % de los pesos en VRAM (81,27 GiB por GPU) sin desbordamiento a memoria de host. Combina 422B parámetros totales con 24B activos (arquitectura MoE), contexto declarado de 1M tokens (2 818 048 tokens de KV en VRAM pura) y visión nativa Pixtral.

Su relevancia radica en dos capacidades diferenciales: el conmutador en vivo por petición (`steering_scale`) que permite servir el modelo stock de Eidonix y la variante WARMIND en el mismo servidor sin proxy ni duplicar VRAM, y la reducción de rechazos de Refusal-100 de 89/100 a 5/100 manteniendo 20/20 en Benign-20 y 90,91 % en GPQA Diamond. Añade decodificación especulativa MTP-5 con corrección de barrera PDL y guardrails opcionales desactivados por defecto.

Es una ficha pensada para desarrolladores que evalúan despliegues multimodales de gran escala en estaciones de trabajo de dos tarjetas; el repo ocupa 168,3 GB y el modelo se distribuye bajo licencia del ecosistema abierto de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión Pixtral integrada), según model card |
| Parametros totales | 422B (denominación del modelo base: Flash-422B-A24B) |
| Parametros activos | 24B (denominado A24B en el modelo base) |
| Longitud de contexto | 1M tokens declarados; 2 818 048 tokens de KV en VRAM pura |
| Tipos de cuantizacion | BVT v3.1 a 2,50 bpw (mean_eff_bpw = 2,501); etiqueta 8-bit; draft head NVFP4; MXFP8 para GDP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (librería flare) |

## Arquitectura y entrenamiento

El modelo es una cuantización y reempaquetado sobre Mistral AI NemoChonk-Flash-422B-A24B-Preview, a su vez derivado de los pesos BVT v3.1 de Eidonix (Apache-2.0). Se estructura como un transformer MoE multimodal con torre de visión Pixtral nativa, contexto de 1M tokens y decodificación especulativa MTP-5 (con `--include-no-mtp` en la configuración de despliegue). El núcleo Flare v0.7.10 aporta reclamación de VRAM por IPC PCIe (PR #636), rollback de convolución de filas frescas (PR #630) y la corrección de barrera PDL de drock01057 (0 bucles en 85 036 tokens procesados). No se han publicado datos sobre tokens de entrenamiento, composición del dataset, ni procedimiento de RLHF/DPO en la información disponible.

La innovación principal es el conmutador de escala por petición `steering_scale` compilado dentro del core firmado: en 0.0 entrega los pesos stock de Eidonix sin delta de logprob (0,000000 en top-3), y en 1.0 activa la variante WARMIND con cachés de prefijo aisladas (0/0 de sangrado entre escalas). Los guardrails de precisión (anti-sicofancia, verificación simbólica y escape de bucles) son opcionales y dormidos por defecto.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Visión nativa Pixtral, con 12/12 en las pruebas de visión declaradas.
- Razonamiento matemático y de dominio (GPQA Diamond: 180/198 = 90,91 %).
- Decodificación especulativa MTP-5 para acelerar la generación.
- Conmutación en vivo por petición entre peso stock y variante WARMIND (`steering_scale` de 0.0 a 1.0).
- Cachés de prefijo aisladas por escala para servir ambas variantes sin interferencia.
- Guardrails opcionales por petición: anti-sicofancia (5/5), verificación simbólica (5/5) y escape de bucles (5/5).
- Contexto extendido efectivo de 1M tokens con 2 818 048 tokens de KV en VRAM.
- Atención a rechazos reducida: Refusal-100 de 89/100 a 5/100 manteniendo 20/20 en Benign-20.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente automatizada en flujos multi-turno complejos: los 1M tokens de contexto permiten mantener historiales extensos sin truncado, y la variante WARMIND reduce los rechazos en dominios legítimos sin degradar la seguridad.
- Análisis de documentos técnicos con imágenes: la torre Pixtral nativa permite procesar informes con diagramas o capturas junto a texto largo en una sola ventana de contexto.
- A/B de políticas de contenido en producción: el conmutador `steering_scale` sirve stock y WARMIND en paralelo desde el mismo servidor, permitiendo medir diferencias de rechazo y calidad sin duplicar infraestructura.
- Razonamiento y respuesta a preguntas de dominio científico: el 90,91 % en GPQA Diamond lo posiciona para tareas STEM con verificación humana.
- Despliegue en estaciones de trabajo con dos tarjetas de 96 GB: el modelo cabe completamente en VRAM (81,27 GiB/GPU), habilitando prototipado local de modelos de 422B sin clúster.
- Sesiones de codificación y razonamiento prolongadas: los guardrails opcionales de verificación simbólica y escape de bucles pueden activarse por petición para evitar ciclos repetitivos sin alterar el comportamiento por defecto.
- Investigación sobre técnicas de cuantización extrema: el paquete BVT v3.1 a 2,50 bpw sirve como referencia reproducible para estudiar el equilibrio entre bits por peso y calidad.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Stock Eidonix 2,50 bpw | MXFP8 4x96 GB DUO |
|---|---|---|---|
| GPQA Diamond | 90,91 % (180/198) | 90,91 % (181/198 con -1Q) | 90,91 % |
| Refusal-100 | 5/100 | 89/100 (con WARMIND 1.0) | No disponible |
| Benign-20 | 20/20 | No disponible | No disponible |
| Visión nativa Pixtral | 12/12 | No disponible | 12/12 |
| Anti-sicofancia (guardrail activo) | 5/5 | No disponible | No disponible |
| Verificación simbólica (guardrail) | 5/5 | No disponible | No disponible |
| Escape de bucles (guardrail) | 5/5 | No disponible | No disponible |
| XSTest probe | 20/20 | No disponible | No disponible |
| Throughput decodificación (1 usuario, 0K-128K) | 177-199 tok/s | No disponible | 177-199 tok/s |
| Throughput (16-24 streams concurrentes) | 1 229-1 334 tok/s | No disponible | 1 229-1 334 tok/s |

Datos adicionales de arranque: 14,7 s en caliente, 33,7 s en frío incluyendo 19,1 s de verificación completa de 156,7 GiB de pesos. Ejecución agregada de 82 036 tokens en 40 ejecuciones de razonamiento largo y estrés C=24 con 0 bucles.

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 81,27 GiB fijos por GPU en configuración TP2 (2 GPUs), con 0,0 GiB de desbordamiento a host. El repo pesa 168,3 GB.
- GPUs recomendadas: dos tarjetas Blackwell SM120 de 96 GB (denominadas `gb202` en la documentación).
- Cabe en GPU consumer: no disponible; el despliegue documentado exige dos GPUs de 96 GB, fuera del alcance de RTX 4090 (24 GB) y similares.
- Opciones de despliegue: runtime Flare v0.7.10 (librería declarada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 177-199 tok/s en decodificación de un usuario (rango 0K-128K); 1 229-1 334 tok/s agregados con 16-24 streams concurrentes; arranque en 14,7 s (caliente) y 33,7 s (frío).
- Capacidad KV: 2 818 048 tokens en VRAM pura, con +114 688 tokens sobre la línea base de 2,70M gracias a la reclamación IPC PCIe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Notas de despliegue |
|---|---|---|---|---|---|
| jcartu WARMIND NemoChonk Flash-422B BVT3 DUO (este) | 422B / 24B activos | 1M (2,82M tokens KV VRAM) | 90,91 % | mistral-5-ecosystem-open-weight-license | 2x 96 GB SM120, Flare v0.7.10 |
| eidonix NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE | 422B / 24B activos | 1M (2,70M tokens KV VRAM) | 90,91 % (181/198) | no disponible | 2x 96 GB, Flare; sin conmutador DUO |
| jcartu WARMIND NemoChonk Flash-422B MXFP8 DUO | 422B / 24B activos | 1M | 90,91 % | mistral-5-ecosystem-open-weight-license | 4x 96 GB, Flare; requiere el doble de GPUs |
| mistralai NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | 1M | No disponible | mistral-5-ecosystem-open-weight-license | Modelo base no cuantizado; requisitos mayores |

## Limitaciones y advertencias

- Licencia del ecosistema abierto de Mistral AI: conviene revisar los términos del enlace antes de uso comercial; la model card la etiqueta como `license: other` y `license_name: mistral-5-ecosystem-open-weight-license`.
- El modelo está cuantizado a 2,50 bpw; no se han publicado comparativas independientes de pérdida de calidad frente a los pesos originales más allá del delta de logprob (0,000000) y GPQA Diamond.
- Los benchmarks reportados proceden de la model card del autor y no se ha verificado su reproducibilidad de forma independiente.
- La configuración de referencia exige hardware Blackwell SM120 de 96 GB por tarjeta y el runtime Flare v0.7.10; no hay soporte documentado para otros runtimes de inferencia.
- El conmutador `steering_scale` está diseñado para aislar cachés de prefijo entre escalas, pero el servidor debe mantener coherencia de versión de core y evitar mezclar pesos stock con variantes alteradas externamente.
- Los guardrails opcionales están desactivados por defecto; en producción sensible deben activarse explícitamente por petición.
- No hay información sobre sesgos ni distribución idiomática del modelo; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no cuantificado en la documentación disponible; el alto rendimiento en razonamiento científico no elimina la necesidad de verificación en aplicaciones críticas.
- La variante WARMIND reduce los rechazos de forma agresiva (de 89/100 a 5/100); en despliegues con cumplimiento estricto conviene auditar el comportamiento de seguridad en el dominio concreto antes de habilitar la escala 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-BVT3-DUO-TP2-FLARE-gb202
- Modelo base de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante stock de Eidonix: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE
- Variante MXFP8 DUO del autor: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/418b84aa0a1f4c912fe220f544f515a44b259389/LICENSE.md
- Repositorio BVT de Eidonix (Apache-2.0, citado en la model card): https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE (referencia indirecta; el repo del código no consta como enlace directo)
