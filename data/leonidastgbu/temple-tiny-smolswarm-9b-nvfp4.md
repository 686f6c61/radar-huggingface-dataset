# LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-NVFP4

## Resumen
Temple-Tiny-SmolSwarm-9B-NVFP4 es una variante cuantizada en NVFP4A16 del modelo SmolSwarm-9B de HuggingFaceSwarms, publicada por el usuario LeonidasTGBU dentro de su colección Temple. Se trata de un modelo de generación de texto con arquitectura Qwen 3.5 (etiqueta `qwen3_5_text`) afinado y posteriormente comprimido mediante una cadena de técnicas propietarias del autor: LoRA con regularización KL (Riemann-8K), KP-QAT en INT4 para capas de atención completa, un borrador de decodificación especulativa DFlash-2, un mecanismo de bucle de ventana deslizante (WS-Loop k=3) y una compuerta de calidad de envío (`verify_ship_gate.py`) que el autor declara en estado PASS.

El principal atractivo de esta variante es la reducción de huella: el autor reporta 10,29 GB frente a los pesos en BF16 del modelo base, lo que supone un factor de compresión de 1,74x con `n_drift=0` (sin deriva de pesos) y verificación con vLLM en arranque en frío. El modelo está pensado para despliegue en vLLM y servicios compatibles con la API de inferencia, y combina una licencia permisiva Apache 2.0 con requisitos modestos para su categoría.

La información pública es escasa: el repositorio tiene 65 descargas y 1 like, la model card no detalla idiomas soportados ni el modo de cuantización exacto más allá de la etiqueta `8-bit`/`compressed-tensors`, y no se proporcionan especificaciones de contexto, arquitectura interna ni datos de entrenamiento más allá de los hiperparámetros de la cadena de optimización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, etiqueta `qwen3_5_text`); no se detallan capas, atención ni configuración MoE |
| Parámetros totales | 9B según el nombre del modelo; recuento de parámetros no verificado en el repo |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona una evaluación de "16K Long-Horizon", pero no confirma la ventana máxima oficial) |
| Tipos de cuantización | NVFP4A16 (4 bits con escalas FP16, etiqueta `nvfp4`); tag `8-bit` en metadatos; `compressed-tensors`; existe una variante SuperTern-v3.5 Neutrino (5,92 GB) en el mismo linaje |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
El modelo base SmolSwarm-9B se etiqueta como `qwen3_5_text`, lo que sugiere una arquitectura de la familia Qwen 3.5 de 9B parámetros en configuración densa; la model card no publica número de capas, dimensiones ocultas, número de cabezas ni si incorpora mecanismos de atención lineal o decodificación especulativa nativa. Lo que sí detalla es la cadena de intervenciones aplicadas sobre ese base:

1. **S1 Riemann-8K KL-LoRA + FP32 Soup Merge**: ajuste con LoRA usando un objetivo de divergencia KL sobre un conjunto Riemann-8K, fusionado por promedio en FP32 con `alpha=0.55`; el autor reporta `delta_test_nll=-0.08887` y `true_test_kl=0.03704`.
2. **KV-QAT INT4 v2**: calibración de cache de clave-valor cuantizada en INT4 sobre las 8 capas de atención completa del modelo, con `kv_int4_kl_vs_bf16=0.00755` y resultado `passed=true`.
3. **Engram Gate v2 (L2)**, **DFlash-2 Drafter** (decodificación especulativa) y **WS-Loop k=3** integrados en el motor de inferencia.
4. **Compresión NVFP4A16** con `n_drift=0` y verificación en vLLM; también se distribuye una variante SuperTern-v3.5 Neutrino vectorial (`vq4d_256`) de 5,92 GB con `mean_cos=0.94736`.
5. La compuerta de envío `verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench` se declara `PASS` sin fallos, y se incluyen recibos JSON con SHA-256 bajo `receipts/`.

No hay información sobre el dataset de preentrenamiento, número de tokens, composición, ni si se aplicaron RLHF o DPO. Tampoco se detalla el proceso de destilación del drafter DFlash-2 ni el funcionamiento interno del mecanismo Engram.

## Capacidades
- Generación de texto conversacional, con etiqueta específica `conversational` en los metadatos.
- Razonamiento y matemáticas: evaluado con GSM8K, ARC-Challenge y GPQA-Diamond en el conjunto de benchmarks del autor.
- Generación de código: evaluado con HumanEval+ y MBPP+.
- Seguimiento de instrucciones: evaluado con IFEval (prompt-strict e inst-strict).
- Llamada a herramientas (tool calling): evaluado con BFCL con 40 casos y 100% de acierto en BF16 y NVFP4.
- Razonamiento de largo horizonte: prueba específica de 16K con cuatro familias de problemas, 37,50% en ambos formatos.
- Decodificación especulativa con drafter DFlash-2 y bucle de ventana deslizante WS-Loop k=3.
- Compatibilidad declarada con `endpoints_compatible` para despliegue como servicio de inferencia.
- Multilingüe: no se especifican idiomas soportados; el benchmark IFEval se reporta en inglés y no consta evaluación multilingüe.
- Capacidades de visión, audio o modo razonamiento extendido: no disponibles.

## Casos de uso
- **Generación de código en pipelines de CI/CD**: el modelo mantiene 73,17% en HumanEval+ y 66,67% en MBPP+ en formato NVFP4, suficiente para tareas de autocompletado y generación de tests dentro de un flujo de integración continua donde el ahorro de VRAM frente a BF16 (1,74x) permite servir varias instancias en una sola GPU.
- **Asistente conversacional con tool calling**: BFCL reporta 100% en la muestra de 40 casos, lo que lo hace adecuado para agentes que deban invocar APIs externas en flujos de atención al cliente o back-office, siempre que se valide en producción dado el tamaño reducido de esa prueba.
- **Servicio de inferencia con vLLM en Kubernetes**: la combinación de licencia Apache 2.0, compatibilidad `endpoints_compatible`, KV-QAT en INT4 y recuento de pesos de 10,29 GB permite desplegar réplicas en GPUs de 16-24 GB sin necesidad de cuantización adicional.
- **Razonamiento matemático de nivel escolar y competición ligera**: 87,04% en GSM8K en NVFP4 y 45,45% en GPQA-Diamond permiten usarlo como componente de un tutor automático o de un sistema de verificación de ejercicios, con reserves en problemas de nivel universitario.
- **Generación de documentación técnica y resúmenes**: el rendimiento en IFEval (82,62% prompt-strict / 88,49% inst-strict) lo hace viable para tareas de extracción y reformateo guiado en pipelines de documentación.
- **Agentes con múltiples pasos sobre ventanas de 16K**: la prueba de 16K Long-Horizon con cuatro familias da 37,50%, lo que sitúa al modelo como candidato para flujos cortos de agente; la latencia baja de la cuantización NVFP4 ayuda en bucles de razonamiento iterativo.
- **Fine-tuning ligero posterior**: al provenir de un base modelo abierto y publicar la cadena de ajuste (LoRA + merge), es reutilizable como punto de partida para ajustes específicos de dominio con menor coste de memoria que el BF16 original.

## Benchmarks y rendimiento

| Benchmark (split completo) | v2 Complete (BF16) | v2 Super (NVFP4) | v2 Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 58,87% | 59,47% | 26,37% |
| GPQA-Diamond (198, acc) | 44,95% | 45,45% | 24,75% |
| GSM8K (1319, strict-match) | 88,78% | 87,04% | — |
| IFEval (541, prompt-strict / inst-strict) | 81,70% / 87,41% | 82,62% / 88,49% | — |
| HumanEval+ (164, pass@1) | 77,44% | 73,17% | — |
| MBPP+ (378, pass@1) | 69,84% | 66,67% | — |
| BFCL Tool-Calling (40) | 100,00% | 100,00% | — |
| Coherency v2 (64 probes, leaks) | 93,75% (0 leaks) | 90,62% (0 leaks) | smoke=False |
| 16K Long-Horizon (tiny, 4 families) | 37,50% | 37,50% | — |

Los datos proceden exclusivamente de la model card del autor y no han sido replicados de forma independiente en la información disponible. La variante Neutrino muestra una degradación severa (por debajo del 27% en ARC y GPQA), mientras que NVFP4A16 mantiene el rendimiento del BF16 con pérdidas de entre 0 y 4,3 puntos porcentuales según la tarea.

## Requisitos de hardware
- **VRAM estimada para inferencia**: el repositorio ocupa 10,29 GB en NVFP4A16, por lo que la inferencia requiere aproximadamente esa cantidad más la cache de clave-valor. Con KV-QAT INT4 la cache se reduce de forma significativa respecto a FP16, aunque el autor no publica cifras de longitud de contexto activa.
- **GPU recomendadas**: para servicio en producción, H100 o A100 con las funciones FP4 nativas de Blackwell sería lo ideal para NVFP4 real; en generaciones anteriores (Hopper/Ada) la ejecución de NVFP4 se emula o se descomprime, lo que habría que verificar con el runtime de `compressed-tensors` y vLLM.
- **Cabe en GPU consumer**: la variante SuperTern-v3.5 Neutrino de 5,92 GB permite caber en RTX 4090 (24 GB) con holgura y en GPUs de 8-12 GB solo con contextos cortos. La variante NVFP4A16 de 10,29 GB cabe en una RTX 4090 de 24 GB sin problemas y en una RTX 3090/4080 de 24 GB, y queda muy justa en tarjetas de 12 GB.
- **Opciones de despliegue**: vLLM (declarado verificado en frío por el autor), `transformers` con `compressed-tensors`, y servicios compatibles con la API de endpoints. No se confirma soporte en llama.cpp, Ollama o TGI en la información disponible; los formatos GGUF no se mencionan en el repositorio.
- **Latencia y throughput**: no disponibles. El autor no publica tiempos por token ni throughput en ninguna de las variantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-SmolSwarm-9B-NVFP4 | 9B (no verificado) | No disponible (medido a 16K) | GSM8K 87,04%; HumanEval+ 73,17%; BFCL 100% | Apache 2.0 | HF, 65 descargas |
| SmolSwarm-9B (base) | 9B | No disponible | Base sin publicar en la ficha | No especificada en la información disponible | HF (HuggingFaceSwarms) |
| Variante SuperTern-v3.5 Neutrino (mismo linaje) | 9B | No disponible | ARC 26,37%; GPQA 24,75% | Apache 2.0 (según el linaje) | HF, incluida en la ficha |

No se han encontrado en la información disponible modelos comparables de terceros con la misma combinación de cuantización NVFP4A16 y ficha de evaluación pública, por lo que no se dispone de una tabla más amplia.

## Limitaciones y advertencias
- La model card proviene de un autor individual con un único enfriamiento publicado (65 descargas, 1 like); no hay evaluación independiente ni revisión por pares de la compuerta de envío (`verify_ship_gate.py`) ni de los recibos SHA-256.
- La prueba de BFCL tool-calling usa 40 casos, muestra insuficiente para garantizar 100% en producción; habría que ampliarla con BFCL v3 completo.
- La prueba de 16K Long-Horizon se marca como "tiny" con cuatro familias y arroja 37,50%, lo que indica que el modelo falla en más de la mitad de las tareas de largo horizonte; no debe usarse como referencia para contextos largos sin validación propia.
- La variante SuperTern-v3.5 Neutrino degrada el rendimiento de forma severa (por debajo del 27% en ARC y GPQA); si el despliegue por VRAM lo permite, debe preferirse NVFP4A16.
- La ejecución de NVFP4 fuera de GPUs Blackwell (H100, B100/B200) puede requerir emulación o descompresión a FP16 en el runtime, con lo que la ganancia de VRAM efectiva en A100 o RTX 4090 no está garantizada por la información disponible.
- La cuantización de la cache KV en INT4 introduce una divergencia KL de 0,00755 frente a BF16; con contextos largos esa divergencia puede acumularse y afectar a la coherencia.
- No hay información sobre sesgos, idiomas soportados fuera del inglés ni comportamientos en dominios sensibles; la evaluación multilingüe es inexistente en la ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SmolSwarm-9B no tiene licencia explícita en la información disponible; convienen confirmar los términos del base antes de producción.
- Riesgo de alucinación no cuantificado: no hay evaluación de fidelidad factual ni de tasas de alucinación en dominios abiertos.
- Los datos de benchmarks y del ship gate son declarados por el autor del modelo, no verificados externamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-NVFP4
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Repositorio de recibos de verificación: disponible en el propio repositorio, carpeta `receipts/` y `SHA256SUMS.txt`
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada
