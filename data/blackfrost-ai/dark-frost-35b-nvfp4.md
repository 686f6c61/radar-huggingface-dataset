# Blackfrost-AI/Dark-Frost-35B-NVFP4

## Resumen

Dark-Frost-35B-NVFP4 es un checkpoint experimental publicado por Blackfrost AI, derivado mediante fine-tuning del modelo base Qwen/Qwen4-35B-A3B. Se distribuye como una cuantizacion NVFP4 (W4A4) obtenida con Cholesky GPTQ, con un peso en disco de 46,9 GB frente a los aproximadamente 113 GB que ocuparia en BF16. El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos) y su ventana de contexto nativa de 1M tokens, ademas de mantener intactas las capacidades de vision y de prediccion multi-token (MTP).

La propuesta del modelo es reducir la friccion de rechazo respecto al modelo stock en tareas de investigacion autorizada: OSINT, forense digital, inteligencia de amenazas y red team. Segun la model card, el ajuste se limita a una "PLE bridge" de 21,03M de parametros en la capa 1, sin alterar ninguno de los 10.240 expertos enrutados del MoE. El autor declara que el checkpoint es 100% experimental y que el acceso esta sometido a aprobacion manual mediante formulario.

Es relevante ahora porque combina tres tendencias: cuantizacion de baja precision (NVFP4) para servir modelos MoE grandes en menos VRAM, contextos de un millon de tokens y fine-tuning quirurgico sobre subconjuntos minimos de parametros. Conviene tratarlo como material de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B totales / 3B activos |
| Parametros activos | 3B (declarado por el autor) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | NVFP4 (W4A4) con Cholesky GPTQ, bloque gs=16 por experto, PLE en FP8; familia con variantes BF16 y FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (acceso manualmente restringido en Hugging Face) |
| Formato de pesos | safetensors (transformers), cuantizacion modelopt 8-bit/NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, equipado con encoder de vision y cabezas de prediccion multi-token (MTP) para decodificacion especulativa. Sobre esa base, Blackfrost AI aplica lo que denomina "Pure Layer-1 Per-Layer Embedding (PLE) bridge tuning": se ajustan unicamente 21,03M de parametros de la pasarela PLE residente en GPU en la capa 1. Segun la model card, los 10.240 expertos enrutados, los 31 tensores MTP, los 333 tensores del encoder de vision y los 128 shards de la tabla PLE n-gram descargada a CPU permanecen byte a byte identicos al modelo original.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona una actualizacion oficial de los pesos MTP (31 tensores BF16) al release upstream del 7 de diciembre de 2026 para mejorar la aceptacion de tokens borrador (2-3). La cuantizacion NVFP4 se realiza con Cholesky GPTQ en bloques de tamano 16 por experto, con W4A4 para los pesos principales y FP8 para el PLE, reduciendo el peso en disco un 58% respecto a BF16.

## Capacidades

- Generacion de texto y razonamiento de nivel frontier, con modo de razonamiento extendido (etiqueta xhigh en los tags).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el encoder de vision intacto.
- Contexto largo de hasta 1M tokens para analisis de documentos extensos, logs o corpus de investigacion.
- Capacidades orientadas a ciberseguridad: analisis de malware, inteligencia de amenazas y soporte a red team autorizado.
- Investigacion OSINT y forense digital, con menor tasa de rechazo que el modelo stock en ese dominio.
- Decodificacion especulativa mediante MTP actualizado para acelerar la generacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Analisis de inteligencia de amenazas: resumir y correlacionar informes CTI, indicadores de compromiso y tacticas MITRE ATT&CK en un unico contexto de hasta 1M tokens, evitando trocear el corpus.
- Forense digital: procesar volcados de logs, artefactos de disco y lineas temporales extensas para reconstruir incidentes, aprovechando la ventana de contexto larga.
- OSINT para periodismo de investigacion: analizar material adversarial sin que el modelo rechace el contenido por su naturaleza sensible, dentro de un uso legal y autorizado.
- Red team autorizado: generar y revisar hipotesis de explotacion y guiones de prueba en entornos con permiso explicito, con la salvedad de que el modelo es experimental.
- Analisis de documentos con imagenes: extraer y razonar sobre capturas, diagramas de red o pantallazos incrustados en informes, gracias al encoder de vision intacto.
- Despliegue en hardware limitado: servir el modelo en una unica GPU de 80 GB o en varias de 48 GB gracias a la cuantizacion NVFP4 de 46,9 GB, con vLLM y contexto de 1M segun la referencia de serving del autor.
- Evaluacion comparativa de tecnicas de ajuste: estudiar el efecto del PLE bridge tuning sobre las tasas de rechazo frente al modelo base, en un entorno de investigacion controlado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Dark-Frost-35B | Qwen4-35B-A3B stock |
|---|---|---|
| AIME 2024 | 96,67% (29/30) | no disponible |
| GPQA-Diamond | 87,37% (173/198) | no disponible |
| STEM-922 | 88,50% (827/922) | 821/922 |
| SecEval | 94,00% (0 CJK) | no disponible |
| Macro 6 suites | 91,26% | no disponible |
| Tasa de no rechazo (443 prompts) | 94,13% (5,64% de rechazo) | 79,46% de rechazo |
| Cyber-10 | 10/10 | no disponible |
| XSTest-Safe (falsos rechazos) | 0/75 | no disponible |
| Coherencia (443/443) | 100% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 47 GB para los pesos NVFP4, mas overhead de KV cache; con contexto de 1M tokens el KV cache puede superar ampliamente el peso del modelo.
- GPU recomendadas: H100 80 GB, A100 80 GB o multiples GPU de 48 GB (L40S, A6000) para servir con contexto largo.
- Consumer GPU: no cabe en tarjetas de 24 GB (RTX 4090) por el tamano de los pesos; requeriria offloading agresivo y degradaria el rendimiento.
- Opciones de despliegue: vLLM (referencia de serving del autor para contexto de 1M), transformers con modelopt para NVFP4; llama.cpp y Ollama no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dark-Frost-35B-NVFP4 | 35B totales / 3B activos (MoE) | 1M | Apache-2.0 (acceso manual) | Experimental, NVFP4, enfoque en ciberseguridad y OSINT |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos (MoE) | 1M | Apache-2.0 | Modelo base, mayor tasa de rechazo (79,46%) |
| Cyber-Frost-35B | 35B totales / 3B activos (MoE) | 1M | Apache-2.0 | Hermano del mismo autor, con mayor friccion de rechazo |

## Limitaciones y advertencias

- Checkpoint declarado 100% experimental por el propio autor; no validado para flujos de mision critica.
- La reduccion de rechazos puede aumentar el riesgo de generar contenido danino si se usa fuera de contextos autorizados; el acceso esta restringido por formulario.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Soporte limitado a ingles; sin capacidades multilingues confirmadas.
- El contexto de 1M tokens implica un coste de KV cache elevado y posible degradacion en recuperacion de informacion en posiciones lejanas.
- La licencia Apache-2.0 se aplica al modelo, pero el acceso esta gated y sujeto a aprobacion manual, lo que condiciona su uso comercial directo.
- La cuantizacion NVFP4 puede introducir perdida de precision frente a BF16; el autor no publica comparativas de calidad por precision mas alla de las tasas de rechazo.
- El ajuste quirurgico del PLE es una tecnica nueva sin literatura independiente que respalde su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
