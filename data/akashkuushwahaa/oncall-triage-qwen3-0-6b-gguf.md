# akashkuushwahaa/oncall-triage-qwen3-0.6b-GGUF

## Resumen

`oncall-triage-qwen3-0.6b-GGUF` es un ajuste fino mediante QLoRA de Qwen3-0.6B, desarrollado por el usuario akashkuushwahaa, que clasifica alertas de Prometheus Alertmanager en Kubernetes en una de diez categorías de fallo (más una categoría `unknown`). Se distribuye en formato GGUF Q4_K_M (397 MB) y está pensado para ejecutarse en CPU dentro del propio clúster con Ollama, con un consumo de memoria de 1 GiB, como primer paso de triaje antes de delegar el diagnóstico en un modelo de mayor tamaño. Forma parte del proyecto On-call Copilot, un copiloto de incidentes instalable mediante Helm.

Su relevancia radica en su especialización extrema y su reducido coste: con solo 0,6 mil millones de parámetros y entrenamiento en una única GPU RTX 4050 de 6 GB, resuelve una tarea concreta de SRE (triaje de alertas) que un modelo base de este tamaño no resuelve. No es un clasificador general de alertas: está entrenado para reconocer diez tipos de fallo de una aplicación de demostración concreta y devolver `unknown` ante cualquier otra alerta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen3 (modelo base Qwen3-0.6B) |
| Parámetros totales | 0,6 mil millones (según el modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | Q4_K_M (archivo de 397 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos `template` y `params` para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-0.6B` cuantizado en 4 bits y se ajusta con LoRA de rango 16 durante 3 épocas, con tasa de aprendizaje 2e-4, secuencia máxima de 1024 tokens y función de pérdida solo sobre la completación (*completion-only loss*), con el modo de razonamiento desactivado. Todo el entrenamiento se realizó en una única RTX 4050 con 6 GB de VRAM.

El conjunto de datos contiene 594 filas de entrenamiento y 66 de validación, con 60 ejemplos por clase. Las diez clases de fallo provienen de alertas capturadas en ejecuciones de caos de la aplicación de demostración, aumentadas posteriormente. La clase `unknown` se construye a partir de las reglas de alerta por defecto de kube-prometheus-stack 96.5.0 con sus plantillas rellenadas; cada tercer grupo de reglas se reserva para evaluación. La precisión de validación reportada es 1,0 (66/66), pero las etiquetas de entrenamiento asignan a todas las clases una confianza fija de 0,9 (incluida `unknown`), por lo que la confianza de salida no está calibrada.

## Capacidades

- Clasificación de alertas de Kubernetes/Alertmanager en once categorías: `oom`, `bad_deploy_crash`, `bad_image`, `bad_deploy_errors`, `bad_probe`, `dependency_down`, `cpu_saturation`, `resource_exhaustion`, `slow_dependency`, `disk_pressure` y `unknown`.
- Generación de salida estructurada con los campos `category` y `confidence`.
- Mecanismo de rechazo: devuelve `unknown` ante alertas que no pertenecen a las diez clases conocidas, para delegar en un modelo mayor.
- Formato conversacional compatible con la plantilla de chat de Qwen3 y con Ollama.
- Procesamiento de la alerta serializada como JSON con los campos `fingerprint`, `alertname`, `namespace`, `pod`, `labels`, `annotations` y `starts_at`.
- Sin capacidades de razonamiento extendido: el modo `think` está desactivado en entrenamiento y el autor advierte de no enviar `think: false`, ya que altera el prompt entrenado.
- Solo inglés.

## Casos de uso

- Triaje de alertas en clúster: integrado en On-call Copilot mediante `ollama.enabled=true`, el modelo clasifica cada alerta entrante en CPU con 1 GiB de memoria y una latencia mediana de 0,67-0,71 s, filtrando y etiquetando antes de invocar a un modelo mayor.
- Enrutamiento de incidentes: la categoría devuelta permite dirigir la alerta al runbook o al equipo correspondiente sin intervención humana en el primer nivel.
- Filtrado previo de alertas irrelevantes: la salida `unknown` descarta alertas de infraestructura estándar de kube-prometheus-stack y evita costes de diagnóstico innecesarios.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con Ollama, es viable en nodos sin GPU o en clústeres de desarrollo k3d.
- Redacción de pipelines de observabilidad: la salida JSON estructurada (`{"category": str, "confidence": float}`) se puede consumir directamente en un flujo automatizado de gestión de incidentes.
- Ahorro en costes de API: al resolver la mayor parte del triaje localmente, reduce las llamadas a modelos externos como Gemini.
- Pruebas y demostraciones de agentes SRE: sirve como pieza de referencia para prototipar copilotos de incidentes con presupuesto de memoria reducido.

## Benchmarks y rendimiento

| Conjunto | Este modelo | Gemini `3.5-flash-lite` | Base `qwen3:0.6b` |
|---|---|---|---|
| 30 alertas de demostración reservadas, categoría correcta | 30/30, p50 0,71 s | 23/30, p50 2,21 s | 15/30, p50 8,52 s |
| 51 alertas reservadas de kube-prometheus-stack, respuesta `unknown` | 50/51, p50 0,67 s | no disponible | 15/51 |

Todas las mediciones se realizaron en CPU de portátil con Ollama y Vulkan desactivado. En una ejecución en vivo de 30 incidentes sobre k3d con este modelo como paso de triaje, triaje correcto en 27 incidentes; 3 recurrieron a Gemini tras un OOM-kill del pod de Ollama. El resultado extremo a extremo (con diagnóstico de Gemini) alcanzó un 100 % de precisión de categoría y un 83 % de precisión de acción.

Precisión de validación reportada: 1,0 (66/66).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q4_K_M ocupa 397 MB y el autor indica 1 GiB de memoria (RAM) en ejecución con Ollama.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en una RTX 4050 de 6 GB.
- Cabe en cualquier GPU consumer y también en CPU de portátil, según las mediciones del autor.
- Opciones de despliegue: Ollama (opción principal, con `ollama pull hf.co/akashkuushwahaa/oncall-triage-qwen3-0.6b-GGUF:Q4_K_M`), cualquier motor compatible con GGUF; en On-call Copilot se instala mediante un chart de Helm.
- Latencia medida: p50 de 0,67-0,71 s por petición en CPU de portátil con Ollama; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oncall-triage-qwen3-0.6b-GGUF | 0,6 mil millones | 1024 tokens (entrenamiento) | Clasificación de alertas Kubernetes en 11 categorías | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B base (`qwen3:0.6b`) | 0,6 mil millones | Contexto nativo de Qwen3 | Propósito general, no especializado en alertas | Apache 2.0 | Hugging Face / Ollama |
| Gemini `3.5-flash-lite` | No disponible | No disponible | Propósito general, usado como referencia en la evaluación | Propietaria | API de Google |

El modelo base obtiene 15/30 en alertas de demostración frente a 30/30 del ajuste, y 15/51 en alertas `unknown` frente a 50/51. Gemini `3.5-flash-lite` obtiene 23/30 en el primer conjunto con una latencia mediana de 2,21 s, más de tres veces superior a la del modelo ajustado.

## Limitaciones y advertencias

- Conocimiento limitado a una única aplicación de demostración: solo clasifica sus diez tipos de fallo; no es un clasificador general de alertas.
- Riesgo de sobreajuste a plantillas: 360 de los 600 ejemplos de entrenamiento de fallos de demostración coinciden con alertas de evaluación salvo en nombre de pod, huella, hora y valores medidos; la puntuación de demostración mide reconocimiento de plantillas conocidas.
- El conjunto de alertas upstream reservadas es sintético y difiere en superficie (URL de runbooks, etiquetas), por lo que el 50/51 mide más "no es una alerta de demostración" que comprensión real; 4 de las 51 son copias casi idénticas de reglas de entrenamiento.
- Las alertas de más de 1024 tokens pueden truncarse.
- Confianza no calibrada: todas las etiquetas de entrenamiento usan 0,9, incluida `unknown`.
- Solo inglés.
- La salida es una pista; en On-call Copilot el diagnóstico debe citar evidencia del clúster textualmente y toda corrección requiere aprobación humana.
- No enviar `think: false`: modifica el prompt entrenado y degrada el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashkuushwahaa/oncall-triage-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Proyecto On-call Copilot: https://github.com/akashkuushwahaa/On-call-Copilot
