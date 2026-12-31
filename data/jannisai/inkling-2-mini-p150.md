# jannisai/inkling-2-mini-p150

## Resumen

Inkling 2 Mini P150a es un paquete de despliegue (modelo, contenedor y plugin de vLLM) que permite ejecutar el modelo de texto `thinkingmachines/Inkling-2-Mini` sobre una única tarjeta Tenstorrent P150a de 32 GB. Lo publica el usuario `jannisai` el 28 de diciembre de 2026, con licencia Apache 2.0 y pesos derivados de su propia conversión `jannisai/Inkling-2-Mini-BFP4-BFP8-P150A`, cuantizada a BFP4/BFP8. No es un modelo entrenado desde cero: es una adaptación de inferencia para hardware Tenstorrent, con servidor compatible con la API de OpenAI.

Su interés radica en la gestión de contexto: una sola tarjeta comparte un pool de 1.048.576 tokens entre hasta 16 clientes concurrentes, con streaming, tool calling y un perfil alternativo (`compat`) para log-probabilities y JSON restringido. El paquete pesa 5,2 GB en el repositorio de Hugging Face (la primera ejecución descarga además 5,23 GB de runtime y 19,58 GB de pesos).

La ficha del modelo no documenta el número de parámetros, la arquitectura interna, los idiomas ni los datos de entrenamiento del modelo base; todo lo relativo a esos puntos se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la información; el modelo base es de tipo texto y hay un perfil de visión separado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (pool compartido entre clientes, incluye entrada y salida) |
| Tipos de cuantizacion | BFP4 / BFP8 (según el nombre del checkpoint base `Inkling-2-Mini-BFP4-BFP8-P150A`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (etiquetas del repositorio); pesos servidos mediante contenedor Tenstorrent y plugin de vLLM |
| Modelo base | `thinkingmachines/Inkling-2-Mini` y `jannisai/Inkling-2-Mini-BFP4-BFP8-P150A` |
| Hardware objetivo | Una tarjeta Tenstorrent P150a de 32 GB |
| Clientes concurrentes | Hasta 16 |
| Plataforma host | Linux x86-64 con Docker, driver de Tenstorrent y hugepages |
| Perfiles de servicio | `default` (decodificación especulativa DSpark, razonamiento `low`) y `compat` (muestreo en host, razonamiento `none`) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de transformer, número de capas, mecanismo de atención ni si emplea Mixture of Experts). Lo que sí se documenta es la capa de inferencia: el modelo se ejecuta sobre Tenstorrent P150a mediante un contenedor y un plugin de vLLM que exponen un servidor compatible con `/v1/chat/completions`.

El perfil `default` aplica decodificación especulativa DSpark con muestreo en dispositivo, mientras que el perfil `compat` traslada el muestreo al host para habilitar log-probabilities y JSON restringido. Una comprobación de precisión sobre ocho documentos de 32K indica que el token más probable coincide con la referencia BF16 en 982 de 1.024 posiciones (95,9 %), con una divergencia KL media de 0,01019 nats. También existe un perfil de visión independiente de 256K, construido desde código fuente con el checkpoint original, pero no incluido en los perfiles del instalador. No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni alineación.

## Capacidades

- Generación de texto y chat multi-turno con contexto de hasta 1.048.576 tokens compartidos entre clientes.
- Razonamiento controlable mediante el parámetro `reasoning_effort` (`none` para respuesta directa, `low` por defecto en el perfil `default`); los tokens de razonamiento cuentan dentro de `max_tokens`.
- Tool calling / function calling con los campos `tools` y `tool_choice: "auto"`; el modelo puede responder directamente o devolver `tool_calls`.
- Streaming de respuestas, con envío separado de `reasoning` y `content` (compatible con `curl -N` y `"stream": true`).
- Log-probabilities de tokens y JSON restringido en el perfil `compat` (el perfil `default` rechaza esas peticiones).
- Recuperación de información a la longitud máxima de contexto verificada en las comprobaciones de instalación (prompt de 1.020.507 tokens).
- Concurrencia de hasta 16 clientes sobre el mismo pool de contexto.
- Capacidad de visión mediante un perfil separado de 256K, no incluido en el instalador.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atención al cliente automatizada en entornos de baja concurrencia: un servidor sobre una P150a puede atender hasta 16 clientes que comparten 1.048.576 tokens de contexto, suficiente para mantener historiales largos de conversación; el streaming y el control de `reasoning_effort` permiten ajustar latencia y verbosidad.
- Procesamiento de documentos extensos: análisis de contratos, informes o expedientes de cientos de miles de tokens en una sola petición, aprovechando el prefill medido a 6.534 tokens/s con 128.698 tokens de entrada y la recuperación verificada en el límite de contexto.
- Agentes con llamadas a herramientas: integración en flujos donde el modelo decide cuándo invocar `tools` y devuelve `tool_calls` con argumentos que el orquestador valida antes de ejecutar, en API compatible con OpenAI.
- Generación de JSON estructurado en pipelines de datos: usando el perfil `compat` con JSON restringido y log-probabilities para validar y filtrar salidas antes de escribir en una base de datos.
- Inferencia en hardware no GPU: escenarios de soberanía o centros de datos con tarjetas Tenstorrent P150a en lugar de NVIDIA, donde este paquete ofrece un `tt serve` de una línea y nombre de modelo `inkling-2-mini` sin reescribir clientes OpenAI.
- Evaluación de modelos cuantizados en BFP4/BFP8: comparación de salidas frente a referencia BF16 con la métrica publicada (95,9 % de coincidencia en el token más probable, KL 0,01019 nats) para decidir si la cuantización es aceptable en una tarea concreta.
- Despliegue en borde con hasta 16 clientes internos: una sola tarjeta de 32 GB sirviendo a un equipo pequeño con presupuesto de contexto compartido, aceptando que las peticiones largas pueden retrasar a otros clientes.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de inferencia del motor responsable del paquete, realizadas con el perfil por defecto, DSpark, temperatura 1, top-p 1 y razonamiento `low`:

| Prueba | Entrada | Salida / latencia |
|---|---|---|
| Prefill | 8.188 tokens | Primer token en 1,014 s; 8.078 tokens/s |
| Prefill | 64.423 tokens | Primer token en 9,094 s; 7.084 tokens/s |
| Prefill | 128.698 tokens | Primer token en 19,697 s; 6.534 tokens/s |
| Decodificación (1 cliente) | Prompt de 82 tokens | 89,2 tokens/s (excluye prefill) |
| Decodificación (16 clientes) | Prompt de 82 tokens | 355,2 tokens/s en total |
| Contexto completo (1 cliente) | 1.020.507 tokens | Primer token en 390,6 s; 34,3 tokens/s después |
| Precisión frente a BF16 | 8 documentos de 32K | 982/1.024 coincidencias (95,9 %); KL medio 0,01019 nats |

## Requisitos de hardware

- VRAM/tarjeta: una única tarjeta Tenstorrent P150a de 32 GB; toda la memoria del modelo y el pool de contexto residen en esa tarjeta.
- No es compatible con GPU NVIDIA ni con consumidores habituales (RTX 4090, etc.): el despliegue está atado al driver de Tenstorrent y a su contenedor. Solo cabe en hardware Tenstorrent P150a.
- Software en el host: Linux x86-64, Docker, driver de Tenstorrent con hugepages y `tt-smi` confirmando una P150a libre; CLI de Tenstorrent (`uv tool install tenstorrent`).
- Almacenamiento: unos 60 GB libres; el sistema de archivos de `HF_HOME` debe soportar hard links.
- Descargas en el primer arranque: 5,23 GB de runtime y 19,58 GB de pesos, más la compilación de kernels.
- Despliegue: `tt serve jannisai/inkling-2-mini-p150` o, con TT Model Manager, `tt-model serve jannisai/inkling-2-mini-p150`; servidor compatible con OpenAI en el puerto impreso al arrancar (habitualmente 20000).
- Ajuste de timeout: `export TT_SERVE_READY_TIMEOUT=10800` para ampliar el arranque de una a tres horas en conexiones lentas.
- Throughput y latencia medidos: 8.078 tokens/s de prefill a 8K, 89,2 tokens/s de decodificación con un cliente y 355,2 tokens/s agregados con 16 clientes; primer token en 390,6 s para un prompt de 1.020.507 tokens.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con modelos de parámetros o categoría equivalentes del modelo base. La única referencia interna es el checkpoint base cuantizado `jannisai/Inkling-2-Mini-BFP4-BFP8-P150A`, del que este paquete reutiliza los pesos.

| Modelo | Parámetros | Contexto | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|
| Inkling 2 Mini P150a (este paquete) | No disponible | 1.048.576 tokens compartidos (hasta 16 clientes) | Apache 2.0 | Tenstorrent P150a 32 GB | 8.078 tok/s prefill 8K; 89,2 tok/s decodificación (1 cliente); 355,2 tok/s (16 clientes) |
| Inkling-2-Mini-BFP4-BFP8-P150A | No disponible | No disponible | Apache 2.0 | Tenstorrent P150a | No disponible |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible en la información | No disponible | No disponible |

## Limitaciones y advertencias

- El contexto de 1.048.576 tokens es un presupuesto compartido entre todos los clientes e incluye la salida; las peticiones concurrentes largas pueden retrasar a otros clientes.
- El prefijo no se reutiliza entre peticiones (prefix reuse deshabilitado), lo que penaliza cargas con prompts repetidos.
- Los tokens de razonamiento cuentan dentro de `max_tokens`; con presupuesto insuficiente la respuesta puede llegar vacía con `finish_reason: length`.
- El perfil por defecto rechaza peticiones de log-probabilities y JSON restringido; para ello hay que detener el servidor y reiniciar con `--profile compat`, cuyo muestreo en host puede cambiar latencia y comportamiento.
- Las restricciones JSON solo aplican a partir del primer token generado.
- La cuantización BFP4/BFP8 puede alterar predicciones: se documentan repeticiones y confusión entre pasajes similares. La coincidencia con BF16 medida es del 95,9 % en el token más probable.
- El port del servidor está orientado a clientes de confianza (según la propia documentación); el ejemplo apunta a 127.0.0.1 y recomienda limitar el acceso.
- La entrada de imagen no está incluida en los perfiles del instalador: requiere compilar el perfil de visión de 256K desde fuente con el checkpoint original.
- Sesgos conocidos, idiomas soportados y riesgos de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permitida para uso comercial, pero el modelo base y los pesos intermedios tienen sus propias condiciones; no se detallan en la información disponible.
- El arranque inicial requiere compilar kernels y descargar aproximadamente 25 GB entre runtime y pesos; sin ajustar `TT_SERVE_READY_TIMEOUT`, el timeout por defecto es de una hora.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta: no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/jannisai/inkling-2-mini-p150
- Pesos cuantizados BFP4/BFP8: https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del proyecto: https://github.com/jannisai/inkling-2-mini-p150
- Matriz de benchmarks LocalMaxxing: https://www.localmaxxing.com/en/inference-benchmarks/cmy4xnbta00ftpl0139q5gjjm
- Datos de benchmark: https://github.com/jannisai/inkling-2-mini-p150/blob/main/BENCHMARK.md
- Comprobaciones del instalador: https://github.com/jannisai/inkling-2-mini-p150/blob/main/RELEASE_CHECKS.md
- Perfil de visión (fuente): https://github.com/jannisai/inkling-2-mini-p150/blob/main/SOURCE.md#vision
- CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli
- TT Model Manager: https://github.com/tenstorrent/tt-model-manager
- Documentación del driver de Tenstorrent: https://docs.tenstorrent.com/getting-started/README
