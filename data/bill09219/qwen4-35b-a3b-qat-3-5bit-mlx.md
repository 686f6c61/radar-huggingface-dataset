# Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX

## Resumen
Qwen4-35B-A3B-QAT-3.5bit-MLX es una cuantización MLX creada por Bill09219 (repositorio Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX) a partir del modelo base Qwen/Qwen4-35B-A3B de Qwen. Es un modelo de arquitectura MoE (etiqueta qwen4_moe en el repo) con capacidad multimodal imagen-texto a texto (pipeline image-text-to-text) y enfoque agentic, pensado para inferencia en Apple Silicon con MLX.

La variante presentada aplica cuantización QAT (quantization-aware training) de 3,5 bits con escalas nativas BF16 sobre las 40 capas principales del backbone, supuestamente sin pesos de 2 bits en esas capas, y mantiene una tabla ple4 de 4 bits (11,52 GB) transmitida desde SSD. El resultado declarado es un backbone de 17,24 GB y un tamaño total en disco de 28,76 GB, que el autor recomienda para usuarios con 24 GB de memoria unificada en Mac.

La relevancia ahora radica en que permite ejecutar un modelo MoE de 35B en hardware Apple Silicon con 24 GB de RAM, manteniendo calidad de razonamiento (los datos publicados muestran mejor perplejidad que el profesor BF16 en 8 de 8 dominios, además de resultados en evaluación de razonamiento y generación de código), algo de interés para desarrolladores que evaluan modelos locales en portátiles Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), proyecto MLX; 40 capas principales + capa auxiliar mtp.layers.0 (2 bits) |
| Parametros totales | 35B (según nombre del modelo y base Qwen/Qwen4-35B-A3B; no verificado) |
| Parametros activos | A3B (3B activos, según nomenclatura; no verificado) |
| Longitud de contexto | No disponible explícitamente (la model card menciona un modo de 96K en bench) |
| Tipos de cuantizacion | 3,5 bits MLX (QAT), 4 bits g64 en tabla ple4, 6 bits en lm_head, escala BF16 nativa; capa mtp auxiliar en 2 bits |
| Idiomas soportados | No disponible (tags no incluyen idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE de tipo transformer del proyecto Qwen que incorpora una extracción "ple4" (tabla de embeddings/ple) de 11,52 GB en 4 bits g64 transmitida desde SSD con caché RAM de 128 MB y una capa auxiliar mtp.layers.0. La cuantización es una QAT (quantization-aware training) de 3,5 bits realizada por Bill09219 con anclaje KL (KL-anchored QAT, tag kl-distillation) sobre un modelo ya post-entrenado con DPO y RFT (tag dpo en el repo). Se mantienen escalas en BF16 nativo en las 40 capas principales y el cabezal lm_head en 6 bits, y se preserva la torre de visión en BF16 para capacidades multimodales.

La model card reporta que las 40 capas principales no contienen pesos de 2 bits, que las escalas son 876/876 BF16 (0 F16), y que el proceso de QAT logra un KL64 de 0,0531 con un Top-1 del 92,50 % frente a la distribución del profesor BF16. No se aportan detalles sobre el número de tokens de entrenamiento del QAT ni sobre la composición específica del dataset usado en el DPO posterior.

## Capacidades
- Generación de texto y conversación multi-turno con pipeline image-text-to-text (etiqueta conversational).
- Capacidades multimodales de visión y OCR (según la model card se pasa Vision OCR en modo multimodal).
- Razonamiento y resolución de problemas de código (evaluado en LiveCodeBench v6 subconjunto de 35 problemas).
- Soporte de tool calling / function calling implícito por diseño agentic (etiquetas agentic en el repo; la model card no ofrece más detalle).
- Modo thinking (etiquetas think, según arquitectura Qwen4; la model card menciona "effort=high").
- Multilingüe: no disponible (idiomas no declarados; la card incluye una descripción en chino).
- Ejecución en Apple Silicon con MLX, incluyendo streaming de la tabla ple4 desde SSD.
- Decodificación especulativa mediante modelo draft recomendado incoai/Qwen4-35B-A3B-DFlash2.

## Casos de uso
- Asistente de programación local en un Mac de 24 GB: el modelo puede autocompletar y razonar código con LCB-35 del 77,14 % (27/35) usando 17 GB de memoria activada, útil como copiloto local sin dependencia de la nube.
- Agentes autónomos multi-paso en Mac: la combinación de 3B parámetros activos, ventana de contexto amplia (la card menciona un modo de 96K) y soporte agentic permite orquestar pipelines de herramientas en una máquina personal con 7–9 GB libres.
- Análisis de imágenes con OCR en local (facturas, documentos escaneados, capturas): la torre de visión en BF16 permite image-text-to-text sin enviar datos a servicios externos.
- Atención al cliente en producción sobre texto en castellano: los 170,8 tok/s declarados en M5 Pro con 100 % de expertos residentes permiten conversaciones multi-turno fluidas; en M5 24 GB realmente medido se obtienen 80,4 tok/s.
- Prototipado de aplicaciones agentic: permite evaluar ideas de agentes con tool calling en un portátil antes de invertir en infraestructura cloud.
- Investigación de cuantización: el repo sirve como caso de estudio reproducible de QAT con anclaje KL y escalas BF16, con métricas de perplejidad por dominio y resultados de código comparables al modelo base.
- Ejecución en entornos con recursos restringidos: el modo de streaming de ple4 permite arrancar el modelo en Mac de 24 GB con 88 % de expertos residentes en RAM, evitando errores de carga por falta de memoria.

## Benchmarks y rendimiento
| Benchmark | Resultado | Modelo comparable | Notas |
|---|---|---|---|
| Hard30 (temp=0) | 29/30 (96,7 %) | Qwen4-35B-A3B-DPO-4.5bit-MLX: 30/30; QAT-2.6bit: 30/30 | Subconjunto propio del autor |
| LiveCodeBench v6, subconjunto LCB-35, effort=high | 27/35 (77,14 %) | DPO-4.5bit-MLX (LCB v6 175 problemas): 108/175 (61,71 %); Flagship: 25/35 | Evaluación sobre subconjunto de 35 problemas |
| Fidelidad KL-QAT 8 dominios | 92,50 % Top-1; KL64 = 0,0531 | Mejor perplejidad que el profesor BF16 en 8/8 dominios | No se aportan números por dominio |
| Throughput M5 Pro 307 GB/s | 170,8 tok/s texto; 153,9 tok/s multimodal | DPO-4.5bit: 144,1 tok/s; QAT-2.6bit: 147,2 tok/s | 100 % residente en RAM |
| Throughput Apple M5 24 GB real | 80,4 tok/s avg (104,2 tok/s JSON) | QAT-2.6bit: 51,8 tok/s (cap 16G) / 18,1 tok/s (cap 8G) | 88 % expertos residentes, macOS 27.0 + Splash 1.9.2 |

Otros resultados declarados en la model card: DeepSWE 92,04 % (para el hermano 4,5bit, no directamente para este repo). La card incluye una tabla de proyecciones para M4 Pro 273 GB/s, M5 153 GB/s, M4 120 GB/s y M1–M3 100 GB/s, pero los valores de columna aparecen truncados en la información disponible.

## Requisitos de hardware
- Backbone en memoria: ~17,24 GB; tamaño total en disco: ~28,76 GB (incluye la tabla ple4 de 11,52 GB transmitida desde SSD).
- Recomendado para Mac con 24 GB de memoria unificada (recomendación del autor), donde deja ~7–9 GB libres para macOS y aplicaciones.
- Verificado en Apple M5 de 24 GB real con 88 % de expertos residentes y 0 errores de arranque; ratio 80,4 tok/s avg.
- En Apple M5 Pro (307 GB/s) con 100 % de expertos residentes se logra 170,8 tok/s en texto y 153,9 tok/s en multimodal.
- No apto para cuantizaciones menores en el mismo modelo; para Mac de 16 GB u 8 GB el autor ofrece la variante QAT-2.6bit-MLX (13,56 GB backbone).
- Despliegue: librería MLX (requiere Apple Silicon), con soporte de decodificación especulativa mediante incoai/Qwen4-35B-A3B-DFlash2. No hay soporte documentado de vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput dependen del ancho de banda de memoria unificado: 153 GB/s en M5, 273 GB/s en M4 Pro, 307 GB/s en M5 Pro (valores de proyección para M4 Pro/M5/M4/M1–M3).

## Comparativa con modelos similares
| Modelo | Parametros | Precisión | Backbone / Disco | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-3.5bit-MLX (este) | 35B MoE (A3B) | 3,5 bits QAT + BF16 scales | 17,24 / 28,76 GB | Hard30 29/30; LCB-35 77,14 %; 170,8 tok/s (M5 Pro) | Apache-2.0 |
| Qwen4-35B-A3B-DPO-4.5bit-MLX | 35B MoE (A3B) | 4,5 bits g64 | 23,50 / 35,02 GB | Hard30 30/30; LCB v6 108/175; 144,1 tok/s | Apache-2.0 |
| Qwen4-35B-A3B-QAT-2.6bit-MLX | 35B MoE (A3B) | 2,6 bits QAT | 13,56 / 25,08 GB | Hard30 30/30; LCB-35 20/35; 147,2 tok/s (16G) | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (A3B) | BF16 | No disponible | Profesor de referencia | Apache-2.0 (según base) |

Los tres modelos de la suite de Bill09219 comparten licencia Apache-2.0 y modelo base; el presentado prioriza ajuste en 24 GB de Mac con rendimiento en código (LCB-35 77,14 %) superior a la variante 2,6 bit (57,14 %).

## Limitaciones y advertencias
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y cualquier cláusula adicional de la colección del autor.
- El modelo es una cuantización: aunque el autor reporta mejor perplejidad que el profesor BF16 en 8/8 dominios, no hay evaluación independiente en la fuente; el KL64 de 0,0531 indica deriva respecto al profesor y no es cero.
- El benchmark Hard30 y LCB-35 son subconjuntos propios del autor con tamaños pequeños (30 y 35 problemas), por lo que las cifras tienen alta varianza y no son directamente comparables con evaluaciones estándar de la comunidad.
- La capa auxiliar mtp.layers.0 está en 2 bits; aunque el autor indica que DFlash2 la evita, cualquier uso de decodificación especulativa personalizado podría acceder a ella y degradar resultados.
- El arranque depende de una tabla ple4 de 11,52 GB transmitida desde SSD; en unidades lentas o con poco espacio libre la latencia de carga y de ejecución puede aumentar.
- Idiomas soportados no declarados; los datos de la model card incluyen contenido en chino, y no hay evaluación de calidad en castellano.
- Ventana de contexto: la documentación no especifica límite oficial; solo se cita un modo 96K sin detallar calidad en contextos largos.
- Riesgo de alucinación no cuantificado por el autor; los benchmarks miden razonamiento y código, no fidelidad factual en producción.
- Requiere Apple Silicon y MLX; no hay exportación documentada a GGUF, vLLM ni llama.cpp en la información disponible.
- El repositorio tiene muy poca tracción verificable (133 descargas, 1 like al momento de la información) y la cuenta autora es no oficial.

## Enlaces
- Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección del autor: https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Repositorio GitHub: https://github.com/heerte869-droid/qwen4-mlx-qat
- Variante 4,5 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
- Variante 2,6 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
- Modelo draft recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
