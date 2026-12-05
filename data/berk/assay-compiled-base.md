# Berk/assay-compiled-base

## Resumen

assay-compiled-base es un modelo de decisión tipada desarrollado por Berk dentro del proyecto Assay, un framework de decisión calibrada que no genera texto. A partir de un estado (un texto de entrada) y una pregunta tipada (`bool`, `choice` o `score`), el modelo devuelve una distribución de probabilidad calibrada junto con una señal de evidencia, y puede abstenerse de responder cuando la confianza no alcanza un umbral conformal preajustado. Con 149 millones de parámetros y un tiempo de decisión de unos 29 ms en CPU, es el escalón pequeño y apto para CPU de la familia Assay, que incluye variantes decoder de 0,6B a 27B.

Arquitectura `compiled` con late interaction sobre el backbone Alibaba-NLP/gte-modernbert-base (ModernBERT). El estado se codifica una sola vez en embeddings de token; cada pregunta se compila una vez en un conjunto de vectores query (8 slots aprendidos más una proyección de su encoding pooled), y cada opción se representa mediante su encoding pooled y sus encodings de token. La decisión combina cross-attention de las queries sobre los tokens del estado, un pequeño MLP lector, una puntuación bilineal contra cada vector de opción y un término de late interaction (la media sobre tokens de opción de la mejor coincidencia coseno entre tokens del estado, multiplicada por una escala aprendida).

Su relevancia está en el enfoque: no es un clasificador de texto al uso, sino un motor de decisión con calibración explícita y abstención conformal, pensado para integrarse en pipelines donde importa más saber cuándo no responder que maximizar la cobertura. Es monolingüe en inglés y su rendimiento en tareas no vistas (0,606 de accuracy) es notablemente inferior al de los escalones decoder, lo que refleja el compromiso entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabecera de decisión `compiled` y late interaction; 8 query slots |
| Parametros totales | 149.014.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo está pensado para CPU en precisión nativa) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Alibaba-NLP/gte-modernbert-base |
| Pipeline | zero-shot-classification / feature-extraction |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Alibaba-NLP/gte-modernbert-base y añade una cabecera de decisión propia del proyecto Assay. El estado de entrada se codifica una única vez en embeddings de token. Cada pregunta se compila una sola vez: la instrucción se transforma en un conjunto de vectores query (slots aprendidos más una proyección de su encoding pooled), y cada opción se representa con su encoding pooled y sus encodings de token. La decisión se calcula mediante cross-attention de las queries sobre los tokens del estado, un MLP lector de pequeña dimensión, una puntuación bilineal contra cada vector de opción con sesgo por opción y un término de late interaction. Las preguntas compiladas pueden cachearse y reutilizarse entre estados, de modo que tras la codificación del estado una decisión se reduce a unos pocos productos matriciales.

El entrenamiento se realiza con el pipeline del proyecto Assay (`python -m assay.pipeline`), que encadena entrenamiento, calibración de temperatura, evaluación y cálculo de umbrales conformales sobre los propios registros del usuario. La temperatura aplicada en evaluación es 1,485, ajustada sobre el split de calibración de tareas vistas. El modelo fue evaluado sobre once conjuntos de datos nunca vistos durante el entrenamiento y sobre la suite de transferencia `jaredpalmer/kev-suites` transfer-v4 dev, cuyas fuentes quedan excluidas del entrenamiento. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Decisión tipada sobre un estado de texto: preguntas `bool` (verdadero/falso), `choice` (selección entre opciones) y `score` (puntuación).
- Salida de distribuciones de probabilidad calibradas, con señal de `evidence` asociada a cada decisión.
- Abstención conformal: en tareas no vistas actúa sobre el 8 % de las preguntas `bool` con una tasa de error del 5,0 % y delega el resto en lugar de adivinar.
- Clasificación de un solo texto: temas, sentimiento y spam, donde el rendimiento es sólido según la model card.
- Caché de preguntas compiladas y reutilización entre estados, lo que reduce el coste por decisión tras la primera compilación.
- Decisión en árbol en un solo forward pass (`/v1/decide_graph`) y registro de agentes con acciones asociadas a los resultados (`/v1/agents`).
- Procesamiento por lotes: las peticiones que llegan juntas comparten una pasada.
- No genera texto en ningún caso; no dispone de tool calling ni de razonamiento multi-paso.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Moderación y filtrado de contenido en CPU: clasificación de textos como spam, tóxico o válido con probabilidades calibradas y abstención cuando la confianza es baja, lo que permite derivar los casos dudosos a revisión humana en lugar de forzar una etiqueta.
- Enrutamiento de tickets de soporte: preguntas `choice` sobre el estado de un ticket para asignarlo a una cola concreta, con umbral conformal que envía a cola genérica los casos ambiguos.
- Verificación de criterios en pipelines de datos: preguntas `bool` del tipo "¿cumple este registro el criterio X?" sobre lotes de documentos, aprovechando que el estado se codifica una vez y las preguntas se cachean.
- Clasificación de sentimiento y temática a gran escala: al ser un modelo de 149M en CPU con unos 29 ms por decisión, encaja en servicios con alto volumen y sin GPU disponible.
- Árboles de decisión automatizados: uso de `/v1/decide_graph` para recorrer un árbol de preguntas tipadas en un único forward pass, útil en triaje o scoring de riesgo con reglas encadenadas.
- Agentes ligeros de decisión: registro de un agente con grafo y acciones (`/v1/agents`) para decidir el siguiente paso de un flujo (por ejemplo, aprobar, rechazar o escalar una solicitud) sin generación de texto.
- Evaluación de transferencia a dominios nuevos: como baseline barato para medir cuánto se degrada la calibración al pasar de tareas vistas a no vistas antes de invertir en un escalón decoder mayor.

## Benchmarks y rendimiento

| Split | n | Accuracy | Brier | NLL | ECE | Errores confiados |
|---|---|---|---|---|---|---|
| Tareas vistas (dev), escalado | 6113 | 0,668 | 0,442 | 0,806 | 0,037 | 0,019 |
| Tareas no vistas (holdout), crudo | 2020 | 0,606 | 0,522 | 0,895 | 0,133 | 0,035 |
| Tareas no vistas (holdout), escalado | 2020 | 0,606 | 0,494 | 0,818 | 0,061 | 0,011 |
| kev transfer-v4 dev, crudo | 764 | 0,542 | 0,613 | 1,048 | 0,174 | 0,064 |
| kev transfer-v4 dev, escalado | 764 | 0,542 | 0,572 | 0,952 | 0,095 | 0,012 |

Latencia en CPU (milisegundos, 8 hilos; estado codificado una vez, preguntas compiladas una vez y cacheadas):

| Preguntas | encode_state_ms | compile_ms | decide_ms | end_to_end_ms |
|---|---|---|---|---|
| 1 | 28,95 | 29,63 | 1,381 | 62,25 |
| 3 | 30,67 | 61,52 | 1,753 | 94,48 |
| 6 | 30,64 | 88,46 | 2,844 | 122,80 |
| 12 | 30,51 | 88,45 | 4,867 | 124,75 |
| 24 | 30,64 | 88,42 | 10,694 | 131,05 |

Comparación dentro de la familia Assay (accuracy / Brier tras temperature scaling):

| Modelo | Tamaño | Tareas no vistas | transfer-v4 |
|---|---|---|---|
| assay-0.6b | 0,6B | 0,704 / 0,397 | 0,636 / 0,499 |
| assay-1.7b | 1,7B | 0,752 / 0,334 | 0,670 / 0,436 |
| assay-4b | 4B | 0,803 / 0,271 | 0,784 / 0,302 |
| assay-8b | 8B | 0,808 / 0,256 | 0,818 / 0,267 |
| assay-27b | 27B | 0,842 / 0,221 | 0,842 / 0,229 |
| assay-compiled-base | 149M | 0,606 / 0,494 | 0,542 / 0,572 |

Las preguntas que requieren conocimiento (MMLU) o razonamiento multi-paso quedan cerca del azar en este escalón.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU, con unos 29 ms por decisión y 62 ms de extremo a extremo para una pregunta según las mediciones del autor con 8 hilos.
- VRAM estimada: no disponible; el caso de uso principal es CPU. El repo ocupa 0,6 GB en safetensors.
- GPU recomendadas: no se especifican; no es el escenario objetivo. Para mayor precisión, el autor recomienda los escalones decoder (assay-4b con 0,803 de accuracy en tareas no vistas).
- Cabe en cualquier equipo consumer por su tamaño (149M de parámetros), aunque la model card no detalla requisitos de memoria por cuantización.
- Despliegue: servidor propio del proyecto (`python -m assay.server --model Berk/assay-compiled-base --port 8000`), con endpoints `/v1/decide`, `/v1/systemone`, `/v1/systemone/batch`, `/v1/decide_graph`, `/v1/agents/<name>/run`, `/health` y `/metrics`. También existe backend `assay.backends.sglang` para despliegue en SGLang.
- Throughput: no disponible más allá de las latencias por número de preguntas indicadas arriba; las peticiones concurrentes comparten una pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy tareas no vistas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| assay-compiled-base | 149M | no disponible | 0,606 | Apache 2.0 | Hugging Face, CPU |
| assay-0.6b | 0,6B | no disponible | 0,704 | no disponible en la información | Hugging Face |
| assay-4b | 4B | no disponible | 0,803 | no disponible en la información | Hugging Face |
| assay-27b | 27B | no disponible | 0,842 | no disponible en la información | Hugging Face |

Dentro de la familia, assay-compiled-base es el escalón más pequeño y el único declarado explícitamente como apto para CPU; los decoder sacrifican latencia y requisitos de hardware a cambio de entre 10 y 24 puntos de accuracy en tareas no vistas. No se dispone de comparación con modelos de decisión de otros proyectos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en tareas no vistas: 0,606 de accuracy y 0,542 en transfer-v4, frente a 0,803 del escalón de 4B; el autor recomienda empezar por assay-4b si hay GPU.
- Preguntas que requieren conocimiento (MMLU) o razonamiento multi-paso quedan cerca del azar; no es un modelo de razonamiento.
- Solo inglés; no hay soporte multilingüe declarado.
- No genera texto, no soporta tool calling ni agentes basados en lenguaje; su rol es la decisión tipada.
- La abstención es alta por diseño en este escalón: actúa sobre el 8 % de las preguntas `bool` en tareas no vistas, de modo que la cobertura efectiva es baja y debe planificarse un flujo de revisión o derivación.
- La calibración empeora fuera de distribución: el ECE crudo sube de 0,037 en tareas vistas a 0,133 en no vistas y 0,174 en transfer-v4, y solo mejora con temperature scaling (0,061 y 0,095 respectivamente).
- Los errores confiados aumentan en crudo (0,035 en no vistas y 0,064 en transfer-v4) y se reducen con escalado (0,011 y 0,012); conviene aplicar el escalado en producción.
- Licencia Apache 2.0, que permite uso comercial, pero no se detallan en la información disponible las condiciones de los datos de entrenamiento ni posibles sesgos específicos.
- No se especifican longitud de contexto ni tipos de cuantización, lo que limita la planificación de despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berk/assay-compiled-base
- Repositorio del proyecto Assay: https://github.com/bgokden/assay
- Colección Assay en Hugging Face: https://huggingface.co/collections/Berk/assay-calibrated-typed-decisions-6ab2fcb2b7eea0b7aaf785ab
- Documentación de despliegue y API: https://github.com/bgokden/assay/blob/main/docs/serving.md
- Documentación de agentes: https://github.com/bgokden/assay/blob/main/docs/agents.md
- Ejemplos ejecutables: https://github.com/bgokden/assay/tree/main/examples
- Comparativa de escalones y latencias: https://github.com/bgokden/assay/blob/main/docs/models.md
- Roadmap y comparación completa: https://github.com/bgokden/assay/blob/main/docs/roadmap.md
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Escalón 0,6B: https://huggingface.co/Berk/assay-0.6b
- Escalón 1,7B: https://huggingface.co/Berk/assay-1.7b
- Escalón 4B: https://huggingface.co/Berk/assay-4b
- Escalón 8B: https://huggingface.co/Berk/assay-8b
- Escalón 27B: https://huggingface.co/Berk/assay-27b
