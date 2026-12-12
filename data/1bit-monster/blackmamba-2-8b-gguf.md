# 1bit-MONSTER/BlackMamba-2.8B-GGUF

## Resumen

BlackMamba-2.8B-GGUF es la conversión al formato GGUF del modelo base Zyphra/BlackMamba-2.8B, publicada por el usuario 1bit-MONSTER. El modelo original, desarrollado por Zyphra, emplea una arquitectura híbrida poco habitual: capas Mamba-1 (modelo de espacio de estados, SSM) alternadas con bloques de mezcla de expertos (MoE) de tipo Switch, con router sigmoide top-1 con sesgo y expertos GELU con compuerta. Esta combinación busca ofrecer la eficiencia de inferencia de los SSM junto con la capacidad representacional de un MoE.

El repositorio contiene una única cuantización publicada, Q8_0, de 2.831 MiB, seleccionada tras un proceso de evaluación de divergencia KL frente a una referencia BF16 propia. La conversión y el código de modelo no están en llama.cpp upstream, sino en un fork del proyecto mantenido por 1bit-MONSTER, que añade soporte de escaneo Mamba-1 en Vulkan. El modelo es de tipo base: continúa texto, no mantiene conversación.

Es relevante para quienes necesitan ejecutar arquitecturas SSM/MoE en hardware de consumo con backend Vulkan, un nicho con escaso soporte en el ecosistema estándar de inferencia. La licencia Apache 2.0 heredada del modelo original facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (SSM) con bloques MoE Switch (router sigmoide top-1 con sesgo, expertos GELU con compuerta) |
| Parametros totales | 2.783.213.584 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (publicado); IQ4_XS con imatrix (medido, no publicado como candidato principal); IQ4_XS sin imatrix (medido, descartado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base BlackMamba-2.8B combina capas Mamba-1, un modelo de espacio de estados con estado recurrente y coste lineal en la longitud de secuencia, con bloques de mezcla de expertos de tipo Switch. El router es sigmoide con top-1 y sesgo, y los expertos usan activación GELU con compuerta. Esta hibridación no es un transformer convencional: no hay atención multi-cabeza en el sentido clásico, lo que explica que llama.cpp upstream no incluya soporte y que la conversión dependa de un fork específico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF no documenta el proceso de entrenamiento del modelo original, solo el de conversión y cuantización. La conversión se realizó con `convert_hf_to_gguf.py` en modo F16 y posterior `llama-quantize` por cada variante, partiendo de la revisión `521a77772f0d` del repositorio de Zyphra. La validación del port frente al código PyTorch original de Zyphra alcanzó 96/96 posiciones con teacher forcing en BlackMamba-1.5B (el 2.8B no se validó por separado de esta forma).

## Capacidades

- Generación y continuación de texto: es un modelo base, no un modelo de instrucciones ni de chat.
- Razonamiento y código: no se documentan evaluaciones específicas; al ser base, su rendimiento en tareas de código o matemáticas depende del prompt y del ajuste posterior.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: eficiencia de decodificación por la naturaleza SSM (coste lineal en secuencia), adecuada para generación de texto largo con estado recurrente.

## Casos de uso

- Generación de texto largo con coste lineal: la arquitectura Mamba-1 evita el crecimiento cuadrático de la atención, por lo que es adecuada para completar documentos extensos o continuar narrativas donde el coste por token se mantiene estable.
- Inferencia en hardware de consumo con Vulkan: el Q8_0 de 2.831 MiB cabe en GPUs integradas y discretas modestas; el backend Vulkan del fork permite ejecutarlo en equipos sin CUDA, como el Strix Halo probado (Radeon 8060S).
- Fine-tuning como base para tareas de dominio: al ser un modelo base Apache 2.0, sirve como punto de partida para ajuste supervisado en clasificación, resumen o extracción de información.
- Experimentación con arquitecturas SSM/MoE: útil en investigación para comparar el comportamiento de Mamba-1 con MoE frente a transformers de tamaño similar en tareas de modelado de lenguaje.
- Prototipado de asistentes de autocompletado: su naturaleza de continuación de texto encaja en editores o entornos de escritura que necesitan sugerencias de continuación sin diálogo multi-turno.
- Despliegue embebido o de borde: el tamaño reducido del GGUF Q8_0 y el soporte Vulkan permiten integrarlo en dispositivos con recursos limitados donde un transformer de 2.8B con atención completa sería más costoso en memoria de activaciones.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del autor de la conversión, no de benchmarks estándar de la comunidad.

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (Q8_0, Vulkan, 60 chunks de 512 tokens) | 15,28 ± 0,34 |
| Perplejidad wikitext-2 (BlackMamba-1.5B, misma prueba) | 17,84 |
| KLD media vs BF16 (Q8_0) | 0,001312 |
| Same top-1 vs BF16 (Q8_0) | 97,99 % |
| KLD media vs BF16 (IQ4_XS con imatrix) | 0,026519 |
| Same top-1 vs BF16 (IQ4_XS con imatrix) | 91,005 % |
| KLD media vs BF16 (IQ4_XS sin imatrix) | 0,032975 |
| Same top-1 vs BF16 (IQ4_XS sin imatrix) | 90,27 % |
| Prefill pp512 (HRX, Strix Halo) | 4.985,27 tok/s |
| Prefill pp4096 (HRX, Strix Halo) | 5.082,12 tok/s |
| Decodificación tg128 (HRX, Strix Halo) | 164,81 tok/s |
| Decodificación Q8_0 (Vulkan, Radeon 8060S) | 229 tok/s |
| Prefill pp512 (Vulkan, Strix Halo) | 5.641 ± 87 tok/s |
| Decodificación tg128 (Vulkan, Strix Halo) | 161 ± 4 tok/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8 GB para Q8_0 (2.831 MiB); alrededor de 1,5 GB para IQ4_XS con imatrix (1.542 MiB).
- GPU recomendadas: cualquier GPU con soporte Vulkan; probado en Radeon 8060S (Strix Halo, AMD Ryzen AI Max+ 395). No se documentan pruebas en A100, H100 o RTX 4090.
- GPU de consumo: sí, cabe en GPUs integradas y discretas con más de 3 GB de memoria disponible; el Q8_0 ocupa 2.831 MiB.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --device hrx`) y el fork de llama.cpp del autor (rama `1bit/vulkan-upstream`). No es compatible con llama.cpp upstream, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput: prefill de ~5.000 tok/s y decodificación de ~160-230 tok/s en Strix Halo según la variante de backend; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-2.8B (este GGUF) | 2,78B | no disponible | Mamba-1 + MoE Switch | Apache 2.0 | GGUF en 1bit-MONSTER |
| Zyphra/BlackMamba-1.5B | ~1,5B | no disponible | Mamba-1 + MoE Switch | Apache 2.0 | Pesos originales en Zyphra |
| Zyphra/BlackMamba-2.8B | 2,78B | no disponible | Mamba-1 + MoE Switch | Apache 2.0 | Pesos originales en Zyphra |

No se dispone de datos de benchmarks comparativos con modelos transformer de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni diálogo; responde continuando texto, lo que puede producir salidas no alineadas con la intención del usuario.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad factual disponibles.
- Sesgos: no documentados; al no conocerse la composición del dataset de entrenamiento, no se pueden caracterizar.
- Idiomas: no se especifican los idiomas soportados; el rendimiento fuera del inglés es incierto.
- Compatibilidad: no funciona en llama.cpp upstream, vLLM, Ollama ni TGI; requiere el fork del autor o el 1bit engine, lo que limita la portabilidad y el soporte comunitario.
- Cuantizaciones: varias cuantizaciones nominales caen silenciosamente a otros formatos en esta arquitectura (por ejemplo, Q6_K se convierte en q8_0 puro, IQ2/IQ3 en iq4_nl), por lo que solo se publican Q8_0 e IQ4_XS con imatrix.
- Validación parcial: el port se validó con teacher forcing solo en BlackMamba-1.5B (96/96 posiciones), no en el 2.8B.
- Licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del repositorio original de Zyphra.
- Repositorio con pocas descargas (296) y sin likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/BlackMamba-2.8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-2.8B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Documentación del proyecto: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
