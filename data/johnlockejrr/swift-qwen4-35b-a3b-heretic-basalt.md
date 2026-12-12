# johnlockejrr/Swift-Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Basalt es un paquete de inferencia autocontenido para el motor Basalt, publicado por johnlockejrr. Empaqueta los pesos del modelo ukisai/Swift-Qwen4-35B-A3B (un derivado de Qwen4-35B-A3B optimizado para razonamiento eficiente) tras aplicar una ablación direccional bilingüe de estilo Heretic, que reduce las negativas del modelo. El resultado se distribuye en un único fichero `.basalt` de 34,4 GB (32,0 GiB) con todos los tensores ya cuantizados.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de visión y lenguaje (pipeline image-text-to-text), derivado de la familia Qwen4. La contribución principal de Swift es reducir el número de tokens de pensamiento manteniendo o mejorando el rendimiento en código, matemáticas, seguimiento de instrucciones y tareas agénticas. El paquete incorpora además dos drafters de decodificación especulativa: el MTP propio del modelo y DFlash 2 de RadixArk.

Es relevante porque demuestra un flujo de despliegue local en GPUs NVIDIA Blackwell (sm_120) con una sola tarjeta, ventana de contexto de hasta 1.048.576 tokens, soporte de imágenes y vídeo, y una API compatible con OpenAI y Anthropic. La licencia Apache-2.0 facilita su uso comercial, aunque la ablación Heretic introduce caveats de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión-lenguaje (familia Qwen4); empaquetado para motor Basalt |
| Parametros totales | 35B (según nombre del modelo; no se detalla en la información disponible) |
| Parametros activos | A3B, aproximadamente 3B activos (según nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 calibrados, proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8, tabla n-gram IQ4_NL, drafter cuantizado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Fichero único `.basalt` (34,4 GB / 32,0 GiB) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (relación: quantized) |
| Librería / motor | basalt (Basalt 0.7.0 o superior) |
| SHA-256 | 3189ad10cb51c1c8e4e927390886c2df2ad1c5ce267f8b3cae97048073b1812b |
| Protocolo de chat | qwen4 |
| Sampling por defecto | temperature 1.0, top-p 0.95, top-k 20, min_p 0.0; `reasoning_effort: xhigh` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4 con torre de visión, lo que habilita entrada image-text-to-text. El paquete Basalt incluye en un solo fichero los pesos, el tokenizador, el protocolo de chat, la torre de visión, el drafter MTP propio del modelo con su vocabulario de borrador y el drafter DFlash 2 de RadixArk. Cada tensor se almacena en una única forma: expertos en NVFP4 calibrados, tabla n-gram IQ4_NL, proyecciones densas en int8, cabeza de salida en int8, filas hyper-connection en FP8 y drafter cuantizado.

El proceso de construcción parte de los pesos BF16 de ukisai/Swift-Qwen4-35B-A3B, aplica una ablación direccional bilingüe de estilo Heretic (rank-3, preservando la norma de columnas, sobre las proyecciones de salida de atención y los expertos enrutados, con el experto compartido a fuerza 0 en la receta por defecto de yanauto), recoge estadísticas de entrada de expertos con `qwen4_expert_stats.py` sobre smoltalk/aya/sc2 y convierte con la receta de cuatro pasos de Qwen4 para Basalt. El modelo base Swift fue entrenado por UkisAI como derivado de razonamiento eficiente de Qwen4-35B-A3B; no se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable es la decodificación especulativa con verificación: los tokens borrador se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting. DFlash 2 genera bloques de 8 (7 tokens nuevos por pasada) a partir de las capas objetivo 19, 23, 27, 31 y 35.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), entrenado y publicado para `reasoning_effort: xhigh`.
- Capacidades de visión: procesamiento de imágenes de hasta 16.384 tokens fusionados.
- Procesamiento de vídeo: 12.288 tokens por defecto, ampliable hasta 262.144 con `--video-max-tokens`.
- Codificación y matemáticas, con mejoras reportadas frente al base en LiveCodeBench y AIME 2026.
- Seguimiento de instrucciones y trabajo agéntico multi-paso (Terminal-Bench 2.1, DeepSWE v1.1).
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa integrada (MTP y DFlash 2) con salida verificada.
- API compatible con OpenAI y Anthropic a través del motor Basalt.
- Hasta 64 peticiones concurrentes.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Agentes de terminal y automatización de shell: el modelo reporta un 77,12% en Terminal-Bench 2.1 con un 48,2% menos de tokens de media, lo que lo hace adecuado para bucles agénticos largos donde el coste por token importa.
- Ingeniería de software agéntica: con 53,39% en DeepSWE v1.1 y contexto de hasta 262.144 tokens usado en esa prueba, encaja en tareas de resolución de issues sobre repositorios grandes.
- Asistencia de código en producción: su rendimiento en LiveCodeBench (72,16%) y la ventana de contexto de hasta 1.048.576 tokens permiten revisar ficheros completos y pipelines de CI/CD.
- Razonamiento matemático y científico: GPQA-Diamond (87,17%) y AIME 2026 (95,33%) lo sitúan para resolución de problemas técnicos con menos tokens de pensamiento.
- Análisis de documentos con imágenes: la torre de visión con hasta 16.384 tokens fusionados permite extraer información de capturas, diagramas y documentos escaneados.
- Procesamiento de vídeo: con hasta 262.144 tokens de vídeo puede resumir o describir clips largos en flujos de moderación o catalogación.
- Despliegue local en estación de trabajo Blackwell: una sola tarjeta de 32 GB aloja todos los expertos; en 16 GB los expertos que no caben residen en RAM del sistema, habilitando prototipado sin infraestructura cloud.
- Servicio multi-cliente: hasta 64 peticiones concurrentes con API compatible con OpenAI/Anthropic facilita sustituir backends comerciales en aplicaciones existentes.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card de UkisAI para Swift en BF16 (vLLM, `reasoning_effort=xhigh`), antes de la edición Heretic y no medidos sobre este paquete Basalt. Puntuaciones de un solo turno promediadas sobre cinco semillas.

| Benchmark | Base | Swift | Tokens medios (base → Swift) | Reducción media | Reducción mediana |
|---|---:|---:|---|---:|---:|
| Terminal-Bench 2.1 | 70,11% | ~77,12% | 64.977 → 33.687 | 48,2% | 54,2% |
| DeepSWE v1.1 | 52,21% | 53,39% | 62.035 → 46.221 | 25,5% | 28,3% |
| GPQA-Diamond | 87,07% | 87,17% | 7.702 → 5.702 | 26,0% | 31,3% |
| MMLU-Pro | 84,91% | 84,48% | 1.120 → 751 | 32,9% | 21,1% |
| C-Eval | 91,77% | 92,20% | 803 → 579 | 27,9% | 21,4% |
| IFBench | 43,80% | 44,60% | 9.470 → 5.820 | 38,5% | 29,2% |
| AIME 2026 | 94,00% | 95,33% | 19.591 → 13.586 | 30,6% | 21,5% |
| LiveCodeBench | 65,03% | 72,16% | 11.261 → 6.699 | 40,5% | 35,1% |

No se han publicado mediciones de benchmarks específicas de este paquete Basalt cuantizado en la información disponible.

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120). En una tarjeta de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben permanecen en RAM del sistema.
- VRAM estimada: 32 GB para alojar el paquete completo en una sola tarjeta; en 16 GB se requiere memoria del sistema adicional para los expertos excedentes.
- Cabe en GPU de consumo Blackwell; no se garantiza compatibilidad con arquitecturas anteriores (el motor está orientado a sm_120).
- Motor de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt` en la información disponible.
- Concurrencia: hasta 64 peticiones simultáneas.
- Memoria KV: se puede reducir con `--kv int8`.
- Latencia y throughput: no disponibles; el paquete usa decodificación especulativa (DFlash 2 por defecto en una tarjeta, MTP en multi-tarjeta) para acelerar la generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Basalt | 35B totales / ~3B activos | 1.048.576 | apache-2.0 | Paquete Basalt con ablación Heretic y drafters integrados |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | Modelo base BF16 de este paquete; sin ablación Heretic |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / ~3B activos | no disponible | no disponible | Ablación Heretic sobre Qwen4 stock, no sobre Swift |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | apache-2.0 | Drafter DFlash 2 incluido en este paquete |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación Heretic reduce las negativas del modelo; esto puede aumentar la probabilidad de generar contenido que el modelo base rechazaría, con implicaciones de seguridad y cumplimiento.
- Los benchmarks reportados corresponden a Swift BF16 antes de la ablación y no a este paquete cuantizado; el rendimiento real puede diferir.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se reportan medidas específicas de mitigación.
- El formato `.basalt` requiere el motor Basalt 0.7.0 o superior y GPUs Blackwell (sm_120); no es portable a otros motores de inferencia sin conversión.
- En tarjetas de 16 GB, los expertos en RAM del sistema pueden degradar la latencia.
- La cuantización NVFP4/int8 puede introducir pérdida de precisión respecto al BF16 original.
- Aunque la licencia es apache-2.0, el uso comercial de un modelo abliterated debe evaluarse según el contexto regulatorio y de seguridad aplicable.
- No se detallan en la información disponible los datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Swift-Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic sobre Qwen4 (yanauto): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio Heretic: https://github.com/yanauto/qwen4-heretic
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
