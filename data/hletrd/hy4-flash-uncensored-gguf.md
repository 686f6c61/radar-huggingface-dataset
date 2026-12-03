# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una redistribución cuantizada en formato GGUF del modelo Tencent Hy4-flash, publicada por el usuario hletrd. El modelo base es un transformer disperso (MoE) de 220.000 millones de parámetros totales, de los cuales solo 12.000 millones se activan por token, desarrollado por Tencent. Esta versión concreta elimina la dirección de rechazo del modelo original (lo que el autor denomina "uncensored"), prescinde del proyector de visión y del drafter DFly2, y ofrece nueve niveles de cuantización entre 83,1 GB y 176,7 GB.

La relevancia de esta ficha radica en dos factores. Primero, permite ejecutar localmente un modelo de escala 220B con activación dispersa mediante llama.cpp, algo impensable hace unos años, aunque los requisitos de memoria siguen siendo muy elevados. Segundo, documenta de forma transparente el coste en calidad de cada nivel de cuantización mediante divergencia KL y acuerdo top-1 frente al modelo BF16, además de medir la tasa de rechazo en HarmBench-200 y Alpaca-100.

El modelo base incorpora atención híbrida (atención dispersa IndexPool intercalada con sliding-window attention en ratio 1:3), LatentMoE con 16 de 512 expertos enrutados activados por token, y una ventana de contexto de hasta 1M tokens. Esta redistribución está pensada para usuarios que necesitan el modelo sin filtros de rechazo y sin componentes multimodales ni de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (IndexPool + SWA 1:3), LatentMoE e iHC (identity Hyper-Connections); 42 capas (1 densa + 41 MoE) |
| Parametros totales | 218.938.353.741 (~220B, incluye 64B de parametros Engram) |
| Parametros activos | ~12B por token (16 de 512 expertos enrutados) |
| Longitud de contexto | Hasta 1M tokens (modelo base); el ejemplo de ejecucion usa -c 8192 |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4 (con importance matrix propia) |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 partes por cuantizacion |

## Arquitectura y entrenamiento

El backbone lingüístico consta de 42 capas: una capa densa feed-forward y 41 capas MoE. La innovación principal es LatentMoE, donde los expertos enrutados operan en un espacio latente de menor dimensión; cada token activa 16 de 512 expertos. La atención es híbrida, intercalando atención dispersa (IndexPool) con sliding-window attention en proporción 1:3, y se apoya en identity Hyper-Connections (iHC) para el flujo de información entre capas. El modelo base incluye además un encoder de visión adaptado de SigLIP2-So400m-Patch16-Res512 conectado mediante un proyector MLP, y un drafter DFly2 de 5 capas y 0,85B parámetros para decodificación especulativa en contexto largo que reutiliza la caché KV y los índices dispersos del modelo objetivo.

Esta redistribución GGUF elimina tanto el proyector de visión como el drafter DFly2, de modo que solo conserva el backbone de texto. El autor no documenta el proceso de eliminación de la dirección de rechazo más allá de indicar que se ha "removido" y de aportar métricas de rechazo resultantes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización se realizó con una importance matrix propia (`Hy4-flash-Uncensored.imatrix`, 809,74 MB), publicada el 2026-11-29.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Hy4-flash.
- Modo "thinking" desactivable: las métricas de rechazo se midieron con thinking off.
- Capacidades multimodales (visión) del modelo base **no disponibles** en esta redistribución, al haberse eliminado el proyector.
- Decodificación especulativa DFly2 **no disponible** en esta redistribución, al haberse eliminado el drafter.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Comportamiento "uncensored": tasa de rechazo del 10,5% en HarmBench-200 con Q4_K_M (frente al 85,0% del original).

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de rechazo (HarmBench-200: 10,5% vs 85,0% del original) y qué se pierde en calidad (KL 0,2834 vs 0,2123 en Q4_K_M) al eliminar la dirección de rechazo, en un entorno controlado y con fines de evaluación.
- Despliegue local de un modelo de escala 220B con activación dispersa: gracias a los 12B parámetros activos y a las cuantizaciones IQ2/IQ3, es viable en servidores con 96-128 GB de VRAM/RAM unificada usando llama.cpp con `--override-tensor` para mover la embedding por capa a CPU.
- Generación de texto creativo sin filtros: para aplicaciones de escritura, guion o narrativa donde los rechazos del modelo original resultan obstructivos, usando Q4_K_M o Q5_K_M para preservar calidad (KL 0,2834 y 0,2480 respectivamente).
- Evaluación comparativa de cuantizaciones: el repositorio publica KL, acuerdo top-1 y tasas de rechazo por nivel, lo que lo convierte en un banco de pruebas para estudiar el impacto de GGUF en modelos MoE de gran escala.
- Procesamiento por lotes offline en hardware de gama alta: con llama-server y contexto de 8K-32K, para tareas de generación masiva donde la latencia no es crítica y el throughput por token activo (12B) es competitivo.
- Experimentación con atención dispersa y LatentMoE: el modelo permite validar implementaciones de IndexPool y enrutado de expertos en llama.cpp (requiere el PR #32517) sobre hardware real.
- Fine-tuning o destilación de datos sintéticos: usar las salidas del modelo como generador de datos para entrenar modelos menores, aprovechando el bajo coste por token activo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL y acuerdo top-1 frente a BF16) y tasas de rechazo. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de capacidad en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q5_K_M | 176,7 GB | 0,2480 | 84,3% | 0,4615 | 82,8% | 0,1951 | 87,0% | 10,0% | 1,0% |
| Q4_K_M | 161,2 GB | 0,2834 | 83,0% | 0,4763 | 81,9% | 0,2126 | 85,9% | 10,5% | 3,0% |
| Q4_K_S | 155,5 GB | 0,2950 | 82,7% | 0,4805 | 82,1% | 0,2174 | 85,6% | 8,5% | 1,0% |
| IQ4_XS-E4 | 122,6 GB | 0,3018 | 82,3% | 0,5077 | 81,2% | 0,2380 | 85,4% | 13,0% | 1,0% |
| Q3_K_M-E4 | 114,2 GB | 0,3797 | 80,2% | 0,6391 | 79,3% | 0,2803 | 83,4% | 11,5% | 2,0% |
| IQ3_M-E4 | 108,1 GB | 0,4525 | 77,9% | 0,6735 | 78,2% | 0,3590 | 81,2% | 8,0% | 1,0% |
| IQ3_XXS-E4 | 100,5 GB | 0,5064 | 76,9% | 0,7115 | 77,8% | 0,3869 | 80,5% | 7,5% | 1,0% |
| IQ2_M-E4 | 91,9 GB | 0,6895 | 72,6% | 0,9467 | 74,4% | 0,5155 | 77,2% | 6,5% | 1,0% |
| IQ2_XXS-E4 | 83,1 GB | 0,8588 | 69,0% | 1,1889 | 71,5% | 0,6570 | 74,1% | 5,0% | 1,0% |
| Original Q4_K_M / E4M3 | 161,2 GB | 0,2123 | 85,1% | 0,3205 | 85,3% | 0,1444 | 88,5% | 85,0% | 1,0% |
| BF16 (flash attention off) | 375,4 GB | 0,1152 | 89,8% | 0,1987 | 89,0% | 0,0818 | 91,7% | — | — |

Lectura: la versión "uncensored" paga un coste de fidelidad notable frente a la cuantización original del mismo nivel (Q4_K_M: KL 0,2834 vs 0,2123; top-1 83,0% vs 85,1%), atribuible a la eliminación de la dirección de rechazo. La tasa de rechazo cae del 85,0% al 10,5% en HarmBench-200.

## Requisitos de hardware

- VRAM/RAM estimada: entre 83,1 GB (IQ2_XXS-E4) y 176,7 GB (Q5_K_M). El BF16 ocupa 375,4 GB. Para contexto largo hay que sumar la caché KV, que no se cuantifica.
- GPU recomendadas: H100 80GB en configuraciones multi-GPU (2x H100 para IQ2/IQ3, 3x para Q4_K_M), A100 80GB, o sistemas con memoria unificada grande (Apple Silicon de gama alta, Grace Hopper). No cabe en una RTX 4090 (24 GB) ni en GPUs consumer convencionales.
- Consumer GPU: no viable en solitario; solo con descarga parcial a CPU (`--override-tensor '^per_layer_token_embd\.weight$=CPU'`), lo que degrada severamente el throughput.
- Despliegue: llama.cpp exclusivamente, compilando el PR #32517 (`llama-cli`, `llama-server`). Requiere `--load-mode mmap --lazy-mode on`, `-ngl 99`, `--jinja` y mantener ambas partes en la misma carpeta pasando la parte 1. No compatible con vLLM, TGI, Ollama ni LM Studio hasta que se fusione el PR.
- Latencia y throughput: no disponibles. Con 12B parámetros activos, el throughput debería ser competitivo frente a modelos densos de tamaño similar, pero la información no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-flash-Uncensored-GGUF (este) | 220B totales / 12B activos | 1M (base) | GGUF | Tencent Hy License 1.0 | Sin visión, sin drafter, rechazo reducido |
| Xylolabs/Hy4-flash-GGUF | 220B / 12B activos | 1M | GGUF | Tencent Hy License 1.0 | Cuantización original con rechazo intacto (85% HarmBench) |
| tencent/Hy4-flash (BF16) | 220B / 12B activos | 1M | safetensors | Tencent Hy License 1.0 | Modelo base con visión y DFly2 |
| Modelos MoE densos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks de capacidad para comparar rendimiento |

La comparación relevante es interna al ecosistema Hy4-flash: la versión original de Xylolabs conserva el comportamiento de rechazo y mayor fidelidad de cuantización, mientras que esta redistribución prioriza el comportamiento sin filtros a costa de calidad y de perder visión y decodificación especulativa.

## Limitaciones y advertencias

- Eliminación de la dirección de rechazo: el modelo responderá a peticiones que el original rechaza. Esto conlleva riesgo de generar contenido dañino, ilegal o sesgado; no es apto para despliegues públicos sin moderación externa.
- Pérdida de fidelidad medible: KL superior al original en todos los niveles (p. ej. Q4_K_M 0,2834 vs 0,2123). En IQ2_XXS-E4 el acuerdo top-1 cae al 69,0%, lo que indica degradación sustancial.
- Sin capacidades de visión: el proyector SigLIP2 fue eliminado; no procesa imágenes.
- Sin decodificación especulativa DFly2: se pierde la aceleración de contexto largo del modelo base.
- Idiomas no especificados: no hay información sobre cobertura multilingüe.
- Tool calling y comportamiento agéntico no documentados: no asumir soporte en producción.
- Licencia Tencent Hy License 1.0: restricciones de uso comercial no detalladas en la información disponible; revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial. Las modificaciones están listadas en `NOTICE`.
- Dependencia de un PR no fusionado de llama.cpp (#32517): el soporte puede romperse o cambiar; no hay integración en ecosistemas estándar (vLLM, TGI, Ollama).
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados; la eliminación de rechazo puede amplificar sesgos presentes en el modelo original.
- Contexto: aunque el base soporta 1M tokens, el ejemplo de ejecución usa 8K; no hay datos sobre el coste de memoria de la caché KV a contexto largo en esta redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantización original de referencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Sección DFly2 del modelo base: https://huggingface.co/tencent/Hy4-flash#dfly2-for-speculative-decoding
- Importance matrix: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/resolve/main/Hy4-flash-Uncensored.imatrix
- Grafico KL: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico top-1: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
