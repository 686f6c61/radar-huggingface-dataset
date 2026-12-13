# Mincofficial/Minico-M2-1.7B-GGUF

## Resumen

Minico M2 (1.7B) es un modelo de razonamiento de 1.700 millones de parámetros desarrollado por Mincofficial mediante ajuste fino sobre LFM3-1.7B de Liquid AI. Su rasgo diferencial es que expone un control explícito del esfuerzo de razonamiento en tres niveles (`low`, `high` y `max`), de modo que el usuario decide cuántos tokens dedica el modelo a pensar antes de emitir la respuesta. Esta ficha cubre la versión cuantizada en GGUF, publicada para su ejecución con llama.cpp.

El modelo está pensado para despliegues ligeros: cabe en equipos de consumo y mantiene un contexto declarado de 262.144 tokens, aunque en la práctica el autor recomienda limitarlo a 32.768 para dejar espacio a respuestas largas. Según la model card, el ajuste respecto a LFM3-1.7B reduce el consumo de tokens en un 22 % y mejora la precisión cuando las respuestas se mantienen por debajo de 16.000 tokens, si bien la mejora media global queda dentro del margen de error.

La relevancia de esta publicación es doble: por un lado, demuestra una estrategia de razonamiento adaptable por petición en un modelo pequeño; por otro, documenta con inusual honestidad estadística sus resultados, incluyendo los benchmarks donde empeora frente a su base. La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredera de LFM3-1.7B de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (recomendado 32.768 en la configuracion de llama.cpp) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (llama.cpp b11976) |

## Arquitectura y entrenamiento

Minico M2 parte de LFM3-1.7B, el modelo de 1.700 millones de parámetros de Liquid AI, y se ajusta mediante fine-tuning para incorporar el comportamiento de razonamiento previo a la respuesta. La model card no detalla la composición del dataset de ajuste, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación publicada.

La innovación principal es el control de esfuerzo de razonamiento en tres niveles, integrado en la plantilla de chat que acompaña a cada archivo GGUF. El modelo fue entrenado y evaluado con el razonamiento de turnos anteriores excluido del historial de conversación, lo que constituye el comportamiento por defecto de su plantilla. La publicación incluye además un prompt de una línea que comunica el nivel de esfuerzo, y el autor señala que parte de la ganancia de eficiencia observada proviene de ese prompt y no solo del entrenamiento. Los archivos se generaron con llama.cpp b11976 y embeben la plantilla de chat.

## Capacidades

- Generación de texto conversacional con razonamiento previo explícito.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` con valores `low`, `high` (por defecto) y `max`.
- Razonamiento matemático y de dominio científico, evaluado en MATH-500, AIME y GPQA.
- Generación de código, evaluada en HumanEval+ y LiveCodeBench.
- Seguimiento de instrucciones, evaluado en IFEval e IFBench.
- Conocimiento general y razonamiento multidisciplinar, evaluado en MMLU-Pro.
- Separación del razonamiento en el campo `reasoning_content` mediante `--reasoning-format auto` o `deepseek`.
- Compatibilidad con endpoints y con el ecosistema llama.cpp.
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en local: con Q4_K_M (1,10 GB) el modelo se ejecuta en portátiles sin GPU dedicada, lo que permite desplegar un asistente con razonamiento explícito en entornos sin conectividad o con requisitos de privacidad.
- Generación de código asistida en el editor: el modelo cubre HumanEval+ y LiveCodeBench, y su tamaño reducido permite integrarlo en flujos de autocompletado o revisión de parches con latencia baja.
- Resolución de problemas matemáticos paso a paso: con `reasoning_effort` en `max` se obtiene una cadena de razonamiento más larga para problemas de MATH-500 o AIME, mientras que `low` sirve para consultas rápidas.
- Clasificación y extracción con contexto largo: el contexto declarado de 262.144 tokens permite procesar documentos extensos, aunque en producción conviene limitarlo a 32.768 para controlar el consumo de memoria.
- Enrutamiento de consultas por coste: la reducción del 22 % en tokens frente a LFM3-1.7B abarata el procesamiento por petición en servicios de alto volumen donde el coste por token es determinante.
- Prototipado de agentes con razonamiento acotado: el nivel `low` permite iteraciones rápidas en bucles de agente donde el razonamiento extenso no aporta y encarece cada paso.
- Evaluación comparativa de técnicas de razonamiento: al publicar los resultados con intervalos de confianza y los benchmarks donde empeora, el modelo sirve como referencia reproducible para estudiar el efecto del prompt de esfuerzo.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo en precisión completa, no a los archivos GGUF de este repositorio. La media sobre 8 benchmarks es de 75,4 frente a 73,4 de LFM3-1.7B, con un intervalo de confianza del 95 % de −0,3 a +4,3, por lo que la mejora global no se considera demostrada. En la ejecución con respuestas de hasta 16.000 tokens (8.000 en el resto), la diferencia es de +4,7 puntos (68,5 frente a 63,8; IC 95 % de +2,2 a +7,5).

| Benchmark | Minico M2 | LFM3-1.7B | Observaciones |
|---|---|---|---|
| Media (8 benchmarks) | 75,4 | 73,4 | Diferencia dentro del margen de error |
| Media con respuestas de 16k/8k | 68,5 | 63,8 | Diferencia significativa (+4,7) |
| MATH-500 | Inferior a LFM3-1.7B | — | Uno de los dos benchmarks donde empeora |
| MMLU-Pro | Inferior a LFM3-1.7B | — | Uno de los dos benchmarks donde empeora |
| AIME, GPQA, HumanEval+, IFBench, IFEval, LiveCodeBench | Incluidos en la media de 8 benchmarks | — | Resultados por benchmark en la model card principal |

En eficiencia, M2 consume un 22 % menos de tokens que LFM3-1.7B; 15 de esos 22 puntos provienen del prompt de esfuerzo (factor 0,854) y el resto del entrenamiento (factor 0,915 adicional). En velocidad, sobre un MacBook Air M5 de 32 GB con Metal y llama-bench (prompt de 512 tokens, 128 tokens nuevos), se midieron aproximadamente 99 tokens/s con Q4_K_M, 79 con Q6_K, 63 con Q8_0 y 35 con F16, con lectura de prompt de 2.650 a 2.820 tokens/s en las cuatro cuantizaciones.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 1,10 GB; Q6_K 1,43 GB; Q8_0 1,85 GB; F16 3,47 GB (tamaños de archivo; la memoria real añade caché KV y buffers de cómputo).
- Con contexto de 32.768 tokens, llama-server b11976 asignó unos 2,0 GB para Q6_K en Metal (modelo 1,42 GB, caché 0,42 GB, buffers 0,19 GB).
- Con el contexto completo de 262.144 tokens, la asignación sube a unos 5,8 GB para Q6_K.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más ejecuta Q4_K_M y Q6_K con contexto moderado; 8 GB permiten contexto largo o F16.
- GPU profesionales (A100, H100) no son necesarias para este tamaño; el modelo está orientado a CPU, Apple Silicon y GPU de gama baja.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`), con invocación directa del repositorio mediante `-hf Mincofficial/Minico-M2-1.7B-GGUF:Q6_K`. Otros runtimes no están documentados en la información disponible.
- Throughput medido: 99 tokens/s (Q4_K_M), 79 (Q6_K), 63 (Q8_0) y 35 (F16) en MacBook Air M5; en equipos sin ventilador el rendimiento puede degradarse en respuestas largas por calentamiento.
- Muestreo recomendado: temperatura 0,6, top_p 0,95, min_p 0,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en 8 benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| Minico M2 1.7B | 1,73 B | 262.144 | 75,4 | LFM Open License v1.0 | GGUF, safetensors |
| LFM3-1.7B (Liquid AI) | 1,7 B (no confirmado) | no disponible | 73,4 | LFM Open License v1.0 | no disponible |
| Otras alternativas de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con LFM3-1.7B, del que M2 deriva. El autor advierte que LFM3-1.7B con el mismo prompt de esfuerzo alcanza 75,5 en la media, prácticamente idéntico a M2, lo que sugiere que buena parte de la ventaja atribuida al ajuste proviene del prompt y no del entrenamiento.

## Limitaciones y advertencias

- La mejora media frente a LFM3-1.7B no es estadísticamente significativa (IC 95 % de −0,3 a +4,3).
- Empeora frente a su modelo base en MATH-500 y MMLU-Pro.
- Los benchmarks se midieron con el modelo en precisión completa; las cuantizaciones GGUF de este repositorio no formaron parte de la evaluación.
- El contexto declarado de 262.144 tokens exige unos 5,8 GB de memoria en Q6_K; en producción conviene limitarlo a 32.768.
- El modelo fue entrenado sin el razonamiento de turnos anteriores en el historial; llama-server lo conserva por defecto, por lo que hay que usar `--no-reasoning-preserve` para replicar el comportamiento de entrenamiento.
- Riesgo de alucinación inherente a un modelo de 1,7 B; no se han publicado evaluaciones específicas de sesgo.
- Idiomas soportados no documentados; no se garantiza un rendimiento homogéneo fuera del inglés.
- Licencia LFM Open License v1.0: las empresas con ingresos anuales de 10 millones de dólares o más no pueden usarlo comercialmente.
- Al redistribuir el modelo hay que incluir `LICENSE` y los avisos de `MODIFICATIONS.md`.
- El rendimiento en equipos sin ventilador puede degradarse en respuestas largas por limitación térmica.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mincofficial/Minico-M2-1.7B-GGUF
- Repositorio principal del modelo: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Modelo base (Liquid AI LFM3-1.7B): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
