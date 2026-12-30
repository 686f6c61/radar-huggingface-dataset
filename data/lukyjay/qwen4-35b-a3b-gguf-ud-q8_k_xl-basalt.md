# lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT

## Resumen
Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT es un paquete de inferencia nativo de Basalt creado por el usuario lukyjay que empaqueta la cuantización UD-Q8_K_XL de Unsloth del modelo Qwen4-35B-A3B junto con el proyector de visión oficial en BF16 y un drafter de decodificación especulativa DFlash 2. El modelo pertenece a la familia Qwen4, con arquitectura Mixture-of-Experts (MoE) de 35B parámetros totales y 3B parámetros activos por token, orientada a generación de texto y comprensión de imagen-texto (pipeline image-text-to-text).

El paquete destaca por priorizar calidad y precisión frente a alternativas de cuantización como NVFP4 o MXFP8 oficiales, manteniendo velocidades de decodificación muy comparables. En las pruebas publicadas por el autor, alcanza un 59,4% de recall en pruebas NoLiMa de 2 saltos no literales sobre prompts de ~230k tokens dentro de una ventana de 262k, con un cambio de solo +6,3 pp entre el 50% y el 90% de profundidad del prompt, mientras que Qwen Flash Next pierde entre 15 y 31 pp en esa misma transición.

Es relevante porque demuestra que una cuantización Q8 dinámica combinada con decodificación especulativa DFlash 2 puede ofrecer fidelidad cercana a BF16 (ratio PPL vs. BF16 de 1,0071, +0,71%) con un acuerdo top-1 del 95,72% con el modelo sin cuantizar, lo que reduce la brecha entre servidores con GPU de 16 GB de VRAM y despliegues en recursos limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; cuantización GGUF UD-Q8_K_XL con proyector de visión BF16 y drafter DFlash 2 para decodificación especulativa |
| Parámetros totales | 35B (familia Qwen4-35B-A3B) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantización | Q8 dinámica UD-Q8_K_XL (Unsloth Dynamic 3.5); el repositorio referenciado incluye además variantes comparadas NVFP4 y MXFP8 oficiales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (paquete Basalt), proyector de visión BF16, drafter DFlash 2 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamaño. El paquete Basalt añade sobre la cuantización GGUF UD-Q8_K_XL un proyector de visión oficial en BF16 para soportar entrada imagen-texto, y un drafter DFlash 2 que actúa como modelo especulativo para acelerar la decodificación.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización emplea Unsloth Dynamic 3.5, que ajusta la precisión de capas clave de forma selectiva. El autor midió fidelidad frente a BF16 con un ratio PPL de 1,0071 (+0,71%) y un acuerdo top-1 del 95,72% ± 0,18%, y comparó el rendimiento en contexto largo mediante pruebas NoLiMa de 2 saltos no literales sobre prompts de ~230k tokens, lo que sugiere que la cuantización preserva notablemente la capacidad de recall a larga distancia.

## Capacidades
- Generación de texto y razonamiento en contexto largo, hasta 262k tokens, con pruebas publicadas de recall no literal a 230k tokens.
- Comprensión de imágenes mediante el proyector de visión BF16 (pipeline image-text-to-text).
- Decodificación especulativa integrada con el drafter DFlash 2 para incrementar throughput de generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor recomienda usar el modelo junto a Qwen Flash Next para revisión entre agentes, lo que implica uso agéntico, aunque no se detalla soporte nativo de function calling.
- Capacidades multilingües: no disponible.
- Capacidad de mantener calidad en posiciones profundas del prompt (90% de profundidad) sin degradación apreciable observada.

## Casos de uso
- Análisis de documentos extensos con recuperación de información no literal: el modelo mantiene un 62,5% de recall a 90% de profundidad sobre prompts de 230k tokens, por lo que puede usarse para revisar contratos, informes o expedientes completos de cientos de miles de tokens pidiendo conclusiones que requieren relacionar dos fragmentos alejados.
- Asistentes de código en producción con revisión entre agentes: el autor sugiere emparejarlo con Qwen Flash Next (UD-Q5_K_XL o superior) para que los agentes se revisen mutuamente, integrándose en flujos de compilación y despliegue.
- Comprensión de imágenes en flujos de documentación técnica: gracias al proyector de visión BF16 y el pipeline image-text-to-text, se pueden procesar diagramas, capturas de pantalla y esquemas adjuntos a informes, manteniendo el texto y la imagen en un mismo contexto de 262k tokens.
- Servidores con GPU de gama alimentaria o workstation de 16 GB VRAM: el autor publica su configuración con 16 GB VRAM y 128 GB de RAM, de modo que el modelo es viable en equipos de sobremesa con mucha memoria de sistema y GPU modesta.
- Inferencia acelerada con decodificación especulativa: la inclusión del drafter DFlash 2 permite alcanzar 173,9 tokens/s en decodificación, útil en aplicaciones interactivas de chat o autocompletado donde importa la latencia percibida.
- Evaluación y comparación de cuantizaciones en pipelines de calidad: el paquete Basalt y las métricas de fidelidad (PPL ratio, KLD, acuerdo top-1) permiten a equipos de ingeniería calibrar qué cuantización usar según el presupuesto de memoria sin degradar la precisión.

## Benchmarks y rendimiento
Resultados publicados por el autor en su model card (medidos antes de la actualización a Unsloth Dynamic 3.5, por lo que los resultados reales serán iguales o mejores). Las pruebas de recall emplean NoLiMa de 2 saltos no literales sobre prompts de ~230k tokens dentro de 262k de contexto.

| Metrica | UD-Q8_K_XL (este modelo) | Huihui-UD-Q8_K_XL | NVFP4 oficial | MXFP8 oficial | Qwen3.8 Flash-Next Q6/Q5/Q4 |
|---|---|---|---|---|---|
| Recall @ 230k (50% + 90%, n=64) | 59,4% | 57,8% | 51,6% | 56,3% | 37,5% / 37,5% / 35,9% |
| Recall 50% baseline (n=32) | 56,3% | 59,4% | 50,0% | 68,8% | 53,1% / 46,9% / 43,8% |
| Recall 90% depth (n=32) | 62,5% | 56,3% | 53,1% | 43,8% | 21,9% / 28,1% / 28,1% |
| Cambio a 90% (vs. 50%) | +6,3 pp | -3,1 pp | +3,1 pp | -25,0 pp | -31,3 / -18,8 / -15,6 pp |
| Acuerdo Top-1 con BF16 | 95,72% ± 0,18% | 92,55% ± 0,28% | 93,67% | 95,37% | 95,92% / 95,65% / 93,96%* |
| PPL | 1,1837 ± 0,0068 | 1,2665 ± 0,0112 | n/a | n/a | 2,2856 / 2,3009 / 2,3103* |
| PPL Ratio vs. BF16 | 1,0071 (+0,71%) | 1,0776 (+7,76%) | 1,047 (+4,7%) | 1,012 (+1,2%) | 0,9988 / 1,0055 / 1,0096* |
| KLD media | 0,034050 ± 0,001874 | 0,099878 ± 0,005412 | 0,0711 | 0,0390 ± 0,0020 | 0,02454 / 0,02906 / 0,05824* |
| KLD mediana | 0,000167 | 0,000565 | n/a | n/a | 0,00198 / 0,00244 / 0,00461* |
| Prefill frente a MXFP8 | 0,81x (5.731 t/s) | 0,81x (5.731 t/s) | 1,49x (10.601 t/s) | 1,00x (7.108 t/s) | n/a / 0,30x (2.132 t/s) / n/a |
| Decode frente a MXFP8 | 1,04x (173,9 t/s) | 1,03x (173,9 t/s) | 1,62x (272,4 t/s) | 1,00x (168,0 t/s) | n/a / 0,28x (46,6 t/s) / n/a |

Nota del autor: la comparación de eficiencia de cuantización frente a Huihui no es del todo justa porque Huihui está abliterated y se espera que sus salidas difieran del BF16 base censurado. Los datos de latencia y throughput se han medido en el despliegue real de Basalt, por lo que están sujetos a ruido (cada respuesta individual equivale a 3,13 pp en las pruebas de recall con n=32).

## Requisitos de hardware
- VRAM estimada: el autor indica una configuración de referencia de 16 GB de VRAM más 128 GB de RAM de sistema; con compilación y decodificación especulativa DFlash 2 el uso de memoria es el correspondiente a UD-Q8_K_XL (~8 bits por parámetro más proyector de visión BF16 y drafter).
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; la configuración publicada está pensada para GPUs de consumidor con 16 GB (por ejemplo, gama RTX 4090 o similares) complementadas con memoria de sistema abundante.
- Cabe en GPU de consumidor: sí, según el autor, con 16 GB de VRAM y 128 GB de RAM.
- Opciones de despliegue: paquete Basalt nativo (https://github.com/jesdga95/basalt). La cuantización de origen es GGUF de Unsloth, por lo que los formatos GGUF son compatibles con toolchains habituales basadas en llama.cpp.
- Latencia y throughput medidos en la configuración del autor: 5.731 tokens/s de prefill y 173,9 tokens/s de decodificación; equivalen a 0,81x y 1,04x respecto a MXFP8 oficial (7.108 t/s de prefill y 168,0 t/s de decode).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q8_K_XL Basalt (este) | 35B totales / 3B activos | 262k | Apache 2.0 | Recall @230k: 59,4%; PPL ratio 1,0071; decode 173,9 t/s | Hugging Face (63.339 descargas) |
| Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL abliterated BASALT | 35B totales / 3B activos | 262k | no disponible en los datos | Recall @230k: 57,8%; PPL ratio 1,0776; decode 173,9 t/s | Hugging Face (enlazado desde la model card) |
| Qwen4-35B-A3B NVFP4 oficial | 35B totales / 3B activos | 262k | no disponible en los datos | Recall @230k: 51,6%; PPL ratio 1,047; decode 272,4 t/s | distribución oficial Qwen |
| Qwen4-35B-A3B MXFP8 oficial | 35B totales / 3B activos | 262k | no disponible en los datos | Recall @230k: 56,3%; PPL ratio 1,012; decode 168,0 t/s | distribución oficial Qwen |
| Qwen3.8 Flash-Next QFN-UD-Q6_K_XL | no disponible | 262k según las pruebas | no disponible en los datos | Recall @230k: 37,5%; cambio -31,3 pp a 90% depth | Hugging Face (variantes Q6/Q5/Q4) |

Resumen: el paquete Basalt UD-Q8_K_XL es el que mejor mantiene calidad en contexto largo (recall 59,4%) frente a NVFP4 y MXFP8 oficiales, y empata en latencia de decodificación con MXFP8 (173,9 frente a 168,0 t/s) a costa de un prefill más lento (0,81x). Frente a Qwen Flash Next, mejora de forma notable la robustez a largo contexto, aunque no se dispone de datos comparativos adicionales (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias
- El modelo base es censurado por el proveedor (según la propia model card); comparaciones de fidelidad frente a variantes abliterated como Huihui no son directamente equivalentes.
- La cuantización UD-Q8_K_XL supone un uso de memoria elevado (~8 bits por parámetro) frente a alternativas de 4 bits; no está pensada para entornos con poca VRAM.
- Riesgo de alucinación: no se han publicado tasas específicas en la información disponible; como todo LLM en contexto largo, puede generar datos falsos si no se controla el contexto.
- Limitaciones de idioma y sesgos conocidos: no disponibles en la información proporcionada.
- El contexto de 262k tokens requiere prompts muy extensos para aprovecharse; en uso cotidiano la configuración del autor recomienda gestionar el contexto con cuidado cuando se combina con Qwen Flash Next para revisión entre agentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card del autor no detalla restricciones adicionales ni obligaciones de atribución más allá de la licencia del modelo base.
- Caveat de despliegue: el paquete depende de la librería Basalt; las métricas publicadas están sujetas a ruido de medida (3,13 pp por respuesta en pruebas de n=32) y se midieron antes de la actualización a Unsloth Dynamic 3.5.
- La decodificación especulativa con DFlash 2 depende del drafter y puede degradar la calidad si el drafter no está alineado con el modelo principal.

## Enlaces
- Hugging Face: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante Huihui abliterated comparada: https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Librería Basalt: https://github.com/jesdga95/basalt
