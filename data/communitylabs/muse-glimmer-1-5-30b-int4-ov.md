# communitylabs/Muse-Glimmer-1.5-30B-int4-ov

## Resumen

Muse Glimmer 1.5 30B int4 ov es una conversion comunitaria a formato OpenVINO IR del modelo Muse Glimmer 1.5 30B de Meta, en su variante cuantizada INT4. La publica Community Labs, sin afiliacion ni respaldo de Meta ni de Intel, y esta pensada para ejecutar el modelo sobre GPUs integradas de Intel mediante OpenVINO Model Server o OpenVINO GenAI. El repositorio ocupa 14,4 GB y conserva los pesos de 4 bits entrenados con quantization-aware training por Meta, sin recuantizar.

Se trata de un modelo denso de 30.000 millones de parametros, solo texto, con una ventana de entrenamiento de 1.048.576 tokens y una ventana deslizante de 2.048 tokens. La conversion mantiene las activaciones y la cache KV en FP16, elimina el codificador de vision y el proyector, y no incluye el drafter de decodificacion especulativa DFlash-2 de Meta. Su relevancia practica es que permite servir un modelo de 30B en equipos con GPU integrada Intel Arc y 32 GB de DDR5, algo inviable con pesos en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (grafo LLM stateful de OpenVINO IR) |
| Parametros totales | 30B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens entrenados; ventana deslizante de 2.048 tokens |
| Tipos de cuantizacion | pesos INT4 con group size 256 (codigos de Meta, sin recuantizar); activaciones y cache KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (stateful LLM), con tokenizer y detokenizer de OpenVINO |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B de Meta, entrenado con un contexto de 1.048.576 tokens y atencion con ventana deslizante de 2.048 tokens. Meta aplico quantization-aware training para obtener pesos de 4 bits con group size 256 y un esquema de dequantizacion `(q + o) * s`, con escala `s` y offset fraccionario `o` por cada 256 pesos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La conversion a OpenVINO IR parte del layout de grafo de la build oficial de Intel para Muse Glimmer 1.0 (`OpenVINO/Muse-Glimmer-30B-int4-ov`), verificando cada constante contra la configuracion de la version 1.5 y sustituyendo todos los pesos. Como OpenVINO solo fusiona zero points enteros, cada capa lineal se descompone exactamente en `(q - 8) * s` mas `(8 + o) * s`, lo que anade un MatMul pequeno por capa pero reproduce numericamente los pesos originales. Se descartan el codificador de vision, el proyector, el esquema de activaciones INT8 y cache KV de 4 bits de Meta, y el drafter DFlash-2. La plantilla de chat se reduce porque la original no parsea en el motor de plantillas de OpenVINO Model Server; segun el autor, genera prompts identicos byte a byte en 13 casos de prueba, incluido el de definiciones de herramientas.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno.
- Modo de razonamiento previo a la respuesta, con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`) mediante `chat_template_kwargs.reasoning_effort`; el valor por defecto es `xhigh`.
- Soporte de tool calling / function calling: Model Server detecta los parsers de tool-call y razonamiento y devuelve las llamadas como `tool_calls` en formato OpenAI.
- Generacion de codigo (validada contra la referencia de llama.cpp en el caso de prueba de generacion de codigo).
- Procesamiento de prompts largos: validado con prompts de 6.000 y 20.000 tokens, muy por encima de la ventana deslizante de 2.048 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no incluidas; el modelo es solo texto.

## Casos de uso

- Asistente conversacional local en mini PC con GPU integrada Intel Arc: el modelo cabe en 13,4 GiB de memoria GPU y se sirve con OpenVINO Model Server con batching continuo, lo que permite desplegar un asistente de 30B sin GPU dedicada.
- Atencion al cliente automatizada: la ventana de entrenamiento de 1.048.576 tokens y la validacion con prompts de 20.000 tokens permiten mantener historiales de conversacion largos y documentos de referencia en el mismo contexto.
- Agentes con tool calling: el parser de tool-calls de Model Server devuelve `tool_calls` en formato OpenAI, lo que facilita integrar el modelo en frameworks de agentes que ya consumen esa interfaz.
- Generacion de codigo asistida en entornos con restricciones de hardware: el modelo reproduce la salida de la referencia llama.cpp en 110 de 110 tokens en la prueba de generacion de codigo, por lo que es adecuado para autocompletado o generacion de funciones en estaciones de trabajo sin GPU dedicada.
- Analisis de documentos largos: con prompts de 20.000 tokens validados (130 de 130 tokens identicos a la referencia) y tiempos de primer token de 47 a 55 segundos, sirve para resumen y extraccion sobre contratos, informes o expedientes que no caben en modelos de contexto corto.
- Razonamiento por etapas con control de coste: el parametro `reasoning_effort` permite bajar a `low` o `medium` en tareas simples y subir a `high` o `xhigh` en tareas complejas, ajustando la latencia segun la carga.
- Despliegue en Windows 11 y Ubuntu 26.04: la conversion se ha validado en ambos sistemas con resultados identicos, lo que facilita entornos de escritorio corporativos heterogeneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de validacion funcional frente a llama.cpp b13007 con el GGUF oficial de Meta de los mismos pesos INT4, en dos mini PC con Intel Core Ultra X7 358H (Panther Lake), GPU Arc integrada y 32 GB de DDR5:

| Comprobacion | Linux GPU | Windows GPU |
|---|---|---|
| Respuesta factual corta | 34 de 34 tokens identicos | 34 de 34 |
| Generacion de codigo | mismo texto via Model Server | 110 de 110 |
| Tool call | parseado correctamente via Model Server | 86 de 86 |
| Prompt de 6.000 tokens | 148 de 148 | 148 de 148 |
| Prompt de 20.000 tokens | 130 de 130 | 130 de 130 |
| Memoria GPU en carga | 13,4 GiB | 13,4 GiB |
| Velocidad de decodificacion | 4,6 a 5,0 tokens/s | 4,6 a 5,0 tokens/s |
| Tiempo al primer token, 6.000 / 20.000 tokens | 15 a 19 s / 50 a 53 s | 16 a 21 s / 47 a 55 s |

Como control, el mismo test de 6.000 tokens con las ventanas deshabilitadas divergio de la referencia en el token 10.

## Requisitos de hardware

- Memoria GPU: 13,4 GiB en carga, medido en GPU Arc integrada de Intel Core Ultra X7 358H con 32 GB de DDR5.
- GPU recomendadas: GPU integrada Intel Arc (Panther Lake) con OpenVINO 2026.5.0; el autor indica que en GPU dedicadas comparables se esperan velocidades mayores, pero no se ha probado otro hardware.
- GPU de consumo: no hay datos de ejecucion en RTX 4090 u otras GPU dedicadas; el formato OpenVINO IR esta orientado a hardware Intel.
- Opciones de despliegue: OpenVINO Model Server 2026.5.0 con batching continuo (endpoint compatible con OpenAI en `/v3/chat/completions`) y `ContinuousBatchingPipeline` de OpenVINO GenAI. No se recomienda el `LLMPipeline` stateful para prompts largos: agoto los recursos de GPU alrededor de 6.000 tokens en las pruebas del autor.
- Latencia y throughput: 4,6 a 5,0 tokens/s de decodificacion; primer token en 15 a 19 s para 6.000 tokens y 50 a 53 s para 20.000 tokens en Linux (16 a 21 s y 47 a 55 s en Windows). El nivel de razonamiento por defecto (`xhigh`) es lento, con velocidades de un solo digito de tokens por segundo.
- Opciones del plugin: `DYNAMIC_QUANTIZATION_GROUP_SIZE=0` y `KV_CACHE_PRECISION=f16` ya estan almacenadas en el IR, sin necesidad de flags adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| communitylabs/Muse-Glimmer-1.5-30B-int4-ov | 30B denso | 1.048.576 entrenados; ventana deslizante 2.048 | OpenVINO IR INT4 | Apache 2.0 | Hugging Face (conversion comunitaria) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B denso | 1.048.576 entrenados | Pesos INT4 de Meta | no disponible en la informacion | Hugging Face (modelo base) |
| OpenVINO/Muse-Glimmer-30B-int4-ov | 30B denso | no disponible | OpenVINO IR INT4 | no disponible | Hugging Face (version 1.0 oficial de Intel) |
| GGUF oficial de Meta (usado como referencia en llama.cpp b13007) | 30B denso | no disponible | GGUF INT4 | no disponible | usado como referencia de validacion |

El modelo base de Meta incluye vision y el drafter DFlash-2, ausentes en esta conversion. La build de Intel para la version 1.0 sirvio de plantilla de grafo; la 1.5 mantiene la misma configuracion de texto.

## Limitaciones y advertencias

- Es una conversion comunitaria: no es una release oficial de Meta ni de Intel, y no esta afiliada ni respaldada por ninguna de las dos.
- Solo texto: no incluye codificador de vision ni proyector, por lo que no procesa imagenes ni video.
- No incluye el drafter DFlash-2 de Meta, de modo que no hay decodificacion especulativa en esta build.
- Las activaciones y la cache KV estan en FP16 en lugar de los esquemas INT8 y KV de 4 bits de Meta, lo que aumenta el consumo de memoria respecto al original.
- La plantilla de chat es una version reducida; la original se incluye como `chat_template.canonical.jinja`. Aunque el autor reporta prompts identicos en 13 casos, conviene revisar el comportamiento con plantillas personalizadas.
- Velocidad baja en GPU integrada: 4,6 a 5,0 tokens/s y primer token de hasta 55 s con prompts de 20.000 tokens; el nivel de razonamiento por defecto (`xhigh`) agrava la latencia.
- El `LLMPipeline` stateful de OpenVINO GenAI agoto recursos de GPU alrededor de 6.000 tokens; usar `ContinuousBatchingPipeline` o Model Server para prompts largos.
- La ventana deslizante de 2.048 tokens implica que el modelo no atiende todo el contexto de forma completa; con las ventanas deshabilitadas la salida divergio de la referencia en el token 10.
- Solo se ha probado en GPU integrada Intel Arc de Panther Lake con OpenVINO 2026.5.0; no hay datos de otros hardware ni de GPU dedicadas.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion.
- Licencia Apache 2.0 en el repositorio de la conversion; las condiciones del modelo base de Meta no se detallan en la informacion disponible, por lo que conviene verificarlas antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/communitylabs/Muse-Glimmer-1.5-30B-int4-ov
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build de Intel para la version 1.0: https://huggingface.co/OpenVINO/Muse-Glimmer-30B-int4-ov
