# lxe/Swift-Qwen4-35B-A3B-q4x-overlay

## Resumen

Swift-Qwen4-35B-A3B-q4x-overlay es un overlay de atencion de 1,36 GB extraido del fine-tune comunitario ukisai/Swift-Qwen4-35B-A3B, que a su vez parte de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. El overlay no es un modelo completo: contiene unicamente las 130 matrices densas de atencion (proyecciones Q, K, V y O) modificadas por el fine-tune Swift, en cuantizacion Q8_0, y se carga junto al checkpoint base qwen4-best-v2.q4x del motor de inferencia lxe/q4x.

El problema que resuelve es el coste de mantener dos checkpoints completos cuando solo una fraccion minima de los pesos difiere entre el modelo base y su fine-tune. Segun el autor, los 10.240 expertos MoE enrutados, los expertos compartidos, los routers, los embeddings, la tabla N-gram de 41 GB y el lm_head son 100% identicos bit a bit entre Qwen4-35B-A3B y Swift-Qwen4-35B-A3B; solo cambiaron las 130 proyecciones de atencion densas. El overlay permite alternar entre el comportamiento base y el comportamiento Swift por peticion, con 0 ms de recarga y sin perdida de velocidad.

Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en produccion y quieren probar la variante Swift (que reduce el overthinking y los bucles de razonamiento verbose entre un 10% y un 34% en tareas de depuracion y codigo agentico) sin duplicar el almacenamiento ni la VRAM del checkpoint completo de 24,5 GB. El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida: 30 capas GDN (gated delta net) + 10 capas QSA (qwen sparse attention); el overlay contiene solo proyecciones densas de atencion |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B); el overlay pesa 1,36 GB |
| Parametros activos | 3.000 millones (MoE, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 524.288 tokens (512K) en la configuracion de referencia con KV INT8 |
| Tipos de cuantizacion | Overlay en Q8_0; el checkpoint base q4x usa cuantizacion q4x propietaria del motor; MTP drafter en int4 con q8d |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .q4x (formato propietario del motor lxe/q4x); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida que combina 30 capas GDN (gated delta net, atencion lineal con estado recurrente) y 10 capas QSA (qwen sparse attention). El fine-tune Swift, realizado por ukisai, modifica exclusivamente las 130 proyecciones densas de atencion (Q, K, V, O) de esas 40 capas; el resto de pesos del modelo (expertos MoE, routers, embeddings, lm_head y tabla N-gram) permanece bit-identico al original. El objetivo del fine-tune es reducir el overthinking y los bucles de razonamiento verbose preservando la precision en tareas de codigo y terminal.

El overlay se genera comparando tensor a tensor los 1.005 tensores de ukisai/Swift-Qwen4-35B-A3B contra Qwen/Qwen4-35B-A3B y extrayendo solo los 130 tensores divergentes en Q8_0. El autor verifica que esos 130 tensores son byte a byte identicos a los del checkpoint completo swift-qwen4-best-v2.q4x y producen logits de evaluacion bit-exactos (KL y NLL identicos hasta 16 decimales). No se documentan en la informacion disponible el numero de tokens de entrenamiento del fine-tune Swift, la composicion del dataset ni si se uso RLHF o DPO. La innovacion tecnica destacable es el mecanismo de overlay del motor q4x: carga de pesos de atencion adicionales en GPU 0 (+1,27 GiB) y conmutacion por peticion entre variantes sin recarga, ademas del uso de decodificacion especulativa MTP con un drafter int4 que alcanza un 98,1% de aceptacion sobre la variante Swift.

## Capacidades

- Generacion de texto y razonamiento con trazas de pensamiento mas cortas que el modelo base (reduccion del 10% al 34% en tokens de thinking en tareas de depuracion y codigo agentico).
- Codigo y tareas de terminal: el fine-tune Swift preserva explicitamente la precision en coding y terminal-task accuracy.
- Razonamiento multi-paso y uso en agentes: el modelo base soporta flujos agenticos; el overlay hereda esas capacidades y reduce la verbosidad de los bucles.
- Tool calling / function calling: heredado del modelo base Qwen4-35B-A3B (no se detalla en la model card del overlay).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: el despliegue de referencia incluye el modulo Vision del motor q4x junto a los overlays, aunque la model card no detalla las capacidades de vision del modelo.
- Componibilidad: el overlay Swift puede combinarse con otros overlays del mismo motor (styletune, uncensored, openuncensored, orcarouter) y con overlays de lm_head y de estilo de escritura.
- Conmutacion en caliente: seleccion de la variante base o Swift por peticion mediante el campo "model" en /v1/chat/completions, /v1/responses o /v1/messages.

## Casos de uso

- Depuracion de codigo en produccion: usar la variante Swift para reducir las trazas de razonamiento en un 10-34% en tareas de debugging, manteniendo la precision del modelo base; util en pipelines de CI/CD donde el coste por token de salida importa.
- Agentes de terminal automatizados: el modelo puede ejecutar tareas de shell multi-paso con contexto de 512K tokens, y la variante Swift evita bucles de razonamiento que consumen presupuesto sin aportar precision.
- Servicio dual base/Swift en una sola instancia: conmutar por peticion entre Qwen4-35B-A3B base y Swift permite ofrecer un modo "rapido" y un modo "profundo" desde el mismo servidor, sin duplicar VRAM ni tiempo de recarga.
- Evaluacion A/B de fine-tunes: comparar el comportamiento base y Swift sobre el mismo prompt con logits bit-exactos respecto al checkpoint completo, util para validar fine-tunes antes de desplegarlos.
- Despliegue en hardware de consumo: con 2x RTX 3090 a 230 W y KV INT8 a 512K de contexto, el conjunto (base + overlay + Vision + MTP + 5 overlays) ocupa 21,3 GiB en GPU 0 y 13,3 GiB en GPU 1, lo que permite servir el modelo en estaciones de trabajo con dos GPUs de 24 GB.
- Personalizacion por capas: componer Swift con overlays de estilo (styletune) o de comportamiento (uncensored, orcarouter) para obtener variantes especificas de dominio sin reentrenar ni almacenar checkpoints completos.
- Investigacion sobre atencion: al aislar las 130 proyecciones de atencion modificadas por el fine-tune, el overlay sirve como material para estudiar que cambios de atencion producen la reduccion de overthinking.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Aceptacion del drafter MTP | 98,1% (5,24 tok/paso) | 2x RTX 3090, 230 W, KV INT8, ctx 524288 |
| Velocidad de decodificacion en caliente | 398-452 tok/s | Igual que el base qwen4-best-v2.q4x, 0% de sobrecarga por el overlay |
| Reduccion de tokens de thinking | -10% a -34% | Tareas de debugging y codigo agentico |
| VRAM con 512K KV INT8 y 5 overlays | 21,3 / 13,3 GiB | GPU 0 / GPU 1 en 2x RTX 3090 |
| Fidelidad de logits | KL y NLL identicos a 16 decimales | Respecto al checkpoint completo swift-qwen4-best-v2.q4x |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM del overlay: +1,27 GiB adicionales en GPU 0 sobre el checkpoint base.
- VRAM total del conjunto de referencia: 21,3 GiB en GPU 0 y 13,3 GiB en GPU 1 con KV INT8 a 512K de contexto, Vision, MTP y cinco overlays cargados.
- GPU recomendadas: 2x RTX 3090 (configuracion medida por el autor); previsiblemente validas tambien A100, H100 y RTX 4090 en configuraciones equivalentes o superiores, aunque no se documentan medidas en esas GPU.
- Cabe en GPU de consumo: si, en 2x RTX 3090 de 24 GB con la configuracion indicada.
- Opciones de despliegue: exclusivamente el motor lxe/q4x (binario Rust, servidor compatible con /v1/chat/completions, /v1/responses y /v1/messages). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato .q4x propietario.
- Latencia y throughput: 398-452 tok/s de decodificacion en caliente con decodificacion especulativa MTP y 98,1% de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lxe/Swift-Qwen4-35B-A3B-q4x-overlay (este) | 35B totales / 3B activos (overlay de 1,36 GB) | 524.288 | .q4x | Apache 2.0 | Overlay de atencion; requiere checkpoint base q4x |
| lxe/Swift-Qwen4-35B-A3B-q4x | 35B totales / 3B activos | 524.288 | .q4x | Apache 2.0 | Checkpoint completo de 24,51 GB; calibracion de expertos propia; servidor separado |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | safetensors (original) | Apache 2.0 | Modelo base sin fine-tune; razonamiento mas verboso |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | safetensors (original) | Apache 2.0 | Fine-tune fuente del overlay; requiere conversion a q4x para usar el overlay |

## Limitaciones y advertencias

- El overlay no es autonomo: requiere el checkpoint base qwen4-best-v2.q4x, el PLE q8, el drafter MTP, el vocabulario de draft y el expert-rank del repo lxe/Qwen4-35B-A3B-q4x, ademas del motor lxe/q4x.
- Formato propietario .q4x: no es compatible con vLLM, llama.cpp, Ollama, TGI ni con safetensors/GGUF; limita la portabilidad y crea dependencia del motor de un solo autor.
- El repo tiene 0 descargas y 0 likes y fue creado el 12 de diciembre de 2026; no hay validacion independiente de las metricas declaradas por el autor.
- Las metricas de rendimiento (398-452 tok/s, 98,1% de aceptacion MTP, 21,3/13,3 GiB) se midieron en una configuracion concreta (2x RTX 3090, 230 W, KV INT8, 512K de contexto) y no son extrapolables sin verificacion.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del fine-tune Swift; el fine-tune modifica solo la atencion, por lo que los sesgos del modelo base Qwen4-35B-A3B se heredan sin cambios.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue mas alla de la del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla obligaciones de atribucion adicionales ni restricciones derivadas de los pesos del modelo base.
- El uso de overlays componibles (styletune, uncensored, openuncensored, orcarouter) puede alterar el comportamiento de forma no evaluada; conviene validar cada combinacion en produccion.
- La reduccion de tokens de thinking (-10% a -34%) puede traducirse en menor profundidad de razonamiento en tareas que se benefician de cadenas largas; el autor no documenta perdida de precision, pero la evaluacion es limitada.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x-overlay
- Checkpoint completo Swift q4x: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x
- Checkpoint base q4x y helpers: https://huggingface.co/lxe/Qwen4-35B-A3B-q4x
- Fine-tune Swift original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia q4x: https://github.com/lxe/q4x
