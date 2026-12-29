# Interactify/Muse-Glimmer-1.5-30B-Slipstream

## Resumen
Muse-Glimmer-1.5-30B-Slipstream es un empaquetado de pesos del modelo multimodal Muse-Glimmer-1.5-30B-NVFP4, publicado por Interactify, preparado específicamente para su motor de inferencia Slipstream en CUDA/C++. No es un modelo nuevo entrenado desde cero: es la conversión sin pérdidas del modelo base a un formato binario propietario (`weights.vbin` + `index.json` por directorio) en cuantización nativa NVFP4 (pesos y activaciones de 4 bits), pensado para ejecutarse en NVIDIA DGX Spark con GPU GB10 (arquitectura sm_121a) y 128 GB de memoria unificada.

Su relevancia práctica reside en el rendimiento medido en hardware concreto: prefill en frío de 4.123 tok/s con 4K de contexto en una sola DGX Spark (TP1) y 1.606 tok/s con 450K, decodificación de hasta 105,4 tok/s en código con decodificación especulativa DFlash2 (árbol best-first de 16 nodos) y una ventana de contexto nativa de 1.048.576 tokens. Todo ello con fidelidad declarada del 100 % bit-exacta entre borrador y generación serial en decodificación codiciosa y con semilla a temperatura 0,7.

El modelo base es una torre de texto de aproximadamente 30.000 millones de parámetros (no se detalla en la información disponible si emplea arquitectura MoE o densa) acompañada de una torre de visión ViT-G/14 de 50 bloques y 3,85 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre de texto Muse-Glimmer-1.5 más torre de visión ViT-G/14 (50 bloques); no se especifica si el texto es denso o MoE |
| Parametros totales | 30B (según la denominación del modelo; no se desglosa) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo); hasta 9,17M de pool KV global en FP8 en una Spark |
| Tipos de cuantizacion | NVFP4 nativo (repack sin pérdidas, W4A4 con prefill cuBLASLt); referencia comparativa MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario Slipstream: `weights.vbin` + `index.json` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento
El repositorio no contiene entrenamiento propio: es una reconversión del base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. La información disponible indica una torre de texto de 30B y una torre de visión ViT-G/14 de 50 bloques (3,85 GB), con pesos empaquetados en NVFP4 para alimentar directamente el kernel de prefill W4A4 de cuBLASLt y una atención FlashAttention-2 con pipeline de 4 etapas que alterna SFU y MMA en FP8. No se detallan datos de entrenamiento (tokens, composición del corpus, RLHF/DPO) ni innovaciones del entrenamiento del modelo base.

Las optimizaciones propias del empaquetado son de inferencia: decodificación especulativa DFlash2 con árbol best-first de 16 nodos (un drafter oficial del base en NVFP4 por bloques de 16), reparto en tensor parallelism TP1 (17,61 GB en una Spark) o TP2 (10,15 GB por rango en dos Sparks con dos clústeres `glimmer15_tp2_r0` y `glimmer15_tp2_r1`), y carga directa sin reempaquetado en tiempo de ejecución. El router multi-modelo del motor expone una API compatible con OpenAI y Anthropic en el puerto 8080.

## Capacidades
- Generación de texto de largo alcance con hasta 1M de tokens de contexto nativo.
- Razonamiento y edición iterativa ("copy-edit") y generación de código, según las métricas de decodificación publicadas.
- Comprensión de imágenes mediante la torre ViT-G/14, verificada de extremo a extremo según la model card.
- Decodificación especulativa con el drafter DFlash2 de bloques de 16, que acelera la generación sin variar la salida bit-exacta.
- Despliegue en endpoints OpenAI y Anthropic a través del router de Slipstream.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingües concretas.

## Casos de uso
- Inferencia de código en producción sobre DGX Spark: con 105,4 tok/s en decodificación de código (97,3 tok/s vía HTTP) y prefill de 4,1K tok/s a 4K, es adecuado para tareas de completado y edición asistida en un nodo local sin clúster GPU externo.
- Análisis de repositorios o documentos largos: la ventana nativa de 1.048.576 tokens permite ingerir bases de código, expedientes o manuales completos sin troceado RAG, con precio de prefill degradado de forma medida (1.606 tok/s a 450K en una Spark).
- Copy-edit y revisión de textos extensos: la métrica de 146,7 tok/s en tareas de copy-edit delata un caso de uso de reescritura iterativa de documentos, donde el modelo aplica correcciones sobre pasajes largos.
- Evaluación multimodal en entornos aislados: la torre ViT-G/14 integrada en una única Spark de 128 GB permite procesar imágenes y texto sin enviar datos a servicios externos, adecuado para cumplimiento normativo y entornos on-premise.
- Servicio multi-cliente local con router: el router de Slipstream carga modelos bajo demanda tras un único endpoint compatible con OpenAI y Anthropic, útil para prototipos y equipos pequeños que comparten una o dos Sparks.
- Benchmarks comparativos de latencia de inferencia: al publicar cifras de prefill y decodificación con fidelidad bit-exacta frente a la generación serial, sirve para validar lenguajes de decodificación especulativa y cuantizaciones NVFP4 frente a MXFP8 en kernels reales.
- Laboratorio de sistemas de GPU: por estar orientado a sm_121a (Blackwell) y NATIVO NVFP4, es un banco de pruebas práctico para desarrollo de kernels CUDA/C++ y pipelines FP8/FP4 en arquitecturas nuevas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas cifras publicadas son mediciones de rendimiento y equivalencia numérica en DGX Spark:

| Medición | Valor |
|---|---|
| Prefill en frío, TP1, 4K | 4.123 tok/s motor (3.629 tok/s HTTP extremo a extremo) |
| Prefill en frío, TP1, 32K | 3.708 tok/s motor (3.449 tok/s HTTP) |
| Prefill en frío, TP1, 106K | 2.993 tok/s motor |
| Prefill en frío, TP1, 450K | 1.606 tok/s motor |
| Prefill en frío, TP2, 4K / 32K / 106K | 4.072 / 3.839 / 3.372 tok/s motor |
| Decodificación TP1, DFlash2 B=16, código | 105,4 tok/s motor / 97,3 tok/s HTTP (9,48 tok/paso) |
| Decodificación TP1, copy-edit | 146,7 tok/s |
| Decodificación TP1, C16 codicioso en código | 1.072,7 tok/s agregados / 1.100,1 tok/s estables |
| Decodificación TP1, C16 muestreo temp=0,7 en código | 892,2 tok/s agregados / 1.085,5 tok/s estables |
| Decodificación TP2, C1 4K prosa | 93,8 tok/s codicioso / 58,3 tok/s a temperatura 0,7 |
| Equivalencia numérica | 100 % bit-exacta `draft == serial` en codicioso y temp=0,7 con semilla (TP1 y TP2); 5/5 orden exacto de log-probs top-5 frente a MXFP8 |

## Requisitos de hardware
- Hardware objetivo único: NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada). Los pesos están precompilados para esta arquitectura y no cargan en GPUs x86 convencionales sin reempaquetado.
- Configuraciones compatibles: TP1 (una Spark, pesos de 17,61 GB) y TP2 (dos Sparks, 10,15 GB por rango). La torre de visión (3,85 GB) se aloja en el primer nodo o en el único.
- Empaquetado total: el repositorio ocupa 57,6 GB por incluir variantes TP1, TP2 y visión.
- No cabe en GPU consumer (RTX 4090, etc.): los binarios son específicos de sm_121a y el motor de la información disponible solo menciona despliegue en Slipstream sobre DGX Spark.
- Opciones de despliegue documentadas: CLI de Slipstream (`python3 server/slipstream.py pull muse-glimmer-1.5` y `serve muse-glimmer-1.5 --profile balanced`) y router multi-modelo (`bash server/router-ctl.sh start`) con endpoint OpenAI + Anthropic en el puerto 8080. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks y rendimiento.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Slipstream (este) | 30B (+ ViT-G/14) | 1.048.576 | Propietario Slipstream (`weights.vbin`) | Apache 2.0 | Repo con 0 descargas, 0 likes; requiere DGX Spark |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible en esta ficha | NVFP4 en safetensors (según el nombre del repo) | No disponible | Base del empaquetado; disponible en Hugging Face |
| Otros modelos de ~30B de propósito general | No disponible | No disponible | GGUF, safetensors | Variable | No disponible |

No se dispone de datos de benchmarks de calidad para establecer una comparativa de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias
- La información no detalla sesgos del modelo base; al derivar de un modelo de 30B entrenado en corpus general, cabe esperar los sesgos habituales de ese tipo de datos, pero no hay datos específicos.
- No hay mediciones de alucinación ni evaluaciones de calidad publicadas en la información disponible.
- Idiomas soportados no disponibles: no se confirma cobertura multilingüe más allá de lo que indique el base.
- Dependencia total del ecosistema Slipstream y de hardware DGX Spark: los pesos no son safetensors ni GGUF, por lo que no se pueden usar directamente en vLLM, llama.cpp, Ollama o TGI. La licencia Apache 2.0 cubre el modelo, pero el motor Slipstream es un proyecto aparte cuyo régimen de uso no se detalla.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 2026-12-29; no hay historial de comunidad ni validación independiente de las métricas publicadas.
- Las cifras de rendimiento son mediciones del propio autor en DGX Spark; conviene reproducirlas antes de asumirlas en producción.
- Para las decodificaciones especulativas se necesita descargar aparte el tokenizador y el drafter DFlash2 (`meta-models/Muse-Glimmer-1.5-30B-NVFP4` sin `*.safetensors` y `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`), lo que añade dependencias externas.
- Soporte de agentes, tool calling y modo thinking no documentado; no asumir su disponibilidad en flujos automáticos.

## Enlaces
- Hugging Face: https://huggingface.co/Interactify/Muse-Glimmer-1.5-30B-Slipstream
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter oficial del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor de inferencia Slipstream: https://github.com/Interactify/slipstream
- Perfil del autor: https://huggingface.co/Interactify
