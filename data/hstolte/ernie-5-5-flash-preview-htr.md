# hstolte/ERNIE-5.5-Flash-Preview-HTR

## Resumen

ERNIE-5.5-Flash-Preview-HTR es una cuantización de la familia ERNIE 5.5 Flash Preview de Baidu, publicada por el usuario hstolte bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos BF16 originales de Baidu a un formato cuantizado propietario denominado HTR (Halo Trellis), diseñado específicamente para ejecutar un modelo MoE de gran tamaño en una única GPU de consumo con memoria unificada, en concreto una AMD Strix Halo con 128 GB de VRAM/GTT.

El objetivo del autor es claro: hacer viable la inferencia de un modelo de aproximadamente 280 000 millones de parámetros totales en hardware que no es de centro de datos. El checkpoint cuantizado ocupa 101,87 GiB (3,13 bits por peso, compresión de 5,48x frente a los 558,4 GiB en BF16), lo que permite mantener el modelo completo en memoria junto con una caché KV NVFP4 de 3,75 GiB que soporta hasta 1 069 855 tokens de contexto. El repositorio incluye además un drafter de decodificación especulativa (DSpark-5) de 5,14 GiB.

La relevancia de esta ficha radica en que combina tres piezas: un cuantizador open source (HTR v0.3.0), unos pesos cuantizados de un modelo MoE de frontera, y un runtime de servicio (vLLM HTR v0.3.1) adaptado a RDNA 3.5. Es un caso poco habitual de optimización agresiva de memoria para un modelo de escala frontier en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; tag `ernie5_5_moe` |
| Parametros totales | 27 877 613 279 (~27,9 B en safetensors); la model card describe el modelo base como 280B MoE |
| Parametros activos | no disponible |
| Longitud de contexto | 1 069 855 tokens KV (1M), retenido en runtime v0.3.1 |
| Tipos de cuantizacion | HTR (Halo Trellis) a 3,13 bpw; KV cache en NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint HTR cuantizado), drafter DSpark-5 en `draft/` |
| Tamano del repositorio | 352,0 GB |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview-BF16 (relacion: quantized) |
| Runtime principal | vLLM HTR v0.3.1 (`ghcr.io/hawgauto/vllm-htr:v0.3.1`) |
| Hardware objetivo | AMD Strix Halo, Radeon 8060s, ROCm, gfx1151 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (Mixture of Experts) de la familia ERNIE 5.5 Flash Preview de Baidu. Los pesos aquí publicados no son el resultado de un entrenamiento nuevo, sino de un proceso de cuantización post-entrenamiento aplicado sobre los pesos BF16 de Baidu. El cuantizador HTR v0.3.0 emplea una suite de calibración multi-escala (2K, 4K y 8K) con generación propia en BF16, técnicas denominadas MaCa, `softp_sq_blend` para las matrices Hessianas de los expertos enrutados y CurveTQ para el reajuste de escalas de fila ponderado por curvatura. El autor documenta una ablación controlada de 13 brazos en `EVIDENCE.md`.

La innovación principal es la compresión a 3,13 bits por peso con una pérdida de fidelidad medida frente al profesor BF16: KL de asistente de 0,0143 a 2K y 0,0218 a 8K, con un Top-1 del 94,97 % en 2K retenido y del 90,64 % en un conjunto de evaluación de 8 dominios con 131K tokens. El repositorio incluye un drafter de decodificación especulativa de tres capas (DSpark-5) que acelera la generación. No se detalla en la información proporcionada el número de tokens de entrenamiento del modelo base ni la composición del dataset original de Baidu, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con contexto largo de hasta 1M tokens.
- Razonamiento y matemáticas: la model card reporta evaluaciones en dominios STEM y `baidu_math`.
- Generación de código: evaluación específica en `code_4k` con Top-1 del 94,25 %.
- Razonamiento agéntico multi-paso: evaluaciones `agentic_4k` y `agentic_hermes`.
- Decodificación especulativa integrada mediante el drafter DSpark-5 (3 capas, 5,14 GiB).
- Servicio concurrente por lotes (B=4 agregado a 52,33 tok/s en el conjunto `baidu`).
- No se documenta soporte explícito de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin fragmentación, manteniendo coherencia entre secciones distantes.
- Asistencia en investigación STEM: sus evaluaciones en matemáticas y dominios científicos lo hacen adecuado para resolución de problemas técnicos paso a paso con contexto de referencias largas.
- Generación y revisión de código en pipelines: el rendimiento en `code_4k` (Top-1 94,25 %) permite integrarlo en tareas de autocompletado, revisión de parches y generación de tests dentro de flujos de CI/CD.
- Agentes autónomos multi-paso: las métricas `agentic_4k` y `agentic_hermes` indican capacidad para planificación y ejecución de tareas encadenadas con estado persistente en contexto largo.
- Despliegue en estación de trabajo local: al caber en una Strix Halo de 128 GB, permite ejecutar un modelo de escala frontier en local sin depender de la nube, útil para entornos con requisitos de privacidad.
- Procesamiento bilingüe inglés-chino: atención al cliente o traducción técnica entre ambos idiomas, los dos únicos declarados.
- Prototipado de inferencia con decodificación especulativa: el drafter incluido sirve para medir y ajustar aceleración en entornos ROCm/gfx1151.

## Benchmarks y rendimiento

| Metrica | v1 | v2 | v3 |
|---|---|---|---|
| Error proxy medio de expertos enrutados | 0,00829 | 0,00799 | 0,00654 |
| KL asistente 2K retenido | no disponible | no disponible | 0,01430 |
| Top-1 2K retenido | no disponible | no disponible | 94,97 % |
| Top-1 factual 2K | no disponible | no disponible | 96,24 % |
| Top-1 STEM 2K | no disponible | no disponible | 95,73 % |
| KL asistente 8K | no disponible | no disponible | 0,02179 |
| Top-1 8K | no disponible | no disponible | 91,33 % |
| KL code_4k | no disponible | 0,0555 | 0,05257 |
| Top-1 code_4k | no disponible | no disponible | 94,25 % |
| PPL agentic_4k | no disponible | 2096,5 | 1658,7 |
| Top-1 agentic_hermes | 83,43 % | 83,76 % | 83,98 % |
| Top-1 gauntlet 131K, 8 dominios | no disponible | no disponible | 90,64 % |

Rendimiento de servicio en Strix Halo (128 GB), runtime v0.3.1: 39,58 tok/s en `baidu_math`, 27,85 tok/s en `baidu_prose` y 52,33 tok/s agregado con lote B=4. Huella de memoria: 101,87 GiB de pesos + 3,75 GiB de KV NVFP4; versión previa v0.3.0 con 111,87 GiB GTT (113,9 GiB totales) y ~5,0 GiB de RAM de host libre. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/GTT estimada: ~112–113 GiB totales en el checkpoint v3, con 101,87 GiB de pesos y 3,75 GiB de caché KV NVFP4.
- GPU objetivo: AMD Strix Halo con Radeon 8060s (gfx1151, RDNA 3.5), 128 GB de memoria unificada.
- No cabe en GPU consumer discretas convencionales (RTX 4090 de 24 GB, etc.); requiere memoria unificada de gran capacidad.
- Despliegue principal: vLLM HTR v0.3.1 vía contenedor `ghcr.io/hawgauto/vllm-htr:v0.3.1` sobre ROCm.
- Alternativa experimental: HTR Loom Serve, servidor nativo en C++ compatible con OpenAI, en pruebas y no soportado como vía principal.
- Throughput medido: 27,85–39,58 tok/s en single-stream y 52,33 tok/s agregado con B=4.
- No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-HTR (este) | ~27,9 B safetensors (base 280B MoE) | 1M | Apache 2.0 | Hugging Face, runtime propio |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 280B MoE (BF16) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la comparación directa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; las métricas de fidelidad se miden frente al profesor BF16, no frente a la verdad factual.
- La cuantización a 3,13 bpw introduce degradación medible: KL de 0,0143–0,0218 y Top-1 del 90,64 % en el conjunto más exigente, por debajo del modelo BF16 original.
- El hardware objetivo es muy específico (Strix Halo, gfx1151, ROCm); el despliegue en otras plataformas no está soportado.
- El runtime HTR Loom Serve es experimental y no recomendado para producción.
- La model card declara `inference: false` en los metadatos, lo que puede afectar a la integración automática en algunas plataformas.
- El número de parámetros reportado en safetensors (~27,9 B) difiere de los 280B MoE descritos en la model card; conviene verificar el recuento real antes de dimensionar infraestructura.
- El autor recomienda los valores de muestreo nativos de Baidu (temperature=1.0, top_p=0.95, do_sample=true); desviarse de ellos puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Cuantizador HTR v0.3.0: https://github.com/HawgAuto/HTR/releases/tag/v0.3.0
- Evidencia de ablación: https://github.com/HawgAuto/HTR/blob/v0.3.0/docs/EVIDENCE.md
- Runtime vLLM HTR v0.3.1: https://github.com/HawgAuto/vllm-htr/releases/tag/htr-v0.3.1
- Servidor experimental HTR Loom Serve: https://github.com/HawgAuto/HTR-Loom-Serve
- Etiqueta v3 de pesos: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v3
- Etiqueta v2 de pesos: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v2
- Etiqueta v1 de pesos: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v1
