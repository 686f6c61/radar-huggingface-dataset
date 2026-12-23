# communitylabs/Muse-Glimmer-1.5-30B-int4-ov

## Resumen
Muse Glimmer 1.5 30B es un modelo de lenguaje denso de 30.000 millones de parametros desarrollado por Meta, disenado para generacion de texto con razonamiento explicito previo a la respuesta. Esta ficha cubre la conversion a OpenVINO IR realizada por la comunidad (Community Labs), que conserva las ponderaciones INT4 originales de Meta (cuantizacion consciente durante el entrenamiento, grupo de 256) y anade activaciones y cache KV en FP16. El resultado es un artefacto de 14,4 GB que ejecuta inferencia en GPU integradas de Intel mediante OpenVINO Model Server o OpenVINO GenAI, sin necesidad de GPU dedicada.

La relevancia de esta version radica en que permite desplegar un modelo de 30B en mini PC con GPU Arc integrada y 32 GB de DDR5, obteniendo velocidades de decodificacion de 4,6 a 5,0 tokens por segundo y coincidencia token a token con la referencia de llama.cpp en pruebas de hasta 20.000 tokens. Es una conversion no oficial, sin afiliacion con Meta ni con Intel, publicada bajo licencia Apache 2.0 y limitada exclusivamente a texto (sin codificador de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (configuracion de texto identica a Muse Glimmer 1.0) |
| Parametros totales | 30B (aproximado, segun el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens entrenados; ventana deslizante de 2.048 tokens |
| Tipos de cuantizacion | INT4 (grupo de 256, codigos de Meta sin recuantizar); activaciones y cache KV en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (LLM con estado), tokenizer y detokenizer de OpenVINO |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B con atencion de ventana deslizante de 2.048 tokens, aunque entrenado con una longitud de contexto de 1.048.576 tokens. La conversion a OpenVINO IR reutiliza el grafo del modelo de Intel `OpenVINO/Muse-Glimmer-30B-int4-ov` (version 1.0), verificando cada constante contra la configuracion de la version 1.5 y sustituyendo todas las ponderaciones, sin que quede ningun peso de la version 1.0.

La innovacion tecnica principal de esta conversion es la reexpresion exacta de la cuantizacion de Meta. El esquema original desquantiza un codigo de 4 bits `q` como `(q + o) * s`, con escala `s` y desplazamiento fraccionario `o` por cada 256 pesos. Como OpenVINO solo fusiona puntos cero enteros, cada capa lineal se divide en `(q - 8) * s` (constante comprimida de 4 bits con signo) mas `(8 + o) * s`, que es constante dentro del grupo y anade una pequena MatMul extra por capa. El resultado son numericamente los mismos pesos que entreno Meta. No se aplican los esquemas de activacion INT8 ni de cache KV de 4 bits de Meta, y no se incluye el drafter de decodificacion especulativa DFlash-2. La plantilla de chat se reduce respecto a la original (que no se parsea en el motor de plantillas de OpenVINO Model Server), aunque se verifico que renderiza prompts identicos byte a byte en 13 casos de prueba, incluida la definicion de herramientas.

## Capacidades
- Generacion de texto conversacional con razonamiento previo a la respuesta, controlable mediante `reasoning_effort` con niveles `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`, lento a pocos tokens por segundo).
- Soporte de tool calling y function calling: el modelo devuelve llamadas en formato OpenAI `tool_calls` y Model Server detecta automaticamente los parsers de razonamiento y de herramientas.
- Razonamiento multi-paso y agentes: la fase de razonamiento explicita permite cadenas de pensamiento antes de responder.
- Procesamiento de prompts largos: validado con prompts de 6.000 y 20.000 tokens, muy por encima de la ventana deslizante de 2.048 tokens.
- Generacion de codigo: validada con coincidencia exacta frente a la referencia de llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (el codificador de vision y el proyector no estan incluidos; solo texto).

## Casos de uso
- Asistente conversacional en mini PC o portatil con GPU integrada Intel: el modelo cabe en 13,4 GiB de memoria GPU y ofrece 4,6 a 5,0 tokens/s en Core Ultra X7 358H, suficiente para prototipos y uso personal sin GPU dedicada.
- Atencion al cliente automatizada con contexto largo: los prompts de 20.000 tokens se procesan correctamente (tiempo hasta el primer token de 47 a 55 s) y la ventana deslizante de 2.048 tokens mantiene coherencia en conversaciones extensas.
- Agentes con tool calling en entornos locales: el modelo emite llamadas a herramientas parseadas como `tool_calls` de OpenAI, integrable en flujos agenticos con OpenVINO Model Server y su endpoint compatible con OpenAI.
- Generacion de codigo en pipelines de desarrollo: validado con coincidencia token a token frente a llama.cpp en generacion de codigo; adecuado para autocompletado y generacion de funciones en entornos con restricciones de hardware.
- Razonamiento con esfuerzo configurable: los niveles `low` a `xhigh` permiten ajustar latencia frente a profundidad de razonamiento segun la tarea (consultas rapidas con `low`, analisis complejos con `high` o `xhigh`).
- Despliegue en produccion ligera con batching continuo: OpenVINO Model Server con `ContinuousBatchingPipeline` soporta batching continuo y multiples peticiones concurrentes en GPU integrada.
- Evaluacion e investigacion en hardware de bajo consumo: la conversion permite reproducir el comportamiento del modelo INT4 de Meta en plataformas Intel sin GPU dedicada, con verificacion frente a llama.cpp.

## Benchmarks y rendimiento

Validacion frente a llama.cpp b13007 con el GGUF oficial de Meta de los mismos pesos INT4, decodificacion greedy, en dos mini PC con Intel Core Ultra X7 358H (Panther Lake), GPU Arc integrada y 32 GB de DDR5:

| Prueba | Linux GPU | Windows GPU |
|---|---|---|
| Respuesta factual corta | 34 de 34 tokens identicos | 34 de 34 |
| Generacion de codigo | mismo texto via Model Server | 110 de 110 |
| Tool call | parseado correctamente via Model Server | 86 de 86 |
| Prompt de 6.000 tokens | 148 de 148 | 148 de 148 |
| Prompt de 20.000 tokens | 130 de 130 | 130 de 130 |
| Memoria GPU al cargar | 13,4 GiB | 13,4 GiB |
| Velocidad de decodificacion | 4,6 a 5,0 tokens/s | 4,6 a 5,0 tokens/s |
| Tiempo hasta primer token (6.000 / 20.000 tokens) | 15 a 19 s / 50 a 53 s | 16 a 21 s / 47 a 55 s |

Como control, el mismo test de 6.000 tokens con las ventanas deshabilitadas divergio de la referencia en el token 10. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 13,4 GiB de memoria GPU al cargar, medido en GPU Arc integrada.
- GPU recomendadas: GPU integrada Intel Arc de Core Ultra X7 358H (Panther Lake), probada con OpenVINO 2026.5.0; no se ha probado otro hardware.
- GPU de consumo: si, cabe en GPU integrada Intel Arc con 32 GB de DDR5 compartida; el modelo denso de 30B esta limitado por el ancho de banda de memoria en esta clase de hardware.
- Opciones de despliegue: OpenVINO Model Server 2026.5.0 (recomendado, con batching continuo y endpoint compatible con OpenAI) y OpenVINO GenAI `ContinuousBatchingPipeline`. No usar `LLMPipeline` con estado para prompts largos: lee el prompt completo en una inferencia y agoto los recursos de GPU a unos 6.000 tokens.
- Latencia y throughput: 4,6 a 5,0 tokens/s de decodificacion; tiempo hasta primer token de 15 a 19 s para 6.000 tokens y de 50 a 53 s para 20.000 tokens en Linux. El nivel de razonamiento por defecto (`xhigh`) es lento a pocos tokens por segundo.
- Opciones del plugin en GPU Intel: `DYNAMIC_QUANTIZATION_GROUP_SIZE=0` y `KV_CACHE_PRECISION=f16`, ya almacenadas en el IR, sin necesidad de flags adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| communitylabs/Muse-Glimmer-1.5-30B-int4-ov | 30B (denso) | 1.048.576 entrenados, ventana 2.048 | OpenVINO IR, INT4 | Apache 2.0 | Comunidad, 69 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (denso) | 1.048.576 entrenados | Pesos INT4 de Meta | No disponible | Modelo base oficial |
| OpenVINO/Muse-Glimmer-30B-int4-ov | 30B (denso) | No disponible | OpenVINO IR | No disponible | Conversion oficial de Intel (version 1.0) |

La version de Community Labs se diferencia de la de Intel en que actualiza los pesos a la version 1.5 del modelo, manteniendo la misma configuracion de texto; frente al modelo base de Meta, elimina el codificador de vision, aplica activaciones y cache KV en FP16 y reduce la plantilla de chat. No se dispone de datos de rendimiento de las alternativas para comparar velocidades.

## Limitaciones y advertencias
- Conversion no oficial de la comunidad: no esta afiliada ni respaldada por Meta ni por Intel; "Muse Glimmer" se usa solo para identificar el modelo de origen.
- Solo texto: el codificador de vision y el proyector no estan incluidos, por lo que no admite entrada de imagen o video.
- Sin decodificacion especulativa: el drafter DFlash-2 de Meta no se ha convertido, lo que limita el throughput.
- Precisión reducida respecto al modelo BF16 completo: las activaciones y la cache KV estan en FP16 en lugar de los esquemas INT8 y de 4 bits de Meta; la divergencia KL frente al modelo BF16 no se detalla en la informacion disponible.
- Plantilla de chat reducida: la plantilla original no se parsea en OpenVINO Model Server; aunque se verifico equivalencia en 13 casos, podria haber casos no cubiertos.
- Ventana deslizante de 2.048 tokens: aunque el modelo se entreno con 1.048.576 tokens, la ventana deslizante limita la atencion efectiva; deshabilitarla provoca divergencia frente a la referencia a partir del token 10 en prompts de 6.000 tokens.
- Rendimiento limitado por ancho de banda de memoria: 4,6 a 5,0 tokens/s en GPU integrada; el nivel `xhigh` de razonamiento por defecto es lento.
- `LLMPipeline` con estado no es adecuado para prompts largos: agota recursos de GPU a unos 6.000 tokens.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; aplican las limitaciones tipicas de los modelos de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base de Meta puede tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/communitylabs/Muse-Glimmer-1.5-30B-int4-ov
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo fuente de Meta (sin cuantizar): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversion de Intel de la version 1.0: https://huggingface.co/OpenVINO/Muse-Glimmer-30B-int4-ov
- Revision de pesos fuente: `a40eef960bfbb0afd41ced4ba1fc168f46d968bf`
- Revision del grafo de Intel: `b997bba6efe1bc7bd577ae1ae9cbcfac8950f3a0`
