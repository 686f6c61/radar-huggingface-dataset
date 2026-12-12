# keptn/ling-3.0-flash-sante-exl3

## Resumen

Ling-3.0-flash-Sante es un modelo de lenguaje de tipo Mixture of Experts (MoE) orientado al dominio médico y biomédico, desarrollado por inclusionAI (equipo Bailing). Sobre esa base, el usuario keptn publica una versión cuantizada denominada KTQ-v1, pensada específicamente para su ejecución en GPUs AMD de arquitectura RDNA 4 (Radeon RX 9070 y Radeon AI PRO R9700) mediante el runtime Radiance y el plugin radiance-ktq. El modelo original pesa 237,47 GiB en BF16, mientras que las cuantizaciones publicadas lo reducen a un rango de 54,44 a 75,55 GiB según el nivel de precisión elegido.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE médico de gran tamaño en hardware de consumo y profesional AMD, un ecosistema tradicionalmente menos cubierto que el de NVIDIA. La cuantización utiliza un esquema de precisión mixta basado en un solver de mochila (knapsack) anclado a 1/8 de bit por peso (bpw), con escalera fraccional, y conserva el cabezal de decodificación especulativa MTP nativo del modelo base.

El modelo mantiene una ventana de contexto nativa de 131k tokens (hasta 262k en configuraciones concretas), emplea atención lineal KDA en 35 de sus 42 capas y caché KV MLA comprimida en las 7 restantes, lo que permite un consumo de 9,00 KiB por token en BF16 y facilita el despliegue en VRAM pura en configuraciones de dos o cuatro GPUs R9700.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: 35 capas con atención lineal KDA y 7 capas con MLA (caché KV comprimida); decodificador especulativo MTP de 1 capa (blk.42) |
| Parámetros totales | no disponible (el modelo base no declara el recuento en la información proporcionada) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131k tokens nativos; hasta 262k en configuraciones concretas (m350) |
| Tipos de cuantización | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`, escalera fraccional de 1/8 bpw); niveles publicados: m350 (3,50 bpw), m375 (3,75 bpw), m450 (4,50 bpw), m500 (5,00 bpw) |
| Idiomas soportados | EN, DE, ZH (según el corpus de evaluación clínica); lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato nativo de Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash-Sante emplea una arquitectura MoE con atención híbrida: 35 de las 42 capas usan atención lineal KDA (Kernelized Dot-product Attention) y las 7 restantes usan MLA (Multi-head Latent Attention) con caché KV comprimida, lo que reduce el coste de memoria a 9,00 KiB por token en BF16. Incorpora expertos compartidos K6.0 y proyecciones fusionadas KDA (`attn_fg`), además de un decodificador especulativo MTP de una capa integrado en el propio checkpoint. La información sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no está disponible en la documentación proporcionada.

La versión publicada por keptn no reentrena el modelo, sino que lo cuantiza con KTQ-v1, un esquema de precisión mixta que asigna bits por peso de forma no uniforme mediante un solver de mochila (knapsack) anclado a 1/8 de bpw y guiado por Hessianos de expertos ponderados por router. El corpus de calibración está enriquecido con contenido clínico. Todos los ficheros incluyen el drafter especulativo MTP nativo, las proyecciones KDA fusionadas, los expertos compartidos K6.0 y el estampado de activaciones densas `a8g128` para acelerar prefill y decode. La decodificación especulativa se activa con `num-speculative-tokens: 3` y `draft-window: adaptive`.

## Capacidades

- Generación de texto en dominio general y, de forma destacada, en contexto clínico y biomédico (evaluado en `med_eval_v1` con documentos en inglés, alemán y chino).
- Razonamiento y respuesta multi-turno con ventanas de contexto largas (131k tokens nativos, hasta 262k en configuraciones específicas).
- Decodificación especulativa nativa mediante el drafter MTP integrado, que acelera la generación sin modelo auxiliar externo.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües limitadas a los idiomas documentados (EN, DE, ZH); el resto no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia clínica documental: el modelo puede resumir historiales, informes y notas clínicas en inglés, alemán o chino gracias a su calibración en corpus médico y a una ventana de 131k tokens que permite procesar documentos completos sin truncar.
- Búsqueda semántica sobre literatura biomédica: con 291.872 tokens de caché KV en BF16 en la configuración m350 sobre 2x R9700, se pueden mantener varias sesiones de 131k simultáneas para consultas sobre corpus extensos.
- Despliegue en infraestructura AMD: organizaciones con clústeres Radeon AI PRO R9700 pueden servir el modelo con Radiance y el plugin radiance-ktq sin depender de CUDA, usando TP2 o TP4 según el nivel de precisión.
- Generación aumentada por recuperación (RAG) médica: la caché KV comprimida (9,00 KiB/token) y el bajo offload a host permiten mantener índices de contexto largos en VRAM, adecuado para pipelines de preguntas y respuestas sobre guías clínicas.
- Evaluación de calidad de cuantización: los cuatro niveles publicados (m350 a m500) permiten a un equipo investigador medir el impacto de la compresión en KL y perplejidad sobre su propio corpus antes de fijar un despliegue en producción.
- Prototipado en hardware de consumo: la configuración m350 (54,44 GiB) cabe en 2x RX 9070 de 16 GiB con offload a host, lo que facilita pruebas de concepto en estaciones de trabajo con GPUs de gama alta para consumidores.
- Servicio de inferencia con latencia ajustada: la configuración m350 alcanza 227,3 tok/s en decode con concurrencia 1 sobre TP2, adecuada para asistentes interactivos de dominio sanitario.

## Benchmarks y rendimiento

Resultados de fidelidad de cuantización frente a la referencia BF16 (237,47 GiB), medidos en 2x Radeon AI PRO R9700 con TP2:

| Modelo | Tamaño | `med_eval` KL media | `med_eval` Top-1 | `med_eval` PPL | `eval160` KL media | Decode (c1) |
|---|---:|---:|---:|---:|---:|---:|
| HF BF16 (referencia) | 237,47 GiB | 0,00000 | 100,00% | 7,8865 | 0,00000 | no disponible |
| ktq-v1-m500 | 75,55 GiB | 0,00666 | 96,94% | 7,9127 | 0,01233 | no medido (TP4) |
| ktq-v1-m450 | 68,51 GiB | 0,00736 | 96,51% | 7,9084 | no disponible | no medido (TP4) |
| ktq-v1-m375 | 57,96 GiB | 0,01200 | 95,60% | 7,9105 | no disponible | ~247 tok/s (smoke) |
| ktq-v1-m350 | 54,44 GiB | 0,01555 | 94,85% | 7,9179 | no disponible | 227,3 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 54,44 GiB (m350), 57,96 GiB (m375), 68,51 GiB (m450) y 75,55 GiB (m500) para los pesos cuantizados.
- GPU recomendadas: Radeon AI PRO R9700 de 32 GiB en configuraciones TP2 (m350, m375) o TP4 (m450, m500); Radeon RX 9070 de 16 GiB con offload a host para los niveles más ligeros.
- Cabe en GPU de consumo: sí, la configuración m350 en 2x RX 9070 de 16 GiB con offload parcial; en 2x R9700 de 32 GiB, m350 corre 100% en VRAM con 291.872 tokens de caché KV BF16 y m375 corre 100% en VRAM hasta 64k de contexto.
- Opciones de despliegue: runtime Radiance con el plugin radiance-ktq (`ktq-2.9.0-r0.6.7` o superior), que aporta `bailing_ktq`, `ktqi` y `libr4d_bailing`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 227,3 tok/s en decode con concurrencia 1 (m350, TP2); ~247 tok/s en prueba de humo con m375. Para prefill de contexto largo se recomienda `max-num-batched-tokens: 2048` y los kernels `libr4d_bailing,libr4d,libavx,ktqi,spechub`.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Hardware objetivo | Formato |
|---|---:|---:|---|---|---|
| Ling-3.0-flash-Sante (BF16) | 237,47 GiB | 131k | MIT | GPUs de datacenter (CUDA o ROCm) | safetensors (presumible) |
| ktq-v1-m350 (esta ficha) | 54,44 GiB | 131k-262k | MIT | 2x R9700 32 GiB o 2x RX 9070 16 GiB | `.rad` |
| ktq-v1-m500 (esta ficha) | 75,55 GiB | 131k | MIT | 4x R9700 32 GiB | `.rad` |

No se dispone de información sobre otros modelos médicos comparables (por ejemplo, Meditron, BioMistral o Med42) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la configuración m350 pierde un 5,15% de Top-1 en `med_eval` frente a BF16 y eleva la KL media a 0,01555, con un máximo de 14,198 en el peor token; en contextos clínicos de alta criticidad conviene usar m450 o m500.
- El modelo está orientado al dominio médico y no se han documentado sus sesgos; no debe usarse como sustituto del criterio clínico profesional.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominio sanitario por la posible generación de referencias, dosis o diagnósticos incorrectos.
- Idiomas documentados limitados a EN, DE y ZH; el rendimiento en castellano no está evaluado.
- El despliegue requiere el runtime Radiance y el plugin radiance-ktq, ambos fuera del ecosistema estándar (vLLM, llama.cpp); esto limita la portabilidad y añade dependencia de un proyecto de nicho.
- El formato `.rad` no es compatible con herramientas convencionales de inferencia; la conversión a otros formatos no está documentada.
- La licencia MIT permite uso comercial, pero el modelo base y los pesos cuantizados deben verificarse contra las condiciones de inclusionAI antes de un despliegue en producción.
- El tamaño del repositorio (523,3 GB) exige almacenamiento considerable y transferencias largas.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración de ejemplo TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
