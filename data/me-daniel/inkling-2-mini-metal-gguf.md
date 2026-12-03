# Me-Daniel/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling 2 Mini es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines, que incorpora una innovación estructural notable: un bucle ("loop") en el que las capas 6 a 17 se ejecutan tres veces sobre los mismos pesos. El modelo base cuenta con 26.070.387.712 parámetros totales según los safetensors publicados. Esta ficha describe concretamente la cuantización GGUF publicada por el usuario Me-Daniel bajo el identificador `Me-Daniel/Inkling-2-Mini-Metal-GGUF`, orientada a ejecución en Apple Silicon mediante llama.cpp.

La aportación principal de esta publicación no es el modelo en sí, sino el proceso de cuantización: el autor aplica una asignación de bits basada en el coste medido por capa y un refinador de redondeo inspirado en GPTQ, obteniendo un archivo de 11,66 GB (IQ3_XXS) que, según sus mediciones de divergencia KL, se aleja menos del original que el archivo UD-IQ3_XXS de Unsloth sin ocupar más espacio. El autor reporta una reducción de deriva del 6,9 % (IC 95 %: 4,8 % a 9,1 %) frente a Unsloth en texto de prueba no visto.

El modelo es relevante ahora porque demuestra que las técnicas de cuantización conscientes de la estructura (en particular, tratando de forma diferenciada el núcleo con bucle) permiten ejecutar un MoE de 26 000 millones de parámetros en equipos de consumo con 16-24 GB de memoria unificada, manteniendo una fidelidad medible respecto al modelo original de 8 bits. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con bucle: capas 6 a 17 ejecutadas tres veces sobre los mismos pesos |
| Parametros totales | 26.070.387.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (recomendado en el comando de ejemplo); 16384 en el archivo de 8,9 GB para Macs de 16 GB |
| Tipos de cuantizacion | IQ3_XXS (11,66 GB), IQ2_XXS (8,93 GB); proyecciones down de expertos de capas 0-19 en NVFP4 tomadas bit a bit del original |
| Idiomas soportados | no disponible (la model card cita pruebas en ingles y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con una particularidad estructural: las capas 6 a 17 se reutilizan tres veces, de modo que el mismo conjunto de pesos de expertos se aplica en tres pasadas sucesivas. Esta arquitectura de "loop" incrementa la profundidad efectiva sin aumentar el número de parámetros. El modelo original se distribuye con las proyecciones down de los expertos en formato NVFP4, y esta cuantización las conserva bit a bit tal como vienen del original, ejecutándose en la GPU del Mac con llama.cpp b12672 o superior.

El proceso de cuantización de esta ficha, documentado por el autor, consta de dos pasos. Primero, una asignación de bits guiada por medición: se cuantifica el coste de comprimir cada parte del modelo (incluido el núcleo con bucle) y se asignan más bits donde la pérdida es mayor. Segundo, un refinador de redondeo que, para 22 de los 24 tensores gate/up de expertos, selecciona los códigos que mantienen la salida de la capa más próxima al original sobre texto real (Wikipedia, conversaciones, prosa, Python y Rust). Ambos pasos se apoyan en trabajo del DASLab del IST Austria: el teorema de linealidad (arXiv:2411.17525) y el redondeo con retroalimentación de error de GPTQ (arXiv:2210.17323). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de prosa, con modo de razonamiento ("reasoning") controlable mediante `--reasoning-budget`.
- Razonamiento matemático: la model card reporta 30 de 30 problemas de matemáticas de primaria resueltos correctamente en las pruebas de sanidad.
- Generación de código: se evaluó la fidelidad de la cuantización sobre código Python y JavaScript de repositorios populares de GitHub.
- Tool calling / function calling: 5 de 5 llamadas a herramientas válidas en las pruebas de sanidad.
- Recuperación de información en contexto largo: un dato oculto a 16K tokens de profundidad fue localizado correctamente.
- Estabilidad de generación: sin bucles de repetición en 10 respuestas largas.
- Capacidades multilingües: se evaluó sobre Wikipedia en inglés y alemán; el conjunto completo de idiomas soportados no está disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 24 GB o más de memoria unificada, el archivo de 11,66 GB cabe holgadamente junto con un contexto de 16K tokens y otras aplicaciones, permitiendo desplegar un asistente privado sin conexión mediante `llama-server`.
- Generación y revisión de código en estación de trabajo: la cuantización preserva especialmente bien la fidelidad en Python (KL 0,01283, un 12,4 % mejor que la referencia de Unsloth), lo que la hace adecuada para autocompletado y refactorización local en proyectos Python.
- Automatización con herramientas: el soporte validado de tool calling permite integrar el modelo en flujos de agentes que invocan APIs o funciones locales a través de la interfaz compatible con endpoints de llama.cpp.
- Procesamiento de documentos largos: con 32K tokens de contexto y buen comportamiento en recuperación a 16K, sirve para resumir o extraer datos de informes, artículos y papers.
- Razonamiento matemático acotado: útil para resolver problemas de nivel escolar o verificación de cálculos, con la cautela de que el modelo base advierte sobre bucles de razonamiento largos, de ahí el límite de 16K tokens de pensamiento.
- Desarrollo y evaluación de cuantizaciones: el repositorio y la metodología documentada (medición de coste por capa, refinador de redondeo, pruebas KL con intervalo de confianza) sirven como referencia reproducible para investigadores que trabajen en compresión de MoE.
- Prototipado en Macs de 16 GB: el archivo de 8,93 GB permite ejecutar el modelo con contexto de 16K dentro del límite de memoria GPU por defecto (11,45 GB), a costa de mayor divergencia (KL 0,0703 en WikiText frente a 0,0285 del archivo de 11,5 GB).

## Benchmarks y rendimiento

Divergencia KL respecto al modelo original en 8 bits, sobre texto de prueba no visto (menor es mejor):

| Area | Este archivo (IQ3_XXS) | Unsloth UD-IQ3_XXS | Diferencia |
|---|---|---|---|
| Codigo Python | 0,01283 | 0,01415 | 12,4 % menor |
| Codigo JavaScript | 0,01016 | 0,01076 | 6,0 % menor |
| Wikipedia aleman | 0,02436 | 0,02599 | 6,2 % menor |
| Wikipedia ingles | 0,02068 | 0,02328 | 10,5 % menor |
| Papers de matematicas (arXiv) | 0,01774 | 0,01764 | 1,3 % mayor |

Resultado agregado: 6,9 % menos deriva (IC 95 %: 4,8 % a 9,1 %) frente a Unsloth; 7,9 % menos (IC 95 %: 5,5 % a 10,2 %) frente a los pesos exactos del original. Pruebas de sanidad: 30/30 problemas de matemáticas correctos, 5/5 tool calls válidas, recuperación de un dato a 16K tokens, sin bucles de repetición en 10 respuestas largas. Para el archivo de 8,93 GB, KL en WikiText de 0,0703 frente a 0,0285 del archivo de 11,5 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 24 GB o más para el archivo de 11,66 GB con contexto de 16K y margen para otras aplicaciones; el proceso completo midió un pico de 13,9 GB con el contexto lleno a 16K tokens (medido con el archivo v1 de 11,5 GB).
- Macs de 16 GB: usar el archivo de 8,93 GB, que cabe en el límite por defecto de 11,45 GB de GPU con 45 MB de sobra a contexto de 16K. Los archivos mayores requieren elevar el límite con `sudo sysctl iogpu.wired_limit_mb=13000` (se restablece al reiniciar).
- GPU recomendadas: Apple Silicon (Metal) es el objetivo declarado; no se documentan requisitos para GPU NVIDIA o AMD en esta publicación.
- Despliegue: llama.cpp b12672 o superior (necesario para soporte de Inkling 2 y velocidad completa en GPU); `llama-cli` y `llama-server` con `--jinja`, `-ngl 99`, `-c 32768`, `--temp 1.0` y `--reasoning-budget 16384`. Compatible con endpoints.
- Latencia y throughput: para el archivo de 8,93 GB, el autor reporta lectura de prompts 1,67 veces más rápida y generación 1,51 veces más rápida que UD-IQ2_XXS de Unsloth con llama.cpp de 21 de noviembre de 2026 (con 7 tensores de expertos fuera de la GPU); la diferencia no se mantiene en versiones más recientes de llama.cpp que ejecutan esos tensores en Metal. No hay cifras de throughput para el archivo de 11,66 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (Me-Daniel, IQ3_XXS) | 26,07 B (MoE con bucle) | 32K | GGUF, 11,66 GB | Apache 2.0 | KL agregado 6,9 % menor que Unsloth |
| Unsloth UD-IQ3_XXS | mismo base | no disponible | GGUF, similar tamano | Apache 2.0 (heredada) | Referencia de comparacion del autor |
| ISTA-DASLab GSQ-RCO-GGUF | mismo base | no disponible | GGUF, hasta 11,4 GB | Apache 2.0 (heredada) | Su archivo mayor tenia mayor KL que el archivo previo del autor (11,57 GB) en cinco areas |
| Inkling-2-Mini-Metal-8.9G (IQ2_XXS) | mismo base | 16K | GGUF, 8,93 GB | Apache 2.0 | Para Macs de 16 GB; KL WikiText 0,0703 |

## Limitaciones y advertencias

- El modelo base advierte sobre bucles de razonamiento largos; se recomienda limitar el pensamiento a 16K tokens con `--reasoning-budget 16384`.
- La fidelidad en papers de matemáticas es ligeramente peor que la referencia de Unsloth (1,3 % más de deriva), aunque dentro del ruido según el intervalo de confianza.
- El archivo de 8,93 GB presenta una divergencia notablemente mayor (KL 0,0703 frente a 0,0285 en WikiText) y solo debe usarse cuando el de 11,66 GB no quepa.
- Los archivos mayores requieren ajustar el límite de memoria GPU de macOS, lo que deja poco margen para otras aplicaciones.
- El archivo de 11,66 GB con ese nombre se actualizó el 3 de diciembre; descargas anteriores deben repetirse.
- No hay información publicada sobre sesgos, cobertura idiomática completa ni resultados en benchmarks estándar; la evaluación se limita a divergencia KL y pruebas de sanidad.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- El rendimiento depende de la versión de llama.cpp; las ventajas de velocidad reportadas para el archivo de 8,93 GB no se mantienen en versiones recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Archivo de 8,9 GB: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF/blob/main/Inkling-2-Mini-Metal-8.9G.gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodología del archivo de 8,9 GB: https://github.com/me-daniel/inkling-2-mini-under10
- GGUFs de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper del teorema de linealidad: https://arxiv.org/abs/2411.17525
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
