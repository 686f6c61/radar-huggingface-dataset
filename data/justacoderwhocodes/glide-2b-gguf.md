# justacoderwhocodes/GLiDE-2B-GGUF

## Resumen

GLiDE-2B es un modelo de decisión desarrollado por Fastino que reformula la inferencia como un problema de clasificación en lugar de generación de texto. Dado un estado (contexto) y una o varias preguntas tipadas (`choice` con hasta 255 opciones, `noul` de sí/no y `score`), devuelve una probabilidad para cada opción mediante un único forward pass a través de una cabeza de lectura de decisión de 255 vías (`cls.output.weight`). No genera tokens: puntúa alternativas.

Esta ficha concreta corresponde a la cuantización Q5_K_M en formato GGUF publicada por el usuario `justacoderwhocodes`, derivada de `fastino/GLiDE-2B`. Su particularidad es que reincorpora el tensor de la cabeza de decisión (`cls.output.weight`, dimensiones `[2048, 255]`, F32) que la conversión estándar de llama.cpp (`convert_hf_to_gguf.py` / `gguf-my-repo`) descarta, ya que este tensor vive en el fichero `readout.safetensors` del repo original. Sin él, un GGUF autoconvertido se comporta como un modelo causal estándar y pierde su capacidad de decisión.

El modelo cuenta con 1.882.347.328 parámetros (aproximadamente 1,88 mil millones) y está pensado para integrarse en sistemas de agentes y motores de decisión que necesitan puntuar opciones discretas de forma determinista, como el motor `xman` de `qnx-tui`, que lee directamente `cls.output.weight` con una correspondencia posicional entre opción y fila de la matriz de lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión basado en transformer con cabeza de clasificación de 255 vías (readout posicional) |
| Parametros totales | 1.882.347.328 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); el repo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Fastino Community License (`fastino-community`, categoría `other`) |
| Formato de pesos | GGUF (con tensor `cls.output.weight` en F32 reincorporado) |

## Arquitectura y entrenamiento

La información disponible describe GLiDE-2B como un modelo de decisión con una cabeza de lectura de 255 vías (`cls.output.weight`, dimensiones `[2048, 255]`, F32). La inferencia consiste en un único forward pass que produce probabilidades para cada opción de una pregunta tipada, en lugar de una decodificación autorregresiva. Los tipos de pregunta soportados son `choice` (hasta 255 opciones), `noul` (sí/no) y `score`. El mapeo entre opción y puntuación es posicional: la opción *i* se puntúa con la fila *i* de la matriz de lectura.

No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias. La innovación técnica destacable de esta build es la preservación del tensor de decisión frente a la conversión estándar a GGUF, que lo elimina al residir en un fichero separado (`readout.safetensors`) del repositorio original.

## Capacidades

- Clasificación de decisión multiopción: puntúa hasta 255 alternativas por pregunta en un solo forward pass.
- Preguntas de sí/no (`noul`) con salida probabilística.
- Preguntas de tipo `score` para puntuación de opciones.
- Salida de probabilidades por opción, apta para selección determinista o muestreo controlado.
- Integración con motores de decisión que leen directamente `cls.output.weight` (por ejemplo, `xman` de `qnx-tui`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No realiza generación de texto libre: no es un modelo causal utilizable como chat o completado.
- Soporte de tool calling, agentes multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado el estado de la conversación y una lista de herramientas disponibles como opciones `choice`, el modelo devuelve la probabilidad de cada una y el orquestador selecciona la más probable, evitando la generación de texto y reduciendo latencia.
- Clasificación de intenciones en asistentes: con el mensaje del usuario como estado y las intenciones predefinidas como opciones, se obtiene una distribución de probabilidad directamente utilizable para umbrales de confianza.
- Toma de decisiones binarias en pipelines: preguntas `noul` para aceptar o rechazar candidatos (por ejemplo, filtrar respuestas antes de publicarlas) con una probabilidad calibrada.
- Puntuación de candidatos en ranking: usar preguntas `score` para ordenar respuestas, fragmentos o acciones según su idoneidad respecto al estado.
- Políticas de decisión en entornos simulados: integrar el modelo como función de política que puntúa acciones discretas en un bucle de control o simulación.
- Moderación y triaje: clasificar contenido entrante en categorías predefinidas mediante preguntas `choice`, con la ventaja de un único forward pass y salida probabilística auditable.
- Selección de siguiente paso en flujos multi-etapa: puntuar las transiciones posibles de un flujo de trabajo y dejar que el motor `xman` elija la de mayor probabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,4 GB en Q5_K_M; se puede estimar en torno a 1,5-2 GB de VRAM en ejecución, aunque no se dispone de una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM debería poder alojarlo.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, dado el tamaño del fichero.
- Opciones de despliegue: llama.cpp y derivados (Ollama, servidores compatibles con GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints. El motor de referencia es `xman` de `qnx-tui`.
- Latencia y throughput estimados: no disponible. Al requerir un único forward pass por consulta, la latencia debería ser baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| GLiDE-2B (esta build) | 1,88 B | No disponible | Decisión por clasificación (255 vías) | Fastino Community | GGUF Q5_K_M |
| fastino/GLiDE-2B (original) | 1,88 B | No disponible | Decisión por clasificación (255 vías) | Fastino Community | Safetensors (incluye `readout.safetensors`) |
| Modelos causales de ~2 B (genéricos) | ~2 B | Variable | Generación de texto | Variable | Safetensors, GGUF |

La comparación con modelos causales de tamaño similar no es directa: GLiDE-2B no genera texto y su salida es una distribución sobre opciones discretas, por lo que las métricas de generación (perplejidad, HumanEval, etc.) no aplican. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, completado de texto ni generación de código.
- La cabeza de decisión está limitada a 255 opciones por pregunta; preguntas con más alternativas no están soportadas.
- La conversión automática a GGUF elimina `cls.output.weight`; esta build lo reincorpora, pero cualquier otra conversión debe verificar su presencia para no degradar el modelo a un causal estándar.
- La licencia Fastino Community (`other`) puede imponer restricciones al uso comercial; es necesario revisar `LICENSE` y `NOTICE` del repositorio original.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado al no generar texto, pero relevante en la calibración de probabilidades), idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10; se trata de una build reciente y sin validación comunitaria.
- El mapeo posicional entre opción y fila de la matriz de lectura exige que el orden de las opciones coincida con el esperado por el motor de decisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/justacoderwhocodes/GLiDE-2B-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-2B/blob/main/LICENSE
