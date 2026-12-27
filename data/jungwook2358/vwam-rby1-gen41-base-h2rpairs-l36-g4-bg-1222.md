# jungwook2358/vwam-rby1-gen41-base-h2rpairs-l36-g4-bg-1222

## Resumen

El modelo `vwam-rby1-gen41-base-h2rpairs-l36-g4-bg-1222` es un checkpoint de mid-training para robótica publicado por el usuario `jungwook2358` en Hugging Face, etiquetado con el pipeline `robotics` y una licencia de tipo `other`. Se trata de un modelo orientado a la generación de acciones para el robot RB-Y1, entrenado sobre pares humano-robot bajo la receta "Gen4.1 base" del proyecto VWAM, con PointFlow aplicado a los 36 bloques y un lienzo ("canvas") de tipo T320. El punto de partida son los pesos EMA del modelo C1 HumanMix PT 100K, sobre los que se han ejecutado 50.000 pasos de entrenamiento optimizador, ya finalizados.

El problema que aborda es el de trasladar datos de demostraciones humanas y de renderizados de robot a una política accionable para un manipulador concreto: el conjunto de datos combina clips humanos de mecka y DexBench con clips de robot (renderizados HuRo y clips de robot de DexBench en 11 tareas), sumando 5.658 clips. El muestreo de clips se realiza de forma proporcional a la duración de cada clip, sin una ratio fija entre clips humanos y de robot, lo que introduce una ponderación implícita por longitud temporal.

Es relevante ahora por su rareza: los checkpoints de modelos robóticos de uso específico con recetas de entrenamiento detalladas (contrato de acciones, preflight de datos, argumentos de lanzamiento y log de entrenamiento completos) son poco frecuentes en Hugging Face, lo que lo convierte en un recurso útil para reproducir o auditar el pipeline VWAM. El repositorio ocupa 24,0 GB e incluye pesos regulares y EMA en formato de checkpoint distribuido del trainer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de mundo/acción (VWAM) para robótica; arquitectura interna no disponible, con PointFlow aplicado sobre 36 bloques y canvas T320 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no es de lenguaje natural; tarea robótica) |
| Licencia | other (no especificada con más detalle) |
| Formato de pesos | checkpoints en formato de checkpoint distribuido del trainer (`checkpoints/iter_*/model`, incluye pesos regulares y EMA; `scheduler` y `trainer`); no hay safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia VWAM (VidWorld/World-Action Model), implementada en la rama `jungwook/gen41-pfexp` del repositorio RLDX-2-VWAM. La receta "Gen4.1 base" aplica PointFlow a los 36 bloques de la red y utiliza un canvas de tipo T320, lo que sugiere un procesamiento por capas/bloques con un presupuesto temporal o espacial fijo de 320 elementos. El modelo se inicializa a partir de los pesos EMA del C1 HumanMix PT 100K, es decir, existe un preentrenamiento previo sobre mezcla humana de 100.000 pasos del que este checkpoint es continuación.

El entrenamiento de mid-training se ha ejecutado durante 50.000 pasos finalizados, con 4 GPU y un batch efectivo de 256 clips por paso de optimizador (4 GPU x 32 x acumulación de gradiente 2). Los datos provienen de cuatro fuentes: human de mecka, renderizados HuRo de mecka, human de DexBench y robot de DexBench (11 tareas), totalizando 5.658 clips. El muestreo se hace en proporción a la duración de cada clip sin ratio fijo humano/robot. Se emplea un fondo de tipo "job-class". Los commits registrados son `5d321c89` hasta el paso 9.253 y `185d20ec` a partir de ahí, con un cambio limitado al data loader para mantener abiertos vídeos multi-episodio grandes. El lanzamiento se realiza con `vwam/rby1_midtrain/train_gen4_study.sh`. No se indica si hubo RLHF, DPO u otro ajuste por preferencias; en un modelo de robótica no es aplicable en el sentido habitual.

## Capacidades

- Generación de acciones para el robot RB-Y1 a partir de observaciones (tarea declarada en el pipeline `robotics`).
- Mid-training sobre pares humano-robot, orientado a la transferencia de demostraciones humanas a comportamiento de robot.
- Aplicación de PointFlow sobre 36 bloques, característica de la receta Gen4.1.
- Soporte de canvas T320, presumiblemente para ventanas temporales o espaciales de 320 unidades.
- No hay evidencia en la información disponible de tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento ("thinking mode").
- Checkpoints regulares y EMA disponibles para su evaluación.
- Trazabilidad completa: preflight de datos, contrato de acciones, argumentos de lanzamiento y log de entrenamiento en `records/`.

## Casos de uso

- Evaluación de la receta Gen4.1 en el robot RB-Y1: cargar el checkpoint final e inspeccionar el rendimiento en las 11 tareas de DexBench presentes en los datos, para reproducir o validar los resultados del mid-training antes de pasar a fine-tuning.
- Investigación en transferencia humano-robot: usar los pesos EMA para estudiar cómo influye la mezcla de clips humanos (mecka, DexBench human) y de robot (HuRo renders, DexBench robot) en la política resultante, dado que el muestreo es proporcional a la duración del clip.
- Punto de partida para fine-tuning específico de tarea: el checkpoint está entrenado con 50.000 pasos sobre 5.658 clips, por lo que sirve como inicialización para adaptar RB-Y1 a una tarea concreta o a un entorno nuevo.
- Auditoría de pipelines de entrenamiento robótico: los ficheros en `records/` (argumentos de lanzamiento, preflight de datos, contrato de acciones, log) permiten reproducir el job con 4 GPU y batch efectivo de 256 clips, útil como referencia metodológica.
- Comparación de checkpoints intermedios: el repositorio incluye `checkpoints/iter_*` con pesos regulares y EMA, lo que facilita el análisis de la evolución del entrenamiento entre iteraciones.
- Investigación en modelos de mundo con PointFlow: usar la configuración de 36 bloques y canvas T320 como referencia para experimentos de ablación sobre arquitecturas robóticas basadas en flujo de puntos.
- Integración en simulación o despliegue controlado: el checkpoint puede cargarse desde el formato distribuido del trainer para pruebas en entornos que emulen el robot RB-Y1 (no hay información sobre si hay inferencia online validada en hardware real).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 24,0 GB, lo que da una cota inferior aproximada en FP16/BF16 (incluyendo los pesos EMA duplicados); sin saber cuántos de esos 24 GB son pesos regulares frente a EMA, no se puede dar una cifra fiable.
- GPU recomendadas: no especificadas. El entrenamiento se realizó con 4 GPU, por lo que una configuración multigpu similar (A100, H100, L40S o RTX 4090 en función del número de parámetros) sería el entorno natural, pero no hay dato publicado.
- ¿Cabe en GPU consumer?: no disponible. Si gran parte de los 24 GB corresponde a pesos en precisión completa o EMA duplicada, podría requerir cuantización o cargar solo los pesos regulares; no hay información para confirmarlo.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es de texto autogenerativo). La carga se realiza en el formato de checkpoint distribuido del trainer, posiblemente vía el código de la rama `jungwook/gen41-pfexp` del repositorio RLDX-2-VWAM.
- Latencia y throughput estimados: no disponibles. El único dato de rendimiento de entrenamiento es el batch efectivo de 256 clips por paso de optimizador en 4 GPU; no hay métricas de inferencia publicadas.

## Comparativa con modelos similares

No hay información en la ficha que permita comparar este checkpoint con modelos concretos de la misma categoría (world-action models para robótica de manipulación). Se indica `no disponible`.

## Limitaciones y advertencias

- Licencia `other`: las condiciones de uso comercial y redistribución no se detallan en la información disponible; deben consultarse con el autor antes de cualquier uso en producción.
- Modelo de uso muy específico: orientado al robot RB-Y1 y a las 11 tareas de DexBench presentes en los datos; fuera de ese dominio o robot no hay garantías de funcionamiento.
- Datos de entrenamiento acotados: 5.658 clips y 50.000 pasos de mid-training; el riesgo de sobreajuste a las tareas y entornos de DexBench/mecka no está cuantificado.
- Sin benchmarks publicados: no hay evidencia numérica de éxito en tareas, tasa de error o rendimiento frente a alternativas.
- Mezcla humano/robot no fijada: el muestreo proporcional a la duración del clip introduce un sesgo implícito en las proporciones efectivas de cada fuente, no cuantificado en la ficha.
- No hay información sobre sesgos demográficos, de idioma ni de contexto computacional; tampoco sobre protocolos de seguridad para despliegue robótico real.
- Los checkpoints están en formato distribuido del trainer y no incluyen estado del optimizador; la reanudación exacta del entrenamiento no es posible con este repositorio.
- El cambio de commit `185d20ec` afecta al data loader (mantener abiertos vídeos multi-episodio grandes), lo que puede implicar diferencias de memoria o comportamiento entre checkpoints anteriores y posteriores al paso 9.253.
- Sin datos de popularidad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/vwam-rby1-gen41-base-h2rpairs-l36-g4-bg-1222
- Código referenciado (rama y commit): repositorio RLDX-2-VWAM, rama `jungwook/gen41-pfexp`, commits `5d321c89` y `185d20ec` (no se proporciona URL directa en la información disponible)
- Script de lanzamiento: `vwam/rby1_midtrain/train_gen4_study.sh` dentro del repositorio anterior (sin URL directa)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
