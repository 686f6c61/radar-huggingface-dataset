# abdulhafis/dagbani-gpt-registry

## Resumen

DagbaniGPT model registry es un repositorio de solo lectura que actúa como tabla comparativa de versiones del modelo DagbaniGPT, un modelo de lenguaje entrenado para la lengua dagbani (también conocida como dagbane o dagomba, hablada en Ghana). El autor, abdulhafis, publica cada ejecución de entrenamiento en un repositorio versionado independiente de Hugging Face y mantiene este registro como punto único de consulta para comparar métricas entre versiones.

El modelo base tiene 41.755.136 parámetros (aproximadamente 41,8 millones), un tamaño propio de un transformer pequeño orientado a un idioma de bajos recursos. Las métricas publicadas son perplejidad (PPL) y bits por token en conjuntos held-out y out-of-distribution (OOD), que el autor señala como el indicador clave de generalización real.

Es relevante porque documenta de forma versionada y auditable el proceso de entrenamiento de un modelo de lenguaje para un idioma africano con escasos recursos digitales, algo poco frecuente en el ecosistema open source. No se ha publicado información sobre arquitectura interna, longitud de contexto, cuantizaciones ni licencia en esta información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el registro no detalla la arquitectura; el nombre «GPT» sugiere una arquitectura causal tipo transformer, no confirmada) |
| Parametros totales | 41.755.136 (todas las versiones registradas) |
| Parametros activos | No aplica: no se describe como modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Dagbani (según los tags y el objetivo del registro); no se publica cobertura detallada |
| Licencia | No disponible |
| Formato de pesos | No disponible en el registro; los pesos están en los repositorios versionados enlazados |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, normalización, tokenizador o número de capas y cabezas). El identificador del proyecto, «DagbaniGPT», sugiere un modelo de lenguaje causal autoregresivo de tipología GPT, con 41.755.136 parámetros en todas las versiones publicadas.

El registro documenta tres ejecuciones de entrenamiento con sus métricas de evaluación. `v1-kaggle` obtiene una perplejidad held-out de 40,76 (5,3492 bits/token) sin evaluación OOD publicada. Las versiones posteriores de la «escalera» de entrenamiento (ladder-r2) muestran valores de held-out de 82,45 (v1) y 61,59 (v2), con OOD de 120,89 (6,9176 bits/token) y 101,82 (6,6698 bits/token) respectivamente. Que las versiones ladder r2 tengan peor perplejidad que `v1-kaggle` sugiere que esta última sigue siendo el mejor modelo registrado; el autor lo denomina puntero «best so far» y solo se actualiza mediante una publicación explícita `--set-best` que supere a todas las versiones registradas. No se mencionan datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas destacables.

## Capacidades

- Generación de texto en dagbani, inferida del objetivo del proyecto y de los tags; no se documentan capacidades específicas.
- Evaluación de modelos mediante perplejidad y bits por token en conjuntos held-out y OOD, con datos legibles por máquina en `models.json`.
- Versionado y trazabilidad de ejecuciones de entrenamiento: cada ejecución se publica en un repositorio propio y se compara en la tabla del registro.
- Selección de modelo base: el registro permite identificar la mejor versión registrada (`abdulhafis/dagbani-gpt`) para reanudar entrenamientos.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas, código, visión o audio: no disponible.
- Capacidades multilingües: no disponible; el registro se orienta a un único idioma.
- Capacidad especial destacable: la tabla comparativa de métricas por versión y el archivo `models.json` como interfaz programática.

## Casos de uso

- Comparación de ejecuciones de entrenamiento: un investigador consulta la tabla del registro para decidir qué checkpoint usar como base; las columnas de PPL held-out y OOD permiten descartar versiones que sobreajustan, como las ladder-r2 frente a `v1-kaggle`.
- Selección automática de checkpoint en pipelines de ML: el script de entrenamiento puede leer `models.json` y apuntar al repositorio ganador sin intervención manual, lo que reduce errores de configuración en experimentos repetidos.
- Investigación sobre lenguas de bajos recursos: el registro documenta de forma pública la evolución de un modelo de 41,8 millones de parámetros en dagbani, lo que sirve como referencia para otros proyectos en idiomas africanos con poca presencia en modelos fundacionales.
- Auditoría de reproducibilidad: al versionarse cada ejecución en su propio repositorio, se puede rastrear qué métrica correspondía a qué pesos, algo útil para revisores o colaboradores que quieran validar resultados.
- Integración en aplicaciones de procesamiento de texto en dagbani: una vez elegida la versión de mejor perplejidad, el modelo puede emplearse para tareas de generación o puntuación de texto en ese idioma, siempre que el equipo verifique las capacidades reales del checkpoint.
- Docencia y formación: el registro sirve como ejemplo práctico de gestión de modelos con registro comparativo y puntero «best so far» controlado por bandera `--set-best`, un patrón trasladable a otros proyectos de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en el registro (métricas del autor; no son benchmarks estándar como MMLU o HumanEval):

| Tag | Held-out PPL | Held-out bits/tok | OOD PPL | OOD bits/tok | Params | Repo |
|---|---:|---:|---:|---:|---:|---|
| v1-kaggle | 40,76 | 5,3492 | n/a | n/a | 41.755.136 | abdulhafis/dagbani-gpt |
| ladder-r2-v2 | 61,59 | 5,9447 | 101,82 | 6,6698 | 41.755.136 | abdulhafis/dagbani-gpt-ladder-r2-v2 |
| ladder-r2-v1 | 82,45 | 6,3655 | 120,89 | 6,9176 | 41.755.136 | abdulhafis/dagbani-gpt-ladder-r2-v1 |

Menor perplejidad y menor bits/token son mejores según el autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de 41,8 millones de parámetros en precisión FP32 ocuparía unos 167 MB de pesos; en FP16 unos 84 MB y en cuantización de 8 bits unos 42 MB, pero el registro no confirma formatos ni precisión de los pesos.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna sería más que suficiente en términos de memoria, pero no hay datos de throughput ni latencia.
- Cabe en GPU consumer: previsiblemente sí (el tamaño es muy reducido), aunque no está documentado ni hay mediciones publicadas.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el registro no menciona formatos compatibles como GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada; el registro no incluye referencias a otros modelos de dagbani ni a modelos multilingües de tamaño similar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DagbaniGPT (registro) | 41.755.136 | No disponible | PPL held-out mínima 40,76 (v1-kaggle) | No disponible | Hugging Face (repos versionados) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es un registro comparativo, no un modelo en sí: los pesos y la inferencia están en los repositorios versionados enlazados, lo que exige revisar cada uno antes de usarlo.
- No se publica licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- No hay información sobre la arquitectura, el tokenizador, la longitud de contexto ni los datos de entrenamiento, por lo que no se puede evaluar el riesgo de sesgos ni la cobertura real del idioma.
- La perplejidad elevada en OOD (101,82 y 120,89 en las versiones ladder-r2) indica mala generalización fuera de la distribución de entrenamiento en esos checkpoints.
- La versión con mejor held-out (`v1-kaggle`) carece de evaluación OOD, así que su comportamiento fuera de dominio es desconocido.
- Al tratarse de un modelo pequeño (41,8 millones de parámetros) para un idioma de bajos recursos, es esperable una tasa de alucinación alta y una calidad limitada en generación; no hay datos publicados que lo cuantifiquen.
- No se documentan cuantizaciones ni formatos de pesos, por lo que no se puede asumir compatibilidad con llama.cpp, Ollama u otros runtimes sin verificarlo.
- El idioma es el dagbani; cualquier uso multilingüe está fuera del alcance declarado del proyecto.

## Enlaces

- Registro en Hugging Face: https://huggingface.co/abdulhafis/dagbani-gpt-registry
- Modelo mejor registrado: https://huggingface.co/abdulhafis/dagbani-gpt
- Versión ladder-r2-v2: https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v2
- Versión ladder-r2-v1: https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v1
