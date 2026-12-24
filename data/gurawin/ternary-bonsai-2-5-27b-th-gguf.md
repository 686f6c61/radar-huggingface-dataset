# Gurawin/Ternary-Bonsai-2.5-27B-TH-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-TH-GGUF es un ajuste fino en tailandés del modelo prism-ml/Ternary-Bonsai-2.5-27B-GGUF, creado por el usuario Gurawin (patch y evaluación atribuidos a Siwakorn Sukhsaran). El objetivo concreto es corregir la fuga de caracteres chinos (CJK) y de otros alfabetos extranjeros que el modelo base produce al responder en tailandés, un problema documentado en 31/100 y 24/100 de las pruebas del autor según la cuantización. La solución aplicada es un parche de espacio de pesos de rango 3 alineado con Hadamard, que repara la capa de lectura sin tocar el proyector de visión ni la cabeza MTP.

El modelo base deriva de Qwen3.8-27B y emplea pesos ternarios (1,58 bits) o de 2 bits, lo que permite ejecutar un modelo de 27B en tarjetas gráficas de consumo con 8-16 GB de VRAM. Esta variante conserva las capacidades de texto, visión (image-text-to-text) y el mecanismo MTP, y se distribuye únicamente en formato GGUF para su uso con la bifurcación PrismML-Eng/llama.cpp. Es relevante para desarrolladores que necesitan un modelo local de tamaño medio con buen soporte de tailandés y sin contaminación de scripts externos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con pesos ternarios/2 bits y cabeza MTP |
| Parametros totales | 27B (metadatos del Hub: 373,760; el nombre del modelo indica 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuración recomendada por el autor (`-c 16384`); 8.192 en el benchmark |
| Tipos de cuantizacion | PTQ1_0 (ternario, 1,58 bits) y PQ2_0 (2 bits); proyector de visión en Q8_0 |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint prism-ml/Ternary-Bonsai-2.5-27B-GGUF, que a su vez es una cuantización post-entrenamiento (PTQ) de Qwen3.8-27B a pesos ternarios y de 2 bits. La intervención del autor no es un reentrenamiento completo, sino un parche en el espacio de pesos ("Hadamard-aligned Rank-3 weight-space readout repair"): se aplica una corrección de rango 3 alineada con una transformada de Hadamard sobre la capa de lectura, calibrada con un conjunto de prompts en tailandés (`calibration_prompts.json`). El autor referencia como inspiración la técnica Wisp de centillex-labs/wisp y su modelo Qwen4-35B-A3B-TH-GGUF.

No se documenta el número de tokens de entrenamiento ni la composición del dataset, porque el proceso es de cuantización y reparación de pesos, no de preentrenamiento. Se conservan intactos el proyector multimodal (mmproj en Q8_0) y la cabeza MTP (multi-token prediction), que permite decodificación especulativa. El autor menciona además compatibilidad opcional con un drafter DFlash 2 de z-lab (Qwen3.8-27B-DFlash2-GGUF, Q4_K_M, 1,14 GB) mediante `--spec-type draft-dflash`.

## Capacidades

- Generación de texto en tailandés e inglés, con eliminación documentada de fugas de caracteres CJK y de otros alfabetos.
- Comprensión de imágenes mediante el proyector multimodal (`Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf`), con pipeline image-text-to-text.
- Razonamiento estructurado y tareas de escritura larga, según las categorías del benchmark del autor (Long-Form Writing, Tech & Science, B2B, Structured & Reasoning).
- Soporte de agentes y uso local como AI Agent, según las etiquetas y la descripción del autor.
- Decodificación especulativa mediante MTP y, opcionalmente, con drafter DFlash 2.
- Capacidades multilingües limitadas a tailandés e inglés; no se documenta soporte de tool calling ni de function calling.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con hasta 16.384 tokens de contexto y, gracias al parche, evita insertar caracteres chinos en respuestas de cara al usuario, un fallo habitual en modelos cuantizados multilingües.
- Generación de contenido editorial en tailandés: redacción de artículos y textos largos (categoría Long-Form Writing del benchmark) sin contaminación de scripts externos, adecuado para medios y agencias.
- Resumen de documentos con imágenes: el proyector de visión permite procesar capturas, escaneos o diapositivas y resumirlas en tailandés, útil en flujos administrativos y B2B.
- Asistentes locales para PYMES tailandesas: al caber en GPU de consumo de 8-16 GB, permite desplegar un asistente privado sin enviar datos a la nube, por ejemplo en talleres industriales o imprentas (los patrocinadores del autor pertenecen a esos sectores).
- Procesamiento de documentación técnica y científica: la categoría Tech & Science del benchmark sugiere uso en explicación de conceptos y resúmenes técnicos en tailandés.
- Agentes locales de automatización: con la cabeza MTP y la integración en llama-server, puede servir como backend de agentes que ejecutan tareas estructuradas y razonamiento en varios pasos en un entorno aislado.
- Evaluación y desarrollo de técnicas de reparación de pesos: el repositorio incluye scripts (`patch_bonsai_thai.py`, `eval_100.json`) reproducibles para investigadores que estudian mitigación de fugas de idioma en modelos cuantizados.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 100 prompts en tailandés (Long-Form Writing 25, Everyday Thai 20, Tech & Science 20, B2B & Printing 20, Structured & Reasoning 15), ejecutada en una AMD Radeon RX 9070 XT (16 GB VRAM, Vulkan) con `temp=0.6`, `top_p=0.95`, `presence_penalty=1.5`, `min_p=0`, `max_tokens=1024` y `-c 8192`:

| Variante | Estado | Prompts con fuga | Caracteres CJK | Otros scripts | Velocidad media |
|---|---|---|---|---|---|
| PTQ1_0-mtp | Antes | 31/100 | 118 | 28 | 63,14 tok/s |
| TH-PTQ1_0-mtp | Después | 0/100 | 0 | 0 | 57,20 tok/s |
| PQ2_0-mtp | Antes | 24/100 | 87 | 12 | 59,01 tok/s |
| TH-PQ2_0-mtp | Después | 0/100 | 0 | 0 | 53,21 tok/s |

Con el drafter DFlash 2 (Q4_K_M) en la misma RX 9070 XT con Vulkan se reportan 57,07 tok/s frente a 57,20 tok/s en decodificación directa, es decir, sin ganancia apreciable en ese entorno. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,31 GB para el archivo PTQ1_0-mtp y 8,51 GB para PQ2_0-mtp, más 629 MB del proyector de visión; con contexto de 16.384 tokens y caché KV el consumo real ronda los 10-12 GB.
- GPU recomendadas: RX 9070 XT (16 GB, validada por el autor con Vulkan); tarjetas NVIDIA de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) son suficientes para PTQ1_0; para PQ2_0 se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores; en 8 GB solo con contexto reducido y sin visión.
- Opciones de despliegue: PrismML-Eng/llama.cpp (build `prism-b12389-d9963a7` o superior), con `llama-server` y `--mmproj` para visión; no se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 57,20 tok/s (PTQ1_0) y 53,21 tok/s (PQ2_0) en RX 9070 XT con Vulkan y contexto de 8.192 tokens; el autor indica `-ngl 99 -np 1 -fa on` para maximizar el offload.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-TH-GGUF | 27B | 16.384 (recomendado) | Apache 2.0 | GGUF, llama.cpp (fork PrismML) | Parche tailandés, visión y MTP |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | Apache 2.0 | GGUF, llama.cpp (fork PrismML) | Modelo base; fuga CJK en 24-31/100 prompts tailandeses |
| centillex/Qwen4-35B-A3B-TH-GGUF | 35B (MoE, activos no disponibles) | no disponible | no disponible | GGUF | Alternativa tailandesa con técnica Wisp, citada como referencia |
| z-lab/Qwen3.8-27B-DFlash2-GGUF | 27B (drafter) | no disponible | no disponible | GGUF | Drafter especulativo opcional, no un modelo de chat |

## Limitaciones y advertencias

- El parche se validó con 100 prompts propios del autor; no hay evaluación independiente ni benchmarks estándar que confirmen la ausencia de fugas en otros dominios.
- El modelo solo declara soporte de tailandés e inglés; el comportamiento en otros idiomas no está documentado.
- Al ser una cuantización ternaria/2 bits, la precisión puede degradarse en tareas sensibles (matemáticas, código, razonamiento complejo) frente al modelo original en precisión completa; no se aportan datos al respecto.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de fidelidad factual.
- Requiere una bifurcación específica de llama.cpp (PrismML-Eng); no es compatible con builds estándar ni con Ollama, vLLM o TGI según la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proyector multimodal deben cumplir también sus condiciones; el autor atribuye el base a Prism ML bajo Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- Los hashes SHA-256 publicados permiten verificar integridad, pero no hay auditoría de seguridad del parche de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Gurawin/Ternary-Bonsai-2.5-27B-TH-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Runtime llama.cpp (fork PrismML): https://github.com/PrismML-Eng/llama.cpp
- Referencia Wisp (modelo): https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Referencia Wisp (repositorio): https://github.com/centillex-labs/wisp
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Patrocinador Wintertech: https://wintertech.co.th/
- Patrocinador Wintertech Thru: https://www.wtthru.com/th/
