# L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-02-FP8-Block es una conversion a FP8 (bloques de 128x128) del checkpoint OpenMed-Medical-27B-Preview-02, un fine-tune medico experimental de Qwen3.8-27B publicado por OpenMed. La conversion la realiza L3Digital con `llm-compressor` 0.15.0 y el esquema `FP8_BLOCK`, empaquetada en formato compressed-tensors y probada unicamente con SGLang. El modelo resultante ocupa 30,9 GB en 18 shards de safetensors, frente a los 55,6 GB de los ficheros FP16 del original, con 27.781.427.952 parametros segun los metadatos del Hub.

El modelo base combina capas de atencion con capas gated DeltaNet, una arquitectura hibrida de Qwen, y mantiene una ventana de contexto nativa de 262.144 tokens. La model card indica que razona antes de responder (modo thinking activado por defecto, con etiquetas think), que incluye torre de vision en los pesos aunque no se ha probado, y que soporta tool calling con al menos un function call parseado en las pruebas del conversor. Es relevante ahora para desarrolladores que necesitan desplegar un modelo medico de 27B en una sola GPU Blackwell con contexto muy largo, sacrificando algo de precision numerica a cambio de reducir a la mitad el espacio de pesos.

Esta es una conversion independiente: no ha sido revisada ni respaldada por OpenMed ni por el equipo de Qwen. El modelo base se describe como un preview de investigacion, no como una herramienta clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.8 con capas gated DeltaNet y capas de atencion; incluye capa de prediccion multi-token (MTP) y torre de vision |
| Parametros totales | 27.781.427.952 (27B, segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (longitud nativa; entrada mas larga probada: 257.898 tokens) |
| Tipos de cuantizacion | FP8 e4m3 en bloques 128x128 con una escala por bloque; activaciones cuantizadas dinamicamente en grupos de 128 valores por token; 407 tensores en FP8 y 792 en 16 bits (embeddings, torre de vision, mergers) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, formato compressed-tensors 0.20.1), 30,9 GB en total |
| Modelo base | OpenMed/OpenMed-Medical-27B-Preview-02 |
| Motor probado | SGLang 0.5.24.dev1; otros motores no probados |
| Razonamiento | Activado por defecto (etiquetas think) |
| Capacidades de vision | No probadas (torre incluida en los pesos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B del equipo Qwen, que combina capas de atencion estandar con capas de gated DeltaNet (un mecanismo de estado lineal) y una capa adicional de prediccion multi-token. Sobre esa base, OpenMed realizo un fine-tune orientado al dominio medico en su checkpoint Preview 02, que ademas incorpora torre de vision. Los datos exactos de entrenamiento, el numero de tokens y la composicion del dataset del fine-tune de OpenMed no estan disponibles en la informacion proporcionada.

La conversion realizada por L3Digital no ha modificado ni el modelo ni los datos del original. Se cuantizaron a FP8 los tensores lineales grandes (proyecciones de atencion, proyecciones de gated DeltaNet como `in_proj_qkv`, `in_proj_z` y `out_proj`, proyecciones del MLP y las del MLP y atencion de la capa MTP). Se mantuvieron en 16 bits byte a byte los embeddings del tokenizer, la torre de vision y los mergers. El proceso uso `model_free_ptq` de `llm-compressor` 0.15.0, en CPU y sin datos de calibracion. La model card menciona un drafter DFlash 2 opcional para decodificacion especulativa, pero no esta incluido en el repositorio.

## Capacidades

- Generacion de texto en ingles con capacidad de razonamiento previo a la respuesta (modo thinking por defecto, con etiquetas think).
- Razonamiento multi-paso dentro de una unica respuesta, orientado a preguntas de tipo medico segun el fine-tune base.
- Soporte de tool calling / function calling: se verifico el parseo de una llamada a funcion en las pruebas del conversor.
- Contexto largo: se probaron entradas de hasta 257.898 tokens sobre la ventana nativa de 262.144 tokens.
- Capacidades de vision presentes en los pesos (torre de vision incluida) pero no probadas ni activadas en las validaciones.
- Generacion compatible con el pipeline `text-generation` y formato conversacional.
- Multilingue: limitado a ingles segun los metadatos (`language: en`).

## Casos de uso

- Despliegue de asistencia sanitaria en un solo nodo: con 28,5 GB de pesos cargados en una GPU RTX PRO 6000 Blackwell (96 GB) y 262.144 tokens de contexto, el modelo puede atender conversaciones multi-turno con historiales clinicos extensos sin truncar documentos.
- Revision de informes medicos largos en ingles: la ventana de contexto de 262.144 tokens permite cargar historiales completos, notas de evolucion y resultados de laboratorio y pedir resumenes o comprobaciones de coherencia.
- Extraccion estructurada via tool calling: usar el soporte de function calling para convertir texto clinico libre en campos estructurados (diagnosticos, medicacion, dosis) que se inserten en sistemas ajenos.
- Investigacion sobre razonamiento medico: el modo thinking por defecto permite registrar cadenas de razonamiento con etiquetas think para analizar el proceso, no solo la respuesta, en tareas de QA medica.
- Chatbot interno de documentacion medica para equipos de desarrollo: desplegado con SGLang 0.5.24.dev1, sirve para consultas sobre guias o literatura cargadas en el contexto sin enviar datos a terceros.
- Generacion asistida de contenido divulgativo: redaccion de borradores en ingles sobre temas medicos con citas de documentos introducidos en el prompt largo; el modelo base se autodeclara experimental y no clinico, por lo que requiere revision humana.
- Prototipos de pipelines RAG de dominio sanitario: la combinacion de tool calling y contexto de 262K permite incluir decenas de fragmentos recuperados y llamar a una herramienta final que devuelva el resultado estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La validacion del conversor consistio unicamente en comprobaciones de puesta en marcha (setup checks): generacion de texto en unos pocos prompts, parseo de una llamada a funcion y comprobacion de que la torre de vision permanece desactivada y sin probar.

Datos de ejecucion medidos por el autor en la model card:

| Metrica | Valor |
|---|---|
| GPU de prueba | RTX PRO 6000 Blackwell, 96 GB |
| Motor | SGLang 0.5.24.dev1 |
| Memoria de pesos en GPU tras la carga | 28,5 GB |
| Contexto configurado en la prueba | 262.144 tokens |
| Entrada mas larga probada | 257.898 tokens |
| RAM host medida | No medida |
| Throughput y latencia | No disponibles |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan unos 30,9 GB en disco y el autor midio 28,5 GB en GPU tras la carga en una RTX PRO 6000 Blackwell de 96 GB. A esa cifra hay que sumar la cache KV y el estado de las capas gated DeltaNet, no cuantificado en la informacion disponible; con 262.144 tokens de contexto el requisito real es alto, aunque el autor confirma que cabe en la GPU de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica probada; resulta adecuada para un contexto grande. Una A100 o H100 de 80 GB deberia poder alojar los pesos, pero no hay pruebas publicadas en la model card. Las GPU consumer con 24 GB (RTX 4090) no pueden alojar los aproximadamente 30,9 GB de pesos FP8.
- Cabe en GPU consumer: no con esta conversion. Solo modelos inferiores o cuantizaciones adicionales (GGUF, AWQ) fuera de este repositorio podrian reducir el requisito, pero no se ofrecen en esta informacion.
- Opciones de despliegue: SGLang 0.5.24.dev1 es el unico soporte probado. Otros motores como vLLM, TGI o llama.cpp no han sido probados por el autor y su compatibilidad con compressed-tensors FP8 block no esta confirmada.
- Latencia y throughput estimados: no disponibles. El modelo esta pensado para usar el drafter DFlash 2 opcional en decodificacion especulativa, pero no esta incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block | 27B | 262.144 tokens | FP8 bloques 128x128 (30,9 GB) | Apache 2.0 | Disponible en el Hub |
| OpenMed/OpenMed-Medical-27B-Preview-02 | 27B | 262.144 tokens | FP16 (55,6 GB) | Apache 2.0 | Disponible en el Hub |
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | 27B | No disponible en la informacion | FP8 bloques 128x128 | Apache 2.0 | Disponible en el Hub |
| Qwen3.8-27B (modelo base) | 27B | 262.144 tokens | FP16 nativo | No disponible en la informacion | No disponible en la informacion |

La informacion proporcionada no incluye datos de benchmarks que permitan comparar rendimiento entre estos modelos; la diferencia documentada entre las versiones FP8 y FP16 es el tamano en disco (30,9 GB frente a 55,6 GB) y la unica version probada con SGLang es la de Preview 02.

## Limitaciones y advertencias

- Modelo de preview experimental: la propia model card indica que es un preview de investigacion y no una herramienta clinica. No debe usarse en decisiones diagnosticas o terapeuticas sin revision humana.
- Conversion independiente: L3Digital no forma parte de OpenMed ni del equipo Qwen, y ninguno de los dos ha revisado o respaldado esta cuantizacion.
- Sin validacion de calidad: no se ejecutaron benchmarks ni comparaciones numericas frente al modelo base FP16, por lo que la perdida de precision derivada de la cuantizacion FP8 no esta medida.
- Sin calibracion: la conversion se realizo con `model_free_ptq` sin datos de calibracion; la activacion se cuantiza dinamicamente en grupos de 128 valores por token, lo que puede introducir errores en casos alejados de la distribucion entrenada.
- Contexto y memoria: aunque la ventana es de 262.144 tokens, el consumo de KV cache a esa longitud no esta documentado y puede exceder la memoria disponible en GPU de 80 GB.
- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Vision sin probar: la torre de vision permanece en 16 bits, pero su funcionamiento no se ha validado en esta conversion.
- Tool calling limitado: solo se comprobo el parseo de una llamada a funcion, no un esquema completo de uso en produccion.
- Motores de inferencia: solo SGLang 0.5.24.dev1 esta probado. Otros motores pueden no cargar correctamente los bloques FP8 compressed-tensors.
- Riesgo de alucinacion: el modelo razona en modo thinking por defecto con etiquetas think, lo que alarga las respuestas y no elimina el riesgo de datos medicos inventados; no hay datos publicados sobre tasa de alucinacion.
- Licencia: Apache 2.0 tanto en la conversion como en el modelo base segun los metadatos, pero el uso en ambito medico puede estar sujeto a normativas adicionales fuera del alcance de la licencia.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Perfil de OpenMed: https://huggingface.co/OpenMed
- Perfil de L3Digital: https://huggingface.co/L3Digital
- Conversor L3Digital y collection de releases FP8: https://huggingface.co/collections/L3Digital/l3digital-fp8-model-releases-6b26c4194f572e3dc373bdb8
- Conversion equivalente de Preview 03: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
