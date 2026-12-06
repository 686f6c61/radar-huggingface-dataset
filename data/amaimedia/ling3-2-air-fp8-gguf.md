# AMAImedia/Ling3.2-air-FP8-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por inclusionAI (equipo vinculado a Ant Group) y distribuido como pesos abiertos. Esta ficha concreta corresponde a la cuantización FP8 en formato GGUF publicada por AMAImedia bajo licencia MIT, derivada a su vez de la cuantización de bartowski y del modelo original inclusionAI/Ling-3.2-air. El modelo combina una arquitectura híbrida de atención lineal y atención latente con un router MoE de 512 expertos, con 124.000 millones de parámetros totales y unos 5.500 millones activados por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamaño equivalente.

La propuesta de valor del modelo se centra en automatización de flujos de trabajo y razonamiento sobre documentos profesionales: análisis cuantitativo de datos, trabajo legal y tareas de terminal. Según la model card, mejora de forma notable a su predecesor en AutomationBench-AA (del 15,7 % al 61 %), AA-Briefcase v1.1 (Elo de 987 a 1340) y Terminal-Bench 4.0 (del 0 % al 27 %), y obtiene una puntuación de 23 en el Artificial Analysis Intelligence Index v5.0.1.

La relevancia actual radica en tres factores: soporta 30 idiomas declarados (incluido el castellano), ofrece una ventana de contexto de 256K tokens con decodificación especulativa NEXTN en SGLang, y se publica en un formato GGUF cuantizado que facilita su despliegue en infraestructura propia. La versión aquí descrita, FP8, prioriza la fidelidad numérica sobre la compresión máxima, por lo que su tamaño de repositorio (263,8 GB) es elevado y está pensada para servidores con múltiples GPU más que para equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (transformer híbrido: 35 capas KDA + 7 capas Gated MLA, proporción 5:1) |
| Parametros totales | 124B (127.920.654.544 según safetensors) |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 256K tokens (262.144) |
| Tipos de cuantizacion | FP8 (esta publicación); el repo base de bartowski ofrece otros niveles GGUF |
| Idiomas soportados | 30 idiomas declarados: zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT |
| Formato de pesos | GGUF (también safetensors en el modelo original); librería transformers, custom_code |

Otros datos de arquitectura: 2 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atención, hidden size 2560, tamaño intermedio de experto 768, tamaño intermedio denso 6144, vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura híbrida de mezcla de expertos con atención lineal. De las 42 capas del transformer, 35 usan KDA (atención lineal) y 7 usan Gated MLA (atención latente con compuerta), en una proporción 5:1 que reduce el coste cuadrático de la atención en contextos largos. El bloque MoE cuenta con 512 expertos enrutados más un experto compartido, activando 8 expertos por token, lo que da lugar a los 5,5B parámetros activos frente a los 124B totales. Es un modelo nativamente multimodal, con la misma arquitectura que Ling-3.0-flash-VL, e incorpora decodificación especulativa NEXTN (MTP) soportada de forma nativa en SGLang.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. Sí se documenta el soporte de razonamiento y de tool calling mediante parsers automáticos (`ling3`) resueltos desde la plantilla de chat, así como optimizaciones de decodificación para hardware Hopper. La cuantización FP8 de AMAImedia se generó con imatrix y está orientada a preservar la precisión numérica del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 256K tokens.
- Razonamiento complejo y modo de razonamiento explícito (etiquetas think gestionadas por el parser `ling3`).
- Capacidades multimodales nativas (visión) heredadas de la arquitectura Ling-3.0-flash-VL.
- Tool calling y function calling con parser automático en SGLang.
- Automatización de flujos de trabajo y razonamiento multi-paso orientado a agentes.
- Ejecución de tareas de terminal (Terminal-Bench 4.0).
- Análisis cuantitativo de datos y razonamiento sobre documentos profesionales (PDF, legal).
- Soporte multilingüe en 30 idiomas, incluidos castellano, inglés, chino, ruso, árabe, hindi y japonés.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Automatización de flujos documentales: el modelo puede procesar contratos, informes y PDFs largos gracias a su contexto de 256K tokens y a su entrenamiento específico en documentos profesionales (GDP.pdf, Harvey LAB-AA), extrayendo cláusulas y resumiendo sin truncar el documento.
- Análisis legal asistido: con una tasa de aprobación de criterios del 87,7 % en Harvey LAB-AA v1.1, es adecuado para revisión preliminar de contratos, detección de cláusulas de riesgo y generación de resúmenes jurídicos, siempre con revisión humana dada su tasa de alucinación material.
- Agentes de automatización de terminal y DevOps: su 27 % de éxito en Terminal-Bench 4.0 permite integrarlo en pipelines de CI/CD para diagnosticar fallos de build, ejecutar comandos de mantenimiento y generar scripts, con supervisión.
- Análisis cuantitativo de datos: puede interpretar tablas y series numéricas, generar código de análisis y explicar resultados, útil en equipos de business intelligence que necesiten un asistente sobre documentos financieros.
- Asistente de atención al cliente multilingüe: los 30 idiomas declarados y el contexto largo permiten gestionar conversaciones con historial extenso y documentación de producto adjunta en una sola ventana.
- Procesamiento multimodal de documentos escaneados: al ser nativamente multimodal, puede extraer información de imágenes y PDFs escaneados en flujos de digitalización y archivo.
- Doblaje y localización automatizada: el modelo se publica en el marco de la plataforma NOESIS de doblaje multilingüe de AMAImedia, por lo que encaja en pipelines de traducción y adaptación de guiones con contexto largo.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-air | Predecesor (Ling-3.0-flash-VL) |
|---|---|---|
| AutomationBench-AA | 61 % | 15,7 % |
| GDP.pdf (all-pass) | 16 % | 8,4 % |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27 % | 0 % |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87,7 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass, antes de control de alucinación) | 8,3 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass, tras control de alucinación) | 0,8 % | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- La cuantización FP8 ocupa aproximadamente 128 GB de pesos (263,8 GB de repositorio incluyen múltiples artefactos); requiere al menos 128-160 GB de VRAM agregada solo para los pesos.
- Configuración recomendada por el autor: 4 GPU de clase 141 GB (H20-3e o H200) o nodos Blackwell de 4 GPU (B300 / GB300) con `--tp 4` para contexto de 256K.
- En tarjetas de 80 GB (H100 / H800) se recomienda escalar a `--tp 8`.
- No cabe en GPU de consumo: una RTX 4090 (24 GB) o una RTX 3060 (6 GB) son insuficientes incluso para los pesos FP8; sería necesario recurrir a cuantizaciones GGUF de menor precisión del repo base de bartowski y a offloading en RAM/CPU.
- Despliegue recomendado: SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`), con soporte de decodificación especulativa NEXTN y parsers automáticos de razonamiento y tool calling. También es compatible con llama.cpp y Ollama para los GGUF de menor tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-air (este) | 124B / 5,5B | 256K | MIT | MoE híbrido lineal, multimodal, foco en automatización y documentos |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | Predecesor directo, misma arquitectura multimodal; superado en todos los benchmarks reportados |
| Alternativas MoE abiertas de escala similar | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con modelos concretos de otros fabricantes sin inventar datos.

## Limitaciones y advertencias

- Tasa de alucinación material relevante en tareas legales: el all-pass de Harvey LAB-AA cae del 8,3 % al 0,8 % tras el control de alucinación, lo que indica que el modelo genera material no verificado con frecuencia y requiere validación humana en dominios de alto riesgo.
- El rendimiento en tareas de terminal es del 27 % en Terminal-Bench 4.0: útil como asistente, no como agente autónomo sin supervisión.
- La model card no documenta sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo por idioma o dominio.
- El contexto de 256K puede degradar la calidad en el extremo superior de la ventana; no se han publicado evaluaciones de aguja en pajar para esta versión.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las condiciones del modelo original inclusionAI/Ling-3.2-air y de la cuantización intermedia de bartowski.
- Esta publicación es una cuantización de terceros (AMAImedia) con `trust_remote_code` y código personalizado (`bailing_moe_v3_vl`): revisar el código antes de ejecutarlo en producción.
- El tamaño FP8 (263,8 GB de repositorio) exige infraestructura de servidor; no es desplegable en hardware de consumo sin cuantizaciones adicionales.
- El soporte de los 30 idiomas es declarativo; no se aportan métricas por idioma, por lo que el rendimiento real en castellano no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImedia/Ling3.2-air-FP8-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantización GGUF base: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Predecesor multimodal: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Web de AMAImedia: https://AMAImedia.com
- X (Twitter) de AMAImedia: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
