# compactintelligence-ai/Terminus-1-ONNX

## Resumen

Terminus 1 es un modelo de lenguaje de 1,57 mil millones de parametros desarrollado por Varun Daiya en Compact Intelligence, orientado a ingles y siete idiomas indios (hindi, bengali, tamil, telugu, marathi, gujarati y kannada). Emplea la arquitectura `Spark2_5ForCausalLM` y esta disenado como un small language model capaz de ejecutarse en CPU y dispositivos locales, con un vocabulario reconstruido especificamente para reducir el coste en tokens de las lenguas indias.

La ficha que nos ocupa, `Terminus-1-ONNX`, es la exportacion a formato ONNX Runtime del modelo base en precision float32 (6,83 GB). Se trata de un export "unico forward pass": admite ejes de batch y secuencia dinamicos, pero no incluye KV cache, por lo que la generacion exige reprocesar todo el prefijo en cada paso. Su proposito es la inspeccion del grafo y la integracion en pipelines personalizados de ONNX Runtime, no la inferencia rapida ni el navegador.

El interes de esta version es acotado pero tecnico: el autor documenta por que ha tenido que reimplementar el forward pass manualmente (optimum no conoce la arquitectura Spark2_5 y las utilidades de enmascarado de Transformers 5.x generan grafos que ONNX Runtime rechaza por un `Reshape` dinamico con cero). Para produccion, el propio autor recomienda las variantes GGUF (1,30 GB en Q4_K_M, unos 22 tok/s con 4 hilos de CPU) o MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Spark2_5ForCausalLM` con atencion causal y sliding-window attention |
| Parametros totales | 1,57B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo float32 en este repo ONNX; el ecosistema GGUF ofrece Q4_K_M y MLX ofrece BF16, 8-bit y 4-bit |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi, gujarati y kannada (la model card de la exportacion no incluye malayalam, aunque la metadata del repo si lo lista) |
| Licencia | compact-open-model-license-v1.0 |
| Formato de pesos | ONNX (`model.onnx` de 663 KB + `model.onnx.data` de 6,83 GB en float32) |

## Arquitectura y entrenamiento

Terminus 1 se basa en la arquitectura Spark2_5, una variante de transformer causal con atencion deslizante (sliding-window attention) ademas de mascara causal. En la exportacion ONNX ese comportamiento se reproduce con operaciones primitivas: mascaras explicitas construidas mediante comparaciones con `arange`, en lugar de depender de las utilidades de enmascarado de Transformers, y sin modificar los pesos del checkpoint original. El grafo acepta `input_ids` de tipo `int64[batch, sequence]` y devuelve `logits` de tipo `float32[batch, sequence, 65536]`.

El trabajo de ingenieria mas destacable es la reconstruccion del tokenizador: el vocabulario pasa de 131.072 a 65.536 tokens (se conservan 44.224 y se anaden 21.312 nuevos) con el objetivo de mejorar la eficiencia en lenguas indias. Segun las mediciones del autor sobre el benchmark Belebele (100 pasajes por idioma), la reduccion de tokens frente al tokenizador base de Spark-X2.5-1.7B es del 41,9 % en telugu, 34,2 % en tamil, 32,2 % en kannada, 28,7 % en marathi, 28,6 % en bengali y 27,0 % en gujarati. No se aportan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo incorpora un modo de razonamiento controlable mediante etiquetas think (desactivable en las variantes GGUF con la opcion `--think=false`).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y siete idiomas indios.
- Transcodificacion eficiente de lenguas indias en token (reducciones del 27 % al 42 % segun idioma).
- Modo de razonamiento opcional mediante etiquetas think.
- Capacidad de respuesta en registros bilingues y mezclados, con atencion declarada a hinglish en las etiquetas del repositorio.
- Ejecucion en CPU sin GPU, orientada a dispositivos locales (tag `on-device`).
- Inferencia en un unico forward pass con batch y secuencia dinamicos (sin cache, pensado para inspeccion de grafo).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, vision, audio ni agentes.

## Casos de uso

- Inspeccion y auditoria del grafo computacional: el export ONNX emite opciones primitivas y mascaras explicitas, lo que permite revisar la estructura del modelo con herramientas como Netron o el propio trazador de ONNX Runtime sin depender de un runtime propietario.
- Validacion numerica de conversiones: con una diferencia maxima absoluta de 0,001348 y una coincidencia de argmax del 100 % frente a la referencia en PyTorch, este repo sirve como test de regresion al portar el modelo a otros formatos o frameworks.
- Pipelines ONNX Runtime personalizados en infraestructura ya existente: empresas con servicio de inferencia basado en ONNX Runtime pueden integrar `model.onnx` sin introducir un segundo runtime, aceptando el coste de reprocesar el prefijo.
- Procesamiento por lotes sin necesidad de cache: para tareas offline de scoring de secuencias completas (clasificacion cero-shot del logits, analisis de sentimiento o extraccion de rasgos linguisticos), el forward pass sin KV cache no penaliza porque no hay decodificacion iterativa.
- Investigacion sobre tokenizadores para lenguas indias: el checkpoint exportado permite reproducir las mediciones de Belebele y analizar la distribucion de tokens del vocabulario reconstruido en cada idioma.
- Generacion en produccion con lenguas indias (via GGUF o MLX): aunque esta exportacion no es la via recomendada, el modelo base cubre casos como transcripcion asistida, redaccion de respuestas en hindi o tamil, y resumen de texto en bengali con coste reducido en tokens.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente las mediciones de eficiencia del tokenizador en Belebele frente al tokenizador base de Spark-X2.5-1.7B:

| Idioma | Cambio en tokens frente al tokenizador base |
|---|---|
| Telugu | −41,9 % |
| Tamil | −34,2 % |
| Kannada | −32,2 % |
| Marathi | −28,7 % |
| Bengali | −28,6 % |
| Gujarati | −27,0 % |

Para el formato GGUF Q4_K_M (1,30 GB), el autor reporta unas 22 tok/s en 4 hilos de CPU Xeon (`llama-bench`: 22,3 ± 0,70) y 248 tok/s de procesamiento de prompt.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para esta exportacion ONNX: al no haber cuantizacion, los pesos float32 ocupan 6,83 GB, por lo que se necesita al menos esa cantidad de memoria mas el espacio de activaciones y logits (65536 clases por token, lo que anade consumo notable en secuencias largas).
- GPU recomendadas para la variante ONNX: no disponible en la documentacion; cualquier GPU con 8-10 GB o mas puede alojar los pesos, aunque sin KV cache el rendimiento en decodificacion sera pobre.
- Ejecucion en CPU: si, con `CPUExecutionProvider` de ONNX Runtime, pero con el coste de reprocesar todo el prefijo en cada token generado.
- Despliegue recomendado para inferencia real: llama.cpp, Ollama o LM Studio con la variante GGUF Q4_K_M (1,30 GB), que cabe en cualquier CPU moderna y en GPUs de consumo; en Apple Silicon, las variantes MLX.
- Latencia y throughput: no disponible para la exportacion ONNX; para GGUF Q4_K_M, 22 tok/s en 4 hilos de CPU y 248 tok/s de prefill segun el autor.
- Compatibilidad: no es un reemplazo directo para Transformers.js ni WebLLM, porque el repo carece de la estructura `config.json` / `onnx/` y de `genai_config.json` que esos proyectos esperan.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Terminus 1 (esta exportacion ONNX) | 1,57B | en, hi, bn, ta, te, mr, gu, kn | compact-open-model-license-v1.0 | ONNX float32 sin KV cache | Solo inspeccion y pipelines ONNX Runtime personalizados |
| Terminus 1 GGUF (mismo modelo) | 1,57B | mismos | compact-open-model-license-v1.0 | GGUF Q4_K_M (1,30 GB) | Recomendado para CPU/GPU con llama.cpp u Ollama; 22 tok/s en 4 hilos |
| Terminus 1 MLX (mismo modelo) | 1,57B | mismos | compact-open-model-license-v1.0 | MLX BF16, 8-bit y 4-bit | Orientado a Apple Silicon |
| Spark-X2.5-1.7B (modelo base del linaje) | 1,7B | no disponible | no disponible | no disponible | Tokenizador de 131.072 tokens; peor eficiencia en lenguas indias segun Belebele |

No se dispone de datos suficientes en la informacion proporcionada para comparar Terminus 1 con modelos de terceros de su misma categoria en terminos de calidad, contexto o rendimiento.

## Limitaciones y advertencias

- La exportacion ONNX no incluye KV cache: cada token generado exige un forward pass completo sobre el prefijo, lo que la hace inadecuada para decodificacion interactiva.
- Solo se publican pesos float32; no hay versiones int8 u otras cuantizaciones ONNX en este repositorio.
- No es compatible con Transformers.js, WebLLM ni ONNX Runtime GenAI sin adaptaciones, al faltar el layout de configuracion que esos proyectos requieren.
- El propio autor recomienda usarla solo para inspeccion y pipelines personalizados, no para inferencia rapida local.
- La licencia `compact-open-model-license-v1.0` es una licencia propia ("other"); no se documentan en la informacion disponible los terminos de uso comercial, por lo que conviene revisar el archivo LICENSE antes de desplegar en produccion.
- Discrepancia de idiomas: la metadata del repositorio lista malayalam entre los idiomas, mientras que el `language` de la model card de la exportacion no lo incluye (si lo hacen las etiquetas generales del modelo).
- No se han publicado datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Al ser un modelo de 1,57B, cabe esperar un techo de capacidad inferior en razonamiento complejo y generacion de codigo frente a modelos de mayor tamano; no hay benchmarks que lo confirmen.
- La longitud de contexto no se documenta de forma explicita en la informacion disponible, aunque la arquitectura emplea ventana deslizante.

## Enlaces

- Repositorio ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Version GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Version MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Demo en navegador: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
