# donicrosby/Qwen4-35B-A3B-Uncensored-loom

## Resumen
Qwen4-35B-A3B-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por donicrosby a partir del checkpoint GGUF sin modificar `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF`, en su cuantizacion `Q4_K_M`. No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de empaquetado optimizado para ejecutar ese GGUF sobre la GPU integrada de AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) mediante el runtime `loom-serve`. El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidades multimodales de imagen a texto y ventanas de contexto configurables por preset.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de inferencia local de un MoE de 35B en hardware consumer de AMD (un SoC con memoria unificada, no una GPU discreta), con presets de 32k, 128k y hasta 1M de tokens y decodificacion especulativa basada en MTP (multi-token prediction). Por otro, ilustra el ecosistema Loom, que compite con llama.cpp ROCm en el mismo GGUF y las mismas prompts, ofreciendo una API compatible con OpenAI.

El autor publica 59 descargas y 0 likes en el momento de redactar esta ficha, y la model card no incluye resultados numericos de rendimiento (la tabla de benchmarks aparece con guiones). La licencia declarada es MIT, heredada del paquete, aunque conviene verificar la del modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con soporte multimodal imagen-texto; empaquetado para el runtime Loom |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B por token (segun el identificador del modelo) |
| Longitud de contexto | 32.768 tokens (preset `chat-32k`), 131.072 tokens (preset `chat-128k`), 1.048.576 tokens (preset `chat-1m`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete distribuye ese checkpoint concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete); licencia del modelo base no verificada en la informacion disponible |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` mas `model.json` |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token a costa de requerir el conjunto completo de pesos en memoria. Incorpora capacidades de vision (pipeline `image-text-to-text`) y un modo de razonamiento opcional con etiquetas think, activado por defecto y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`. El autor del paquete no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del modelo base, no incluida aqui.

La innovacion tecnica relevante en este artefacto no esta en el entrenamiento sino en el runtime. Loom implementa decodificacion especulativa con MTP (multi-token prediction) a profundidad 3 en las pruebas de un solo stream, y ofrece presets de contexto con estrategias de memoria distintas: `--pool_backing=fixed` reserva el pool de memoria por adelantado para 32k y 128k, mientras que `chat-1m` usa `--pool_backing=elastic` con `--memory_bytes=88000000000` (unos 88 GB) para crecer de forma elastica. El paquete esta afinado para la GPU integrada gfx1151 del Ryzen AI Max+ 395, con un techo de roofline calculado a 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Razonamiento explicito con modo thinking activado por defecto y control de esfuerzo mediante `reasoning_effort` con valores `low`, `high` y `xhigh`.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- Procesamiento de imagenes junto a texto (pipeline `image-text-to-text`), lo que habilita tareas de descripcion, extraccion y respuesta sobre documentos visuales.
- Contexto largo configurable por preset: 32k, 128k y hasta 1M de tokens por peticion.
- Decodificacion especulativa con MTP para acelerar la generacion en un solo stream.
- Servicio concurrente con soporte de multiples streams (la metodologia cita pruebas con 4 streams agregados).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en estacion de trabajo: el modelo se sirve con `loom-serve` sobre la GPU integrada y expone una API compatible con OpenAI, de modo que cualquier cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo.
- Analisis de documentos extensos: con el preset `chat-128k` o `chat-1m` se pueden procesar contratos, informes o bases de codigo completas en una sola peticion, algo inviable en modelos con ventanas de 8k o 32k.
- Procesamiento de documentos escaneados o capturas: la capacidad imagen-texto permite extraer informacion de facturas, formularios o diagramas combinando OCR implicito con razonamiento sobre el contenido.
- Agente con tool calling en local: la integracion de `tools` y `tool_calls` en formato OpenAI facilita construir agentes que consulten APIs internas o bases de datos sin enviar datos a la nube, relevante por privacidad.
- Razonamiento con esfuerzo configurable: para tareas de analisis se puede fijar `reasoning_effort: high` o `xhigh`, y para respuestas rapidas de chat desactivar el modo thinking, ajustando latencia y calidad por caso de uso.
- Despliegue en hardware AMD sin GPU discreta: el paquete esta pensado para el Ryzen AI Max+ 395, lo que permite montar un servidor de inferencia en un equipo compacto con memoria unificada en lugar de depender de una A100 o H100.
- Evaluacion comparativa de runtimes: al incluir la metodologia frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, sirve para medir el rendimiento relativo de Loom en gfx1151 en cargas de prefill y decode.
- Generacion asistida con contexto masivo y decodificacion especulativa: en tareas de resumen o extraccion sobre corpus largos, el MTP a profundidad 3 reduce el coste por token generado en el stream principal.

## Benchmarks y rendimiento
La model card incluye una tabla de rendimiento frente a llama.cpp ROCm, pero todos los valores numericos aparecen como «no medidos» (guiones) en la informacion proporcionada. Las filas previstas son: decode tok/s con prompt corto, decode tok/s a 2k de contexto, decode tok/s a 32k, prefill tok/s con documentos de 1k, 2k, 8k, 16k y 32k, decode agregado con 4 streams y porcentaje de tokens aceptados en decodificacion especulativa.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | no medido | no medido | no medido |
| Decode tok/s, contexto 2k | no medido | no medido | no medido |
| Decode tok/s, contexto 32k | no medido | no medido | no medido |
| Prefill tok/s, documento 1k | no medido | no medido | no medido |
| Prefill tok/s, documento 2k | no medido | no medido | no medido |
| Prefill tok/s, documento 8k | no medido | no medido | no medido |
| Prefill tok/s, documento 16k | no medido | no medido | no medido |
| Prefill tok/s, documento 32k | no medido | no medido | no medido |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no medido | n/a | n/a |

La metodologia si esta documentada: comparacion contra llama.cpp ROCm con el mismo GGUF, mismo runner DevLab y mismas prompts; Loom con espera activa (`completion_spin_ns=4294967295`); sin barrido de ajustes en ninguno de los dos motores; Loom con MTP a profundidad 3 en las filas de un stream y llama.cpp sin drafting (decisiones distintas entre motores, segun el propio autor); 4 streams con drafting desactivado en ambos. Los datos brutos de throughput y techos de roofline se remiten a `info.json`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada: el preset `chat-1m` reserva hasta 88 GB (`--memory_bytes=88000000000`) con pool elastico; los presets `chat-32k` y `chat-128k` usan pool fijo, cuyo tamano exacto no se detalla. El checkpoint Q4_K_M de un MoE de 35B ronda los 20 GB de pesos, aunque el requisito total depende del contexto y del pool.
- GPU recomendada: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), el hardware de referencia del paquete. No se documenta compatibilidad con otras GPU en la model card.
- GPU consumer: el paquete esta disenado especificamente para una GPU integrada de SoC AMD, no para GPU discretas de consumo como RTX 4090; no hay datos de funcionamiento en esas tarjetas.
- Opciones de despliegue: `loom-serve` (runtime propio, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull donicrosby/Qwen4-35B-A3B-Uncensored-loom`). No se menciona soporte de vLLM, TGI, llama.cpp u Ollama para este paquete concreto.
- Latencia y throughput: no disponibles; la tabla de rendimiento esta sin medir.
- Notas de configuracion: `completion_spin_ns=4294967295` activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y es el ajuste usado en las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-loom (este) | 35B totales / 3B activos | 32k, 128k y 1M por preset | MIT (paquete) | Hugging Face, 59 descargas | Empaquetado Loom para Strix Halo; sin benchmarks de calidad publicados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Checkpoint GGUF original; el paquete Loom no modifica los pesos |
| llama.cpp ROCm (runtime alternativo) | n/a (ejecuta el mismo GGUF) | limitado por configuracion del servidor | MIT | Amplia | Referencia de comparacion del autor; sin drafting en las pruebas |

No se dispone de datos de benchmarks para establecer una comparacion de calidad frente a otros modelos de la misma categoria (MoE de 35B con 3B activos). La comparativa se limita a aspectos de empaquetado, licencia y disponibilidad.

## Limitaciones y advertencias
- El paquete no incluye ningun resultado de rendimiento medido: la tabla de la model card esta vacia y no hay benchmarks de calidad, por lo que no se puede avalar ninguna cifra de velocidad o precision.
- La comparacion con llama.cpp usa decisiones distintas entre motores (Loom con MTP a profundidad 3, llama.cpp sin drafting) y no registra la build de llama.cpp ni sus argumentos de servidor, lo que limita la reproducibilidad.
- El modelo base es una variante «uncensored», lo que implica un filtrado de seguridad reducido o inexistente; en produccion habria que anadir capas propias de moderacion y evaluar riesgos de contenido.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; se desconoce el comportamiento en dominios especializados.
- El contexto de 1M de tokens depende de un pool de memoria elastico de 88 GB y del hardware concreto; en equipos con menos memoria unificada ese preset no sera viable.
- El despliegue esta atado al runtime Loom y al hardware gfx1151; no se documenta portabilidad a otras GPU o backends, lo que introduce dependencia de un ecosistema joven y con pocas descargas.
- La licencia MIT se declara para el paquete, pero la del modelo base no se verifica en la informacion proporcionada; antes de un uso comercial conviene revisar la model card del checkpoint original.
- El modelo tiene 0 likes y 59 descargas, senal de adopcion muy baja; no hay evidencia de la comunidad sobre su estabilidad en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/donicrosby/Qwen4-35B-A3B-Uncensored-loom
- Modelo base en Hugging Face: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
