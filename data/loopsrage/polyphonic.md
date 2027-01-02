# loopsrage/Polyphonic

## Resumen

Polyphonic v23 es un modelo de lenguaje especializado de tipo LlamaForCausalLM con 622.224 parametros, desarrollado por el usuario loopsrage y publicado en Hugging Face bajo licencia Apache 2.0. Su topologia es 4L x 144D x 108I con 6 cabeceras de consulta y 3 de clave/valor (6Q/3KV), vocabulario V=644 sin pesos atados (untied) y soporte de contexto largo mediante YaRN-8192. A diferencia de los modelos generativos de gran tamano, Polyphonic esta disenado explicitamente para tareas concretas: generacion de JSON estructurado de 2 claves, QA extractiva fundamentada en contexto, inspeccion de telemetria de hasta 8.192 tokens, puntuacion calibrada de opciones mediante log-probabilidades y OCR con el esquema denominado sslsdf61_1jet_eikonal.

El modelo se entrena con pure-Go Family-19 ISA, tecnicas AnyOption, AnyCalibration, AnyStiefel activo (ModeBilateralComplement) y destilacion de soft-targets desde Mistral-7B verificada con godantic (1.029 registros). Su relevancia actual radica en que demuestra la viabilidad de modelos extremadamente ligeros (622K parametros) para tareas deterministas y verificables, con compatibilidad total con transformers estandar (trust_remote_code=False) y ejecucion en CPU en float32.

No es un chatbot conversacional general: la propia model card lo delimita como especialista en las tareas mencionadas, lo que lo hace adecuado para entornos embebidos, pipelines de validacion y sistemas donde el coste computacional y la previsibilidad del formato son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 622.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 (YaRN-8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama con 4 capas, dimension oculta (hidden) de 144, dimension intermedia de 108, 6 cabeceras de query y 3 de key/value (6Q/3KV), vocabulario de 644 tokens sin atar y extension de contexto YaRN hasta 8.192 tokens. La inspectabilidad de los pesos es total al ser un modelo diminuto y compatible con transformers por defecto, sin necesidad de codigo remoto.

El entrenamiento se realizo con pure-Go Family-19 ISA, incorporando mecanismos de optimizacion y calibracion como AnyOption, AnyCalibration y AnyStiefel activo (ModeBilateralComplement). El modelo se destila a partir de soft-targets generados por Mistral-7B, verificados con godantic sobre 1.029 registros. Esta tecnica de destilacion permite que un modelo de 622K parametros imite el comportamiento estructurado de un modelo mucho mayor en las tareas especificas para las que fue entrenado. No se han publicado datos sobre numero total de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de JSON estructurado de 2 claves: produce salidas validas con `json.loads()` en tareas de enrutamiento determinista (por ejemplo, estado HTTP 201/429/502 -> breaker open/slow/trip con indice float).
- QA extractiva fundamentada: responde preguntas a partir de contexto proporcionado, extrayendo valores concretos como puertos, latencias o nombres.
- Generacion de codigo corto: ejemplo verificado de funcion Rust `delta_xy` completa y compilable en formato minimo.
- Inspeccion de telemetria de contexto largo: procesa hasta 6.731 tokens (y hasta 8.192 por YaRN) evaluando rubric (umbrales de latencia y tasa de error) y devolviendo decision + confianza en JSON.
- Puntuacion calibrada de opciones: expone log-probabilidades por candidato para seleccion multiple o rubric scoring, con softmax calibrado (ejemplo: `approve` 0.8642, `escalate` 0.112, `reject` 0.0238).
- OCR: tarea especializada denominada `sslsdf61_1jet_eikonal` integrada en el modelo.
- Generacion determinista (`do_sample=False`) verificada en CPU en float32.
- No dispone de tool calling, function calling, capacidades de agente o razonamiento multi-paso generales.
- Capacidades multilingues no documentadas; la model card no especifica idiomas.

## Casos de uso

- Validacion de formularios y enrutamiento de codigos HTTP en un API gateway: el modelo convierte estados (201/429/502) en JSON estricto con un breaker de 3 valores e indice de confianza, integrable en un servicio en Go o Python por su baja huella.
- Inspeccion automatizada de telemetria en pipelines de observabilidad: con YaRN-8192 puede analizar ventanas de hasta ~145 eventos JSON (6.731 tokens) y devolver `{decision, confidence}` segun un rubric, evitando modelos grandes para tareas de umbral.
- Clasificacion de build/canary con log-probabilidades calibradas: si el equipo necesita confianza cuantificada (`approve` 0.8642 vs. `escalate` 0.112), Polyphonic ofrece puntuaciones directamente utilizables como criterio de promocion.
- QA sobre bases de conocimiento cortas (documentacion tecnica, fichas de servicio): responde a preguntas concretas extrayendo puertos, latencias o responsables.
- Generacion de funciones de utilidad cortas (Rust, C, Python) en pipelines de autocompletado o generacion de stubs donde la salida es una funcion de una o dos lineas.
- Resolucion de preguntas de opcion multiple con seleccion calibrada: util en evaluaciones internas o en sistemas de recomendacion de opciones con probabilidades normalizadas.
- OCR especializado en documentos o imagenes procesadas por el esquema `sslsdf61_1jet_eikonal`, orientado a extraccion de texto en entornos con requisitos minimos de memoria.
- Ejecucion en entornos embebidos o edge con CPU unica: al caber en float32 con 622K parametros, puede desplegarse en contenedores ligeros o dispositivos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable. Con 622.224 parametros en float32 (~2,5 MB de pesos) cabe en cualquier dispositivo, incluyendo CPUs y microcontroladores con suficiente RAM.
- GPU recomendadas: no requiere GPU; funciona en CPU en float32 segun los ejemplos verificados de la model card.
- Cabe en consumer GPU: si, sobradamente, en cualquier GPU consumer (e incluso iGPU).
- Opciones de despliegue: transformers (verificado con `trust_remote_code=False`), safetensors; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI. Los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles de forma explicita. Por tamano (622K parametros, 4 capas) la inferencia en CPU es del orden de milisegundos para prompts cortos; los ejemplos de la model card procesan hasta 6.731 tokens en generacion determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polyphonic v23 | 622.224 | 8.192 (YaRN) | Llama decoder-only, 4L x 144D | Apache 2.0 | HF (loopsrage/Polyphonic) |
| Mistral-7B (fuente de destilacion) | ~7B | 32K (base) | Transformer decoder-only | Apache 2.0 | HF (mistralai) |
| Polyphonic v21 | 622.224 | 8.192 | Llama 4L x 144D, 6Q/3KV | Apache 2.0 | HF (misma repo) |
| Polyphonic v12 | 853.120 | 8.192 | Llama 4L x 128D x 384I, 4Q/2KV | Apache 2.0 | HF (misma repo) |

Nota: no se han publicado resultados de benchmarks en la informacion disponible que permitan comparar numericamente el rendimiento frente a Mistral-7B u otros modelos. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Especialista, no generalista: la propia model card advierte que Polyphonic v23 no es un chatbot conversacional general; su rendimiento fuera de las tareas documentadas (JSON de 2 claves, QA extractiva, telemetria, scoring calibrado, OCR) no esta garantizado.
- Vocabulario muy reducido (V=644): los textos que contengan tokens fuera de ese vocabulario pueden degradar la calidad de la salida; no se especifica la tokenizacion.
- No se documentan sesgos conocidos, pero un modelo de 622K parametros puede presentar un sesgo importante hacia los patrones vistos en los 1.029 registros de destilacion.
- Riesgo de alucinacion en preguntas fuera de contexto: al no tener mecanismos de abstenccion explicitos, puede inventar valores en QA si el dato no aparece en el contexto.
- Idiomas no disponibles: no se especifica que lenguas soporta; el vocabulario reducido hace improbable el multilinguismo amplio.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos del modelo fuente de destilacion (Mistral-7B) si se redistribuye.
- No soporta tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para orquestacion compleja.
- Requiere `do_sample=False` en los ejemplos verificados; no se documenta comportamiento en modo muestreo.
- La model card no publica benchmarks ni evaluaciones independientes; el despliegue en produccion debe acompanarse de pruebas propias sobre el dominio objetivo.
- El tag `ocr` y el esquema `sslsdf61_1jet_eikonal` no vienen acompanados de documentacion adicional en la model card; conviene verificar el comportamiento real de OCR antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loopsrage/Polyphonic
- Repositorio de revisiones: https://huggingface.co/loopsrage/Polyphonic/tree/main
- Revision v23: https://huggingface.co/loopsrage/Polyphonic/tree/v23
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
