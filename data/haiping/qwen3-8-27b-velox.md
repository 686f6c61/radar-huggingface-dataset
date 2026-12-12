# haiping/Qwen3.8-27B-velox

## Resumen

Qwen3.8-27B-velox es una distribución cuantizada y optimizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario haiping. No se trata de un modelo entrenado desde cero, sino de un conjunto de artefactos de inferencia en formato propietario `.vi` (v1) diseñados específicamente para el motor velox-inferer. El objetivo es reducir los requisitos de memoria y acelerar la decodificación y el prefill mediante una mezcla de codificaciones de baja precisión.

El paquete incluye el modelo de texto, la torre de visión y el drafter DFlash2 para decodificación especulativa, pero omite la cabeza MTP porque los ficheros se sirven con DFlash2. La estrategia combina codificaciones IQ3_XXS e IQ2_S para las fases limitadas por ancho de banda de memoria (decode y verificación del drafter) con NVFP4 para las fases limitadas por cómputo (prefill sobre tensor cores FP4).

Es relevante ahora porque demuestra una técnica de cuantización híbrida por fase de inferencia, con benchmarks reproducibles sobre RTX 5090 y RTX PRO 6000, y porque permite ejecutar un modelo de 27B con torre de visión en GPUs de consumo de 16, 24 y 32 GB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN y atención, torre de visión y drafter DFlash2 (detalles del modelo base no disponibles) |
| Parámetros totales | 27B (según el nombre del modelo base; no confirmado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan entradas de 4K tokens) |
| Tipos de cuantización | NVFP4, IQ3_XXS, IQ2_S, FP8 E4M3FN, Q8, Q5, Q4, BF16 (mezcla por objeto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vi` v1 (propietario de velox-inferer); no compatible con NInfer |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, del que no se proporcionan detalles de entrenamiento en la información disponible. La model card describe la arquitectura de los artefactos velox: cada fichero `.vi` contiene el modelo de texto, la torre de visión y el drafter DFlash2, y omite la cabeza MTP. Se mencionan capas GDN (probablemente Gated DeltaNet u otra variante de atención lineal) y proyecciones de atención con query, gate, key, value y z.

La innovación principal es la codificación híbrida por fase. En v3, las proyecciones grandes de prefill se codifican en NVFP4 con activaciones FP4 para ejecutarse en tensor cores FP4, mientras que los pesos de decode se mantienen en IQ3_XXS para reducir bytes leídos. Las proyecciones de entrada GDN y de atención se recodifican como NVFP4 con FP4, y el divisor de activación de cada capa se deriva del bound de su RMSNorm de entrada, `sqrt(dim) * max|1 + w|`, para evitar saturación. No se indica si hubo RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento (heredados del modelo base Qwen3.8-27B).
- Procesamiento de visión: los artefactos incluyen la torre de visión y se evalúan en ScreenSpot-v2 con precisión de clic del 95,6% en v3.
- Decodificación especulativa mediante el drafter DFlash2 incluido.
- Capacidades de agente y clic en pantalla (grounding visual) según la evaluación ScreenSpot-v2.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia de un modelo de 27B con visión en RTX 5090 (32 GB): el fichero recomendado `iq3_xss_nvfp4_hybrid_v3.vi` (24,09 GB) está en producción desde el 1 de noviembre de 2026 y ofrece TTFT p50 de 53,3 ms en ShareGPT con un cliente.
- Despliegue en GPUs de 16 GB: el fichero `iq2_s_nvfp4_hybrid_v1.vi` (12,46 GB) está pensado para tarjetas como la RTX 5060 Ti con una lane.
- Despliegue en RTX 4090 (24 GB sin tensor cores FP4): se recomienda el fichero `qwen3_8_27b_gsq_iq2s_p_v1.vi` (11,35 GB) con dos lanes de 64K.
- Automatización de agentes de interfaz gráfica: la precisión de clic del 95,6% en ScreenSpot-v2 permite usar el modelo para localizar elementos en pantalla a partir de instrucciones en lenguaje natural.
- Servicio de alto rendimiento en RTX PRO 6000 (96 GB): con 10 lanes y 10 clientes, el mismo fichero v3 escala en producción; los datos completos están en el repositorio de benchmarks.
- Evaluación comparativa de técnicas de cuantización: los scripts y resultados crudos en `bench/2026-11-01-rtx5090-32g-public` permiten reproducir las mediciones de TTFT, TPOT y throughput.

## Benchmarks y rendimiento

Resultados públicos sobre RTX 5090 (32 GB), media de las medianas de tres rondas:

| Test | Métrica | Baseline NVFP4 | v2 | v3 |
|---|---|---:|---:|---:|
| ShareGPT, 1 cliente | TTFT p50 | 58,2 ms | 61,2 ms (+5,2%) | 53,3 ms (−8,4%) |
| | TPOT p50 | 5,5 ms | 4,8 ms (−12,7%) | 4,5 ms (−17,9%) |
| | End-to-end p50 | 814 ms | 722 ms (−11,3%) | 677 ms (−16,8%) |
| ShareGPT, 6 clientes | TTFT p50 | 118 ms | 124 ms (+5,3%) | 112 ms (−5,0%) |
| | TPOT p50 | 12,2 ms | 14,3 ms (+17,4%) | 11,9 ms (−2,8%) |
| | Tokens de salida/s | 445 | 334 (−24,8%) | 503 (+13,2%) |
| Random 4K, 1 cliente | TTFT p50 (prefill) | 672 ms | 726 ms (+8,0%) | 640 ms (−4,7%) |
| | TPOT p50 | 6,3 ms | 5,7 ms (−9,1%) | 5,3 ms (−15,9%) |
| ScreenSpot-v2 | Precisión de clic | 96,1% | 95,8% | 95,6% |

La model card advierte de que los tokens de salida por segundo son ruidosos porque velox ignora `ignore_eos` y las variantes generan longitudes distintas; recomienda comparar TTFT y TPOT. La puntuación de ScreenSpot-v2 usa un prompt propio del autor, no el oficial, por lo que no es una entrada de leaderboard.

## Requisitos de hardware

- VRAM estimada: 24,09 GB para el fichero v3 recomendado; 12,46 GB para el fichero IQ2_S de 16 GB; 11,35 GB para el fichero GSQ IQ2_S de RTX 4090.
- GPU recomendadas: RTX 5090 (32 GB) para el fichero v3; RTX 5060 Ti (16 GB) para el IQ2_S; RTX 4090 (24 GB, sin tensor cores FP4) para el GSQ IQ2_S; RTX PRO 6000 Blackwell Server Edition (96 GB) para despliegue con 10 lanes.
- Cabe en GPU de consumo: sí, en RTX 5090, RTX 4090 y RTX 5060 Ti según el fichero elegido.
- Opciones de despliegue: exclusivamente velox-inferer; NInfer no puede leer ficheros `.vi`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos artefactos (vLLM solo se usa como herramienta de benchmark).
- Latencia y throughput: TTFT p50 de 53,3 ms y TPOT p50 de 4,5 ms con un cliente en ShareGPT sobre RTX 5090; 503 tokens de salida/s con 6 clientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-velox (v3) | 27B (según nombre) | no disponible | Apache 2.0 | `.vi` (solo velox) | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Baseline NVFP4 del autor | 27B (según nombre) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que no es posible una comparación de rendimiento con terceros.

## Limitaciones y advertencias

- Los ficheros `.vi` solo pueden leerse con velox-inferer; no son portables a otras herramientas de inferencia.
- La cabeza MTP no está incluida; el modelo debe servirse con DFlash2.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del modelo Qwen original antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Los benchmarks de ScreenSpot-v2 usan un prompt propio del autor y no son comparables con resultados oficiales.
- Las métricas de tokens de salida por segundo son ruidosas por diferencias de longitud y por paradas de conexión en el host de pruebas Windows.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/haiping/Qwen3.8-27B-velox
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor velox-inferer: https://github.com/Oceania2018/velox-inferer
- Benchmarks públicos RTX 5090: https://github.com/Oceania2018/velox-inferer/tree/main/bench/2026-11-01-rtx5090-32g-public
