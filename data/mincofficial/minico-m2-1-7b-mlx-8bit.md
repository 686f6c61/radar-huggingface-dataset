# Mincofficial/Minico-M2-1.7B-MLX-8bit

## Resumen

Minico M2 es un modelo de razonamiento de 1.700 millones de parametros desarrollado por Mincofficial, obtenido mediante fine-tuning del modelo LFM3-1.7B de Liquid AI. Su caracteristica principal es que razona antes de responder y permite al usuario controlar la profundidad de ese razonamiento mediante tres niveles de esfuerzo (`low`, `high` y `max`), con `high` como valor por defecto. La variante descrita aqui es una conversion a formato MLX cuantizada a 8 bits, pensada para ejecucion en Apple Silicon.

El modelo se distribuye unicamente como pesos en formato MLX (safetensors) con plantilla de chat propia, sin codigo Python, ya que MLX no utiliza los ficheros de modelado de Liquid AI. La arquitectura subyacente es LFM3, una arquitectura nueva que requiere runtimes MLX actualizados (mlx-vlm 0.8.4 o mlx-lm con soporte LFM3 anadido). El repositorio ocupa 1,9 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

La relevancia de esta variante es practica: permite ejecutar un modelo de razonamiento de 1,7B en un portatil Apple Silicon con un consumo de memoria de aproximadamente 1,99 GB y velocidades de unos 62 tokens por segundo en un MacBook Air M5, lo que lo situa en el rango de modelos pequenos desplegables en local. La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, segun la model card del modelo base) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (existen builds 4-bit y bf16 en repos separados) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors en formato MLX (sin codigo Python en el repo) |
| Tamano del repositorio | 1,9 GB (1,86 GB en GB decimales) |
| Modelo base | Mincofficial/Minico-M2-1.7B (a su vez fine-tune de LFM3-1.7B de Liquid AI) |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card indica que LFM3 es una arquitectura nueva y que estos pesos son una conversion de los de Minico M2 mediante mlx_lm 0.32.2 con soporte LFM3 anadido. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. El modelo base LFM3-1.7B procede de Liquid AI y M2 se presenta como un fine-tune del mismo orientado a razonamiento.

La innovacion destacable es el control del esfuerzo de razonamiento: la plantilla de chat acepta el parametro `reasoning_effort` con valores `low`, `high` o `max`, que se inyecta en el prompt y modula la longitud del bloque de razonamiento. Segun los resultados reportados por el autor, el prompt de esfuerzo por si solo explica buena parte de la mejora de eficiencia: 15 de los 22 puntos de ahorro de tokens provienen unicamente del prompt (factor 0,854), y el entrenamiento de M2 anade el resto (factor 0,915 adicional). El razonamiento se delimita con etiquetas think en la salida.

## Capacidades

- Generacion de texto conversacional con razonamiento previo a la respuesta.
- Control de profundidad de razonamiento mediante tres niveles de esfuerzo (`low`, `high`, `max`).
- Razonamiento matematico: la model card cita pruebas con MATH-500 y AIME.
- Generacion de codigo: se evalua en HumanEval+ y LiveCodeBench.
- Razonamiento cientifico y de conocimiento: GPQA y MMLU-Pro.
- Seguimiento de instrucciones: IFBench e IFEval.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento con etiquetas think y presupuesto de tokens de pensamiento configurable.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de competicion (AIME, MATH-500) en un portatil Apple Silicon, con el nivel `max` para los casos dificiles y `low` para consultas rapidas, ajustando el coste computacional al problema.
- Generacion de codigo en entornos de desarrollo sin conexion: con HumanEval+ y LiveCodeBench entre sus benchmarks, es adecuado para autocompletar y revisar fragmentos de codigo en un IDE local sin enviar datos a la nube.
- Tutoria educativa con explicaciones razonadas: el bloque de razonamiento permite mostrar al estudiante el proceso intermedio antes de la respuesta final, util en plataformas de aprendizaje.
- Prototipado de agentes de razonamiento en Mac: al ejecutarse con mlx-vlm o mlx-lm, sirve para validar pipelines de razonamiento multi-paso y comparar niveles de esfuerzo antes de escalar a modelos mayores.
- Procesamiento por lotes en local con bajo consumo: con 1,99 GB de memoria en 8 bits y 62 tokens/s en un M5, es viable para tareas de clasificacion, extraccion y respuesta sobre lotes moderados sin GPU dedicada.
- Evaluacion comparativa de eficiencia de razonamiento: su diseno de presupuesto de tokens permite experimentar con el equilibrio entre precision y coste, comparando el mismo modelo con `low`, `high` y `max` sobre el mismo conjunto de pruebas.
- Asistente personal en dispositivos Apple: el build 4-bit (0,99 GB, unos 110 tokens/s) cabe en equipos con memoria unificada modesta y permite un asistente conversacional privado.

## Benchmarks y rendimiento

La model card reporta resultados del modelo en precision completa (no de estos builds MLX). La media sobre 8 benchmarks es de 75,4 frente a 73,4 de LFM3-1.7B, con un intervalo de confianza del 95% de -0,3 a +4,3, lo que situa a M2 a la par del modelo base sin mejora demostrada. En la ejecucion con respuestas limitadas a 16k tokens (8k en el resto), la diferencia es de +4,7 puntos (68,5 frente a 63,8; IC 95% +2,2 a +7,5). El ahorro de tokens es del 22%.

| Benchmark | M2 (media agregada) | LFM3-1.7B |
|---|---|---|
| Media de 8 benchmarks | 75,4 | 73,4 |
| Ejecucion limitada a 16k/8k tokens | 68,5 | 63,8 |

No se han publicado en la informacion disponible los resultados desglosados por benchmark (AIME, GPQA, HumanEval+, IFBench, IFEval, LiveCodeBench, MATH-500, MMLU-Pro); la model card remite al repositorio principal para el detalle completo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,99 GB de pico con el build 8-bit; 1,13 GB con el build 4-bit; 3,48 GB con bf16 (datos medidos en MacBook Air M5 de 32 GB).
- GPU recomendadas: Apple Silicon (M5 y equivalentes) con memoria unificada; no se mencionan GPU NVIDIA ni AMD para estos builds MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas por el runtime MLX.
- Opciones de despliegue: mlx-vlm 0.8.4 (incluye soporte LFM3) o mlx-lm 0.32.2 con el fichero de modelo del pull request #2016.
- Latencia y throughput: unos 110 tokens/s con 4-bit, 62 tokens/s con 8-bit y 33 tokens/s con bf16 en un MacBook Air M5 enchufado, con respuestas cortas (155-239 tokens nuevos). En respuestas largas el rendimiento puede degradarse en equipos sin ventilador por calentamiento.
- Parametros de muestreo recomendados: temperatura 0,6, top_p 0,95, min_p 0,05; reservar 16k-32k tokens nuevos para matematicas y codigo dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B (esta ficha) | 1,7B | no disponible | 75,4 de media en 8 benchmarks | LFM Open License v1.0 (uso comercial restringido a empresas < 10M USD) | Repos MLX (4-bit, 8-bit, bf16) |
| LFM3-1.7B (Liquid AI) | 1,7B | no disponible | 73,4 de media en los mismos 8 benchmarks | LFM Open License v1.0 | Modelo base, disponible |
| Alternativas de 1-2B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion proporcionada es frente a LFM3-1.7B, su modelo base. No se dispone de datos de otros modelos de tamano similar para una comparativa completa.

## Limitaciones y advertencias

- La mejora media frente a LFM3-1.7B (75,4 frente a 73,4) esta dentro del margen de error; no se puede afirmar que M2 sea mejor en terminos generales.
- El autor reconoce que parte de la mejora de eficiencia proviene del prompt de esfuerzo y no solo del entrenamiento; LFM3-1.7B con el mismo prompt obtiene resultados practicamente identicos.
- Los benchmarks reportados corresponden al modelo en precision completa; estos builds MLX cuantizados no fueron parte de la evaluacion, por lo que el rendimiento real puede diferir.
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento multilingue en la informacion disponible.
- Riesgo de alucinacion: no documentado en la model card; aplicable el riesgo habitual de modelos de 1,7B en tareas de conocimiento factual.
- La licencia LFM Open License v1.0 prohibe el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas; al compartir el modelo deben incluirse `LICENSE` y los avisos de `MODIFICATIONS.md`.
- Requiere un runtime MLX con soporte LFM3; mlx-lm 0.32.2 no lo incluye de serie y necesita el fichero del pull request #2016.
- El rendimiento puede degradarse en equipos sin ventilador durante generaciones largas por calentamiento.
- No hay informacion sobre tool calling, uso como agente ni longitud de contexto, lo que limita su evaluacion para esos escenarios.

## Enlaces

- Repositorio Hugging Face (8-bit MLX): https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-8bit
- Repositorio principal del modelo: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Build 4-bit MLX: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-4bit
- Build bf16 MLX: https://huggingface.co/Mincofficial/Minico-M2-1.7B-MLX-bf16
- Pull request de mlx-lm con soporte LFM3: mlx-lm pull request #2016 (referenciado en la model card, sin URL directa)
- Modelo base LFM3-1.7B de Liquid AI: no disponible en la informacion proporcionada
