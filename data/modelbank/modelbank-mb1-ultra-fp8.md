# ModelBank/ModelBank-MB1-Ultra-FP8

## Resumen

ModelBank-MB1-Ultra-FP8 es la versión cuantizada en FP8 del modelo multimodal ModelBank-MB1-Ultra, desarrollado por ModelBank. Se trata de un MoE disperso con 56.823.261.843 parámetros totales y 3B parámetros activos, con una longitud de contexto nativa de 1M tokens y hasta 128K tokens de salida. Está afinado de forma transparente sobre Qwen/Qwen4-35B-A3B mediante 24K On-Policy Dr.GRPO y Sparse-STE-32 (Top-3.5% / 0,035 + EMA), con paridad de mezcla LoRA-a-BF16 bit-exacta.

El modelo está orientado a cargas agénticas y multimodales (pipeline image-text-to-text), con capacidades de razonamiento, generación de código, matemáticas e instrucciones complejas. Forma parte del ecosistema ModelBank Engine v2.0 + Studio 2.1, que incluye cartuchos de conocimiento `.mbpack`, especialistas neuronales ONNX para 1.833 idiomas y búsqueda offline verificada.

La relevancia actual de esta variante FP8 radica en su huella reducida: 60,17 GB en 33 shards `.safetensors` (frente a los 113,65 GB del núcleo BF16), lo que permite desplegarlo en GPUs de 64-80 GB en servidores de producción con vLLM. La licencia es Apache-2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (≈56,8B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens nativos; 128K tokens máximos de salida |
| Tipos de cuantizacion | FP8 2D blockwise `[128,128]` (`float8_e4m3fn`) + PLE FP8; visión, MTP, norms y routers en BF16 sin pérdida. También existe versión GGUF (6 niveles dinámicos `imatrix`) y Strata v3 |
| Idiomas soportados | Multilingüe: en, zh, ja, ko, de, fr, es, pt, ru, ar, hi, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards `float8_e4m3fn`, 60,17 GB) |

## Arquitectura y entrenamiento

ModelBank-MB1-Ultra-FP8 deriva de Qwen/Qwen4-35B-A3B y conserva su arquitectura de mezcla de expertos dispersa (MoE) con 35B parámetros totales y 3B activos. El ajuste se realizó con 24K On-Policy Dr.GRPO junto a Sparse-STE-32 (Top-3.5% / 0,035 + EMA), manteniendo paridad bit-exacta entre la mezcla LoRA y BF16 (mean_kl_lora_vs_merged = 0.0). La cuantización FP8 aplica bloques 2D de `[128,128]` en `float8_e4m3fn`, preservando en BF16 sin pérdida los componentes de visión, MTP (Multi-Token Prediction), normas y routers.

El modelo incorpora PLE (Positional-Length Extension) para alcanzar el contexto nativo de 1M tokens y soporte de MTP para decodificación especulativa. Su diseño prioriza el papel de orquestador rápido (3B activos) dentro del stack local de ModelBank, que combina cartuchos `.mbpack` v1.0 con indexación `route.bloom`, búsqueda FTS5 CJK-bigram y reranking 1-bit `MBBQ`/`SQ8`, junto con especialistas ONNX de 1.833 idiomas en CPU.

## Capacidades

- Generación de texto multimodal (imagen-texto) y razonamiento multilingüe en 13 idiomas declarados.
- Razonamiento matemático avanzado y resolución de problemas de competición (AIME 2025 pass@4 del 96,67 %).
- Generación y comprensión de código (HumanEval+ 92,07 %, LiveCodeBench v6 52,57 %).
- Cumplimiento estricto de instrucciones complejas (IFEval prompt-strict 82,99 %, instruction-strict 88,01 %).
- Soporte para cargas agénticas y ejecución de múltiples pasos, con integración en el ecosistema ModelBank Engine.
- Razonamiento con modo think (etiquetas think) y gestión eficiente de tokens de razonamiento (reducción del 28 % en restricciones ZH).
- Capacidad de predicción multi-token (MTP) y decodificación especulativa.
- Integración con cartuchos de conocimiento `.mbpack` y especialistas ONNX externos para búsqueda y reranking.
- Soporte de tool calling y function calling mediante la integración con el stack ModelBank Engine (información específica del endpoint no disponible en la model card).

## Casos de uso

- Orquestador agéntico local: el modelo actúa como núcleo de 3B activos que coordina búsqueda web, consultas a cartuchos `.mbpack` y especialistas ONNX, adecuado por su baja latencia y su contexto de 1M tokens.
- Asistencia de código en producción: con HumanEval+ del 92,07 % y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión, generación y pruebas de código.
- Atención al cliente multilingüe: cubre 13 idiomas declarados y conversaciones multi-turno con contexto largo de hasta 1M tokens, útil para historiales extensos de clientes.
- Razonamiento matemático y científico: AIME 2025 pass@4 del 96,67 % y GPQA-Diamond del 85,35 % lo hacen apto para tutoría o resolución de problemas técnicos.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas y documentos escaneados combinados con texto.
- Análisis de instrucciones complejas: IFEval prompt-strict del 82,99 % lo hace adecuado para tareas de cumplimiento estricto de formatos y restricciones en pipelines automatizados.
- Despliegue en servidores de 64-80 GB: la huella de 60,17 GB en FP8 permite servir el modelo en producción con vLLM sin necesidad de GPUs de 96 GB o 128 GB.

## Benchmarks y rendimiento

Los datos publicados corresponden a la versión BF16 de ModelBank-MB1-Ultra v4.1 en vLLM (160,3 tok/s), sin búsqueda web, sin recuperación `.mbpack` y sin herramientas externas. No se han publicado resultados específicos de la variante FP8 en la información disponible.

| Benchmark | Base limpia BF16 | ModelBank-MB1-Ultra v4.1 | Delta |
|---|---:|---:|---:|
| Eval-42 Macro (EN+ZH) | 72,90 % | 75,00 % | +2,10 % |
| FULL IFEval (541 prompt-strict) | 81,15 % | 82,99 % | +1,84 % |
| MMLU-Pro (500Q, 14 dominios) | 80,80 % | 83,40 % | +2,60 % |
| AIME 2025 (30Q avg@4) | 90,83 % | 90,83 % | +0,00 % |
| GPQA-Diamond (198/198) | 85,35 % | 85,35 % | +0,00 % |
| HumanEval+ (164/164) | 92,68 % | 92,07 % | -0,61 % |
| LiveCodeBench v6 (175/175 @20K) | 53,14 % | 52,57 % | -0,57 % |
| ARC-AGI Official Eval (100/100) | 42,00 % | 37,00 % | -5,00 % |

Detalles verificados: AIME 2025 cons@4 del 93,33 % y pass@4 del 96,67 % (+3,34 % frente al base). MMLU-Pro: Math 100,0 %, Bio 94,9 %, Physics 91,4 % (417/500). Eval-42 con restricciones ZH: 58,3 % → 66,7 % (-28 % tokens think).

## Requisitos de hardware

- VRAM estimada: 60,17 GB para la variante FP8 (33 shards `float8_e4m3fn`); el núcleo BF16 ocupa 113,65 GB.
- GPU recomendadas: 64-80 GB para FP8 (servidores de producción); 96 GB GPU o 128 GB Mac para BF16.
- Cabe en GPU consumer: la variante FP8 no en GPUs consumer típicas (12-24 GB). Las alternativas GGUF (25,4-60,0 GB) y Strata v3 (15,3-28,1 GB) están orientadas a GPUs consumer de 4-64 GB, Apple M1-M5 y Ryzen AI Max+.
- Opciones de despliegue: vLLM (soporte nativo declarado en tags y guía); llama.cpp y ModelBank para GGUF; Strata/ModelBank para variantes Strata; también existe la aplicación de escritorio ModelBank Studio 2.1 con API compatible con OpenAI.
- Latencia y throughput: 160,3 tok/s en BF16 con vLLM, medido en el conjunto de evaluación de la model card. Datos de throughput para FP8 no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formatos | Estado |
|---|---|---:|---:|---|---|---|
| ModelBank-MB1-Ultra-FP8 | 56,8B | 3B | 1M | apache-2.0 | safetensors FP8 | Disponible |
| ModelBank-MB1-Ultra (BF16) | 56,8B | 3B | 1M | apache-2.0 | safetensors BF16 | Disponible |
| ModelBank-MB1-Ultra-GGUF | no disponible | 3B | no disponible | apache-2.0 | GGUF (6 niveles) | Disponible |
| ModelBank-MB1-Ultra-Strata | no disponible | 3B | no disponible | apache-2.0 | Strata v3 | Disponible |
| Qwen/Qwen4-35B-A3B (base) | ≈35B | 3B | no disponible | no disponible en la info | no disponible | Modelo base |

Nota: la model card describe el modelo como "35B-total" en el título pero los metadatos del Hub registran 56.823.261.843 parámetros de peso completos; la discrepancia no se resuelve en la información disponible. No se dispone de benchmarks de la variante FP8 para comparar rendimiento entre versiones.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Alucinación: riesgo no cuantificado en la model card; como modelo de generación con knowledge cut-off y sin acceso por defecto a herramientas, puede producir contenido erróneo, especialmente en dominios no cubiertos.
- Regresión frente al base: ARC-AGI cae 5,00 puntos (42,00 % → 37,00 %), HumanEval+ -0,61 % y LiveCodeBench v6 -0,57 %. Conviene validar en la tarea concreta antes de producción.
- Benchmarks publicados solo para BF16: los resultados de v4.1 corresponden a la versión BF16, no a FP8; la degradación por cuantización no está documentada.
- Contexto e idioma: contexto nativo de 1M tokens y soporte de 13 idiomas declarados; el resto de idiomas pueden degradarse o no estar garantizados.
- Licencia: apache-2.0, permite uso comercial; verificar las restricciones del modelo base Qwen4-35B-A3B (no detalladas en la información disponible).
- Despliegue: FP8 requiere vLLM y GPUs de 64-80 GB; no es viable en GPUs consumer sin recurrir a GGUF o Strata.
- Estado del repositorio: 0 descargas y 0 "likes" en el Hub en la fecha de consulta; repositorio creado el 2026-12-31 y actualizado el 2027-01-01, por lo que la comunidad aún no ha validado su estabilidad en producción.

## Enlaces

- Modelo FP8 en Hugging Face: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra-FP8
- Modelo base BF16: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra
- Versión GGUF: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra-GGUF
- Versión Strata: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra-Strata
- Especialista PackExpert-Global: https://huggingface.co/ModelBank/ModelBank-PackExpert-Global
- Especialista WebGuard-Global: https://huggingface.co/ModelBank/ModelBank-WebGuard-Global
- Starter Packs (dataset): https://huggingface.co/datasets/ModelBank/ModelBank-Starter-Packs
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web oficial: https://modelbank.ai
- Repositorio ModelBank Engine v2.0 + Studio 2.1: https://github.com/modelbank-ai/modelbank
