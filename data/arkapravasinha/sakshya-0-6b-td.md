# arkapravasinha/sakshya-0.6b-td

## Resumen

Sakshya 0.6B TD es un modelo pequeno de codigo abierto especializado en "decisiones tipadas" (typed decisions): recibe un texto y una o varias preguntas con opciones cerradas y devuelve siempre una respuesta perteneciente al conjunto permitido, acompanada de una probabilidad o de un numero entero. Lo desarrolla el usuario arkapravasinha y se publica bajo licencia Apache 2.0 el 22 de diciembre de 2026. El modelo nunca genera texto libre, lo que lo hace adecuado para flujos de triaje y agentes donde la salida debe ser estructurada y validable.

Se trata de un ajuste fino mediante LoRA (rango 16) sobre el modelo base Qwen/Qwen3-0.6B, al que se anade una cabeza de decision tipo transformer y una cabeza de conteo, sumando 45 millones de parametros entrenados. Esta variante concreta (`-td`) esta especializada en el conjunto de datos typed-decisions, con contexto de entrada de hasta 2.048 tokens y soporte unicamente para ingles. Su relevancia actual radica en proponer una alternativa compacta y determinista a los LLM generativos para tareas de clasificacion y enrutamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-0.6B con LoRA (rango 16) y cabeza de decision transformer y cabeza de conteo |
| Parametros totales | Base Qwen3-0.6B mas 45M parametros entrenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y aplica un ajuste LoRA de rango 16, complementado con una pequena cabeza de decision transformer para las preguntas de tipo clasificacion (choice, boolean, score) y una cabeza de conteo para preguntas de tipo integer en el rango 0 a 1000. El entrenamiento se realizo en un Apple M4 Max, lo que confirma que es un modelo disenable en hardware de consumo.

Los datos de entrenamiento consisten primero en el conjunto del modelo general Sakshya y despues en 3 epocas sobre 1.080 ejemplos de typed-decisions mas copias aumentadas. Algunas fuentes tienen licencias CC BY o CC BY-SA; los conjuntos con licencias no comerciales o poco claras se utilizaron solo para evaluacion. Las etiquetas de typed-decisions provienen de modelos profesor y no de anotadores humanos. El diseno original preve recopilar evidencia en varios pasos internos, aunque el autor advierte que en pruebas de versiones anteriores esos pasos adicionales apenas modificaban las respuestas.

## Capacidades

- Clasificacion con etiquetas cerradas y probabilidad asociada (tipos choice, boolean y score).
- Preguntas de conteo con respuesta entera entre 0 y 1000 (tipo integer, sin probabilidad).
- Resolucion de varias preguntas simultaneas sobre el mismo texto.
- Indicador de escalado (`escalate`) para preguntas que el modelo no puede resolver con confianza.
- Modo zero-shot: admite opciones y definiciones arbitrarias en la consulta.
- Salida estrictamente estructurada: el modelo nunca produce texto libre.
- Entrada en ingles de hasta 2.048 tokens.

## Casos de uso

- Triaje de agentes y operaciones: decidir si una ejecucion debe continuar, escalarse a revision humana o detenerse, usando preguntas de tipo choice y boolean con probabilidad asociada.
- Enrutamiento de tickets de soporte: clasificar incidencias en categorias predefinidas y marcar las ambiguas con la bandera de escalado para que las revise una persona.
- Validacion de estado en pipelines: responder a preguntas boolean del tipo "se completo la orden" o "la llamada tuvo exito" a partir de registros de ejecucion, evitando salidas no parseables.
- Conteo rapido sobre registros: extraer recuentos de eventos descritos en texto mediante preguntas integer, util para contadores y metricas de proceso.
- Clasificacion de sentimiento o spam en texto corto en ingles, tareas para las que el autor declara resultados en conjuntos de evaluacion dedicados.
- Clasificacion zero-shot con definiciones personalizadas: el modelo mantiene rendimiento cuando se intercambian las definiciones de las etiquetas, segun los benchmarks del autor.
- Filtros de moderacion o cumplimiento con salida determinista: al restringir la salida a un conjunto finito de etiquetas, se simplifican las comprobaciones de postprocesado en produccion.

## Benchmarks y rendimiento

Resultados de exactitud publicados por el autor, comparados con Laya 0.5.12:

| Benchmark | Sakshya | Laya | Sakshya-td | Laya-td |
|---|---|---|---|---|
| General tasks | 0.823 | 0.736 | 0.815 | No disponible |
| Held-out datasets | 0.800 | 0.764 | 0.800 | No disponible |
| typed-decisions | 0.436 | 0.363 | 0.757 | 0.766 |
| typed-decisions, long inputs | 0.376 | 0.253 | 0.508 | 0.473 |
| typed-decisions, swapped definitions | 0.353 | 0.341 | 0.746 | 0.567 |

El autor advierte que estas cifras pueden ser optimistas: los datos de entrenamiento se seleccionaron despues de observar resultados previos sobre estos benchmarks, no estan confirmados sobre conjuntos de test nuevos y proceden de una unica ejecucion de entrenamiento. Dos diferencias no son estadisticamente significativas: Sakshya-td frente a Laya-td en typed-decisions, y Sakshya frente a Laya en definiciones intercambiadas.

## Requisitos de hardware

- El modelo base Qwen3-0.6B ocupa aproximadamente 1,5 GB en descarga; el repositorio de Sakshya 0.6B TD ocupa 0,2 GB (adaptadores y cabezas). La VRAM estimada en fp16 se situa alrededor de 1,5 a 2 GB para el base mas los componentes entrenados, aunque no hay cifras oficiales publicadas.
- Soporta ejecucion en MPS, CUDA o CPU, segun la documentacion de la libreria `sakshya`.
- El entrenamiento se completo en un Apple M4 Max, por lo que cabe en hardware de consumo con memoria unificada; no se detallan GPUs concretas recomendadas.
- El autor no publica opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; la unica via documentada es la libreria `sakshya` instalada desde GitHub con Python 3.12.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sakshya 0.6B TD | Qwen3-0.6B + 45M entrenados | 2.048 tokens | Decisiones tipadas especializado | Apache 2.0 |
| Sakshya 0.6B (general) | Qwen3-0.6B + 45M entrenados | 2.048 tokens | Decisiones tipadas general | Apache 2.0 |
| Laya 0.5.12 | No disponible | No disponible | Decisiones tipadas | No disponible |
| Qwen3-0.6B | 0,6B | No disponible en esta informacion | LLM generativo general | Licencia de Qwen3 (no especificada here) |

El autor recomienda usar la variante `-td` para tareas de tipo typed-decisions: en esa evaluacion, la eleccion de la respuesta mas frecuente logra 0,461, por encima del modelo general Sakshya, pero muy por debajo de Sakshya-td (0,757). El modelo general obtiene mejores resultados en las tareas generales porque fue entrenado sobre esas familias de tareas.

## Limitaciones y advertencias

- La precision varia segun la tarea; el autor recomienda probar el modelo con ejemplos propios antes de confiar en el.
- Los recuentos grandes son estimaciones y contar eventos descritos en prosa es menos fiable.
- La recopilacion de evidencia en varios pasos internos apenas cambio las respuestas en versiones anteriores segun las pruebas del autor.
- Las etiquetas de typed-decisions proceden de modelos profesor, no de anotadores humanos, lo que introduce sesgos heredados de esos modelos.
- El modelo solo admite ingles y un maximo de 2.048 tokens de entrada.
- No debe usarse para decisiones sobre salud, credito, seguridad o derechos legales sin revision humana.
- Los resultados solo proceden de una ejecucion de entrenamiento y los datos de entrenamiento se filtraron tras observar benchmarks, por lo que las cifras pueden ser optimistas.
- Las restricciones de licencia de las fuentes de datos: algunos conjuntos son CC BY o CC BY-SA, y los de licencia no comercial o poco clara solo se usaron en evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/arkapravasinha/sakshya-0.6b-td
- Modelo general Sakshya 0.6B: https://huggingface.co/arkapravasinha/sakshya-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la libreria Sakshya: https://github.com/arkapravasinha/sakshya
