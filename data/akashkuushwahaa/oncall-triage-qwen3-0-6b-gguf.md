# akashkuushwahaa/oncall-triage-qwen3-0.6b-GGUF

## Resumen

oncall-triage-qwen3-0.6b-GGUF es un modelo de clasificación de alertas de Kubernetes afinado a partir de Qwen/Qwen3-0.6B por el usuario akashkuushwahaa. Su función es leer una alerta de Alertmanager (nombre, etiquetas y anotaciones) y devolver una única categoría entre 10 fallos conocidos o la etiqueta `unknown` cuando el patrón no coincide con ninguno. El objetivo es actuar como primer filtro de triaje en sistemas de respuesta a incidentes, derivando a un modelo mayor únicamente los casos que no reconoce.

El modelo está pensado para un dominio muy estrecho: los 10 fallos provienen de ejecuciones de caos de una aplicación de demostración concreta y la clase `unknown` se construye a partir de las reglas por defecto de kube-prometheus-stack 96.5.0. Con 0.6 mil millones de parámetros y una ventana de contexto de 1024 tokens, ocupa unos 397 MB en cuantización Q4_K_M y responde en torno a 0,7 segundos por alerta en CPU de portátil, lo que permite desplegarlo dentro del propio clúster sin GPU dedicada.

Su relevancia actual radica en que forma parte del proyecto open source On-call Copilot como paso de triaje previo a un modelo de mayor tamaño que diagnostica el incidente y exige evidencia del clúster. La licencia Apache 2.0 y el formato GGUF compatible con Ollama facilitan su integración en un Helm chart que lo descarga por defecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), afinado con QLoRA sobre Qwen/Qwen3-0.6B |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B; el recuento del repositorio no está verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia usada en entrenamiento; alertas más largas pueden truncarse) |
| Tipos de cuantización | GGUF Q4_K_M (único archivo publicado, 397 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con archivos `template` y `params` de plantilla de chat y token de parada |

## Arquitectura y entrenamiento

El modelo es un Qwen3-0.6B de arquitectura transformer decoder-only, adaptado mediante QLoRA en 4 bits sobre `unsloth/Qwen3-0.6B`. La configuración del ajuste es r=16, 3 épocas, tasa de aprendizaje 2e-4, secuencia máxima de 1024 tokens, pérdida calculada solo sobre la respuesta (completion-only loss) y modo de razonamiento desactivado (sin etiquetas think). Todo el entrenamiento se realizó en una única GPU de portátil RTX 4050 con 6 GB de VRAM.

El conjunto de datos consta de 594 filas de entrenamiento y 66 de validación, con 60 ejemplos por clase. Las 10 categorías de fallo (oom, bad_deploy_crash, bad_image, bad_deploy_errors, bad_probe, dependency_down, cpu_saturation, resource_exhaustion, slow_dependency y disk_pressure) se obtuvieron a partir de alertas recogidas en ejecuciones de caos de la aplicación de demostración y se aumentaron posteriormente. La clase `unknown` se derivó de las reglas por defecto de kube-prometheus-stack 96.5.0, dejando fuera uno de cada tres grupos de reglas para las pruebas. La precisión de validación reportada es de 66/66.

## Capacidades

- Clasificación de alertas de Kubernetes en una de 11 categorías exactas (10 fallos y `unknown`), con salida estructurada JSON validada mediante el parámetro `format` de Ollama.
- Devolución de un campo `confidence` numérico, aunque no está calibrado (todas las etiquetas de entrenamiento usaron 0,9).
- Detección explícita de casos fuera de dominio mediante `unknown`, lo que permite el enrutamiento a modelos mayores.
- Ejecución en CPU con latencia moderada (mediana de 0,67-0,71 s por alerta en un portátil).
- Integración con Ollama y despliegue dentro de Kubernetes como pod de triaje.
- Funcionamiento con la plantilla de chat y el prompt de sistema exactos usados en entrenamiento; no requiere modo de razonamiento.
- Clasificación de texto en inglés; no multilingüe.

## Casos de uso

- Triaje automático en un clúster de Kubernetes: un controlador recibe las alertas de Alertmanager, las envía al modelo y obtiene una categoría preliminar que etiqueta el incidente antes de que intervenga un operador. El tamaño y la latencia del modelo permiten hacerlo en el propio nodo sin GPU.
- Enrutamiento por prioridad: las categorías reconocidas (por ejemplo, `oom` o `cpu_saturation`) dirigen la alerta a runbooks específicos, mientras que `unknown` se envía al modelo principal de diagnóstico de On-call Copilot o a un LLM mayor vía API.
- Filtro de ruido en guardias: el modelo descarta alertas que no coinciden con los patrones conocidos y reduce el volumen de notificaciones que llegan al operador en el turno de guardia.
- Evaluación rápida de cambios en reglas de alertado: al ser un clasificador con salida acotada, sirve para comprobar si una nueva regla produce una categoría reconocida o cae en `unknown`, útil en pipelines de preproducción.
- Copiloto de incidentes con validación humana: dentro de On-call Copilot la respuesta del modelo actúa solo como pista; el diagnóstico final lo genera un modelo mayor que debe citar evidencia del clúster y cada remedio necesita aprobación humana.
- Prototipado y demos en portátil: un investigador puede replicar en local el flujo completo de triaje (Ollama + kube-prometheus-stack) sin provisionar infraestructura de GPU.
- Base para adaptar el dominio a otros clústeres: el procedimiento de QLoRA documentado (594 filas, RTX 4050) permite reentrenar el clasificador con alertas propias de una organización.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en CPU de portátil a través de Ollama (salvo Gemini, ejecutado por API). Tiempos en mediana.

| Conjunto de prueba | On-call triage (Qwen3-0.6B) | Gemini 3.5-flash-lite | Qwen3-0.6B base |
|---|---|---|---|
| 30 alertas de demostración reservadas, categoría correcta | 30/30 (0,71 s) | 23/30 (2,21 s) | 15/30 (8,52 s) |
| 51 alertas ascendentes no vistas, respuesta `unknown` | 50/51 (0,67 s) | no ejecutado | 15/51 (8,17 s) |

El autor advierte de que las alertas de demostración son plantillas: 360 de los 600 ejemplos de entrenamiento coinciden con una alerta de prueba salvo el nombre de pod, la huella, el instante y los valores medidos, por lo que el 30/30 refleja reconocimiento y no generalización. Del mismo modo, las 51 alertas ascendentes son sintéticas y provienen de reglas de kube-prometheus-stack, de modo que el 50/51 mide en gran parte la capacidad de no clasificar como alerta de demostración. Cuatro de esas 51 son casi copias de reglas de entrenamiento. No se han publicado otros benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el artefacto GGUF Q4_K_M ocupa 397 MB y se ejecuta en CPU, por lo que un servidor con 1 GB de RAM libre sería suficiente.
- GPU recomendadas: no requiere GPU; el autor ejecuta la inferencia en CPU de portátil. El entrenamiento (QLoRA 4 bits, 0,6 B) cabe en una RTX 4050 con 6 GB de VRAM.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1 GB de VRAM sería suficiente; no hay medida de latencia en GPU publicada.
- Opciones de despliegue: Ollama (`ollama pull hf.co/akashkuushwahaa/oncall-triage-qwen3-0.6b-GGUF:Q4_K_M`) y despliegue en Kubernetes mediante el Helm chart de On-call Copilot. No se documentan configuraciones para llama.cpp, vLLM o TGI, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput: mediana de 0,67-0,71 s por alerta en CPU de portátil con Ollama; no se informa de throughput bajo carga concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oncall-triage-qwen3-0.6b-GGUF | 0,6 B | 1024 tokens | 30/30 en demo, 50/51 en `unknown` (CPU/Ollama) | Apache 2.0 | GGUF en HF, integrado en On-call Copilot |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible | 15/30 en demo, 15/51 en `unknown` | Apache 2.0 | HF, Ollama (`qwen3:0.6b`) |
| Gemini 3.5-flash-lite | no disponible | no disponible | 23/30 en demo | Propietaria | API de Google |
| Clasificadores de alertas de Kubernetes genéricos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa solo es posible con el Qwen3-0.6B base y con Gemini en el conjunto de demostración. El modelo afinado supera al base tanto en precisión como en latencia (0,71 s frente a 8,52 s) y responde `unknown` en 50 de 51 alertas no vistas frente a 15 del base.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo reconoce 10 fallos de una aplicación de demostración concreta. No es un clasificador general de alertas y debe devolver `unknown` para todo lo demás.
- Riesgo de sobreajuste a plantillas: 360 de 600 ejemplos de entrenamiento comparten estructura con las alertas de prueba, por lo que las métricas publicadas sobreestiman la generalización.
- Las 51 alertas ascendentes de la evaluación son sintéticas y su resultado mide en gran parte la capacidad de detectar "esto no es una alerta de demostración".
- El campo `confidence` no está calibrado: todas las etiquetas de entrenamiento usaron el valor 0,9.
- La salida depende de la plantilla de chat y del prompt de sistema exactos usados en entrenamiento; cambios en el prompt o el uso del indicador `think` alteran el comportamiento. No se deben enviar literales de etiquetas think.
- Las alertas de más de 1024 tokens pueden truncarse, perdiendo parte de la información.
- La ventana de contexto de 1024 tokens es corta para alertas con anotaciones extensas.
- Solo soporta inglés.
- La licencia Apache 2.0 no impone restricciones de uso comercial, pero el autor no ofrece garantías de precisión en producción ni en entornos fuera de su aplicación de demostración.
- En una ejecución en vivo de 30 incidentes, 3 derivaron a Gemini porque el pod de Ollama se quedó sin memoria, lo que indica que el despliegue necesita límites de memoria adecuados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashkuushwahaa/oncall-triage-qwen3-0.6b-GGUF
- Repositorio On-call Copilot: https://github.com/akashkuushwahaa/On-call-Copilot
- Informe de evaluación de triaje: https://github.com/akashkuushwahaa/On-call-Copilot/blob/main/eval/TRIAGE.md
- Informe de evaluación general: https://github.com/akashkuushwahaa/On-call-Copilot/blob/main/eval/REPORT.md
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
