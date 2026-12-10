# Code0000/flint-iq8r-control-vectors

## Resumen

`flint-iq8r-control-vectors` es un paquete de vectores de control (control vectors) para el modelo `flint-iq8r`, publicado por el usuario Code0000 bajo licencia Apache 2.0. No se trata de un modelo de lenguaje en sí, sino de un conjunto de artefactos de steering por activaciones (activation steering) que se aplican sobre un modelo base para modificar su comportamiento en inferencia sin reentrenar los pesos. El paquete sigue el formato CAST v3 y está diseñado para el runtime Radiance (PR #932), un motor de inferencia que soporta la inyección de vectores de control en capas intermedias.

El objetivo declarado es mejorar ligeramente el rendimiento agregado del modelo base en varias tareas (macro score de 0.5410 a 0.5482, es decir, +0.72 puntos porcentuales) mediante un enrutador lineal por dominio que selecciona el vector adecuado según la tarea. La banda de steering se sitúa en las capas 14 a 19 y el enrutador opera en la capa 26. El paquete incluye un fichero GGUF con los vectores y un JSON de configuración con parámetros como `alpha_think` (0.085) y `alpha_answer` (0.028).

Es relevante ahora porque ilustra una tendencia creciente: la personalización de modelos mediante intervención en el espacio de activaciones en lugar de fine-tuning completo, lo que reduce costes de cómputo y permite ajustes por dominio con artefactos de muy pocos parámetros (el repo ocupa 0.0 GB y el recuento reportado de parámetros en safetensors es de 182.272, coherente con tensores de steering, no con un modelo completo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre modelo base `flint-iq8r`; formato CAST v3 con enrutador lineal por dominio |
| Parametros totales | 182.272 (tensores de steering, no pesos de modelo completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base `flint-iq8r`) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en GGUF y JSON |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) + JSON (`control-vector.json`) |

## Arquitectura y entrenamiento

El paquete no entrena un transformer desde cero: genera vectores de dirección en el espacio de activaciones del modelo `flint-iq8r` y los aplica durante la inferencia en una banda concreta de capas (14 a 19). Un enrutador lineal situado en la capa 26 clasifica el dominio de la petición y selecciona el vector correspondiente, lo que permite un steering específico por tarea (instrucciones, ciencia, estilo, tool calling, grounding factual, uso agéntico). El esquema CAST v3 define parámetros separados para la fase de razonamiento (`alpha_think = 0.085`) y la fase de respuesta (`alpha_answer = 0.028`), con `think_end_id = -1` indicando que no se usa un token delimitador de fin de razonamiento.

No se dispone de información sobre el dataset de entrenamiento de los vectores, el número de tokens utilizados ni la metodología exacta de extracción (contrastive activation addition, diferencias de medias por clase u otra). La model card solo reporta la evaluación en subconjuntos retenidos por dominio (típicamente `n = 25` prompts por dominio), lo que limita la significancia estadística de las mejoras reportadas.

## Capacidades

- Modificación del comportamiento del modelo base `flint-iq8r` en inferencia mediante steering por activaciones, sin reentrenamiento.
- Enrutamiento por dominio: selecciona automáticamente el vector adecuado según la tarea (instrucciones, ciencia, estilo, tool calling, factual, agéntico).
- Ajuste diferenciado de la fase de razonamiento y de la fase de respuesta mediante los parámetros `alpha_think` y `alpha_answer`.
- Compatibilidad con el runtime Radiance (PR #932) y el formato CAST v3.
- No aporta capacidades nuevas por sí mismo: hereda las del modelo base (generación de texto, razonamiento, código, tool calling, etc.), que no se detallan en la información disponible.
- Soporte multilingüe: no disponible.
- No incluye visión, audio ni modo thinking propio; depende enteramente de `flint-iq8r`.

## Casos de uso

- Ajuste fino de comportamiento sin reentrenar: un equipo que ya despliega `flint-iq8r` con Radiance puede activar el paquete para modular respuestas por dominio sin tocar los pesos, reduciendo coste y riesgo de regresión en el pipeline.
- Mejora de razonamiento científico: el vector de dominio GPQA eleva la puntuación de 0.4000 a 0.4500 (+5 pp), útil en asistentes de investigación que responden preguntas de nivel graduate sobre química, física o biología.
- Tool calling en producción: el dominio BFCL mantiene la puntuación (0.8500) pero incrementa los tokens un 24,6 %, lo que puede interesar a quien priorice exhaustividad en la generación de llamadas a funciones frente a la latencia.
- Control de estilo anti-slop: el vector de WildBench preserva la puntuación (0.6271) y los tokens, permitiendo mantener un registro de escritura consistente en aplicaciones de generación de contenido.
- Puerta de seguridad en QA corto: el dominio Short-QA Control mantiene una puntuación perfecta (1.0000) con un incremento del 21,4 % en tokens, adecuado como filtro de respuestas breves en sistemas de moderación.
- Experimentación en investigación de interpretabilidad: sirve como caso práctico de activation steering con enrutador por dominio para estudiar cómo afectan las intervenciones en capas 14-19 al comportamiento del modelo.
- Despliegue agéntico multi-paso: el vector Agentic-Long mantiene la puntuación (0.1600) con +8,7 % de tokens, útil en pipelines de agentes donde se quiera forzar mayor detalle en la traza de razonamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor (subconjuntos retenidos, típicamente `n = 25` por dominio):

| Benchmark | Stock | Steered | Δ score | Δ tokens |
|---|---:|---:|---:|---:|
| IFEval (instruction following) | 0.6500 | 0.6500 | +0.00 pp | +0.0 % |
| GPQA (ciencia graduate) | 0.4000 | 0.4500 | +5.00 pp | -1.8 % |
| WildBench (estilo) | 0.6271 | 0.6271 | +0.00 pp | +0.0 % |
| BFCL (tool calling) | 0.8500 | 0.8500 | +0.00 pp | +24.6 % |
| SimpleQA (grounding factual) | 0.1000 | 0.1000 | +0.00 pp | +0.0 % |
| Agentic-Long (multi-step) | 0.1600 | 0.1600 | +0.00 pp | +8.7 % |
| Short-QA Control (seguridad) | 1.0000 | 1.0000 | +0.00 pp | +21.4 % |
| **Macro promedio** | **0.5410** | **0.5482** | **+0.72 pp** | **+1.6 %** |

El autor advierte explícitamente que estos vectores no se han evaluado en suites completas y que pueden existir regresiones no detectadas en otros benchmarks o cargas de trabajo.

## Requisitos de hardware

- El paquete en sí ocupa 0.0 GB y 182.272 parámetros, por lo que el coste de almacenamiento es despreciable.
- El requisito real de VRAM viene determinado por el modelo base `flint-iq8r`, cuyo tamaño y cuantización no se especifican en la información disponible.
- GPU recomendadas: no disponible; depende del modelo base y del runtime Radiance.
- Compatibilidad con GPU de consumo: no disponible; condicionada al modelo base.
- Despliegue: exclusivamente a través de Radiance (PR #932) con soporte CAST v3; requiere colocar `control-vector.gguf` y `control-vector.json` en el mismo directorio que el fichero `.rad` del modelo y activar `control-vector: on` en el YAML de configuración.
- Latencia y throughput: no disponibles; el steering añade un enrutador lineal en la capa 26 y modificaciones en capas 14-19, con impacto no cuantificado.

## Comparativa con modelos similares

| Paquete | Modelo base | Formato | Enrutador por dominio | Licencia | Evaluación |
|---|---|---|---|---|---|
| `flint-iq8r-control-vectors` | `flint-iq8r` | GGUF + JSON (CAST v3) | Sí (capa 26) | Apache 2.0 | Subconjuntos n=25 |
| Control vectors genéricos (p. ej. repE, CAA) | Cualquiera | Tensores direccionales | No | Variable | No disponible |
| Fine-tuning LoRA por dominio | Cualquiera | safetensors | No | Variable | No disponible |

No se dispone de información sobre otros paquetes CAST v3 comparables ni sobre el modelo base `flint-iq8r` en la documentación proporcionada.

## Limitaciones y advertencias

- Evaluación muy limitada: solo subconjuntos retenidos de ~25 prompts por dominio; las mejoras de +0.72 pp en macro promedio no son estadísticamente significativas y pueden no generalizar.
- Riesgo de regresiones no detectadas en otros benchmarks, casos límite o cargas de trabajo específicas, tal como advierte el propio autor.
- Dependencia total del modelo base `flint-iq8r` y del runtime Radiance (PR #932); no es portable a otros motores de inferencia sin adaptación.
- Incremento de tokens en varios dominios (BFCL +24,6 %, Short-QA +21,4 %, Agentic-Long +8,7 %), lo que encarece la inferencia en esos casos.
- SimpleQA se mantiene en 0.1000, un valor bajo que sugiere poca fiabilidad en grounding factual; no debe usarse como fuente de verdad sin verificación externa.
- Agentic-Long se queda en 0.1600, indicando capacidad limitada en razonamiento multi-paso con herramientas.
- Idiomas soportados no especificados; se heredan del modelo base, sin garantías.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `flint-iq8r` puede tener condiciones propias que no se detallan aquí.
- No hay información sobre sesgos, alucinación o comportamiento en producción más allá de las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/flint-iq8r-control-vectors
- Radiance PR #932 (CAST v3): https://codeberg.org/StillDeadcode/radiance/pulls/932
