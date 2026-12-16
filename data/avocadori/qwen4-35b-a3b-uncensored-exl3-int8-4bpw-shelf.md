# avocadori/Qwen4-35B-A3B-Uncensored-EXL3-INT8-4bpw-Shelf

## Resumen

Qwen4-35B-A3B-Uncensored-EXL3-INT8-4bpw-Shelf es una cuantización self-quantized del modelo MoE `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una variante abliterated/uncensored de la arquitectura Qwen4-35B-A3B de Qwen Team (Alibaba Cloud). El autor, avocadori, lo ha generado con el cuantizador oficial sin modificar `kusuriya-labs/shelf` (`shelf_quantize.py`) en formato EXL3-INT8 a 4,01 bits por peso en promedio, con un total de ~29 GiB (30,3 GB) de pesos.

El checkpoint está diseñado para ejecutarse directamente con `shelf-server` sobre una única GPU de 32 GiB, usando GPU-MCU, MTP (K=2) y PLE-Ngram4. Incluye 16 tablas PLE-Ngram4 y un encoder de visión cuantizado a 6 bits (aunque `shelf-server` es actualmente solo texto). Es relevante porque demuestra una ruta de despliegue de un MoE de ~35B parámetros totales y ~3B activos en hardware de gama profesional de un solo nodo (AMD Radeon AI PRO R9700, 32 GiB), con rendimiento medido de hasta 722,87 tok/s agregados en concurrencia 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con HyperConnection (capas 20+) y MTP |
| Parametros totales | ~35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura del modelo base; recuento sin verificar) |
| Longitud de contexto | No disponible como límite nominal; la cache RotG4 k4v4 documentada soporta ~2,09M tokens KV en 32 GiB |
| Tipos de cuantizacion | EXL3-INT8 4,01 bpw (mul1 / 0x00DCD12D, min_attn_shared_5bit); lm_head 6-bit; vision 6-bit; MTP 4-bit; embeddings y HyperConnection int8_w32; PLE-Ngram4 4-bit lloyd-row-f16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Shelf con EXL3 + tablas PLE-Ngram4) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva de la arquitectura Qwen4-35B-A3B de Qwen Team. Se trata de un transformer de mezcla de expertos (MoE) con aproximadamente 35B parámetros totales y ~3B activos, al que se ha añadido HyperConnection a partir de la capa 20 y un módulo MTP (multi-token prediction) que el runtime explota con K=2 para decodificación especulativa.

La cuantización emplea EXL3-INT8 a 4,01 bits por peso promedio con la variante `min_attn_shared_5bit`, calibrada con 250 secuencias de 2048 tokens. Los pesos de `lm_head` y del encoder de visión se conservan a 6 bits, el módulo MTP a 4 bits, y `embed_tokens` junto con las capas HyperConnection a `int8_w32`. Sobre el checkpoint base se añaden 16 tablas PLE-Ngram4 cuantizadas a 4 bits con esquema `lloyd-row-f16` (error relativo L2 ≈ 0,091), que el runtime usa para predicción n-grama a nivel de prompt. La validación de integridad (`validate_exl3.py`) reporta PASS sobre 31.923 tensores EXL3 y las 16 tablas PLE-Ngram4.

El modelo base ha sido sometido a un proceso de abliteration/uncensoring por parte de OpenUncensored; no se dispone de detalles sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento, con modo thinking activable (el benchmark reporta métricas separadas para thinking ON y OFF).
- Razonamiento multi-paso y decodificación especulativa vía MTP (K=2) integrada en `shelf-server`.
- Soporte de tool calling / function calling: no disponible de forma explícita en la documentación del checkpoint; depende del modelo base.
- Soporte de agentes: no documentado específicamente en la model card.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidad de visión: el pipeline declarado es `image-text-to-text` y los tensores del encoder de visión están preservados y cuantizados a 6 bits, pero `shelf-server` es actualmente solo texto; la visión queda reservada para soporte futuro.
- Comportamiento uncensored/abliterated: el modelo base ha sido modificado para reducir rechazos, lo que amplía el rango de respuestas pero traslada la responsabilidad de uso al operador.

## Casos de uso

- Atención al cliente automatizada: con ~2,09M tokens de cache KV RotG4 en una GPU de 32 GiB, el modelo puede mantener conversaciones multi-turno con historiales muy largos y varios usuarios concurrentes (hasta 16 peticiones simultáneas a 50,52 tok/s por usuario según el benchmark).
- Generación de código en producción: el modelo base Qwen4-35B-A3B está orientado a tareas de código y razonamiento; el checkpoint cuantizado permite servir generación de código en una sola GPU con TTFT de ~80-90 ms en c=1, adecuado para asistentes de IDE.
- Procesamiento de documentos largos: la ventana efectiva de cache KV permite resumir, extraer y responder preguntas sobre contratos, informes o bases de conocimiento extensas en una sola pasada.
- Razonamiento con modo thinking para tareas analíticas: el modo thinking ON mantiene 211,13 tok/s en decodificación c=1, útil para pipelines de análisis que requieren cadenas de razonamiento antes de responder.
- Despliegue on-premise en hardware AMD: el checkpoint está optimizado para ROCm y Radeon AI PRO R9700 (32 GiB), lo que permite servir un MoE de ~35B en entornos sin GPUs NVIDIA, con `SHELF_MCU=auto`.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar el efecto del uncensoring en el comportamiento del modelo, siempre con las salvaguardas de uso correspondientes.
- Evaluación de cuantización EXL3-INT8 a 4 bpw: sirve como referencia reproducible para medir la degradación de calidad de EXL3 frente al modelo base en tareas de razonamiento y generación.

## Benchmarks y rendimiento

Medidos en 1× AMD Radeon AI PRO R9700 (32 GiB) con `SHELF_MCU=auto` y MTP K=2:

| Carga | Throughput | Latencia / notas |
|---|---|---|
| c=1 Decode (thinking OFF, 768 tok) | 223,05 tok/s | TTFT 89,6 ms |
| c=1 Decode (thinking ON, 768 tok) | 211,13 tok/s | TTFT 82,1 ms |
| c=4 Concurrent Aggregate | 414,82 tok/s (107,89 tok/s/usuario) | TTFT medio 150,9 ms |
| c=16 Concurrent Aggregate (16×300 tok) | 722,87 tok/s (50,52 tok/s/usuario) | TTFT medio 325 ms · 16/16 OK · 32,1 GiB VRAM |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: ~32,1 GiB en el escenario de máxima concurrencia (c=16) medido; el checkpoint está diseñado para caber en una GPU de 32 GiB.
- RAM de host: ~13,5 GiB adicionales.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GiB) con ROCm; cualquier GPU de 32 GiB compatible con ROCm debería poder ejecutarlo, aunque no hay pruebas documentadas en otras.
- GPU de consumo: no cabe en GPUs consumer de 24 GiB o menos (el checkpoint pesa ~29 GiB en disco); no se documenta soporte en RTX 4090.
- Despliegue: `shelf-server` con `SHELF_MCU=auto`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 82-90 ms en c=1; 223 tok/s en decodificación c=1; hasta 722,87 tok/s agregados en c=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-EXL3-INT8-4bpw-Shelf | ~35B totales / ~3B activos (sin verificar) | ~2,09M tokens KV en 32 GiB (cache RotG4) | 223 tok/s c=1; 722,87 tok/s c=16 en R9700 | Apache 2.0 | Hugging Face, runtime Shelf |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales / ~3B activos (sin verificar) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Qwen4-35B-A3B (base original, Qwen Team) | ~35B totales / ~3B activos (sin verificar) | No disponible | No disponible | No disponible en la información | Modelo base citado por el autor |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, otros MoE de ~30-40B) en parámetros, contexto, rendimiento o licencia; se indica "no disponible".

## Limitaciones y advertencias

- Modelo abliterated/uncensored: reduce los rechazos del modelo base, lo que puede producir contenido inapropiado o dañino; el usuario es responsable de cumplir leyes, políticas y prácticas de despliegue seguro.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad del checkpoint cuantizado.
- Cuantización agresiva: 4,01 bpw en capas MoE y densas implica pérdida de precisión frente al modelo base; no hay benchmarks de calidad que cuantifiquen esa degradación.
- Visión no operativa: aunque el pipeline declarado es `image-text-to-text` y los tensores de visión están presentes a 6 bits, `shelf-server` es actualmente solo texto.
- Idiomas: no se han publicado los idiomas soportados; no se garantiza cobertura multilingüe más allá del modelo base.
- Compatibilidad de runtime: solo se documenta `shelf-server`; no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Recuento de parámetros sin verificar: el tamaño de pesos y la VRAM no deben inferirse del recuento de parámetros del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe evaluar la exposición legal derivada del carácter uncensored del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/avocadori/Qwen4-35B-A3B-Uncensored-EXL3-INT8-4bpw-Shelf
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Runtime y cuantizador Shelf: https://github.com/kusuriya-labs/shelf
