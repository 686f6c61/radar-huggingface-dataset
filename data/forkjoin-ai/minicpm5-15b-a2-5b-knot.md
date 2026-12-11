# forkjoin-ai/minicpm5-15b-a2.5b-knot

## Resumen

MiniCPM5-15B-A2.5B-knot es un reempaquetado del modelo base openbmb/MiniCPM5-15B-A2.5B en el formato de contenedor propietario KNOT, realizado por forkjoin-ai para su uso en el motor de inferencia distribuida `open-source/gnosis/distributed-inference`, escrito en Rust. No se trata de un fine-tune ni de una modificacion de los pesos: es la misma red en un formato binario propio (magic, version, metadatos JSON, separador y payload) generado mediante la herramienta `gguf-to-knot.py` en su rama `minicpm5_moe`.

El modelo base es un transformer MoE de 28 capas con 160 expertos enrutados y top-16, mas un experto compartido sin compuerta de anchura 512, lo que da un total de 15B parametros con aproximadamente 2,5B activos por token. Declara una ventana de contexto de 524 288 tokens, atencion con 32 cabezas y solo 2 cabezas KV (GQA), y un router sigmoide con sesgo de seleccion por experto. La licencia es Apache-2.0, heredada del modelo base, y el reempaquetado no anade terminos adicionales.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de contexto muy largo con licencia permisiva; por otro, ilustra un caso de empaquetado propietario orientado a inferencia distribuida en CPU, con verificacion criptografica y de qspec incluida, lo que lo hace interesante para despliegues soberanos sin GPU. El repositorio ocupa 9,1 GB y el fichero de pesos Q4_K_M pesa exactamente 9 110 777 165 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas, 160 expertos enrutados top-16 + 1 experto compartido sin compuerta, capa 0 densa) |
| Parametros totales | 15B (segun nombre del modelo base) |
| Parametros activos | ~2,5B (segun nombre del modelo base; ~1,7 GB de pesos activos por token medidos) |
| Longitud de contexto | 524 288 tokens declarados |
| Tipos de cuantizacion | Q4_K (expertos enrutados, atencion, embeddings), Q6_K (cabeza de salida), F32 (normas y sesgos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | KNOT (contenedor propietario; tokenizer separado en `tok.gguf`) |

Otros datos tecnicos relevantes: hidden 2048, 32 cabezas de atencion con 2 cabezas KV a head_dim 128, intermediate 8192, RoPE NEOX sobre la cabeza completa con theta 5e6, 418 tensores, EOS `[1, 130073]` (`</s>`, `<|im_end|>`).

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 28 capas, hidden de 2048 y 32 cabezas de atencion con solo 2 cabezas KV (GQA), lo que reduce drasticamente el coste de cache KV en contextos largos. El bloque MoE contiene 160 expertos enrutados con top-16 y un router sigmoide que incorpora un sesgo de seleccion por experto (`exp_probs_b`) aplicado unicamente en la fase de seleccion; las probabilidades se renormalizan y se multiplican por 3,66. Ademas, hay un experto compartido sin compuerta de anchura 512 que se suma a la salida de los expertos enrutados, y la capa 0 es densa. La atencion incorpora una compuerta separada (`attn_gate`) que multiplica `sigmoid(gate)` sobre la salida de atencion antes de `o_proj`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos ni si hubo fases de RLHF o DPO; la model card del reempaquetado no los detalla y remite al modelo base. La innovacion tecnica destacable de este artefacto no esta en el entrenamiento sino en el formato: contenedor KNOT con metadatos JSON embebidos, tokenizer tipado con array `token_type`, verificacion qspec de dos lados (con control negativo rechazado) y reproduccion independiente de los top-8 por una implementacion en TypeScript (`MiniCpm5KnotTrunk`), lo que da garantias de integridad y portabilidad entre codebases.

## Capacidades

- Generacion de texto autoregresiva con decodificacion estandar; no se documentan modos de razonamiento extendido ni etiquetas think.
- Razonamiento y matematicas: capacidad esperada por el modelo base, pero no verificada en esta ficha por falta de benchmarks publicados.
- Generacion de codigo: no confirmada en la informacion disponible.
- Tool calling / function calling: no soportado en esta implementacion. La ruta `/v1/chat/completions` rechaza `tools` con HTTP 400 porque la rama de herramientas ChatML no se renderiza en este contenedor.
- Streaming: no soportado. `stream: true` se rechaza con HTTP 400; la ruta no emite SSE incremental.
- Capacidades de agente multi-paso: no disponibles en esta implementacion.
- Multilingue: no disponible; no se declaran idiomas en la model card.
- Capacidad especial: contexto declarado de 524 288 tokens, util para documentos muy largos si el motor lo soporta.
- Verificacion de integridad: el contenedor incluye sha256 del fichero y del tokenizer, y se valida con `monster-guard qspec verify`.

## Casos de uso

- Despliegue soberano en CPU sin GPU: el modelo esta medido a 3,71 tok/s de decodificacion en un miembro de 16 vCPU (CPX62) con Q4_K_M y una sola secuencia; encaja en entornos donde no hay acelerador y se prioriza la residencia de datos sobre la latencia.
- Procesamiento de documentos largos con contexto de 524 288 tokens: resumen, extraccion de entidades o QA sobre expedientes completos, aprovechando la ventana declarada y el bajo coste de cache KV por las 2 cabezas KV.
- Inferencia distribuida en flota: el formato KNOT y el kernel Rust de `distributed-inference` estan disenados para servir el modelo en varios nodos; util para replicar el mismo artefacto verificado en toda la flota.
- Pipelines batch de generacion de texto: con 3,71 tok/s por secuencia y sin streaming, es adecuado para trabajos por lotes donde la latencia no es critica pero si la reproducibilidad (sha256 fijo).
- Auditoria y verificacion de modelos: el par de verificacion qspec (prompt `[0,608,4894,304,6918,357]` con salida esperada `8181` " Paris") permite validar que un despliegue concreto carga exactamente los pesos declarados.
- Prototipado de motores de inferencia alternativos: la implementacion TypeScript independiente que reproduce top-8 a tres decimales sirve como referencia cruzada para desarrolladores que implementen el formato KNOT.
- Servicio HTTP compatible con OpenAI para chat basico: `POST /v1/chat/completions` con `model: minicpm5-15b-a2.5b`, sin herramientas ni streaming, para integraciones simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento medidos son de inferencia:

| Metrica | Valor |
|---|---|
| Decodificacion (mediana, n=5 x 128 tokens) | 3,71 tok/s |
| Decodificacion incluyendo prefill | 3,31 tok/s |
| Primer token | ~3,9 s |
| Pesos activos por token | ~1,7 GB |
| Hardware de medida | 16 vCPU (CPX62), sin GPU, Q4_K_M, una secuencia |

La decodificacion esta limitada por ancho de banda de memoria, segun la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el formato esta pensado para CPU. El fichero Q4_K_M ocupa 9,1 GB en disco y debe caber en RAM junto con la cache KV y el tokenizer (5,1 MB).
- GPU recomendadas: no disponibles; no se documenta soporte GPU para este contenedor.
- Cabe en GPU consumer: no confirmado; el kernel `distributed-inference` descrito se ejecuta en CPU.
- Opciones de despliegue: exclusivamente el kernel Rust `open-source/gnosis/distributed-inference` con el formato KNOT; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto (aunque el tokenizer se distribuye como `tok.gguf`).
- Latencia y throughput: 3,71 tok/s de decodificacion mediana y ~3,9 s hasta el primer token en 16 vCPU; sin datos para otros hardware.
- Endpoints: `GET /v1/models`, `POST /v1/chat/completions`, `POST /generate` en `https://minicpm5.forkjoin.ai`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el unico punto de comparacion documentado es el modelo base openbmb/MiniCPM5-15B-A2.5B, del que este artefacto es un reempaquetado sin cambios de pesos: misma arquitectura, mismos parametros y misma licencia Apache-2.0, pero distinto formato (KNOT frente a los pesos originales) y distinto motor de inferencia.

## Limitaciones y advertencias

- No soporta streaming ni tool calling en esta implementacion; ambas peticiones se rechazan con HTTP 400.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no cuantificado; sin benchmarks no puede estimarse.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- El contexto de 524 288 tokens es una declaracion de metadatos; no se documenta la calidad de recuperacion en ventanas tan largas ni el consumo real de cache KV.
- Formato propietario KNOT: requiere el kernel Rust especifico; no es cargable por herramientas estandar como llama.cpp, vLLM u Ollama sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-11; no hay evidencia de uso en produccion por terceros.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base; el reempaquetado no anade restricciones, pero conviene verificar los terminos del modelo base por si hubiera condiciones adicionales no reflejadas aqui.
- El rendimiento medido (3,71 tok/s) es bajo para interaccion en tiempo real; apto solo para batch o entornos con tolerancia a latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/forkjoin-ai/minicpm5-15b-a2.5b-knot
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Endpoint de servicio: https://minicpm5.forkjoin.ai
- Hoja de operacion y trampas del motor: `open-source/gnosis/distributed-inference/MINICPM5_15B_A2.5B_SERVING.md` (referenciada en la model card; no se proporciona URL directa)
- Repositorio del kernel de inferencia distribuida: `open-source/gnosis/distributed-inference` (referenciado; no se proporciona URL directa)
- Herramienta de conversion: `gguf-to-knot.py`, rama `minicpm5_moe` (referenciada; no se proporciona URL directa)
