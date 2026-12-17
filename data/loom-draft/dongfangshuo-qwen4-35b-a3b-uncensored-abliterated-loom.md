# loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom

## Resumen

`loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF`, en su variante `Q4_K_M`. No se trata de un modelo nuevo entrenado desde cero, sino de una recompilacion del grafo de inferencia para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientada especificamente al chip AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, segun su nomenclatura, corresponde a una familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE) con un ratio de activacion de aproximadamente 1:11.6. La variante "Uncensored-Abliterated" sugiere un ajuste fino con reduccion de los mecanismos de rechazo del modelo original. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Es relevante ahora porque representa un ejemplo temprano de empaquetado nativo para aceleradores AMD de consumo profesional (Strix Halo, con memoria unificada), un nicho donde el soporte de runtimes alternativos a llama.cpp es todavia escaso. La propia tarjeta advierte que el paquete es un "draft runtime" y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde el commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json` y `llm_config.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con mezcla de expertos, segun se deduce del sufijo `A3B` (3.000 millones de parametros activos sobre 35.000 millones totales). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de expertos, funcion de activacion ni mecanismo de atencion. Tampoco hay datos sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion del corpus ni si se aplicaron tecnicas de RLHF, DPO o similares en el modelo base.

El paquete Loom en si no modifica los pesos: la tarjeta indica explicitamente que se genera a partir del checkpoint GGUF "unmodified". La innovacion tecnica reside en la capa de ejecucion: `loom-port` (commit `c78994a957`) compila el grafo de inferencia a programas `.loom` ejecutables sobre el runtime `hrx-system` de ROCm, con backports de runtime propios. El paquete esta configurado con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La decodificacion especulativa se marca como "no aplicable" en este paquete.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos o conversaciones multi-turno extensas.
- Capacidad multimodal de imagen: el modelo subyacente la tiene (segun la propia tarjeta: "the upstream model has it"), pero Loom no la soporta en este paquete.
- Tool calling / function calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Razonamiento con esfuerzo configurable (`reasoning effort`): estado "no determinado".
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado"; la puerta de correccion `sampling` no tiene ejecucion registrada.
- Capacidades multilingues: no disponibles; la tarjeta no lista idiomas.
- Concurrencia: 1 peticion simultanea.
- Sin soporte de audio (entrada ni salida).

## Casos de uso

- Asistente conversacional local en estacion de trabajo con Strix Halo: el paquete permite servir un modelo de 35B (3B activos) sobre memoria unificada de un Ryzen AI Max+ 395 mediante `loom-serve`, con una API compatible con OpenAI que cualquier cliente existente puede consumir sin cambios. Es adecuado para entornos donde no se quiere depender de CUDA ni de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola peticion, sin necesidad de trocear el texto.
- Generacion de codigo asistida en local: con 3B de parametros activos por token, el coste por token generado es bajo comparado con un denso de 35B, lo que lo hace viable para autocompletado y generacion de fragmentos de codigo en un IDE integrado contra el endpoint local.
- Prototipado de agentes y flujos multi-paso: la API OpenAI-style permite conectar frameworks de agentes (LangChain, LlamaIndex, etc.) contra el servidor local. No obstante, el tool calling esta "no determinado", por lo que habria que validarlo antes de depender de el.
- Evaluacion de runtimes alternativos en AMD: este paquete existe precisamente para medir y comparar el rendimiento de Loom frente a llama.cpp en gfx1151. Es util como banco de pruebas de kernels, precision numerica y puertas de correccion (`golden`, `kl`, `compare`, etc.).
- Investigacion sobre modelos sin censura: la variante "Uncensored-Abliterated" interesa a investigadores que estudian comportamiento de rechazo, seguridad y alineacion en modelos abiertos, siempre que se asuman los riesgos asociados.
- Despliegue en entornos aislados (air-gapped): al ser un paquete autocontenido con tokenizer, configuracion y pesos en formato Loom, puede copiarse a una maquina sin red y servirse localmente con `loom-fetch` y `loom-serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay por tanto evidencia registrada de precision numerica ni de velocidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B de parametros en Q4_K_M (aproximadamente 4,5 bits por peso), el peso en disco ronda los 20 GB; a eso hay que sumar el pool de memoria fijo del preset Loom y las activaciones. En Strix Halo la memoria es unificada, por lo que el modelo se sirve desde la memoria del sistema compartida con la GPU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma con mediciones previstas en la tarjeta. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmacion de que quepa en GPUs de consumo con VRAM discreta; el paquete esta orientado a memoria unificada de Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade con `lemonade pull loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom` (aunque la tarjeta advierte que la version publicada de Lemonade aun no puede servirlo). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo para comparar con alternativas. A continuacion se comparan solo caracteristicas estructurales conocidas o inferidas de la nomenclatura, marcando como "no disponible" lo que no consta.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated (este paquete) | 35B | 3B | 40.960 tokens (preset Loom) | MIT | Loom (desde GGUF Q4_K_M) |
| Qwen4-35B-A3B (base, sin ajuste) | 35B | 3B | no disponible | no disponible | GGUF / safetensors (no confirmado) |
| Modelos MoE densos comparables de 30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada alternativas concretas con las que comparar rendimiento, contexto o disponibilidad. Cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- Runtime en estado draft: la tarjeta advierte que los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e` con backports propios, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay garantia publicada de que la salida coincida con llama.cpp ni de que la precision numerica sea aceptable.
- Sin mediciones de rendimiento: no hay datos de velocidad ni de latencia en Strix Halo.
- Capacidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado". No deben asumirse en produccion sin validacion previa.
- Sin soporte de imagen en Loom: aunque el modelo subyacente es multimodal, el runtime Loom no soporta entrada de imagen en este paquete.
- Concurrencia limitada a 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Modelo "Uncensored-Abliterated": la reduccion de mecanismos de rechazo implica mayor riesgo de generar contenido inapropiado, danino o ilegal. Requiere filtros y politicas de uso en cualquier despliegue real.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion para este modelo ni para su base.
- Idiomas: no se documentan los idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el ajuste "Uncensored" pueden tener condiciones adicionales no reflejadas en la tarjeta; conviene revisar la licencia del checkpoint de origen.
- Dependencia de hardware especifico: el paquete esta generado y medido (o pendiente de medir) para gfx1151; no hay informacion sobre portabilidad a otras GPU AMD o NVIDIA.
- Fecha de creacion futura en los metadatos (2026-12-17) y cero descargas: el paquete es muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/loom-draft/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
