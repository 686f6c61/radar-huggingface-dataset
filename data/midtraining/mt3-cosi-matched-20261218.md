# midtraining/mt3-cosi-matched-20261218

## Resumen

`midtraining/mt3-cosi-matched-20261218` no es un modelo listo para usar, sino un paquete de código de experimentación para un estudio de *mid-training* sobre Qwen3-1.7B. Lo publica el usuario `midtraining` el 18 de diciembre de 2026 y reutiliza el código y el estado de un entrenamiento previo identificado como `mt3-late8b-20261201/source`, que parte de un punto de control de 7B con 7.601 pasos y 7.000.358.857 tokens objetivo de texto.

El experimento compara dos ramas de mid-training sobre el mismo corpus: una rama "S" con entrenamiento alternado y una penalización KL de límite 0,3, y una rama "Plain" que elimina descripciones y relleno del texto de entrada al estudiante, aplicando solo entropía cruzada sobre el texto principal y desactivando la pasada del profesor y la KL. Ambas ramas continúan desde el mismo punto de datos de 7B con un presupuesto nominal de 1B de tokens (1.229 pasos, 983.275.479 tokens objetivo reales) y después se someten a un SFT completo sin descripciones de dos épocas (22.360 pasos, 1.430.994 ejemplos, 972.337.132 tokens).

La relevancia es metodológica: el paquete define métricas de evaluación emparejadas (la diferencia de pérdida con descripción B y el coste en texto desnudo P) y un protocolo de verificación reproducible en CPU y GPU, con comprobaciones SHA256, evaluación estándar de 18 tareas y una evaluación complementaria de 18 tareas con descripciones congeladas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete no contiene pesos; el código reutiliza la pila de entrenamiento de `mt3-late8b-20261201` y menciona Qwen3-1.7B como modelo base de la rama experimental) |
| Parámetros totales | No disponible en el paquete; el punto de partida del mid-training es un punto de control de 7B |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No contiene pesos; el repositorio son scripts y configuración (tamaño total del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura del modelo en detalle: hereda la del modelo sobre el que se aplica el mid-training, que según el propio README es un punto de control de 7B con 7.601 pasos previos y 7.000.358.857 tokens de texto objetivo consumidos. La rama experimental declarada en el repositorio es Qwen3-1.7B, sobre la que se ejecutan dos ramas de mid-training "de último tramo" desde el mismo punto de datos de 7B con un presupuesto nominal de 1.000 millones de tokens.

Los datos de entrenamiento no están incluidos: el repositorio solo contiene código de lanzamiento y verificación, y el README indica explícitamente que no incluye datos de entrenamiento, componentes de puntuación, claves ni pesos. La innovación técnica que documenta es el par de ramas controladas: la rama S mantiene el entrenamiento alternado original con KL de límite 0,3; la rama Plain conserva la misma búsqueda de anotaciones, el mismo salto de faltantes, los mismos marcadores de prefijo y la misma posición del texto, pero alimenta al estudiante sin descripciones ni relleno y calcula solo entropía cruzada sobre el texto principal, anulando la pasada directa del profesor y la KL. La evaluación superior se hace con SFT completo sin descripciones de Tülu a dos épocas sobre el punto final de cada rama.

## Capacidades

- No aplica como modelo de inferencia: el repositorio no incluye pesos ni una pipeline declarada.
- Automatiza un protocolo de mid-training reproducible con etapas separadas para preparación en CPU, mid-training, verificación, microajuste y recogida de resultados.
- Ejecuta verificaciones de integridad: comprobación SHA256 del paquete, sumas de comprobación del entrenador y del punto de entrada de microajuste, y lectura completa de pesos, cursor y anotaciones en la precomprobación.
- Registra 8 × 1.229 registros por paso (tokens preempaquetados, huellas de metadatos, número real de objetivos, origen, tasa de aprendizaje, vistas y KL).
- Ejecuta evaluación estándar de 18 tareas por pregunta con análisis numérico estricto para matemáticas, y una evaluación independiente de 18 tareas con descripciones congeladas mediante `with_description.py`.
- Genera paquetes de resultados anonimizados (`PP_results_*.tar.gz`, `PP_sit_*.json.gz`) sin pesos, preguntas originales, texto de salida ni configuración de rutas.
- Gestiona reanudación tras interrupción: reutiliza las fases completadas y delega los puntos de reanudación al script original.

## Casos de uso

- Reproducción de experimentos de mid-training en un clúster propio: el paquete estructura la ejecución en `prepare`, `mt both`, `verify`, `ft S`, `ft Plain` y `collect`, asignando 8 GPUs al mid-training y 4+4 al microajuste, con presupuesto estimado de 354–396 horas-GPU totales.
- Estudio comparativo de la combinación "descripción + KL" frente a entropía cruzada pura sobre texto principal: las métricas B y P permiten cuantificar el efecto de quitar descripciones en un protocolo con empaquetado fijo.
- Auditoría de integridad de entrenamientos reproducibles: las sumas SHA256, la comprobación de las 8 × 1.229 alertas por paso y la verificación de los puntos de control finales sirven como patrón de validación para cualquier ejecución en clúster.
- Evaluación estándar y con descripciones congeladas: los scripts ejecutan 18 tareas con análisis numérico estricto en matemáticas, evaluaciones de HumanEval y MBPP con sus reglas originales, y un conjunto complementario con descripciones fijas.
- Reproducción con presupuesto controlado: el paquete puede usarse en una sola ventana de 8 GPUs con ejecución en serie del mid-training y microajuste 4+4 en paralelo, con presupuesto estimado de 44–50 horas.
- Diagnóstico de puntos de control intermedios: la protección de instantánea `epoch1_inference/` permite guardar la primera época completa del microajuste para inferencia sin conservar el optimizador, con comprobación SHA256 y marcador `EPOCH1_SAVED`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio define la evaluación emparejada (B = 1000 × (pérdida con descripción de Plain − pérdida con descripción de S), P = 1000 × (pérdida desnuda de S − pérdida desnuda de Plain)), pero no incluye valores numéricos de resultados.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete no contiene pesos ni guía de inferencia.
- GPU recomendadas: el README indica un nodo con 8 GPUs (CUDA_VISIBLE_DEVICES), 8 GPUs en serie para el mid-training y dos grupos de 4 GPUs en paralelo para el microajuste de las ramas S y Plain; el modelo concreto no se especifica.
- Cabida en GPU de consumidor: no disponible.
- Opciones de despliegue: no aplica como modelo (no hay pesos); el paquete documenta una pila de entrenamiento y evaluación con vLLM, Piston, un clasificador congelado y la edición mathdiag del 11 de diciembre de 2026 como dependencias.
- Latencia y rendimiento: no disponible. El README estima 130–156 horas-GPU para el mid-training y 224–240 horas-GPU para SFT más evaluación (total 354–396 horas-GPU, aproximadamente 44–50 horas en una ventana de 8 GPUs), weiteren como referencia histórica 1,3 horas-GPU por rama en el plan de evaluación complementaria, con 3–5 horas-GPU recomendadas en total.

## Comparativa con modelos similares

| Aspecto | Este paquete | Qwen3-1.7B (modelo base citado) | `mt3-late8b-20261201` |
|---|---|---|---|
| Naturaleza | Código de experimento | Peso del modelo | Código de entrenamiento previo |
| Parámetros | No aplica (sin pesos) | 1,7B (según el README) | Punto de partida de 7B |
| Longitud de contexto | No disponible | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Contenido | Scripts y configuración | Pesos | Estado y código originales |

No se dispone de datos de parámetros, contexto, rendimiento ni licencia del resto de alternativas en la información suministrada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, pipeline ni licencia explícita: no es desplegable como modelo sin el estado de entrenamiento original.
- El experimento requiere el entorno original ya desplegado (código de entrenamiento `late8b`, Piston, clasificador congelado y la versión de mathdiag del 11 de diciembre de 2026) y su propio `local_paths.json`; si un componente falta o la suma SHA256 no coincide, el README instruye a detenerse y descartar el error.
- Sesgos conocidos: no disponible. Los idiomas declarados son chino e inglés.
- Riesgo de alucinación: no disponible. No es un modelo generativo desplegable.
- Restricciones de licencia para uso comercial: no disponible.
- El paquete tiene dependencias de entorno no portables: rutas absolutas, estado U7 con cursor rank 0 en 11.408.249 y requisito de espacio en el disco de `runs` para instantáneas (`epoch1_inference/`), con riesgo de fallo si falta espacio.
- Riesgos operativos del experimento: interrumpir o copiar el trabajo está explícitamente prohibido; no se deben iniciar dos comandos en el mismo grupo de GPUs; las etapas consumen horas-GPU significativas y pueden fallar por causas de cola, IO, evaluación y reintentos.
- Los resultados deben interpretarse como una comparación de la combinación "descripción + KL" frente a entropía cruzada pura sobre texto principal; no aíslan el efecto de la KL ni de la descripción por separado, y no debe tomarse la rama Plain como una línea base regular sin anotaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midtraining/mt3-cosi-matched-20261218
- Dependencia mathdiag (versión del 11 de diciembre de 2026): https://huggingface.co/midtraining/mt3-mathdiag-20261209/tree/c00cf0eee7ca37f0011ec8f7fe3c967ee15e1324
- Evaluación sitbench: https://huggingface.co/midtraining/mt3-sitbench-20261203
