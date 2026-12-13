# Mincofficial/Minico-M2-1.7B-MLX-bf16

## Resumen

Minico M2 (1.7B) es un modelo de razonamiento de 1.728.801.536 parametros desarrollado por Mincofficial, obtenido mediante fine-tuning de LFM3-1.7B de Liquid AI. Su caracteristica principal es un mecanismo de "pensamiento" configurable: el usuario elige cuanto razona el modelo antes de responder mediante el parametro `reasoning_effort`, con tres niveles (`low`, `high` por defecto y `max`). El modelo genera primero un bloque de razonamiento delimitado por etiquetas think y despues la respuesta final.

Esta ficha concreta corresponde al build MLX en bf16, pensado para ejecucion en Apple silicon. El repositorio incluye unicamente los pesos convertidos con mlx_lm 0.32.2 y la plantilla de chat (`chat_template.jinja`), sin codigo Python de modelado, ya que MLX no utiliza los ficheros de modelado de Liquid AI. Existen tambien builds cuantizados en 4 bits (0,99 GB) y 8 bits (1,86 GB) publicados por el mismo autor.

El modelo es relevante por su tamano reducido (1,7B) combinado con razonamiento explicito y un consumo de tokens inferior al de su modelo base, lo que lo hace adecuado para inferencia local en portatiles Apple. La licencia LFM Open License v1.0 impone restricciones relevantes para uso comercial en empresas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (arquitectura propia de Liquid AI, soportada por mlx-vlm y mlx-lm con parche) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo), 4-bit group size 64 (0,99 GB), 8-bit group size 64 (1,86 GB) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", licencia_name: lfm1.0) |
| Formato de pesos | safetensors (MLX), bf16 sin cuantizar; tamano del repo 3,5 GB (3,48 GB decimales) |

## Arquitectura y entrenamiento

El modelo se basa en LFM3-1.7B de Liquid AI, una arquitectura que el autor describe como nueva y que requiere runtimes MLX actualizados: mlx-vlm 0.8.4 la incluye de serie, mientras que mlx-lm 0.32.2 no la soporta sin aplicar el parche del pull request #2016. Minico M2 se obtiene por fine-tuning sobre ese modelo base, con el objetivo de anadir razonamiento configurable y reducir el consumo de tokens.

El entrenamiento incorpora un prompt de una linea que controla el esfuerzo de razonamiento (`low`, `high`, `max`). Segun la model card, parte de la mejora observada respecto a LFM3-1.7B procede de ese prompt y no solo del fine-tuning: al aplicar el mismo prompt al modelo base, este obtiene resultados practicamente identicos. De los 22 puntos de ahorro de tokens declarados, 15 provienen solo del prompt (factor 0,854x) y el resto del entrenamiento de M2 (0,915x adicional). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con razonamiento explicito previo a la respuesta (etiquetas think).
- Razonamiento configurable en tres niveles de esfuerzo: `low`, `high` (por defecto) y `max`.
- Razonamiento matematico: la model card cita MATH-500 y AIME entre los benchmarks evaluados.
- Generacion de codigo: evaluado en HumanEval+ y LiveCodeBench.
- Conocimiento general y profesional: evaluado en MMLU-Pro y GPQA.
- Seguimiento de instrucciones: evaluado en IFEval e IFBench.
- Inferencia local en Apple silicon mediante MLX, con builds en 4, 8 y 16 bits.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada (el runtime mlx-vlm lo ejecuta, pero no se declaran capacidades multimodales).

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de MATH-500 o AIME con `reasoning_effort` en `high` o `max`, permitiendo entre 16k y 32k tokens nuevos para cadenas de razonamiento largas. Es adecuado para entornos sin conexion en portatiles Apple.
- Generacion de codigo en estaciones de trabajo macOS: con el build de 8 bits (1,86 GB) se puede integrar en editores o scripts de automatizacion locales para completar funciones y resolver tareas de LiveCodeBench sin depender de la nube.
- Prototipado de asistentes conversacionales: la plantilla de chat incluida y el control de esfuerzo permiten ajustar el coste computacional segun la dificultad de la consulta, usando `low` para respuestas rapidas y `max` para consultas complejas.
- Evaluacion de tecnicas de razonamiento eficiente: investigadores pueden comparar el consumo de tokens de M2 frente a LFM3-1.7B con el mismo prompt, ya que la model card documenta ambos escenarios (75,4 frente a 73,4 de media, y 68,5 frente a 63,8 con respuestas limitadas a 16k tokens).
- Despliegue en MacBook Air sin ventilador: con el build de 4 bits se alcanzan aproximadamente 110 tokens/s y un pico de memoria de 1,13 GB, lo que permite ejecutar el modelo en segundo plano en un equipo de 32 GB mientras se trabaja en otras tareas.
- Seguimiento de instrucciones en pipelines locales: el modelo esta evaluado en IFEval e IFBench, por lo que puede usarse para tareas de transformacion de texto y cumplimiento de formatos en scripts de automatizacion ejecutados en Apple silicon.
- Educacion y experimentacion con modelos pequenos: al ser un modelo de 1,7B con pesos abiertos y builds cuantizados, es util para docencia sobre razonamiento en modelos pequenos y para experimentar con `reasoning_effort` sin grandes requisitos de hardware.

## Benchmarks y rendimiento

La model card proporciona resultados agregados sobre 8 benchmarks (AIME, GPQA, HumanEval+, IFBench, IFEval, LiveCodeBench, MATH-500 y MMLU-Pro), pero no desglosa las puntuaciones por benchmark. Los datos disponibles son:

| Metrica | Minico M2 | LFM3-1.7B | Diferencia | Intervalo de confianza 95% |
|---|---|---|---|---|
| Media en 8 benchmarks | 75,4 | 73,4 | +2,0 | -0,3 a +4,3 |
| Media con respuestas limitadas (16k en MATH-500, LiveCodeBench, AIME y GPQA; 8k en el resto) | 68,5 | 63,8 | +4,7 | +2,2 a +7,5 |
| Consumo relativo de tokens | 0,915x | 1,0x | -8,5% | no disponible |
| Consumo relativo de tokens solo con el prompt de esfuerzo | 0,854x | 1,0x | -14,6% | no disponible |

El autor advierte que la diferencia media de +2,0 puntos queda dentro del margen de error, por lo que el modelo se considera en paridad con LFM3-1.7B, no demostradamente superior. La mejora de +4,7 puntos con respuestas limitadas en longitud es la mas solida. Las pruebas se realizaron con el modelo en precision completa; los builds MLX no formaron parte de la evaluacion. El desglose completo por benchmark esta en el repositorio principal.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 0,99 GB para el build de 4 bits, 1,86 GB para 8 bits y 3,48 GB para bf16 (tamanos decimales de pesos; el pico medido en inferencia fue de 1,13 GB en 4 bits, 1,99 GB en 8 bits y 3,48 GB en bf16).
- Hardware objetivo: Apple silicon. Las mediciones se hicieron en un MacBook Air M5 con 32 GB de memoria unificada y sin ventilador.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el repositorio esta empaquetado para MLX y no se documenta soporte CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac Apple silicon con al menos 8 GB de memoria unificada para el build de 4 bits; no se documenta compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-vlm 0.8.4 (recomendado, incluye LFM3) y mlx-lm 0.32.2 con el parche del pull request #2016. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en MacBook Air M5 (32 GB, enchufado, respuestas cortas de 155 a 239 tokens nuevos): aproximadamente 110 tokens/s con 4 bits, 62 tokens/s con 8 bits y 33 tokens/s con bf16. En respuestas largas el rendimiento puede degradarse al calentarse el equipo sin ventilador.
- Parametros de muestreo recomendados: temperatura 0,6, top_p 0,95, min_p 0,05; reservar entre 16k y 32k tokens nuevos para matematicas y codigo dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento configurable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B (este) | 1,73B | no disponible | Si (low/high/max) | LFM Open License v1.0 | Hugging Face, builds MLX 4/8/bf16 |
| LFM3-1.7B (Liquid AI) | 1,7B | no disponible | No documentado en la informacion | LFM Open License v1.0 | Hugging Face |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con LFM3-1.7B, su modelo base: M2 anade el control de esfuerzo de razonamiento y reduce el consumo de tokens, pero en la media agregada de 8 benchmarks no supera de forma estadisticamente significativa a su base. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora media de +2,0 puntos frente a LFM3-1.7B esta dentro del margen de error; el autor no la considera demostrada.
- Parte de la ganancia de precision y de ahorro de tokens se atribuye al prompt de esfuerzo, no al entrenamiento: al aplicar el mismo prompt al modelo base, los resultados son casi identicos.
- Los builds MLX no fueron evaluados; los benchmarks corresponden al modelo en precision completa.
- El modelo requiere runtimes MLX especificos (mlx-vlm 0.8.4 o mlx-lm 0.32.2 con parche); versiones sin soporte LFM3 no podran cargarlo.
- El rendimiento puede degradarse en respuestas largas en equipos sin ventilador por limitacion termica.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de idioma en la informacion proporcionada.
- La licencia LFM Open License v1.0 prohibe el uso comercial a empresas con ingresos anuales iguales o superiores a 10 millones de dolares.
- Al compartir el modelo es obligatorio incluir el fichero `LICENSE` y los avisos de `MODIFICATIONS.md`.
- El repositorio no incluye codigo Python de modelado; solo pesos y plantilla de chat.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio MLX bf16: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-bf16
- Repositorio principal: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Build MLX 4 bits: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-4bit
- Build MLX 8 bits: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-8bit
- Pull request de mlx-lm con soporte LFM3: #2016 (referenciado en la model card, sin URL directa disponible)
- Modelo base LFM3-1.7B de Liquid AI: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
