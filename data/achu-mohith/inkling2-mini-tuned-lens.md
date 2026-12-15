# achu-mohith/inkling2-mini-tuned-lens

## Resumen

Inkling 2 Mini tuned lens v0.4 es un conjunto de traductores afines (affine translators) de rango 256 entrenados sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo de lenguaje independiente, sino un artefacto de interpretabilidad: una "lente ajustada" (tuned lens) que permite proyectar los estados ocultos intermedios del modelo base hacia el espacio de distribuciones de siguiente token, aproximando lo que el modelo "piensa" en cada visita (capa) concreta.

El paquete contiene traductores para las visitas 12, 24, 34, 35, 36, 43, 44, 45, 46 y 47. Cada traductor aplica la transformación `h + (h @ down) @ up + bias` al estado que entra en su visita, y después se aplica la normalización final y la cabeza de salida de Inkling. Se entrenaron con divergencia KL sobre el vocabulario completo respecto a la distribución final de siguiente token del modelo base.

El interés actual radica en que este tipo de lentes ajustadas son herramientas clave para interpretabilidad mecanística y para el seguimiento de representaciones internas en modelos de razonamiento. El autor lo publica en el contexto de la Looped Lens Challenge de NDIF, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductores afines (rank-256) sobre estados ocultos de un transformer; no es un modelo generativo independiente |
| Parametros totales | No disponible (depende de la dimensión oculta del modelo base; no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible; los pesos se publican en bfloat16 safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

Cada traductor es una transformación afín de rango 256 con la forma `h + (h @ down) @ up + bias`, donde `down` y `up` son matrices de proyección de bajo rango y `bias` es un término aditivo. La lente toma el estado oculto `h` que entra en una visita concreta, lo transforma y aplica después la normalización final y la cabeza de salida del modelo `Inkling-2-Mini` para obtener una distribución sobre el vocabulario. Se incluyen traductores para diez visitas: 12, 24, 34, 35, 36, 43, 44, 45, 46 y 47.

El entrenamiento se realizó localmente con divergencia KL sobre el vocabulario completo frente a la distribución final de siguiente token de Inkling. NDIF capturó todas las posiciones de token en 160 pasajes de entrenamiento y 40 pasajes de validación del conjunto WikiText-2 raw (`Salesforce/wikitext`). Una cuarta parte de los pasajes de cada partición utiliza la plantilla de chat de Inkling con la respuesta del asistente iniciada, de modo que la lente se ajusta tanto a texto plano como a formato conversacional.

## Capacidades

- Proyección interpretativa de estados ocultos intermedios a distribuciones de siguiente token en diez visitas concretas.
- Aproximación de la distribución final del modelo base mediante divergencia KL de vocabulario completo.
- Funciona sobre texto plano y sobre secuencias con plantilla de chat (respuesta del asistente iniciada).
- No genera texto por sí misma: requiere el modelo base `thinkingmachines/Inkling-2-Mini` y su cabeza de salida.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios.
- Capacidades multilingües: no disponibles (dependen del modelo base y no se documentan).

## Casos de uso

- Interpretabilidad mecanística: inspeccionar qué distribución de siguiente token predice el modelo en capas intermedias (por ejemplo, visitas 34-36) para estudiar cómo se forma la decisión final y detectar circuitos o representaciones latentes.
- Análisis de trayectorias de razonamiento: aplicar la lente en las visitas 43-47 para observar cómo evoluciona la distribución candidata a lo largo de las capas finales en tareas de razonamiento multi-paso.
- Detección de "puntos de decisión": comparar la distribución de la lente en visitas tempranas (12, 24) con la final para localizar en qué capa el modelo fija la respuesta, útil en estudios de calibración y confianza.
- Investigación sobre alineación y seguridad: monitorizar distribuciones intermedias para identificar representaciones asociadas a contenido no deseado antes de que se materialicen en la salida final.
- Evaluación comparativa de lentes: servir como referencia reproducible (con particiones de entrenamiento y validación documentadas sobre WikiText-2) en el marco de la Looped Lens Challenge de NDIF.
- Estudio de formato conversacional: analizar cómo cambia la distribución interna cuando la entrada usa la plantilla de chat con la respuesta del asistente iniciada frente a texto plano, gracias a que el entrenamiento incluyó ambos regímenes.
- Docencia y divulgación: ilustrar con un caso real y ligero (safetensors en bfloat16, rango 256) cómo funcionan las lentes ajustadas y la proyección de estados ocultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0.0 GB y los traductores son de rango 256 en bfloat16, por lo que el coste adicional sobre el modelo base es pequeño. El requisito dominante es el del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se especifican.
- GPU recomendadas: no disponibles; dependen del modelo base. Para el artefacto de lente en sí, cualquier GPU capaz de ejecutar el modelo base en bfloat16 es suficiente.
- Cabe en GPU de consumo: no disponible (depende del modelo base; el artefacto de lente por sí solo es ligero).
- Opciones de despliegue: carga directa de safetensors en PyTorch/Transformers junto con el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| achu-mohith/inkling2-mini-tuned-lens (v0.4) | Tuned lens (traductores afines rank-256) sobre Inkling-2-Mini | No disponible | No disponible | MIT | Hugging Face |
| achu-mohith/inkling2-mini-tuned-lens (v0.3) | Versión anterior de la misma lente | No disponible | No disponible | MIT | Hugging Face (tag v0.3) |
| Lentes ajustadas genéricas (p. ej. tuned-lens de Belrose et al.) | Metodología de lentes ajustadas | Depende del modelo base | Depende del modelo base | MIT/Apache según implementación | Repositorios públicos |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas concretas; la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma para producir texto, código ni respuestas; requiere el modelo base `thinkingmachines/Inkling-2-Mini`.
- Solo cubre diez visitas concretas (12, 24, 34, 35, 36, 43, 44, 45, 46 y 47); las predicciones en otras capas no están soportadas por esta release.
- La lente aproxima la distribución final del modelo base; no garantiza fidelidad perfecta y puede introducir sesgo de aproximación, especialmente en visitas tempranas.
- Entrenada sobre WikiText-2 raw (160 pasajes de entrenamiento, 40 de validación) con una cuarta parte en formato de chat; su generalización a dominios muy alejados (código, matemáticas, multilingüe) no está documentada.
- Idiomas soportados no disponibles; el comportamiento fuera del inglés no está evaluado.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base puede tener sus propias condiciones que deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigación sin validación comunitaria extensa.
- No se documentan requisitos de hardware ni latencias; en producción habría que medirlos sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/achu-mohith/inkling2-mini-tuned-lens
- Versión v0.3: https://huggingface.co/achu-mohith/inkling2-mini-tuned-lens/tree/56c538ed670e3cbbdbf264c1c2ab633b8f254ae4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/#competition
