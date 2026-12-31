# agentscope-ai/Piccolo1.5-4B

## Resumen

Piccolo1.5-4B es un modelo de decision multimodal (vision-lenguaje) desarrollado por AgentScope (agentscope-ai) para agentes. En lugar de generar texto libre, puntua conjuntamente un conjunto de respuestas candidatas y devuelve una distribucion de probabilidad sobre ellas, de modo que la aplicacion anfitriona decide si actua. El modelo recibe una pregunta junto con contexto (conversacion, documento o captura de pantalla) y asigna una probabilidad a cada opcion, lo que lo hace util para elegir herramientas, seleccionar contexto relevante o interpretar lo que aparece en una pantalla.

Con 4,54 mil millones de parametros (4.539.265.536 segun los metadatos del Hub), la arquitectura `PiccoloLoopModel` se basa en Qwen3.5 e incorpora un bucle de reutilizacion de bloques: 32 capas de lenguaje fisicas que se invocan 40 veces en una pasada de puntuacion, y 24 capas de vision que se invocan 24 veces. El procesador admite hasta 262.144 tokens por pregunta codificada, incluidas las plantillas y los tokens de imagen.

Su relevancia actual radica en que propone una alternativa a la generacion autoregresiva para tareas de decision en agentes: la atencion bidireccional en las capas de atencion completa permite leer todo el prompt en ambos sentidos, mientras que las capas Gated DeltaNet permanecen causales. La licencia Apache 2.0 y el soporte de solo ingles y chino condicionan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PiccoloLoopModel` basada en Qwen3.5 (capas de atencion completa con atencion bidireccional y capas Gated DeltaNet causales) |
| Parametros totales | 4,54 B (4.539.265.536) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta codificada, incluyendo plantilla y tokens de imagen |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, con 24 tensores de normalizacion en FP32) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (2 shards, 9,08 GB) |

Datos adicionales: 32 capas de lenguaje y 24 capas de vision fisicas; 40 llamadas a capas de lenguaje y 24 a capas de vision por pasada de puntuacion. Repositorio de 9,1 GB.

## Arquitectura y entrenamiento

Piccolo1.5-4B es un modelo de arquitectura hibrida basada en Qwen3.5 que combina capas de atencion completa con capas Gated DeltaNet. Durante la puntuacion, las capas de atencion completa pueden leer todo el prompt en ambas direcciones, mientras que las capas Gated DeltaNet mantienen comportamiento causal. La revision predeterminada (`main`) usa PiccoloLoop, que ejecuta bloques seleccionados dos veces con pesos compartidos y coeficientes de mezcla; la revision `no-loop` carga `PiccoloModel` con los mismos pesos y ejecuta cada capa una sola vez. El modelo no soporta `model.generate()`: cada pregunta produce una distribucion independiente sobre sus candidatos, y las claves de `item.option_keys` siguen el mismo orden que las probabilidades.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo se declara compatible con Transformers 5.19.0 y PyTorch 2.11, con `trust_remote_code=True` y `attn_implementation="sdpa"`.

## Capacidades

- Puntuacion de respuestas candidatas con probabilidades por opcion (decision model), en lugar de generacion autoregresiva.
- Seleccion de herramientas y acciones en agentes (por ejemplo, elegir entre `create_event`, `list_events` o `send_invite`).
- Puntuacion multimodal de imagenes: responde preguntas sobre capturas de pantalla, facturas o documentos mediante claves que conectan las imagenes del bloque `assets` con el contexto de la pregunta.
- Atencion bidireccional sobre el prompt completo en capas de atencion completa, util para tareas de lectura y verificacion de contexto.
- Contexto amplio de hasta 262.144 tokens por pregunta codificada; el procesador rechaza entradas que superen el limite en lugar de truncarlas.
- Soporte de preguntas de tipo eleccion (`type: "choice"`) con criterios descritos para cada opcion.
- No soporta `model.generate()` ni generacion de texto libre.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Enrutamiento de herramientas en asistentes de agenda: el modelo puntua acciones candidatas como `list_events` frente a `create_event` a partir del estado conversacional; la aplicacion decide si ejecuta la accion de mayor probabilidad o pide confirmacion.
- Revision de facturas y documentos escaneados: con una imagen en `assets` y una pregunta de eleccion, el modelo puntua si el documento contiene un total, una fecha o un concepto determinado, lo que permite clasificar documentos en pipelines de contabilidad.
- Interpretacion de capturas de pantalla en agentes de interfaz de usuario: permite decidir que elemento o accion corresponde a la pantalla actual antes de actuar, con la aplicacion controlando la ejecucion.
- Seleccion de contexto relevante: el modelo puntua entre fragmentos o secciones candidatas para decidir que documento incluir en el siguiente paso de un agente, aprovechando el limite de 262.144 tokens.
- Validacion de decisiones en flujos de atencion al cliente: se puntuan respuestas o acciones propuestas y se usa un umbral de probabilidad para escalar a revision humana cuando la confianza es baja.
- Control de calidad en pipelines de agentes: puntuar la alternativa mas probable frente a una opcion de respaldo tipo `ask_user` para detectar casos en los que ninguna accion propuesta es adecuada.
- Evaluacion de politicas de decision: la revision `no-loop`, con los mismos pesos, permite comparar el coste y el comportamiento de una pasada unica frente al bucle de PiccoloLoop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en BF16 de 9,08 GB (2 shards), por lo que la carga requiere una GPU con capacidad BF16 y espacio adicional para activaciones, o una CPU con memoria suficiente.
- No se proporcionan estimaciones de VRAM por cuantizacion; los tipos de cuantizacion no estan disponibles en la informacion.
- No se indican GPU recomendadas ni latencia o throughput estimados.
- El ejemplo de referencia carga el modelo completo en un unico dispositivo (`cuda:0` si hay GPU, en caso contrario CPU).
- Opciones de despliegue: Transformers con `trust_remote_code=True`, `attn_implementation="sdpa"`, Python 3.12, PyTorch 2.11 y Transformers 5.19.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piccolo1.5-4B | 4,54 B | 262.144 tokens | Modelo de decision multimodal (puntuacion de candidatos) | Apache 2.0 | Hugging Face (`agentscope-ai/Piccolo1.5-4B`) |
| Piccolo-27B | no disponible | no disponible | Perteneciente a la familia Piccolo de AgentScope | no disponible | Referenciado en los enlaces de la model card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se ha podido contrastar frente al versionado de mayor tamano de la misma familia, mencionado en los enlaces de la model card; no hay datos de rendimiento ni especificaciones completas de ese modelo en la informacion disponible.

## Limitaciones y advertencias

- No genera texto libre: no soporta `model.generate()`, de modo que no sirve para tareas generativas convencionales.
- Las probabilidades son relativas al conjunto de opciones suministrado; se recomienda incluir una opcion de respaldo como `ask_user` cuando ninguna accion propuesta sea adecuada.
- El procesador rechaza las entradas por encima de 262.144 tokens en lugar de truncarlas, por lo que hay que gestionar el limite en la aplicacion.
- Requiere `trust_remote_code=True`, lo que implica revisar los archivos Python descargados antes de ejecutarlos.
- Idiomas soportados limitados a ingles y chino; no hay soporte declarado de castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no hay datos especificos; el modo de puntuacion reduce la generacion abierta, pero no se documentan evaluaciones de fiabilidad.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y los cambios realizados.
- El repositorio registra 1 descarga y 1 like en el momento de la consulta, por lo que la comunidad y la validacion externa son muy limitadas.
- Version muy reciente (creada el 28 de diciembre de 2026 y actualizada el 31 de diciembre de 2026), sin resultados de benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentscope-ai/Piccolo1.5-4B
- Repositorio del proyecto en GitHub: https://github.com/agentscope-ai/Piccolo
- Decision Playground: https://decisionplayground.agentscope.io/
- Modelo relacionado de la familia: https://huggingface.co/agentscope-ai/Piccolo-27B
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
