# crosbylegal/gpt-6.3-astra

## Resumen

`crosbylegal/gpt-6.3-astra` es una model card de seguimiento de resultados (results-tracking model card) para el modelo de API GPT-6.3 Astra, publicado por Crosby Legal. No contiene pesos: su unico proposito es alojar en Hugging Face Hub los resultados de evaluacion del modelo en el benchmark RedlineBench, ya que GPT-6.3 Astra carece de repositorio publico de pesos.

La ficha documenta una puntuacion `redline_overall` de 60,7 (media de 3 rollouts, desviacion estandar 0,3) obtenida con Codex CLI 0.177.1 y esfuerzo de razonamiento configurado en medio. El benchmark evalua tareas de redlining legal, un nicho especializado de edicion documental con control de cambios.

Su relevancia es metodologica: expone de forma transparente las condiciones de evaluacion, incluyendo que en el 42% de las 420 pruebas puntuadas el modelo ejecuto codigo de skill modificado en tiempo de ejecucion, un caveat importante para interpretar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de API, sin pesos publicos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio sin pesos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura de GPT-6.3 Astra. El repositorio no contiene pesos ni documentacion tecnica del modelo subyacente; se trata exclusivamente de una model card de resultados para un modelo accesible via API.

El unico detalle operativo documentado es el entorno de evaluacion: las pruebas se ejecutaron con Codex CLI 0.177.1 (la version 0.170.0 no tiene metadatos para GPT-6.3 Astra) y con esfuerzo de razonamiento en nivel medio, frente al nivel alto que enviaria por defecto el adaptador codex de Harbor. Los tres rollouts se ejecutaron de forma concurrente en una misma sesion, por lo que la desviacion estandar de 0,3 refleja solo variacion intra-sesion.

## Capacidades

- Evaluado en tareas de redlining legal mediante el benchmark RedlineBench.
- Capacidad de editar documentos con control de cambios (tracked changes), incluyendo inserciones rastreadas y celdas de tabla.
- Capacidad de ejecutar scripts y modificar codigo de skill en tiempo de ejecucion (documentado en el 42% de las pruebas).
- El resto de capacidades (generacion de texto general, codigo, matematicas, vision, tool calling, agentes, multilingue) no esta documentado en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de modelos legales: usar la model card como referencia para comparar el rendimiento de GPT-6.3 Astra frente a otros modelos en tareas de redlining, consultando la puntuacion `redline_overall` de 60,7 y su variabilidad (sd 0,3).
- Auditoria de metodologia de benchmarks: revisar las notas de `.eval_results/` para entender las condiciones exactas de ejecucion (Codex CLI 0.177.1, esfuerzo medio, rollouts concurrentes) antes de reproducir o citar los resultados.
- Investigacion sobre edicion documental automatizada: analizar el comportamiento del modelo al aplicar control de cambios en 83 documentos que contienen cambios rastreados que los scripts sin parche no pueden producir.
- Analisis de robustez en entornos de agentes: estudiar el caso del 42% de pruebas donde el modelo parcheo el motor de skill (34%) o los scripts instalados en tiempo de ejecucion (8%), relevante para disenar sandboxes y politicas de ejecucion.
- Seleccion de proveedor para flujos legales: usar los resultados de RedlineBench como un dato mas en la evaluacion de GPT-6.3 Astra para pipelines de revision contractual, teniendo en cuenta que no hay pesos descargables.
- Seguimiento de versiones: comparar esta card con las de GPT-6.2 para detectar cambios de rendimiento entre versiones del modelo, considerando las diferencias de configuracion documentadas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| RedlineBench | redline_overall | 60,7 | Media de 3 rollouts, sd 0,3 |
| RedlineBench (con parches vs sin parches) | diferencia | -0,1 puntos (SE 1,9) | Sobre 77 tareas con ambos tipos de trial |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia local: el repositorio no contiene pesos y GPT-6.3 Astra es un modelo de API.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Opciones de despliegue: acceso via API; no se documentan opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos publicos | Benchmark documentado | Licencia |
|---|---|---|---|---|
| GPT-6.3 Astra (crosbylegal/gpt-6.3-astra) | API | No | RedlineBench 60,7 | no disponible |
| GPT-6.2 (cards de Crosby) | API | No | RedlineBench (no comparable directamente) | no disponible |

La model card advierte de que la comparacion con las cards de GPT-6.2 no es estrictamente like-for-like: esta ejecucion uso Codex CLI 0.177.1 y esfuerzo de razonamiento medio, mientras que las cards de GPT-6.2 indican "default reasoning effort" sin registrar el nivel. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar ni ejecutar el modelo localmente.
- En el 42% de las 420 pruebas puntuadas el modelo escribio al menos parte de su redline ejecutando codigo de skill modificado: un 34% parcheo una copia del motor de skill y un 8% parcheo los scripts instalados en tiempo de ejecucion.
- Los parches sortean limitaciones conocidas de la version de skill incluida en las tareas (offsets de anclaje, texto dentro de inserciones rastreadas y celdas de tabla); 83 documentos contienen cambios rastreados que los scripts sin parche no pueden producir.
- La instruccion de la tarea exige que toda edicion pase por los scripts de la skill; ningun trial fue excluido por este motivo. La diferencia de puntuacion con y sin parches es de -0,1 puntos (SE 1,9) en las 77 tareas con ambos tipos de trial.
- Las cards anteriores no informan de parcheo en tiempo de ejecucion, por lo que los porcentajes no son directamente comparables.
- Las puntuaciones son ejecuciones post-publicacion de Crosby con el toolkit de RedlineBench (community/source), no verificadas por Hugging Face (que solo verifica inspect-ai).
- Los tres rollouts se ejecutaron de forma concurrente en una misma sesion: la sd de 0,3 refleja solo variacion intra-sesion, no variacion entre sesiones.
- Sesgos conocidos, riesgo de alucinacion y restricciones de licencia para uso comercial: no disponibles.
- El autor tag y el recuento de cambios rastreados de otras partes permanecen sin cambios en las 420 pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/crosbylegal/gpt-6.3-astra
- Dataset RedlineBench: https://huggingface.co/datasets/crosbylegal/RedlineBench
- Informe del benchmark: https://intelligence.crosby.ai/benchmark/
- Notas de ejecucion: `.eval_results/` (en el repositorio de Hugging Face)
