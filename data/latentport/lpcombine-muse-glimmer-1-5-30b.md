# latentport/LPCombine-Muse-Glimmer-1.5-30B

## Resumen

LPCombine-Muse-Glimmer-1.5-30B es un componente de runtime publicado por latentport (Simon P. Villani) que permite combinar dos estados de texto capturados de forma independiente del modelo base Meta Muse-Glimmer-1.5-30B, en orden de izquierda a derecha, para producir un estado nuevo que se puede consultar, guardar o bifurcar. No es un modelo de lenguaje entrenado desde cero, sino un readout compartido (archivo `model.safetensors`) que se superpone al checkpoint Muse Glimmer 1.5-30B de Meta para habilitar la funcionalidad LPCombine sobre la caché KV del modelo.

El problema que resuelve es la gestión de contexto y la reutilización de caché KV: evita tener que reprocesar prefijos largos cuando se quiere fusionar contextos, recuperar tokens a partir del estado guardado (cache-only recovery) o bifurcar una sesión en varias ramas. La relevancia actual es práctica: en inferencia de modelos de 24.672 millones de parámetros, cualquier técnica que reduzca el coste de reprocesar prefijos o permita componer contextos es directamente útil para agentes, RAG y despliegues multi-sesión.

El repositorio tiene un tamaño de 0,0 GB (contiene el readout y los archivos de perfil, no los pesos completos del modelo base) y acumula 69 descargas y 1 like en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componente de runtime; el modelo base Meta Muse-Glimmer-1.5-30B es un LLM del que no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 24.672 (pesos completos segun metadatos del Hub); el propio repositorio solo contiene el readout en `model.safetensors` |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NF4 (cuantizacion runtime), GGUF Q4_K_M (compatible; el loader por defecto usa llama.cpp b12977) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (readout) + pesos base BF16 de Meta; opciones GGUF y NF4 |

## Arquitectura y entrenamiento

LPCombine-Muse-Glimmer-1.5-30B no es un transformer entrenado, sino un readout que se aplica sobre estados de texto del modelo base Muse-Glimmer-1.5-30B. Su funcionamiento: se capturan dos estados (`left` y `right`) con el mismo checkpoint, backend y ajustes de ejecucion, y `model.combine(left, right, method="cache")` los une en un estado nuevo que puede consultarse, persistirse o bifurcarse. El readout compartido proyecta los valores de atencion de la primera capa de 256 a 96 dimensiones en BF16 y NF4 para hacer recuperacion cache-only: busca candidatos en el vocabulario del modelo cargado y verifica cada candidato contra los vectores de valor originales. Tras la primera vuelta de la ventana deslizante, el runtime recupera tokens a partir de los canales de embedding de entrada guardados con el estado; en GGUF se usan estos canales en todo momento. Ademas, el runtime reproduce los tokens recuperados a traves del estado `left`.

En cuanto al metodo, `method="tokens"` utiliza un historial de tokens registrado, mientras que el valor por defecto `method="auto"` emplea ese historial cuando esta disponible y, si no, opta por la recuperacion cache-only. No se especifica en la informacion proporcionada si el modelo base recibio RLHF o DPO.

El readout se entreno con proyecciones emparejadas BF16 y NF4 sobre una NVIDIA L40S. En la validacion, recupero el primer candidato correcto para los 4.096 tokens de validacion retenidos en cada formato. En 19 comparaciones cache-only, el estado combinado produjo exactamente los mismos logits que un append nativo en el mismo backend, tanto de forma inmediata como tras guardar, recargar y anadir un sufijo; el caso largo uso un estado `right` de 2.051 tokens. En NF4 se compararon las secuencias completas de tokens generados en seis pruebas (lookup en dos partes, aritmetica y evaluacion de Python) con un presupuesto de 1.024 tokens, y las ejecuciones combinada y nativa coincidieron token a token en las seis. Con `reasoning_effort` en `low`, ambas respondieron correctamente a las tres; con el valor por defecto `xhigh`, ambas acertaron en aritmetica y Python y agotaron el presupuesto antes de terminar el lookup.

## Capacidades

- **Reutilizacion y combinacion de contextos**: fusion en orden de izquierda a derecha de dos estados de texto capturados de forma independiente (`model.combine(left, right)`), con resultado consultable, guardable y bifurcable.
- **Gestion de cache KV**: permite guardar, recargar y anadir sufijos sobre estados combinados; en validacion los logits coinciden exactamente con el append nativo.
- **Recuperacion de tokens (cache-only recovery)**: recupera tokens a partir de los canales de embedding de entrada cuando el historial de tokens no esta disponible; el readout compartido proyecta atencion de primera capa de 256 a 96 dimensiones y verifica candidatos contra los vectores de valor originales.
- **Modo de recuperacion configurable**: `method="tokens"` usa el historial de tokens registrado; `method="auto"` (por defecto) lo usa si existe y, si no, aplica cache-only recovery.
- **Sesiones con consulta multi-paso**: API `model.session(joined)` con `session.ask(...)` y `max_new_tokens`, con opcion de decodificar tokens con `special=True`.
- **Control de esfuerzo de razonamiento**: `model.codec.template_kwargs.update(reasoning_effort=...)` soporta, al menos, los valores `low`, `xhigh` (por defecto) y presumiblemente el resto de niveles del modelo base.
- **Compatibilidad multi-backend**: BF16, NF4 (cuantizacion runtime sobre el checkpoint BF16 de Meta) y GGUF (Q4_K_M, con offload a CUDA mediante `NativeOptions(library=..., gpu_layers=-1)` o ejecucion en CPU en Windows/Linux x64).
- **Streaming de capas**: el runtime puede transmitir capas del decodificador desde memoria host en una unica GPU en backend BF16/N-
- **Formato de respuesta estructurado**: los ejemplos de la model card extraen la respuesta entre las etiquetas `to=user<|message|>` y `<|eot|>`.
- **Multi-step reasoning y tool calling**: no disponibles de forma explicita en la informacion proporcionada (dependen del modelo base).
- **Capacidades multilingues**: no disponibles.
- **Vision, audio**: no disponibles.

## Casos de uso

- **Agentes con bifurcacion de contexto**: en un flujo de agente que explora varias ramas de razonamiento, se captura el estado comun (`left`) y se combina con distintos sufijos (`right`) para obtener contextos alternativos sin reprocesar el prefijo completo. El modelo base de 24,672M parametros mantiene el contexto base, y LPCombine evita la recomputacion del prefijo.
- **RAG con prefijos largos reutilizables**: si el contexto recuperado es estable entre consultas, se puede precalcular y almacenar como estado (`left`) y combinar con la consulta del usuario en cada peticion. La validacion demuestra coincidencia exacta de logits con el append nativo, por lo que no hay degradacion silenciosa en el resultado.
- **Atencion al cliente multi-turno con persistencia de sesion**: la API `save`/`reload` sobre estados combinados permite persistir el estado de una conversacion y reanudarla con un sufijo nuevo, evitando reprocesar el historial completo. La reduccion de coste es directa en despliegues con muchas conversaciones concurrentes.
- **Despliegue con presupuesto de GPU limitado**: el modo GGUF Q4_K_M con llama.cpp b12977 permite ejecutar el modelo base en CUDA con offload de capas (`gpu_layers=-1`) o en CPU en Windows/Linux x64, y el streaming de capas desde memoria host permite servir en una unica GPU. Apropiado para entornos de desarrollo o produccion con VRAM restringida.
- **Evaluacion offline y reproduccion de inferencias**: los estados guardados con `model.safetensors` y las checksums fijadas en `config.json` permiten fijar el checkpoint y la revision del modelo base, lo que facilita reproduccion en entornos de evaluacion.
- **Procesamiento de documentos largos con hibridacion de fuentes**: dado un flujo donde dos fragmentos de documento se procesan en paralelo en la misma maquina (mismo checkpoint, backend y ajustes), los estados resultantes se combinan en `left + right`. Es adecuado porque LPCombine impone exactamente esa condicion de igualdad de checkpoint/backend/ajustes y verifica la equivalencia con append nativo.
- **Pruebas de regresion de inferencia**: los indicadores `training.json` y `runtime-validation.json` se pueden usar como referencia para pruebas propias de paridad de logits y tokens en BF16, NF4 y GGUF Q4_K_M.
- **Servicio con modo de razonamiento ajustable**: el ejemplo de la model card usa `reasoning_effort="low"` para respuestas cortas y directas, lo que permite modificar el comportamiento del modelo base sin cambiar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las pruebas internas de validacion del runtime:

| Prueba | Backend | Resultado |
|---|---|---|
| Recuperacion del primer candidato correcto (4.096 tokens retenidos, por formato) | BF16 y NF4 | 4.096/4.096 en cada formato |
| Coste de combinacion de estados cache-only | BF16 | 19 comparaciones con logits identicos a append nativo (inmediato y tras save/reload/sufijo) |
| Igualdad de logits tras combinacion | NF4 | 19 comparaciones con logits identicos a append nativo |
| Casos cortos con 5 tokens generados | BF16, NF4, GGUF Q4_K_M (CUDA), GGUF Q4_K_M (CPU) | 4/4 en cada uno |
| Caso largo (estado `right` de 2.051 tokens) | BF16, NF4, GGUF Q4_K_M (CUDA) | 1/1 en cada uno |
| Caso largo | GGUF Q4_K_M (CPU) | no probado |
| Igualdad token a token en generacion (6 pruebas: lookup, aritmetica, Python; presupuesto 1.024 tokens) | NF4 | 6/6 identicos |
| Exactitud en las 3 tareas con `reasoning_effort=low` | NF4 | 3/3 correctas (combinado y nativo) |
| Exactitud con `reasoning_effort=xhigh` (por defecto) | NF4 | aritmetica y Python correctas; lookup no completado dentro del presupuesto |

No se han publicado puntuaciones de MMLU, HumanEval, GSM8K ni similares para este componente ni para su modelo base en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia del modelo base (24.672M parametros)**: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~24.7B en BF16 ocupa aproximadamente 49 GB solo en pesos, pero esta cifra no la confirma la model card.
- **GPU recomendadas**: no disponibles en la model card. El entorno de entrenamiento del readout fue una NVIDIA L40S. El runtime soporta offload a CUDA mediante llama.cpp b12977 con `NativeOptions(library="/path/to/libllama.so", gpu_layers=-1)`.
- **Cabe en GPU consumer**: no disponible. El modo GGUF Q4_K_M en CPU (Windows/Linux x64) permite ejecutar sin GPU, pero no se especifica VRAM para GPUs consumer.
- **Opciones de despliegue**:
  - `latentport` como libreria de Python: `pip install "latentport[muse]>=0.4.18"` para BF16 y GGUF, y `pip install "latentport[muse-nf4]>=0.4.18"` para NF4.
  - GGUF mediante llama.cpp b12977 (build CUDA o CPU), cargado con `backend="gguf"` y `model_path`.
  - Streaming de capas del decodificador desde memoria host en una unica GPU (BF16 y NF4).
  - No se mencionan vLLM, Ollama ni TGI como opciones compatibles en la informacion disponible.
- **Latencia y throughput**: no disponibles. Solo se documenta el presupuesto de generacion usado en validacion (`max_new_tokens=1024` en las pruebas NF4).

## Comparativa con modelos similares

| Modelo / componente | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Muse-Glimmer-1.5-30B | 24.672 (modelo base); readout en `model.safetensors` | no disponible | Combinacion de estados de texto y reutilizacion de cache KV sobre Muse-Glimmer-1.5-30B | apache-2.0 | Hugging Face: latentport/LPCombine-Muse-Glimmer-1.5-30B |
| Meta Muse-Glimmer-1.5-30B | 24.672 | no disponible | Modelo base; sin la funcion combine | no disponible | Hugging Face: meta-models/Muse-Glimmer-1.5-30B |
| Muse-Glimmer-1.5-30B GGUF | 24.672 | no disponible | Pesos GGUF del modelo base | no disponible | Hugging Face: ggml-org/Muse-Glimmer-1.5-30B-GGUF |

No se dispone de modelos comparables de la misma categoria en la informacion proporcionada, dado que LPCombine es un componente de runtime especifico para Muse Glimmer 1.5 y no un LLM autonomo.

## Limitaciones y advertencias

- **No es un modelo autonomo**: requiere el checkpoint Muse-Glimmer-1.5-30B de Meta (o sus pesos GGUF) y el runtime `latentport` >= 0.4.18. El repositorio solo incluye el readout en `model.safetensors` y los archivos de perfil.
- **Condicion de igualdad estricta**: los dos estados combinados deben proceder del mismo checkpoint, backend y ajustes de ejecucion. Mezclar backends, cuantizaciones o revisiones del modelo base produce resultados no documentados.
- **Casos no probados**: el caso largo en GGUF Q4_K_M sobre CPU figura como "Untested" en la validacion. La paridad token a token solo se verifico en NF4 y sobre 6 pruebas concretas.
- **Muestra de validacion pequena**: las pruebas de paridad de generacion se limitaron a 6 casos y a un conjunto concreto de indicaciones; la model card advierte explicitamente de que esta muestra pequena comprueba el comportamiento solo en esas indicaciones.
- **Riesgo de alucinacion**: depende del modelo base y de la tarea. En las pruebas NF4 con `reasoning_effort=xhigh`, el lookup no completo la respuesta dentro del presupuesto de 1.024 tokens, lo que evidencia que el presupuesto de generacion puede agotarse con el esfuerzo de razonamiento por defecto.
- **Idiomas**: no disponibles en la model card; no se garantiza comportamiento multilingue.
- **Restricciones de licencia**: la licencia declarada para este componente es apache-2.0, pero el modelo base Meta Muse-Glimmer-1.5-30B no tiene licencia especificada en la informacion proporcionada; es necesario verificar la licencia upstream antes de uso comercial en produccion.
- **Compatibilidad no documentada**: la model card no menciona soporte en vLLM, Ollama ni TGI; el despliegue autorizado se limita a la libreria `latentport` y llama.cpp b12977.
- **Dependencia de b12977**: el loader GGUF por defecto instala llama.cpp b12977 para Windows o Linux x64 en CPU; para offload CUDA hay que proporcionar una build CUDA correspondiente a esa version.
- **Trazabilidad**: el perfil fija la checksum del readout y la revision del checkpoint upstream; cualquier desviacion respecto a esas revisiones invalidaria las pruebas de paridad documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Producto LPCombine: https://latentport.com/#combine
- Repositorio del runtime: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Contacto: simon@latentport.com
- Archivos de validacion referenciados en la model card: `training.json` y `runtime-validation.json` (en el repositorio del modelo); `config.json` (perfil)
