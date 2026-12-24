# g1c2/Qwen3-8B-Abliterated-Agent-GGUF

## Resumen

Qwen3-8B-Abliterated-Agent-GGUF es un paquete de cuantizacion en formato GGUF del modelo Qwen3-8B de Alibaba Cloud, al que se le ha aplicado una ablacion de direcciones de rechazo (abliteration) para reducir las negativas del modelo y al que se le ha restaurado la plantilla de chat oficial de Qwen3 con soporte de tool calling. No es un modelo original: el autor, g1c2, reempaqueta el trabajo previo de huihui-ai (abliteration) y de mradermacher (cuantizacion GGUF), anadiendo como unica modificacion la plantilla Jinja oficial en el campo de metadatos `tokenizer.chat_template` del archivo.

El problema que resuelve es concreto: el GGUF abliterated de origen carecia por completo de plantilla de chat, de modo que los runtimes que dependen de la plantilla embebida cargaban el modelo en modo de generacion de texto plano y se perdia la capacidad de function calling con la que se entreno Qwen3. Con la plantilla restaurada, el modelo vuelve a exponer llamadas a herramientas en llama.cpp, LM Studio, text-generation-webui y en versiones de Ollama que lean plantillas Jinja embebidas.

El modelo tiene 8.000 millones de parametros, una ventana de contexto de 32.768 tokens (heredada de Qwen3) y se distribuye bajo licencia Apache 2.0. Su relevancia es practica: permite desplegar localmente un agente con tool calling y con menos rechazos en hardware de consumo, sin necesidad de levantar un framework completo de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Nota: los datos de arquitectura base y contexto proceden del modelo original Qwen3-8B; la model card de este paquete no los enumera explicitamente.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros entrenado por Alibaba Cloud. Sobre esos pesos se aplico una ablitteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) realizada por huihui-ai (variante v2), que reduce la tendencia del modelo a negarse a responder. Posteriormente, mradermacher convirtio y cuantizo esos pesos a GGUF en nivel Q4_K_M.

En este repositorio no se ha reentrenado ni modificado ningun peso: la unica diferencia respecto al GGUF upstream es la insercion literal de la plantilla de chat Jinja oficial de Qwen3-8B, tomada de su `tokenizer_config.json`, en el campo `tokenizer.chat_template`. Esa plantilla incluye la logica de tool calling y de modo thinking del modelo base, que la ablitteracion no altera.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Tool calling y function calling mediante la plantilla de chat oficial de Qwen3 restaurada.
- Flujos de agente y razonamiento multi-paso, siempre que el programa anfitrion gestione la ejecucion de las herramientas.
- Modo thinking heredado de Qwen3 (etiquetas think en la salida), segun la plantilla oficial.
- Razonamiento matematico y generacion de codigo (capacidades del modelo base Qwen3-8B).
- Reduccion de rechazos por ablitteracion: el modelo accede a peticiones que el Qwen3 original filtraria.
- Multilingue: no disponible (la model card no detalla el conjunto de idiomas).

## Casos de uso

- Agente de linea de comandos local: con Q4_K_M (~4,7 GB) cabe en una GPU de consumo y expone tool calling via llama.cpp `server`, lo que permite construir agentes CLI que ejecutan funciones definidas por el usuario en el equipo local.
- Automatizacion de flujos con Ollama: cargando el modelo con un `Modelfile` que incluya la plantilla oficial, se obtiene un agente conversacional local con soporte de herramientas, util en tareas de consulta a APIs internas o bases de datos.
- Asistente de codigo sin restricciones de rechazo: la ablitteracion reduce las negativas del modelo en tareas de generacion de codigo, util en entornos de desarrollo donde Qwen3-8B original rechazaria por politicas de seguridad.
- Prototipado de pipelines de function calling antes de pasar a modelos mayores: el modelo permite validar esquemas de herramientas, formatos de llamada y bucles de agente sin coste de API.
- Investigacion sobre alineamiento y comportamiento de rechazo: el repositorio permite comparar las respuestas del Qwen3-8B original y su variante abliterated con la misma plantilla de chat, util en estudios empiricos de seguridad.
- Atencion al cliente en entornos de texto sin filtros: el modelo gestiona conversaciones multi-turno con el contexto heredado de 32.768 tokens, aunque sin funciones de vision ni audio.
- Despliegue en LM Studio o text-generation-webui: al incluir metadatos GGUF estandar y plantilla embebida, el modelo se carga directamente en estas interfaces de escritorio sin configuracion manual de chat template.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta cifras de MMLU, HumanEval, GSM8K ni comparativas con otros modelos, y la ablitteracion no modifica el conocimiento del Qwen3-8B original.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: unos 4,7 GB de pesos, por lo que con overhead de contexto (32.768 tokens) se recomienda disponer de al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, 3070, 4070, 4060 Ti 16 GB), y en GPU de 6 GB solo con contextos cortos.
- GPU recomendadas: RTX 4090, RTX 4070 Ti y superiores para mayor velocidad; A100/H100 solo si se sirve a muchos usuarios en paralelo.
- Opciones de despliegue: llama.cpp (`main` y `server`), LM Studio, text-generation-webui y Ollama (en versiones que lean plantillas Jinja embebidas; la model card indica que Ollama 0.7.1 no las lee y requiere un `Modelfile` con `TEMPLATE` e `SYSTEM` definidos manualmente).
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tool calling | Notas |
|---|---|---|---|---|---|
| Qwen3-8B original | 8B | 32.768 | Apache 2.0 | Si (oficial) | Sin ablitteracion; con rechazos de politicas |
| Huihui-Qwen3-8B-abliterated-v2-GGUF | 8B | 32.768 | Apache 2.0 | No (sin plantilla de chat) | GGUF upstream del que procede este paquete |
| Qwen3-8B-Abliterated-Agent-GGUF | 8B | 32.768 | Apache 2.0 | Si (plantilla restaurada) | Unica diferencia funcional frente al upstream |

La comparativa con otros modelos de 8B abliterated de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Abliteration reduce rechazos, pero no anade conocimiento ni mejora la precision: cualquier afirmacion factual debe verificarse.
- La ejecucion de tool calls depende por completo del programa anfitrion; el modelo solo solicita la llamada y no ejecuta herramientas.
- El repositorio solo contiene los pesos cuantizados; no es un framework de agentes.
- No se ha anadido ni eliminado filtro de seguridad alguno mas alla de lo que ya aplica la ablitteracion upstream; debe usarse unicamente para fines lícitos.
- La plantilla embebida puede no ser leida por versiones antiguas de Ollama (la model card indica que 0.7.1 no lo hace), en cuyo caso hay que definir el `TEMPLATE` a mano en un `Modelfile`.
- Solo se distribuye una cuantizacion (Q4_K_M); no hay versiones Q8, Q5 ni F16 en este repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion.
- Idiomas soportados y sesgos concretos: no disponibles en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/g1c2/Qwen3-8B-Abliterated-Agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Abliteration upstream (huihui-ai): https://huggingface.co/huihui-ai
- GGUF upstream (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF
