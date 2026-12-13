# Mincofficial/Minico-M2-1.7B-MLX-4bit

## Resumen

Minico M2 1.7B es un modelo de lenguaje de 1.728.801.536 parámetros (1,7B) especializado en razonamiento, desarrollado por Mincofficial mediante ajuste fino (fine-tuning) sobre LFM3-1.7B de Liquid AI. Su característica principal es que razona antes de responder y permite al usuario controlar la longitud del razonamiento mediante un parámetro de esfuerzo (`low`, `high` o `max`). Esta ficha cubre la build MLX de 4 bits, pensada para Apple Silicon.

El repositorio documentado aquí es una cuantización de 4 bits (group size 64) del modelo base Minicofficial/Minico-M2-1.7B, convertida con mlx_lm 0.32.2 y soporte para LFM3. Ocupa 0,99 GB en disco y está pensada para ejecutarse en Macs con chip de la serie M mediante mlx-vlm o mlx-lm. La arquitectura subyacente es LFM3, una arquitectura nueva que requiere runtimes MLX actualizados.

La relevancia de este modelo radica en su enfoque de razonamiento configurable en un tamaño muy reducido, lo que permite desplegarlo en hardware de consumo. Según la model card, el modelo base obtiene resultados en 8 benchmarks comparable a LFM3-1.7B (75,4 frente a 73,4 de media, dentro del margen de error), con un ahorro del 22% en tokens. La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer; arquitectura propia de Liquid AI) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64), 8-bit (group size 64), bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | safetensors (MLX), cuantizacion 4-bit |

## Arquitectura y entrenamiento

El modelo se basa en LFM3, la arquitectura de Liquid AI empleada en LFM3-1.7B, sobre la que Mincofficial aplica un ajuste fino orientado a razonamiento. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el control del esfuerzo de razonamiento: el prompt de sistema abre una etiqueta think y el razonamiento termina con el cierre de dicha etiqueta antes de la respuesta final, con tres niveles de esfuerzo (`low`, `high` por defecto, `max`).

La model card indica que el modelo base M2 puntua 2 puntos por encima de LFM3-1.7B de media (75,4 frente a 73,4 en 8 benchmarks), aunque el intervalo de confianza del 95% (−0,3 a +4,3) incluye el cero, por lo que el autor reconoce que el rendimiento global es equivalente, no demostrablemente superior. En una ejecucion separada con respuestas limitadas a 16k tokens (8k en el resto), la mejora es de +4,7 puntos (68,5 frente a 63,8; IC 95% +2,2 a +7,5). El autor tambien senala que parte de la mejora puede atribuirse al prompt de esfuerzo de una linea, ya que LFM3-1.7B con ese mismo prompt obtiene resultados similares.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento configurable (`low`, `high`, `max`).
- Razonamiento matematico (evaluado en MATH-500 y AIME).
- Generacion de codigo (evaluado en HumanEval+ y LiveCodeBench).
- Seguimiento de instrucciones (evaluado en IFEval e IFBench).
- Conocimiento general y razonamiento experto (evaluado en MMLU-Pro y GPQA).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de MATH-500 o AIME con el nivel de esfuerzo `max`, permitiendo hasta 16k-32k tokens nuevos para respuestas largas. Es adecuado para entornos donde no se quiere enviar datos a la nube, ejecutandose en un Mac con Apple Silicon.
- Generacion de codigo en estaciones de trabajo Apple: con soporte de LiveCodeBench y HumanEval+, puede usarse como asistente de programacion offline en Macs, con la build de 4 bits ocupando menos de 1 GB de disco y 1,13 GB de memoria pico.
- Prototipado rapido de agentes de razonamiento: el parametro `reasoning_effort` permite ajustar el coste computacional segun la tarea, usando `low` para consultas simples y `max` para problemas complejos, lo que facilita experimentar con presupuestos de tokens variables.
- Evaluacion y benchmarking de tecnicas de razonamiento: investigadores pueden comparar el efecto del prompt de esfuerzo frente al ajuste fino, replicando el analisis de la model card sobre ahorro de tokens (0,854x por prompt, 0,915x adicional por entrenamiento).
- Educacion y tutoria offline: el modelo puede explicar paso a paso problemas de matematicas y logica en un portatil sin conexion, mostrando su cadena de razonamiento entre las etiquetas think.
- Procesamiento de texto en dispositivos con recursos limitados: con 0,99 GB en 4 bits y unos 110 tokens/s en un MacBook Air M5, es viable para tareas de generacion de texto en tiempo real en hardware de consumo.

## Benchmarks y rendimiento

La model card reporta resultados del modelo base M2 (no de estas builds MLX) en 8 benchmarks: AIME, GPQA, HumanEval+, IFBench, IFEval, LiveCodeBench, MATH-500 y MMLU-Pro. La media es de 75,4 frente a 73,4 de LFM3-1.7B, con un IC del 95% de −0,3 a +4,3. En la ejecucion con limite de 16k/8k tokens, la media es 68,5 frente a 63,8 (+4,7; IC 95% +2,2 a +7,5). No se desglosan los resultados por benchmark en la informacion disponible; el autor remite a la model card principal para el detalle completo, incluyendo MATH-500 y MMLU-Pro, donde M2 puntua por debajo.

| Metrica | Minico M2 1.7B | LFM3-1.7B | Diferencia | IC 95% |
|---|---|---|---|---|
| Media en 8 benchmarks | 75,4 | 73,4 | +2,0 | −0,3 a +4,3 |
| Media con limite 16k/8k tokens | 68,5 | 63,8 | +4,7 | +2,2 a +7,5 |
| Uso de tokens (relativo) | 0,854x (prompt) y 0,915x (entrenamiento) | 1,0x | −22% | no disponible |

Rendimiento de inferencia en un MacBook Air M5 (32 GB, sin ventilador, conectado a corriente), con respuestas cortas (155-239 tokens nuevos) y mlx_lm:

| Build | Tokens/s | Memoria pico |
|---|---|---|
| 4-bit | ~110 | 1,13 GB |
| 8-bit | ~62 | 1,99 GB |
| bf16 | ~33 | 3,48 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,13 GB pico para la build 4-bit, 1,99 GB para 8-bit y 3,48 GB para bf16.
- GPU recomendadas: chips Apple Silicon de la serie M (el autor probo en un MacBook Air M5 con 32 GB). No hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no hay datos de compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-vlm 0.8.4 (incluye LFM3 y ejecuta estas builds directamente) o mlx-lm 0.32.2 con soporte LFM3 anadido (model file del pull request #2016). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 110 tokens/s en 4-bit con respuestas cortas; el rendimiento puede degradarse en respuestas largas en equipos sin ventilador por calentamiento.
- Parametros de muestreo recomendados: temperatura 0,6, top_p 0,95, min_p 0,05; reservar 16k-32k tokens nuevos para matematicas y codigo dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B (este) | 1,7B | no disponible | 75,4 media en 8 benchmarks (base) | LFM Open License v1.0 (uso comercial restringido a <10M USD de ingresos) | Hugging Face (MLX 4-bit, 8-bit, bf16) |
| LFM3-1.7B (Liquid AI) | 1,7B | no disponible | 73,4 media en 8 benchmarks | LFM Open License v1.0 | Hugging Face |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con LFM3-1.7B, el modelo base del que deriva. No se proporcionan datos de otros modelos de tamano similar.

## Limitaciones y advertencias

- La mejora de rendimiento frente a LFM3-1.7B no es estadisticamente concluyente en la media global (IC 95% incluye el cero); el autor lo reconoce explicitamente.
- Parte de la mejora en eficiencia de tokens proviene del prompt de esfuerzo y no del entrenamiento (15 de los 22 puntos de ahorro).
- Los benchmarks se realizaron con el modelo a plena precision; las builds MLX (incluida esta de 4 bits) no formaron parte de la evaluacion.
- La cuantizacion a 4 bits puede degradar la calidad respecto a bf16; no se aportan mediciones de esta degradacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de este tamano.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se confirma soporte multilingue.
- Restriccion de licencia: empresas con 10 millones de dolares o mas de ingresos anuales no pueden usarlo comercialmente.
- Obligacion de compartir: si se redistribuye el modelo, hay que incluir `LICENSE` y los avisos de `MODIFICATIONS.md`.
- Requiere un runtime MLX con soporte LFM3; mlx-lm 0.32.2 sin el parche del pull request #2016 no lo ejecuta.
- En equipos sin ventilador, las respuestas largas pueden ralentizarse por calentamiento.

## Enlaces

- Repositorio Hugging Face (esta build): https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Build MLX 8-bit: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-8bit
- Build MLX bf16: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-bf16
- Pull request de mlx-lm con soporte LFM3: #2016 (referenciado en la model card)
- mlx-vlm 0.8.4 (PyPI): runtime con soporte LFM3
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio
