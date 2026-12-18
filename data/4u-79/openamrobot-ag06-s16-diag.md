# 4u-79/openamrobot-ag06-s16-diag

## Resumen

OpenAMRobot AG06 S16 Diagnostic Checkpoint es un artefacto de política robótica basado en la arquitectura ACT (Action Chunking Transformer), publicado por el usuario 4u-79 en Hugging Face. Se trata de un checkpoint de diagnóstico temporal (`act_policy_last.pt`) vinculado a la incidencia Issue #24, sección S16, cuyo propósito es comparar el comportamiento de los pesos en modo EMA frente a no-EMA sobre el commit `800beda`. El artefacto se mantiene separado del archivo congelado S11/S14 (`4u-79/openamrobot-ag06-act-s11`) para la fase S15.

El modelo está etiquetado como `simulation-only` y cuenta con la gobernanza `NOT_VERIFIED_PHYSICAL` y `production_acceptance: NOT_VERIFIED`, lo que indica que su salida de brazo está deshabilitada y que no ha sido validado en entorno físico. El repositorio ocupa aproximadamente 0,1 GB y contiene pesos de una política entrenada sobre el dataset `manasreddyarumalla/openamrobot-ag04-pick-lift` (997 episodios: 798 de entrenamiento y 199 de validación).

Su relevancia es acotada: no es un modelo de propósito general, sino un checkpoint de trazabilidad para depuración de experimentos de entrenamiento en robótica manipulativa, con verificación criptográfica mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, archivo `act_policy_last.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT (Action Chunking Transformer), un transformer de política diseñado para imitación robótica que predice secuencias de acciones ("action chunks") a partir de observaciones. El checkpoint corresponde a los pesos raw no-EMA de la época 3 del experimento S11, con una diferencia máxima absoluta (`max |diff|`) de 0,002218 respecto a `act_policy_best.pt`.

El entrenamiento se realizó con el código del repositorio `4u-79/openamrobot-embodied-ai`, en la rama `draft/ag06-train-sync-8a925fe` (commit `1f9e0018717eed336657685afb0a687fb211943e`), sobre el dataset `manasreddyarumalla/openamrobot-ag04-pick-lift`, compuesto por 997 episodios divididos en 798 de entrenamiento y 199 de validación. No se dispone de información sobre el número de tokens, composición del dataset, ni sobre el uso de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Generación de acciones robóticas para tareas de manipulación (pick-and-lift) en simulación.
- Política de imitación basada en observaciones, con predicción de chunks de acción.
- Ejecución en modo simulación exclusivamente (`simulation-only`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- La salida de brazo está deshabilitada según la gobernanza del artefacto (`policy arm output disabled`).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Depuración de experimentos de entrenamiento: comparar los pesos no-EMA de la época 3 frente a `act_policy_best.pt` para evaluar el impacto de la media móvil exponencial en la política, gracias a la diferencia máxima documentada de 0,002218.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante el hash SHA-256 `52b33471a24acec43bb710c1027d0edab1f9f5298afb0da80b71ad5427727313` antes de reutilizarlo en evaluaciones de validación.
- Trazabilidad de incidencias: servir como artefacto de referencia para la Issue #24, sección S16, permitiendo auditar qué pesos exactos se evaluaron en la comparación val-only EMA vs. no-EMA.
- Validación en simulación de políticas pick-and-lift: ejecutar la política sobre el conjunto de validación de 199 episodios del dataset `openamrobot-ag04-pick-lift` para medir su comportamiento sin riesgo físico.
- Integración en pipelines de investigación: cargar el checkpoint en el código de entrenamiento (`4u-79/openamrobot-embodied-ai`, commit `1f9e0018717eed336657685afb0a687fb211943e`) para continuar experimentos de sincronización de entrenamiento.
- Archivo histórico de experimentos: mantener separado este diagnóstico del archivo congelado S11/S14 (`4u-79/openamrobot-ag06-act-s11`) para preservar la reproducibilidad de la fase S15.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño, pero no se especifica el tamaño en parámetros ni la VRAM necesaria).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (0,1 GB) es plausible que quepa en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: no disponible (formato PyTorch `.pt`, sin mención a vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de robótica, el despliegue típico sería mediante el código de entrenamiento del repositorio `4u-79/openamrobot-embodied-ai`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenAMRobot AG06 S16 Diagnostic (`4u-79/openamrobot-ag06-s16-diag`) | ACT | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| OpenAMRobot AG06 ACT S11 (`4u-79/openamrobot-ag06-act-s11`) | ACT | no disponible | no disponible | no disponible | no disponible | Hugging Face (archivo congelado S11/S14) |
| Otros modelos ACT de robótica | ACT | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable identificada en la información es el archivo congelado S11/S14 del mismo autor (`4u-79/openamrobot-ag06-act-s11`), del que este checkpoint se mantiene separado para la fase S15. No se dispone de datos de parámetros, contexto, rendimiento ni licencia para ninguno de los dos.

## Limitaciones y advertencias

- Artefacto de diagnóstico temporal: no está pensado para uso en producción, sino para la comparación val-only EMA vs. no-EMA de la Issue #24 (S16).
- Restricción `simulation-only`: no debe emplearse en entornos físicos; la gobernanza indica `NOT_VERIFIED_PHYSICAL` y `production_acceptance: NOT_VERIFIED`.
- Salida de brazo deshabilitada (`policy arm output disabled`), lo que impide su uso como política operativa.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Sin capacidades lingüísticas ni multilingües: no es un modelo de lenguaje y no admite prompts en texto.
- Sin datos de benchmarks ni de rendimiento en validación publicados en la información disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El hash SHA-256 debe verificarse antes de cualquier reutilización para garantizar la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/4u-79/openamrobot-ag06-s16-diag
- Repositorio de código de entrenamiento: `4u-79/openamrobot-embodied-ai` (rama `draft/ag06-train-sync-8a925fe`, commit `1f9e0018717eed336657685afb0a687fb211943e`)
- Dataset: `manasreddyarumalla/openamrobot-ag04-pick-lift`
- Archivo congelado S11/S14: https://huggingface.co/4u-79/openamrobot-ag06-act-s11
