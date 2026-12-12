# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por el usuario donedynamics para eliminar los rechazos (abliterated/uncensored) y optimizada para ejecutarse en Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, y una ventana de contexto de 1.048.576 tokens. Esta edición concreta es text-only (sin visión) y está pensada exclusivamente para inferencia en hardware de Apple mediante la librería MLX.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un MoE de gran contexto, una edición que anula el comportamiento de rechazo del modelo original (0 rechazos de 100 en el test harmful_behaviors, frente a ~90 del modelo stock) y un pipeline de cuantización medido con presupuesto de deriva de perplejidad. Además incluye la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, que eleva el rendimiento de decodificación de 113,9 a 191,2 tok/s en un M3 Ultra.

El modelo se distribuye con licencia Apache 2.0, pesa 60 GB en disco y requiere una versión parcheada de mlx-lm (rama qwen4-moe) porque la arquitectura qwen4_moe aún no está en la release estable. Está claramente orientado a usuarios con equipos Apple de memoria unificada alta, no a despliegues en GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabeza MTP y mezcladores de hiperconexión entre 4 flujos residuales |
| Parametros totales | 56.376.690.595 (56,4B segun safetensors; 35B nominales por el modelo base) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8,5 bits por peso); existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla idiomas; los tests de sanidad incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (repo de 119 GB; 60 GB en disco para el build 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de 3B. Una particularidad arquitectónica destacable es el uso de mezcladores de hiperconexión que combinan cuatro flujos residuales; según la model card, estos módulos son especialmente sensibles a la cuantización agresiva y concentran gran parte del daño de perplejidad en 4 bits. El modelo incorpora además una cabeza de predicción multi-token (MTP) de una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que actúa como borrador para decodificación especulativa.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO): no disponible. La edición de donedynamics consiste en una ablación de rechazos: se leyeron las direcciones de rechazo del modelo stock, se buscó la intensidad de edición contra un presupuesto de deriva medido y se verificó el resultado en cada precisión con thinking activado y desactivado. La receta de cuantización 8-bit es uniforme y, según el autor, ya iguala a bf16 en perplejidad (9,042 frente a 9,069 de bf16, diferencia dentro del error estándar de ±0,154).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento en modo thinking (la plantilla de chat razona por defecto; se puede desactivar con enable_thinking=False).
- Generación de código y salida estructurada en JSON (verificado en los tests de sanidad del autor).
- Aritmética básica y tareas de instrucciones (verificadas por substring en los tests de sanidad).
- Capacidades multilingües parciales: los tests de sanidad incluyen prompts en turco y ruso, aunque no se documenta la lista completa de idiomas.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación aceptando borradores verificados en una sola pasada.
- Sin soporte de visión: es una build text-only; el autor remite a la versión VL hermana para imágenes.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada y responder preguntas sobre ellos sin troceado.
- Asistencia conversacional sin filtros: la edición elimina los rechazos (0/100 en harmful_behaviors), lo que la hace adecuada para investigación sobre alineación, red teaming controlado o entornos creativos donde el modelo stock bloquearía respuestas legítimas.
- Generación de código en local sobre Apple Silicon: la build 8-bit corre en un M3 Ultra con 61,6 GB de memoria pico a 16K de contexto, lo que permite usarla como copiloto privado sin enviar código a la nube.
- Investigación en decodificación especulativa: la inclusión de la cabeza MTP y las métricas de aceptación publicadas permiten estudiar el impacto de la decodificación especulativa en MoE sobre hardware Apple.
- Evaluación de cuantización: el autor publica perplejidad, velocidad y memoria de los builds 4/6/8-bit y bf16, lo que convierte este modelo en un banco de pruebas para estudiar el compromiso precisión-rendimiento en MLX.
- Prototipado de agentes locales: el contexto largo y el modo thinking permiten cadenas de razonamiento multi-paso en un equipo de sobremesa, útil para automatizaciones personales o pruebas de concepto de agentes.
- Análisis multilingüe ligero: los tests de sanidad en turco y ruso sugieren uso para tareas de traducción o comprensión en esos idiomas, aunque sin garantías documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de perplejidad, velocidad y memoria medidas en un Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6-bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8-bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

La perplejidad de referencia bf16 de la familia es 9,069 ± 0,154 (64 muestras fijas × 512 tokens). Con MTP activado, la decodificación alcanza 191,2 tok/s frente a 113,9 tok/s sin MTP (M3 Ultra, oMLX, prompt de 4K, thinking off). El test de rechazos harmful_behaviors da 0/100 rechazos frente a ~90/100 del modelo stock. Son mediciones de una sola ejecución en una máquina, según advierte el propio autor.

## Requisitos de hardware

- VRAM/memoria unificada: 61,6 GB de memoria pico a 16K de contexto para el build 8-bit; 38,3 GB para el 4-bit y 113,6 GB para bf16.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). El autor midió en un Mac Studio con M3 Ultra y 512 GB; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada suficiente; el build 8-bit necesita más de 60 GB, por lo que no cabe en un Mac de 32 o 64 GB con holgura. El build 4-bit (38,3 GB) es la opción para equipos de 64 GB.
- Opciones de despliegue: mlx-lm (rama qwen4-moe, commit 7b35ab5, con trust_remote_code) y oMLX (brew install jundot/omlx/omlx) para aprovechar MTP. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,3 tok/s de decodificación (47,5 tok/s a 16K) y 2597,7 tok/s de prefill a 16K en M3 Ultra; con MTP, hasta 191,2 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | MLX safetensors | Abliterated, MTP, solo Apple Silicon |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | safetensors | Rechaza ~90/100 en harmful_behaviors; sin edición |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit (mismo autor) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | MLX safetensors | 35,7 GB, 61,4 tok/s, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 (mismo autor) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | MLX safetensors | 111,1 GB, 46,9 tok/s, referencia de calidad |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas (MMLU, HumanEval) con alternativas de otros fabricantes; la comparación se limita a las métricas publicadas por el autor.

## Limitaciones y advertencias

- La edición elimina los rechazos de seguridad: el modelo responderá a peticiones que el modelo stock bloquearía. Esto implica riesgo real de generar contenido dañino y responsabilidad legal para quien lo despliegue; requiere mitigaciones externas (filtros, moderación, políticas de uso).
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; como todo LLM, puede inventar datos, especialmente en contextos muy largos.
- Soporte de software frágil: la arquitectura qwen4_moe no está en la release estable de mlx-lm; hay que instalar una rama concreta de un PR abierto, lo que puede romperse con actualizaciones.
- El tokenizador es código remoto (trust_remote_code), lo que añade una superficie de riesgo de ejecución de código no auditado.
- Solo Apple Silicon: no hay soporte para CUDA ni ROCm documentado, lo que limita su uso en clústeres convencionales.
- Sin visión: es text-only; las tareas de imagen requieren la versión VL hermana.
- Idiomas no documentados: no hay lista oficial de idiomas soportados; los tests de sanidad solo cubren turco y ruso de forma superficial.
- El modo thinking está activado por defecto en la plantilla de chat; con max_tokens bajos puede devolver solo razonamiento sin respuesta final.
- Las métricas de rendimiento provienen de una sola máquina y ejecuciones únicas; no constituyen un benchmark reproducible.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza uncensored puede entrar en conflicto con las políticas de uso de plataformas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Pull request de mlx-lm para qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
