# haiping/Qwen3.8-27B-hybrid-IQ3XXS-NVFP4-velox

## Resumen

Qwen3.8-27B-hybrid-IQ3XXS-NVFP4-velox es una cuantización híbrida de precisión mixta del modelo base Qwen/Qwen3.8-27B, publicada por el usuario haiping. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado para el motor de inferencia velox, que empaqueta en un único fichero `.vi` el modelo de texto, la torre de visión y el borrador DFlash2 para decodificación especulativa. El objetivo es reducir el coste de memoria y acelerar tanto el prefill como el decode en GPUs de consumo, en particular la RTX 5090 de 32 GB.

La innovación principal es la combinación de dos codificaciones de pesos en el mismo artefacto: codificaciones de bajo bit (IQ3_XXS, Q4, Q5) para las fases limitadas por ancho de banda de memoria, como el decode y la verificación del borrador especulativo, y NVFP4 (punto flotante de 4 bits) para las fases limitadas por cómputo, como el prefill, que se ejecuta sobre tensor cores FP4. La versión v3, recomendada en producción desde el 1 de noviembre de 2026, reencoda además las proyecciones de query/key/value de atención y de GDN en NVFP4 con activaciones FP4, de modo que todas las proyecciones grandes de prefill corren en tensor cores FP4.

El modelo base Qwen3.8-27B pertenece a la familia Qwen3 de Alibaba, con arquitectura híbrida que combina atención y capas GDN (Gated DeltaNet), e incluye capacidades de visión. El artefacto tiene un tamaño de repositorio de 89 GB, aunque los ficheros individuales van de 11,35 GB a 24,09 GB según la variante. La licencia es Apache 2.0. Es relevante ahora porque demuestra una vía práctica para servir un modelo de 27B con visión y decodificación especulativa en una sola GPU de consumo, con ganancias medidas de hasta el 16,8% en latencia extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y GDN (Gated DeltaNet), más torre de visión y borrador DFlash2 |
| Parámetros totales | 27B (modelo base Qwen3.8-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la variante GSQ para RTX 4090 menciona 2 lanes x 64K) |
| Tipos de cuantización | IQ3_XXS, IQ2_S, NVFP4, FP8 E4M3, Q8, Q6, Q5, Q4, BF16 (mezcla por capa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vi` v1 (formato propietario de velox); no compatible con NInfer |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que intercala capas de atención con capas GDN (Gated DeltaNet), un mecanismo de atención lineal con estado recurrente. El artefacto cuantizado conserva esta estructura y añade dos componentes: una torre de visión para entrada multimodal y un borrador DFlash2 para decodificación especulativa. La cabeza MTP (multi-token prediction) del modelo original se elimina deliberadamente, porque estos ficheros se sirven con DFlash2 como mecanismo de especulación.

La cuantización es de precisión mixta y se organiza por función. En la versión v3, las proyecciones `gate`/`up` de MLP mantienen IQ3_XXS para el decode y llevan además una copia NVFP4 etiquetada como prefill, que velox usa para fragmentos de más de 16 tokens. Las proyecciones `down` de MLP y las salidas de GDN y atención se sustituyen por pesos NVFP4 o FP8. Las proyecciones de entrada de GDN y atención se reencodan como NVFP4 con activaciones FP4, partiendo de los pesos FP8 de la release NVFP4. El divisor de activación de cada capa se deriva de la cota de su RMSNorm de entrada, `sqrt(dim) * max|1 + w|`, para evitar la saturación de activaciones. El desglose de formatos de la v3 incluye 193 objetos NVFP4 (12,95 GB), 64 objetos IQ3_XXS (4,37 GB), 80 objetos FP8 E4M3 (4,15 GB), 8 objetos Q8 (1,57 GB), 55 objetos Q4 (0,49 GB) y 620 tensores BF16 (0,45 GB), entre otros.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO; esa información correspondería a la model card de Qwen/Qwen3.8-27B, no a este artefacto de cuantización.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Comprensión de imágenes mediante la torre de visión incluida en el artefacto.
- Localización de elementos en pantalla (ScreenSpot-v2), con una precisión de clic del 95,6% en la variante v3.
- Decodificación especulativa mediante el borrador DFlash2 integrado, que acelera la generación sin cambiar la distribución objetivo.
- Prefill acelerado en tensor cores FP4 para fragmentos de más de 16 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona la reproducción de una sesión de agente privada como carga de producción, lo que sugiere uso agéntico, pero no se detallan capacidades específicas.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de un modelo de 27B con visión en una RTX 5090 de 32 GB: la variante v3 (24,09 GB) cabe en la GPU y deja margen para el contexto y el borrador especulativo, lo que permite desplegar un modelo multimodal grande en hardware de consumo.
- Despliegue en estaciones de trabajo con RTX PRO 6000 de 96 GB: la model card reporta pruebas con 10 lanes en esta tarjeta, lo que permite servir múltiples peticiones concurrentes con la misma instancia.
- Automatización de interfaz gráfica y agentes de navegador: la precisión de clic del 95,6% en ScreenSpot-v2 hace que el modelo sea adecuado para localizar elementos de UI a partir de instrucciones en lenguaje natural.
- Inferencia de baja latencia en producción: con un TTFT p50 de 53,3 ms y un TPOT p50 de 4,5 ms en ShareGPT con un cliente, el artefacto es adecuado para asistentes interactivos donde importa el tiempo hasta el primer token.
- Servicio con concurrencia moderada: con 6 clientes concurrentes, la v3 alcanza 503 tokens de salida por segundo y un TTFT p50 de 112 ms, suficiente para un servicio departamental o interno.
- Evaluación comparativa de técnicas de cuantización: al publicar scripts, resultados crudos y hashes, el artefacto sirve como referencia reproducible para medir el impacto de NVFP4 frente a IQ3_XXS en prefill y decode.
- Sustitución de despliegues en tarjetas de 16 GB: la variante IQ2_S hybrid v1 (12,46 GB) permite ejecutar el modelo en una RTX 5060 Ti con una sola lane.
- Despliegue en RTX 4090 sin tensor cores FP4: la variante GSQ IQ2_S base (11,35 GB) está pensada para 2 lanes de 64K de contexto en tarjetas de 24 GB sin soporte FP4.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y se ejecutaron en una RTX 5090 de 32 GB con `benchmark_serving.py` v0.6.6.post1 de vLLM. Los números de servicio son la media de las medianas de tres rondas, con variación de ±3% entre rondas (±6% para el TPOT de v2 a 6 clientes).

| Test | Métrica | Baseline NVFP4 | v2 | v3 |
|---|---|---:|---:|---:|
| ShareGPT, 1 cliente | TTFT p50 | 58,2 ms | 61,2 ms (+5,2%) | 53,3 ms (−8,4%) |
| | TPOT p50 | 5,5 ms | 4,8 ms (−12,7%) | 4,5 ms (−17,9%) |
| | Extremo a extremo p50 | 814 ms | 722 ms (−11,3%) | 677 ms (−16,8%) |
| ShareGPT, 6 clientes | TTFT p50 | 118 ms | 124 ms (+5,3%) | 112 ms (−5,0%) |
| | TPOT p50 | 12,2 ms | 14,3 ms (+17,4%) | 11,9 ms (−2,8%) |
| | Tokens de salida/s | 445 | 334 (−24,8%) | 503 (+13,2%) |
| Random 4K, 1 cliente | TTFT p50 (prefill) | 672 ms | 726 ms (+8,0%) | 640 ms (−4,7%) |
| | TPOT p50 | 6,3 ms | 5,7 ms (−9,1%) | 5,3 ms (−15,9%) |
| ScreenSpot-v2 | Precisión de clic | 96,1% | 95,8% | 95,6% |

La model card advierte de que velox ignora `ignore_eos`, por lo que las variantes generan longitudes distintas y la métrica de tokens de salida por segundo no es directamente comparable; recomienda comparar TTFT y TPOT. También señala que el prompt de ScreenSpot es propio y que las puntuaciones solo comparan los tres ficheros entre sí, no son entradas de leaderboard. Los resultados en RTX PRO 6000 se mencionan en la model card pero el texto disponible queda truncado, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada: la variante v3 (24,09 GB) requiere una tarjeta de 32 GB; la v2 (24,38 GB) también. La variante IQ2_S hybrid v1 (12,46 GB) está pensada para tarjetas de 16 GB; la GSQ IQ2_S base (11,35 GB) para tarjetas de 24 GB sin tensor cores FP4.
- GPU recomendadas: RTX 5090 (32 GB) para producción con la v3; RTX PRO 6000 Blackwell Server Edition (96 GB) para despliegues con 10 lanes; RTX 5060 Ti (16 GB) con la variante IQ2_S; RTX 4090 (24 GB) con la variante GSQ IQ2_S base.
- Cabe en GPU de consumo: sí, en RTX 5090, RTX 4090 y RTX 5060 Ti según la variante elegida.
- Opciones de despliegue: exclusivamente velox (`.vi` v1); NInfer no puede leer estos ficheros. No se mencionan vLLM, llama.cpp, Ollama ni TGI como motores compatibles, aunque las pruebas de servicio usan el script de benchmarking de vLLM contra el servidor velox.
- Latencia y throughput: TTFT p50 de 53,3 ms y TPOT p50 de 4,5 ms con un cliente en ShareGPT; 503 tokens de salida por segundo con 6 clientes; prefill de 640 ms p50 para 4096 tokens de entrada en Random 4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hybrid-IQ3XXS-NVFP4-velox (v3) | 27B | no disponible | `.vi` (solo velox) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors (presumiblemente) | Apache 2.0 | Hugging Face |
| Baseline NVFP4 citado en la model card | 27B | no disponible | no disponible | no disponible | no disponible |

La model card solo compara las tres variantes del propio artefacto (baseline NVFP4, v2 y v3) y no ofrece comparación con otros modelos de la misma categoría. No se dispone de datos de benchmarks frente a alternativas como Llama, Mistral o Gemma en la información proporcionada.

## Limitaciones y advertencias

- El formato `.vi` es propietario de velox: no se puede cargar con NInfer ni, presumiblemente, con otras herramientas estándar como llama.cpp, Ollama o TGI. Esto limita la portabilidad y crea dependencia de un único motor.
- La cabeza MTP no está incluida, por lo que no se puede usar la predicción multi-token nativa del modelo base; la especulación depende de DFlash2.
- La cuantización IQ3_XXS e IQ2_S introduce pérdida de precisión respecto al modelo base. La model card reporta una caída de 0,5 puntos en ScreenSpot-v2 (6 aciertos menos de 1272) para la v3 frente al baseline NVFP4, pero no documenta el impacto en otras tareas.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no el equipo de Qwen. No hay garantía de mantenimiento ni de soporte.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; esa información debe consultarse en la model card de Qwen/Qwen3.8-27B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos cuantizados pueden estar sujetos a las condiciones adicionales de Qwen; conviene verificar la licencia del modelo base antes de un despliegue comercial.
- Las pruebas de rendimiento se ejecutaron en un host Windows, y la model card advierte de que algunas conexiones bloqueadas hacen ruidosa la métrica de tokens de salida por segundo.
- Los resultados de ScreenSpot-v2 usan un prompt propio del autor, no el oficial, por lo que no son comparables con entradas de leaderboard.
- El contexto máximo no se documenta para las variantes principales; solo la variante GSQ para RTX 4090 menciona 2 lanes de 64K, lo que sugiere un contexto efectivo de 64K por lane en esa configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiping/Qwen3.8-27B-hybrid-IQ3XXS-NVFP4-velox
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor velox: https://github.com/Oceania2018/velox-inferer
- Scripts y resultados de benchmarks públicos: https://github.com/Oceania2018/velox-inferer/tree/main/bench/2026-11-01-rtx5090-32g-public
