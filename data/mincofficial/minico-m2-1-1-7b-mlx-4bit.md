# Mincofficial/Minico-M2.1-1.7B-MLX-4bit

## Resumen

Minico M2.1 es un modelo de razonamiento de 1,7B parámetros desarrollado por Mincofficial, derivado de Minico M2 y, en última instancia, del LFM3-1.7B de Liquid AI. Su característica diferencial es la gestión explícita del presupuesto de razonamiento: el modelo lleva cuenta del tiempo de "pensamiento" y cierra la respuesta cuando agota el límite configurado, con tres niveles seleccionables (`low`, `medium`, `high`).

Este repositorio concreto es una cuantización de 4 bits en MLX, el framework de Apple para ejecución local en silicio de Apple. Los pesos ocupan 0,99 GB, lo que permite ejecutar el modelo en portátiles Mac con poca memoria unificada. La cuantización usa group size 64 sin código Python asociado: MLX no emplea los ficheros de modelado de Liquid AI.

Según la model card, en su ajuste por defecto (`medium`) M2.1 iguala aproximadamente el rendimiento de LFM3-1.7B (72,2 frente a 73,4) usando un 42 % menos de tokens, y con respuestas limitadas a 16k tokens obtiene 7 puntos más (70,7 frente a 63,8) con un 24 % menos de tokens. Los resultados citados corresponden al modelo en precisión completa, no a esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Liquid AI LFM3-1.7B (familia `lfm3`); detalles internos no disponibles |
| Parametros totales | 1.7B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona presupuestos de respuesta de 16k y 32k tokens) |
| Tipos de cuantizacion | 4-bit con group size 64 (este repo); también existen builds 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`other`, `lfm1.0`) |
| Formato de pesos | safetensors (MLX), 0.99 GB en este repo |
| Libreria / runtime | MLX (`mlx-vlm==0.8.4`) |
| Repo base | Mincofficial/Minico-M2.1-1.7B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna del modelo. La model card indica que Minico M2.1 se construye a partir de Minico M2, que a su vez es un ajuste fino de LFM3-1.7B de Liquid AI. El repo está etiquetado con la arquitectura `lfm3`, lo que sugiere que hereda la estructura de la familia LFM3, aunque no se especifica si es un transformer con atención lineal, híbrido o de otro tipo. Tampoco se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación descrita es la gestión del presupuesto de razonamiento: el modelo registra cuánto tiempo lleva pensando y termina la respuesta dentro del límite configurado por el usuario. Los niveles (`low`, `medium`, `high`) renombran los de M2 (`low`, `high`, `max`), de modo que el `high` actual equivale al `max` anterior; `max` sigue siendo aceptado como alias. La model card no documenta a qué valor numérico de tokens equivale cada nivel.

## Capacidades

- Generación de texto con razonamiento explícito previo a la respuesta.
- Presupuesto de razonamiento controlable (`low`, `medium`, `high`), con cierre garantizado del razonamiento dentro del límite.
- Reducción del gasto de tokens: la model card reporta un 42 % menos de tokens que LFM3-1.7B a rendimiento comparable en el ajuste `medium`.
- Razonamiento matemático (el ejemplo oficial es contar números primos por debajo de 100).
- Generación conversacional (`conversational` en los tags del repo).
- Ejecución local en Apple silicon mediante MLX y `mlx-vlm`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no indicados).
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de razonamiento en local en Mac: el modelo se ejecuta con `mlx-vlm` sobre memoria unificada y ocupa 0,99 GB en 4-bit, por lo que cabe en portátiles de 8 GB o menos; útil para tareas de razonamiento sin conexión.
- Razonamiento con coste acotado: el ajuste `low` o `medium` permite limitar el gasto de tokens en tareas de clasificación o resolución de problemas sencillos donde no conviene un razonamiento largo.
- Aplicaciones cifradas o sin red: la inferencia en silicio de Apple evita enviar datos a servidores externos, adecuado para prototipos que procesan texto sensible.
- Generación de explicaciones paso a paso: el modo de razonamiento produce cadenas de pensamiento explícitas antes de la respuesta final, útil en entornos de desarrollo y depuración.
- Educación y aprendizaje interactivo: un modelo de 1,7B que razona y cuenta su propio tiempo de pensamiento encaja en demostraciones de cómo funcionan los modelos con modelos de razonamiento acotado.
- Prototipado rápido de aplicaciones de chat: la API de generación de `mlx_vlm` con parámetros de muestreo (`temperature`, `top-p`, `min-p`) facilita integrarlo en scripts de prueba sin infraestructura de GPU.
- Evaluación comparativa de modelos pequeños: sirve como referencia local para medir la relación entre presupuesto de razonamiento y calidad de respuesta en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados son del modelo en precisión completa, no de esta cuantización de 4 bits. El benchmark empleado no se identifica en la información disponible.

| Modelo | Ajuste | Puntuación | Tokens | Notas |
|---|---|---|---|---|
| Minico M2.1 | medium (por defecto) | 72.2 | 5,070 | ~42 % menos tokens que LFM3-1.7B |
| Minico M2.1 | high | 75.2 | no disponible | Equivale al `max` de M2 |
| Minico M2.1 | medium, límite 16k | 70.7 | no disponible | 24 % menos tokens que LFM3-1.7B; +7 puntos |
| LFM3-1.7B | no disponible | 73.4 | no disponible | Base del modelo |
| LFM3-1.7B | límite 16k | 63.8 | no disponible | — |
| Minico M2 | 32k de límite | 75.5 | 6,931 | — |
| MiniCPM5-2B | 32k de límite | 75.8 | 8,705 | — |

No se indican resultados de MMLU, HumanEval o GSM8K en la información proporcionada.

## Requisitos de hardware

- Este repo (MLX 4-bit, group size 64): 0,99 GB de pesos; VRAM/memoria unificada estimada ~1,5-2 GB contando caché KV y overhead (estimación propia, no figura en la model card).
- Builds alternativos del mismo modelo: 8-bit 1,86 GB y bf16 3,48 GB.
- Hardware objetivo: Apple silicon (MLX no funciona en GPU NVIDIA).
- GPUs AMD/NVIDIA: no soportadas por este repo; requerirías otros formatos (GGUF/safetensors estándar), no disponibles aquí.
- Memoria mínima razonable: Mac con 8 GB de memoria unificada para el build 4-bit; 16 GB recomendable para 8-bit o bf16.
- Despliegue: `mlx-vlm==0.8.4` mediante `python -m mlx_vlm.generate`. `mlx-lm` 0.32.2 no incorpora todavía LFM3.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este repo.
- Precisión de rendimiento (latencia/throughput): no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (misma prueba citada) | Tokens | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Minico M2.1 (4-bit MLX) | 1.7B | no disponible | 72.2 (medium) / 75.2 (high) | 5,070 | LFM Open License v1.0 | MLX |
| LFM3-1.7B | 1.7B | no disponible | 73.4 (default) / 63.8 (límite 16k) | no disponible | LFM Open License v1.0 | Librerías de Liquid AI |
| Minico M2 | 1.7B | no disponible | 75.5 (hasta 32k) | 6,931 | no disponible | MLX (builds existentes) |
| MiniCPM5-2B | 2B | no disponible | 75.8 (hasta 32k) | 8,705 | no disponible | no disponible |

La comparación se basa únicamente en la prueba citada en la model card; no se dispone de datos de otros benchmarks ni de longitud de contexto que permitan una comparación más completa.

## Limitaciones y advertencias

- Restricción comercial: la LFM Open License v1.0 impide el uso comercial a empresas con 10 millones de dólares o más de ingresos anuales. Revisar `LICENSE` y `MODIFICATIONS.md` antes de cualquier despliegue.
- Obligación de atribución: al redistribuir el modelo hay que incluir `LICENSE` y los avisos de `MODIFICATIONS.md`; es un derivado de LFM3-1.7B de Liquid AI vía Minico M2 y M2.1.
- Calidad por debajo del modelo completo: los benchmarks publicados corresponden al modelo en precisión completa; esta cuantización de 4 bits puede degradar el rendimiento respecto a bf16.
- Presupuesto de razonamiento: con respuestas permitidas hasta 32k tokens, M2 (75.5) y MiniCPM5-2B (75.8) superan el ajuste por defecto de M2.1 (72.2); el ahorro de tokens tiene contrapartida en calidad.
- Limitación de plataforma: el repo solo funciona en Apple silicon con MLX; no hay pesos GGUF ni soporte en llama.cpp, vLLM, Ollama o TGI.
- Compatibilidad de librerías: requiere `mlx-vlm==0.8.4`; `mlx-lm` 0.32.2 no incluye LFM3.
- Idiomas soportados y contexto máximo: no documentados, lo que impide garantizar un comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card.
- Modelo con 0 descargas y 0 likes en Hugging Face: poca validación comunitaria y documentación escasa.
- Los resultados de la model card no están verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-4bit
- Repo principal, pesos completos: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Build MLX 8-bit: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-8bit
- Build MLX bf16: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-MLX-bf16
- Modelo anterior, Minico M2: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Modelo base, LFM3-1.7B de Liquid AI: no se proporciona enlace directo en la información disponible
- Licencia: fichero `LICENSE` del repositorio (LFM Open License v1.0)
- Webs, papers, demos u otros repositorios: no disponibles en la información proporcionada
