# crosbylegal/claude-opus-5-6

## Resumen

`crosbylegal/claude-opus-5-6` no es un modelo de pesos abiertos, sino una tarjeta de seguimiento de resultados (results-tracking model card) creada por Crosby para alojar en Hugging Face Hub las evaluaciones de RedlineBench sobre el modelo de API Claude Opus 5.6. El repositorio no contiene pesos ni artefactos de inferencia: existe porque Claude Opus 5.6 carece de repositorio público de modelo donde publicar métricas reproducibles.

El único dato de rendimiento publicado es la métrica `redline_overall` de RedlineBench: 58,5, calculada como media de 3 ejecuciones (rollouts) con una desviación estándar de 1,7. Las puntuaciones proceden de ejecuciones posteriores a la publicación realizadas por Crosby con el toolkit de RedlineBench, marcadas como comunitarias o de código fuente y no como verificadas por Hugging Face (que solo admite inspección mediante inspect-ai).

Su relevancia es acotada: sirve como referencia de evaluación para quien necesite comparar modelos en la tarea de redlining legal definida por RedlineBench, pero no permite descargar, ejecutar ni inspeccionar el modelo en sí. Toda la información sobre arquitectura, tamaño o entrenamiento de Claude Opus 5.6 queda fuera del alcance de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de API propietario; el repositorio no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no aloja pesos) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura ni entrenamiento en la información disponible. El repositorio es una tarjeta de resultados que documenta evaluaciones de un modelo servido exclusivamente mediante API; el autor indica explícitamente que no contiene pesos y que su propósito es hospedar los resultados de RedlineBench en Hugging Face Hub ante la ausencia de un repositorio público de Claude Opus 5.6.

La única información técnica asociada al proceso de evaluación es metodológica: la métrica `redline_overall` se obtiene como media de 3 rollouts con desviación estándar de 1,7, ejecutados con el toolkit de RedlineBench. Las notas de configuración se encuentran en el directorio `.eval_results/` del repositorio. Las puntuaciones se clasifican como comunitarias o de código fuente, no verificadas por Hugging Face, cuyo sistema de verificación solo admite inspect-ai.

## Capacidades

- No se describen capacidades del modelo en la información disponible.
- El repositorio no permite invocar el modelo: solo aloja resultados de evaluación.
- No hay mención a soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No hay información sobre capacidades multilingües.

## Casos de uso

- Comparación de modelos en tareas de redlining legal: el valor `redline_overall` de 58,5 (media de 3 rollouts, sd 1,7) permite situar a Claude Opus 5.6 frente a otros modelos evaluados con el mismo toolkit de RedlineBench, siempre que se respete la metodología de ejecución documentada en `.eval_results/`.
- Reproducibilidad de evaluaciones: el repositorio actúa como registro público de las ejecuciones de Crosby, de modo que terceros pueden auditar la configuración y contrastar sus propias mediciones con las publicadas.
- Trazabilidad de resultados comunitarios: al distinguir explícitamente entre puntuaciones comunitarias o de código fuente y puntuaciones verificadas por Hugging Face, permite a equipos de evaluación filtrar qué métricas cumplen sus criterios de rigor antes de citarlas.
- Referencia para informes internos: un equipo que redacte un informe comparativo de modelos de API puede citar este repositorio como fuente primaria del dato de RedlineBench para Claude Opus 5.6, con la advertencia de que no es una verificación oficial de Hugging Face.
- Diseño de pipelines de evaluación propios: el toolkit de RedlineBench y las notas de `.eval_results/` sirven como plantilla para replicar el mismo protocolo (3 rollouts, métrica agregada con desviación estándar) sobre otros modelos.
- Seguimiento de versiones del modelo: al tratarse de una tarjeta asociada a una versión concreta (Claude Opus 5.6), facilita comparar resultados entre versiones sucesivas del mismo modelo de API cuando cada una reciba su propia tarjeta.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| RedlineBench | `redline_overall` | 58,5 | Media de 3 rollouts, desviación estándar 1,7; ejecuciones de Crosby con el toolkit de RedlineBench; comunitario o de código fuente, no verificado por Hugging Face |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos, por lo que no hay inferencia local posible.
- El modelo subyacente (Claude Opus 5.6) se consume exclusivamente como API; los requisitos de hardware recaen en el proveedor del servicio, no en el usuario.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no existen artefactos de pesos en el repositorio.
- No hay datos de latencia ni throughput en la información disponible.
- El único requisito práctico es acceso a red para consultar el repositorio y al dataset RedlineBench si se desea reproducir la evaluación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos en RedlineBench ni datos de arquitectura o licencia que permitan establecer una comparación técnica con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, ejecutar ni inspeccionar el modelo.
- Las puntuaciones son comunitarias o de código fuente, no verificadas por Hugging Face; la verificación de Hugging Face solo admite inspect-ai.
- El resultado se basa en 3 rollouts, una muestra pequeña; la desviación estándar de 1,7 indica una variabilidad no despreciable en la métrica.
- La licencia no está declarada en la información disponible, por lo que no puede asumirse ningún permiso de uso comercial sobre los datos o el contenido del repositorio.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de contexto o cobertura idiomática del modelo evaluado.
- El nombre del repositorio (`claude-opus-5-6`) puede llevar a confusión: no es un checkpoint de Claude Opus 5.6, sino una tarjeta de resultados de evaluación.
- No se especifica la fecha exacta de las ejecuciones ni la versión del toolkit de RedlineBench empleada en la información disponible; solo se remite a `.eval_results/` para los detalles de configuración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crosbylegal/claude-opus-5-6
- Dataset RedlineBench: https://huggingface.co/datasets/crosbylegal/RedlineBench
- Informe del benchmark: https://intelligence.crosby.ai/benchmark/
- Notas de configuración de la evaluación: `.eval_results/` (dentro del repositorio)
