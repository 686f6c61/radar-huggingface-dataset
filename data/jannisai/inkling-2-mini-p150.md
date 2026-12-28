# jannisai/inkling-2-mini-p150

## Resumen

`jannisai/inkling-2-mini-p150` es un paquete de inferencia (repo de 5,2 GB, safetensors) desarrollado por jannisai que porta el modelo Inkling-2-Mini de Thinking Machines Lab a hardware Tenstorrent p150 mediante TT-Metal, TTNN y el plugin TT para vLLM. El artefacto se publica mediante tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y se sirve con una API compatible con OpenAI en el puerto 20000.

El modelo emplea una mezcla de expertos con bucle (looped mixture of experts): los expertos de las capas 0-21 se ejecutan en BFP4 y los de las capas 22-23 en BFP8, mientras que las proyecciones densas de decodificación usan BFP8. Destaca por ofrecer una ventana de 1.048.576 tokens compartida entre hasta 16 clientes sobre una única tarjeta P150a de 32 GB, con caché KV paginada y decodificación especulativa mediante la cabeza draft DSpark.

Su relevancia es fundamentalmente de despliegue: demuestra que un modelo MoE grande puede servirse con contexto de un millón de tokens en una tarjeta de acelerador no-GPU, con métricas publicadas de 8.078 tokens de entrada/s a 8K, 89,2 tokens de salida/s con una petición corta y 355,2 tokens de salida/s agregados con 16 peticiones. El soporte de tool calling, separación de razonamiento y perfiles de servicio lo orientan a producción en chat, análisis de documentos largos y asistencia de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts con bucle (looped MoE); expertos BFP4 en capas 0-21, expertos BFP8 en capas 22-23, proyecciones densas en BFP8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (compartidos entre hasta 16 clientes, incluyendo tokens generados); 16.400 bloques físicos de KV de 64 tokens (1.049.600 slots) |
| Tipos de cuantizacion | BFP4 y BFP8 (formato numérico propio de Tenstorrent); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos) |
| Formato de pesos | safetensors (empaquetado con tt-model-container / tt-model-cache) |

## Arquitectura y entrenamiento

El modelo es un MoE con bucle (looped mixture of experts) derivado de `thinkingmachines/Inkling-2-Mini`, adaptado a Tenstorrent mediante el port independiente `jannisai/Inkling-2-Mini-BFP4-BFP8-P150A`. La documentación especifica la distribución de precisión por capas: expertos en BFP4 para las capas 0 a 21 y expertos en BFP8 para las capas 22 y 23, con proyecciones densas de decodificación en BFP8. La memoria KV es paginada y compartida entre clientes, y el prefill se procesa en bloques de 8.192 tokens para soportar entradas largas.

En inferencia se utiliza decodificación especulativa con la cabeza draft DSpark del modelo. El perfil `default` habilita esa ruta con esfuerzo de razonamiento `low` por defecto; el perfil `compat` la desactiva y mueve el muestreo al host para ofrecer log-probabilidades y generación restringida (JSON con restricciones desde el primer token). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras) aplicadas al modelo base.

## Capacidades

- Generación de texto y chat en formato conversacional (chat completions y completions de la API OpenAI).
- Tool calling / function calling: parser `inkling_mini`, con `tool_calls` y `finish_reason: tool_calls`; con elección automática el modelo puede responder directamente o devolver una llamada de herramienta.
- Razonamiento separado: parser `inkling_mini` que entrega el texto de pensamiento en el campo `reasoning`, aparte de `content`; esfuerzo de razonamiento configurable (`low` por defecto en el perfil por defecto, `none` en `compat`).
- Decodificación especulativa con cabeza draft DSpark (perfil `default`).
- Generación restringida y log-probabilidades por token (perfil `compat`).
- Streaming de respuestas.
- Contexto multimodalidad, visión y audio: no disponible.

## Casos de uso

- Análisis de documentos extensos: una petición individual puede consumir todo el presupuesto de 1.048.576 tokens, lo que permite cargar libros técnicos, expedientes o repositorios completos y preguntar sobre ellos sin troceado externo.
- Chat de atención al cliente multi-turno: hasta 16 clientes comparten el mismo pool de contexto de un millón de tokens; el soporte de historial largo evita truncar conversaciones prolongadas.
- Asistencia de código con herramientas: el modelo devuelve llamadas a funciones y argumentos; el cliente valida y ejecuta, por ejemplo una búsqueda en el repositorio o la ejecución de tests en CI, y devuelve el resultado al modelo en el siguiente turno.
- Servidor de razonamiento con salida estructurada: el perfil `compat` restringe JSON desde el primer token generado, adecuado para extracción de campos, clasificación de tickets o generación de objetos validables por esquema.
- Procesamiento por lotes de alto rendimiento: con 8.078 tokens de entrada/s a 8K y 355,2 tokens de salida/s agregados con 16 peticiones cortas, es viable para tareas de resumen, clasificación o extracción sobre grandes volúmenes en una sola tarjeta P150a.
- Auditoría de razonamiento: el campo `reasoning` separado de `content` permite inspeccionar la traza de pensamiento en productos donde deba registrarse o filtrarse antes de mostrar la respuesta final.
- Entorno de pruebas sin GPU: ofrece una alternativa a despliegues NVIDIA/H100 sobre Tenstorrent p150 con API compatible con OpenAI, útil para diversificar hardware y evitar dependencia de CUDA.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Prefill a 8K | 8.078 tokens de entrada/s |
| Decode, 1 petición corta | 89,2 tokens de salida/s |
| Decode, 16 peticiones cortas (agregado) | 355,2 tokens de salida/s |
| Hardware | 1x P150a estándar (32 GB) |
| Configuracion de test | llm-inference-bench 0.7.7, temperature 1, top-p 1, reasoning effort `low`, DSpark; runtime en `b989cdfe177f`; 45 celdas de decode y 8 mediciones de prefill válidas, sin bucles detectados |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no es un despliegue GPU; requiere una tarjeta Tenstorrent p150 de 32 GB (un P150a disponible en el host).
- Host: Linux x86-64 con driver de Tenstorrent funcional y hugepages configuradas.
- Almacenamiento: unos 25 GB para las dos descargas del Hub, más capas de Docker y compilaciones de núcleos; se recomiendan al menos 55 GB libres. El sistema de ficheros debe soportar hard-links para la caché de Hugging Face (`HF_HOME` configurable antes de la descarga).
- Primer arranque: compila núcleos para el dispositivo; en el sistema de pruebas tardó aproximadamente diez minutos. El servidor está listo cuando aparece `Application startup complete`.
- Despliegue: `tt serve jannisai/inkling-2-mini-p150` (Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve jannisai/inkling-2-mini-p150`; Docker obligatorio; servidor OpenAI-compatible en el puerto 20000 o el siguiente libre.
- Perfiles: `default` (p150, malla P150, max_num_seqs 16, max_model_len 1048576, DSpark) y `compat` (muestreo en host, sin DSpark, para log-probabilidades y generación restringida).
- Latencia y throughput: ver la tabla de benchmarks (prefill 8.078 tokens/s a 8K, hasta 355,2 tokens/s de salida agregados con 16 peticiones).

## Comparativa con modelos similares

| Modelo | Hardware | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| inkling-2-mini-p150 | Tenstorrent p150 (32 GB) | 1.048.576 tokens compartidos entre 16 clientes | Apache 2.0 | tt-model-manager + vLLM TT plugin | MoE con bucle BFP4/BFP8, DSpark, API OpenAI |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base original; esta ficha solo cubre el port a p150 |
| jannisai/Inkling-2-Mini-BFP4-BFP8-P150A | no disponible (pesos BFP4/BFP8 sobre p150) | no disponible | Apache 2.0 | tt-model-manager | Paquete de pesos usado por esta ficha |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos fiables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El paquete está acoplado a hardware Tenstorrent p150; no se documenta ejecución en GPU NVIDIA/AMD, CPU ni cuantizaciones GGUF.
- La ventana de contexto de 1.048.576 tokens es un presupuesto compartido entre hasta 16 clientes e incluye los tokens generados: una petición larga reduce la capacidad del resto.
- El perfil `default` no ofrece log-probabilidades ni generación restringida; para ello hay que detener el servidor y relanzar con `--profile compat`, con DSpark desactivado y menor rendimiento.
- El puerto de la API se publica en el host; el autor recomienda restringirlo a clientes de confianza. El servidor no autentica ni valida herramientas: el cliente debe validar y ejecutar las llamadas solicitadas.
- La decodificación especulativa depende de la cabeza DSpark; el perfil `compat` la desactiva, lo que afecta al throughput no tabulado en la información disponible.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad ni composición de datos de entrenamiento.
- Idiomas soportados: no disponible; no hay constancia de rendimiento fuera del inglés.
- Licencia Apache 2.0 para los pesos, sin cláusulas de uso añadidas en la información disponible; conviene revisar la licencia del modelo base (Inkling-2-Mini) antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jannisai/inkling-2-mini-p150
- Pesos asociados: https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Matriz de rendimiento (LocalMaxxing): https://www.localmaxxing.com/en/inference-benchmarks/cmy4xnbta00ftpl0139q5gjjm
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Repositorio de pesos (revisión usada por tt serve): https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A/tree/d8dae6cf392c545da8d9b1abfb77c9a009c950ae
