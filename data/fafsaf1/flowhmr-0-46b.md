# fafsaf1/flowhmr-0.46B

## Resumen

FlowHMR es un modelo de captura de movimiento humano 3D a partir de vídeo monoculo, desarrollado por el autor fafsaf1 y publicado bajo el identificador `fafsaf1/flowhmr-0.46B`. No es un modelo de lenguaje: es un modelo de flujo (flow matching) preentrenado para la tarea de generación de movimiento condicionada por vídeo, con 0,46 mil millones de parámetros y un repositorio de 3,7 GB. Aborda el problema de la ambigüedad de profundidad inherente a la reconstrucción de movimiento desde una sola cámara, que en los métodos de regresión directa tiende a colapsar hacia soluciones promediadas.

La innovación principal es reformular la captura de movimiento como un problema de generación condicionada por vídeo, en lugar de regresión directa, y después afinar el modelo con Group Relative Policy Optimization (GRPO) usando dos recompensas: una de fidelidad al vídeo de entrada y otra de seguimiento físico. Esto desplaza la preferencia de salida hacia movimientos que un controlador basado en física puede rastrear con éxito.

El modelo se acompaña del conjunto de datos Wild-4K, con aproximadamente 4.000 vídeos de internet, para evaluar la recuperación de movimiento en condiciones reales. Según la model card, alcanza una tasa de éxito de seguimiento físico del 82,47 % frente al 62,82 % del mejor baseline (GVHMR). La licencia es solo para uso académico y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flow matching condicionado por vídeo (no transformer de lenguaje; detalles internos no disponibles) |
| Parametros totales | 0,46B (460 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada es vídeo, no texto) |
| Licencia | flowhmr-license (solo uso académico, educativo y sin ánimo de lucro; sin licencias comerciales individuales) |
| Formato de pesos | No disponible (repositorio de 3,7 GB) |

## Arquitectura y entrenamiento

FlowHMR se formula como un problema de generación de movimiento condicionada por vídeo. En una primera fase se preentrena un modelo de flow matching que, dada una entrada de vídeo, genera candidatos de movimiento diversos. Esta formulación evita el colapso hacia la solución media que sufren los métodos de regresión directa bajo la ambigüedad de profundidad del vídeo monoculo.

En una segunda fase, el modelo se afina con Group Relative Policy Optimization (GRPO) empleando dos recompensas: una recompensa de fidelidad que penaliza las desviaciones respecto al vídeo de entrada, y una recompensa de seguimiento que favorece los movimientos que un controlador basado en física puede rastrear con éxito. El resultado es un modelo que mantiene la fidelidad al vídeo y produce movimiento físicamente plausible. No se dispone de información sobre el número de tokens, la composición exacta del dataset de preentrenamiento ni la arquitectura interna de la red.

## Capacidades

- Reconstrucción de movimiento humano 3D global a partir de vídeo monoculo.
- Generación de múltiples candidatos de movimiento diversos dada una misma entrada de vídeo.
- Producción de movimiento físicamente plausible y rastreable por controladores basados en física.
- Fidelidad al vídeo de entrada gracias a la recompensa de fidelidad del post-entrenamiento.
- Evaluación en condiciones reales mediante el conjunto Wild-4K.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Captura de movimiento para animación y videojuegos: a partir de un vídeo monoculo se obtienen secuencias de movimiento global que pueden exportarse a motores de animación; la plausibilidad física reduce el trabajo de limpieza posterior.
- Reconstrucción de movimiento en producción audiovisual: permite extraer movimiento de metraje existente sin necesidad de estudios de captura con marcadores.
- Entrenamiento de controladores físicos en simulación: los movimientos generados son rastreables por controladores basados en física, lo que facilita su uso en pipelines de simulación de personajes.
- Análisis biomecánico aproximado: la recuperación de movimiento global con profundidad consistente permite estudiar trayectorias y desplazamientos en vídeos de actividad humana.
- Investigación en visión por computador: sirve como base para comparar métodos de recuperación de movimiento en el benchmark Wild-4K.
- Reconstrucción de movimiento en escenarios no controlados: el entrenamiento y evaluación sobre vídeos de internet lo orientan a condiciones de captura reales.
- Generación de candidatos para selección posterior: la naturaleza generativa permite muestrear varias hipótesis de movimiento y elegir la más adecuada según criterios externos.

## Benchmarks y rendimiento

| Metrica | FlowHMR | GVHMR (mejor baseline) |
|---|---|---|
| Tasa de éxito de seguimiento físico | 82,47 % | 62,82 % |

Según la model card, FlowHMR supera al estado del arte en fidelidad global de movimiento y en tasa de éxito de seguimiento físico sobre el conjunto Wild-4K. No se han publicado en la información disponible resultados numéricos de otras métricas estándar (por ejemplo, errores de posición o rotación) ni comparativas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 3,7 GB, lo que da una referencia del espacio en disco necesario para los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowHMR | 0,46B | No disponible | 82,47 % de éxito de seguimiento físico | Solo académica/no comercial | Hugging Face |
| GVHMR | No disponible | No disponible | 62,82 % de éxito de seguimiento físico | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restringida: los pesos preentrenados solo pueden usarse con fines académicos, educativos y sin ánimo de lucro; no se ofrecen licencias comerciales individuales.
- Los resultados de movimiento generados sí pueden usarse comercialmente según la model card, pero los pesos siguen sujetos a la licencia no comercial.
- La ambigüedad de profundidad del vídeo monoculo sigue siendo una fuente de error inherente a la tarea.
- Riesgo de movimientos no fieles al vídeo si las recompensas no cubren todos los casos; el post-entrenamiento mitiga pero no elimina este problema.
- No se documentan sesgos demográficos, de género ni étnicos del modelo ni del conjunto Wild-4K.
- No hay información sobre el rendimiento en idiomas o regiones específicas, al no tratarse de un modelo de texto.
- Componentes de terceros (modelos, datasets) incluidos en el pipeline quedan sujetos a sus propias licencias.
- El modelo se distribuye "AS IS", sin garantía de ningún tipo.

## Enlaces

- Hugging Face: https://huggingface.co/fafsaf1/flowhmr-0.46B
- Paper: https://arxiv.org/abs/2610.03691
- Código: https://github.com/flowhmr/flowhmr
- Página del proyecto: https://flowhmr.github.io/
- Licencia: https://huggingface.co/fafsaf1/flowhmr-0.46B/blob/main/LICENSE
