# MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF

## Resumen
MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF es un conjunto de builds GGUF de investigación derivados de tvall43/Qwen3.5-4B-heretic, un ajuste de Qwen3.5-4B (modelo denso de 4.000 millones de parámetros de Alibaba Qwen, anunciado el 2 de marzo de 2026). El repositorio lo mantiene MouseWurX y recoge seis variantes (NARIQ-2, NARIQ-1.6, WICK-2, WICK-1.6 y sus versiones "heal") producidas con la técnica WickTrim, orientada a cuantizaciones extremadamente agresivas de 2 y 1,6 bits por peso aproximados.

La particularidad clave es que estos archivos no usan los tipos de tensor estándar de llama.cpp: emplean tipos propios del motor Lamplight (códigos trellis y otros tipos exclusivos), de modo que solo Lamplight puede cargarlos. Otras aplicaciones basadas en llama.cpp fallan al leerlos o informan de un tipo de tensor desconocido. Se conservan como material de verificación de resultados, no para uso diario.

Es relevante ahora porque documenta un experimento reproducible (con paper, código y checksums) sobre compresión de pesos por debajo de 2 bits por parámetro con calidad evaluada frente a cuantizaciones estándar (IQ2_XXS e IQ1_M) y un techo Q8, en tareas definidas de correo, ofimática, repositorio y web.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B); formato de pesos con tipos trellis/Lamplight |
| Parametros totales | 4B según el nombre del modelo base; sin verificar |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (~2 bits/peso) e IQ1_M (~1,6 bits/peso), en variantes NARIQ, WICK y HEAL-WICK |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 indicada en la model card (la ficha de Hugging Face marca "no disponible") |
| Formato de pesos | GGUF con tipos de tensor propios de Lamplight (no legibles por llama.cpp estándar) |

## Arquitectura y entrenamiento
El modelo subyacente, Qwen3.5-4B, es un transformer denso de aproximadamente 4.000 millones de parámetros publicado por Alibaba Qwen el 2 de marzo de 2026. Sobre él, tvall43 publicó el 3 de marzo de 2026 la variante Qwen3.5-4B-heretic, que constituye el base_model de este repositorio; no hay detalles disponibles sobre en qué consistió ese ajuste.

MouseWurX aplica WickTrim, un método de cuantización con imatrix (matriz de importancia) que codifica los tensores mediante códigos trellis y tipos propios del motor Lamplight. El experimento del 2 de diciembre de 2026 (pod con GPU L40S) generó seis builds: dos algoritmos de codificación (NARIQ y WickTrim) a dos presupuestos de bits (2 y 1,6), más dos variantes tras un paso de "heal". Cada build se compara con la cuantización estándar equivalente (STOCK-IQ2_XXS o STOCK-IQ1_M) y con un techo Q8 llamado FRAME, que no se almacena porque puede regenerarse desde el modelo base. Los archivos de este repositorio proceden de la forma trellis inicial, anterior a las herramientas actuales de WickTrim, que ya escriben tipos estándar de llama.cpp.

## Capacidades
- Generación de texto conversacional (pipeline text-generation) sobre el modelo base Qwen3.5-4B y su ajuste heretic.
- Codificación y procesamiento de tareas evaluadas en el benchmark "Bob's held-out jobs": correo, ofimática, repositorio y web.
- Funcionamiento local en CPU con el motor Lamplight: WICK-2, WICK-1.6 y NARIQ-2 cargaron y respondieron correctamente en Lamplight commit 2908ea7 (21 de diciembre de 2026).
- Compatibilidad declarada con endpoints (tag endpoints_compatible), siempre que el entorno soporte los tipos Lamplight.
- Capacidades adicionales del modelo base (tool calling, agentes, multilingüismo, visión) no disponibles en la información proporcionada.

## Casos de uso
- Investigación en cuantización extrema: reproducir y auditar los resultados de WickTrim comparando WICK/NARIQ a 2 y 1,6 bits frente a IQ2_XXS, IQ1_M y el techo Q8, con checksums en keep-sha256.txt.
- Evaluación de motores alternativos: validar el motor Lamplight frente a llama.cpp en un mismo modelo base, midiendo cargas, respuestas y consumo en CPU.
- Despliegue en entornos sin GPU: los builds a ~1,6-2 bits caben en repositorio de 8,9 GB para todo el conjunto, lo que permite ejecutar un modelo de 4B en CPU en condiciones de memoria muy reducidas.
- Automatización de tareas de correo y ofimática en local: las cuatro familias de tareas de "Bob's held-out jobs" (mail, office, repo, web) definen un uso concreto de asistencia offline sin enviar datos a la nube.
- Docencia y experimentación con formatos de pesos: los tipos trellis y de Lamplight sirven para estudiar alternativas a los tipos GGUF convencionales.
- Referencia de trazabilidad: el repositorio documenta fechas exactas de anuncio, subida y apertura, útil para citar el experimento en publicaciones técnicas.
- No es adecuado para producción: la model card lo indica explícitamente ("kept so the results can be checked, not for everyday use").

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que los seis archivos se puntuaron sobre "Bob's held-out jobs" (mail, office, repo, web), pero no incluye cifras. Como datos de funcionamiento verificables solo consta que WICK-2, WICK-1.6 y NARIQ-2 cargaron y respondieron correctamente en Lamplight commit 2908ea7 (21 de diciembre de 2026) sobre CPU; los otros tres archivos y la ejecución en GPU no se habían probado.

## Requisitos de hardware
- VRAM estimada: no disponible en la documentación. El repositorio completo ocupa 8,9 GB para seis archivos, de modo que cada archivo es necesariamente menor; no se debe inferir el tamaño de cada peso a partir del recuento de parámetros sin verificar.
- GPU sugeridas: no disponibles; la model card solo menciona que el experimento de cuantización se ejecutó en un pod con L40S, lo cual no implica requisitos de inferencia.
- Ejecución en consumer GPU: no confirmada; las pruebas de carga se hicieron en CPU.
- Opciones de despliegue: exclusivamente Lamplight (motor basado en llama.cpp de MouseWurX). No funcionan llama.cpp estándar, LM Studio, Ollama ni otras aplicaciones basadas en llama.cpp.
- Latencia y throughput: no disponibles.
- Formato: GGUF con tipos propios; las nuevas builds de WickTrim sí usarán tipos estándar de llama.cpp, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits/peso | Licencia | Ejecutable en llama.cpp |
|---|---|---|---|---|---|
| MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF | 4B aprox. (base) | no disponible | ~1,6 y ~2 | Apache 2.0 (según model card) | No, solo Lamplight |
| tvall43/Qwen3.5-4B-heretic | 4B aprox. | no disponible | formato original | no disponible | no disponible |
| Qwen/Qwen3.5-4B | 4B | no disponible | 16 (BF16) y quants estándar | Apache 2.0 (según la model card de este repo) | Sí, mediante GGUF estándar |
| STOCK-IQ2_XXS / STOCK-IQ1_M (no almacenados aquí) | 4B aprox. | no disponible | 2 y 1,6 | Apache 2.0 | Sí |

## Limitaciones y advertencias
- Incompatibilidad total con llama.cpp estándar, LM Studio, Ollama y demás aplicaciones basadas en llama.cpp: los tensores usan tipos exclusivos de Lamplight y serán rechazados o reportados como tipo desconocido.
- Archivos de investigación, no de producción: la propia model card recomienda no usarlos en el día a día.
- Solo tres de los seis archivos están verificados (WICK-2, WICK-1.6, NARIQ-2) y únicamente en CPU; NARIQ-1.6, HEAL-WICK-2 y HEAL-WICK-1.6, así como la ejecución en GPU, no se han probado.
- Construidos con la forma trellis anterior (2 de diciembre de 2026); las herramientas actuales de WickTrim escriben tipos estándar, por lo que no reproducen exactamente estos archivos.
- Riesgo de alucinación: no evaluado; la cuantización a ~2 bits y ~1,6 bits por peso puede degradar la calidad, y no se aportan cifras para valorarlo.
- Licencia: la ficha de Hugging Face indica "no disponible" mientras que la model card muestra Apache 2.0; conviene confirmar la licencia del base_model (tvall43/Qwen3.5-4B-heretic) antes de cualquier uso comercial.
- Idiomas y longitud de contexto: no disponibles; no se debe asumir el contexto de Qwen3.5-4B sin verificar.
- El alcance del recuento de parámetros no está verificado; no se debe deducir tamaño de pesos ni VRAM a partir de él.
- Sesgos conocidos: no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF
- Modelo base: https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Anuncio de Qwen: https://x.com/Alibaba_Qwen/status/2028460046510965160
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper de Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Código de WickTrim: https://github.com/MouseWurX/WickTrim
- Motor Lamplight: https://github.com/MouseWurX/lamplight
- Herramienta Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor: https://huggingface.co/MouseWurX
- Historial de subidas del modelo base: https://huggingface.co/tvall43/Qwen3.5-4B-heretic/commits/main
- Historial de subidas de este repo: https://huggingface.co/MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF/commits/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
