# altomek/NemoChonk-Nano-95B-A7B-Heretic-basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic es un modelo multimodal de tipo mezcla de expertos (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, construido sobre la arquitectura `mistral5`. Lo publica el usuario altomek en Hugging Face como un unico fichero `.basalt` de 55,15 GiB, empaquetado para el runtime Basalt, no como checkpoint GGUF ni safetensors convencional. El modelo procesa texto e imagen (pipeline `image-text-to-text`) y declara una ventana de contexto de 1.048.576 tokens.

La variante `Heretic` indica que el checkpoint ha pasado por una eliminacion de rechazos sin entrenamiento (busqueda Optuna/TPE con modificador ARA y puntuadores de tasa de palabras clave y divergencia KL), en lugar de fine-tuning o fusion de pesos. El origen exacto del checkpoint consolidado no queda registrado en los metadatos del paquete, y el autor no aporta resultados de benchmarks ni tasas de rechazo. Es relevante ahora porque combina una arquitectura hibrida Mamba-2/atencion/MoE con cuantizacion MXFP4 en expertos y MXFP8 en pesos densos, todo en un formato de despliegue propietario del runtime Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral5`, hibrida Mamba-2 / atencion / MoE, multimodal (texto + imagen) |
| Parametros totales | 95B (denominacion del modelo; no se detalla el desglose exacto en la model card) |
| Parametros activos | ~7B (denominacion A7B) |
| Longitud de contexto | 1.048.576 tokens (configuracion local del autor: 262.144) |
| Tipos de cuantizacion | Expertos enrutados MXFP4 (ggml type 39, E2M1 con escalas UE8M0); pesos densos MXFP8 (E4M3, escalas por bloque de 32); normas F32 y algunos tensores pequenos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.basalt` (Basalt pack, fichero unico de 59.214.119.840 bytes / 55,15 GiB); no compatible con GGUF ni safetensors |

Otros parametros declarados en los metadatos del paquete:

| Parametro | Valor |
|---|---|
| Tamano oculto | 3072 |
| Capas | 72 bloques (28 capas MoE de expertos) |
| Tamano de vocabulario | 262.144 |
| Atencion | 16 cabezas, 1 cabeza KV, dimension de cabeza 256; indexador DSA (4 cabezas, top-k 2048) |
| Expertos | 512 enrutados, 10 activos por token, 1 compartido; oculto de experto 4096, latente 768, escala enrutada 3,16 |
| Feed-forward denso | 12288 |
| Codificador de vision | 30 capas, oculto 2048, patch 14, tamano de imagen 1540 |
| Prediccion de siguiente token (MTP) | 1 capa, profundidad 3 |
| Muestreo por defecto | temperatura 1,0, top_p 1,0, min_p 0,005 |
| SHA-256 del fichero | `99333cab5bf3e3206b0086457c172d7d4b88a17b50ef859b52440a9ebfa1b880` |

## Arquitectura y entrenamiento

El modelo sigue un patron de capas hibrido que alterna Mamba-2, atencion y capas MoE dentro de los 72 bloques, con 28 capas de expertos. La atencion usa 16 cabezas de consulta y una sola cabeza KV (GQA) con dimension de cabeza 256, mas un indexador DSA de 4 cabezas con top-k 2048, lo que apunta a un mecanismo de atencion dispersa para sostener el contexto declarado de 1.048.576 tokens. La capa MoE tiene 512 expertos enrutados con 10 activos por token y uno compartido, con oculto de experto 4096 y latente 768. Incorpora una capa MTP (multi-token prediction) de profundidad 3, util para decodificacion especulativa.

El paquete se genero a partir de un checkpoint consolidado de cuatro shards safetensors (~63,3 GB totales) cuya identidad upstream no queda registrada en los metadatos: solo constan nombres de shard y huellas. La cuantizacion reparte los expertos enrutados a MXFP4 y los pesos densos a MXFP8 con escalas por bloque de 32, manteniendo normas en F32. La variante Heretic se obtuvo con una busqueda Optuna/TPE de modificadores ARA puntuados por tasa de palabras clave y divergencia KL; los parametros exactos de las pruebas y el checkpoint previo a Heretic no se documentan, y no se aportan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`), con codificador de vision de 30 capas y patch 14 sobre imagenes de hasta 1540 px.
- Razonamiento multi-paso y contexto muy largo: la arquitectura declara 1.048.576 tokens, aunque la configuracion local del autor limita `max-context` a 262.144.
- Mezcla de expertos con 10 expertos activos por token, orientada a eficiencia de inferencia con 95B totales y ~7B activos.
- Decodificacion especulativa mediante la capa MTP (profundidad 3); la configuracion de ejemplo usa `spec: 4`.
- Capacidad de vision con el codificador ejecutable en CPU (`"vision": "cpu"` en la configuracion de ejemplo).
- Comportamiento de rechazo reducido por la modificacion Heretic: puede aceptar peticiones que el modelo base rechazaria.
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto declarado de 1.048.576 tokens permite procesar libros, informes o expedientes completos junto con figuras y capturas, sin trocear el material en fragmentos.
- Revision de capturas y diagramas tecnicos: el codificador de vision de 30 capas y 1540 px admite leer diagramas de arquitectura, tablas escaneadas o interfaces de usuario y devolver descripciones o extracciones estructuradas.
- Procesamiento por lotes en dos GPU: la configuracion de ejemplo (`gpu: "1,0"`, `gpu-mode: "peer"`, `max-running: 1`, `kv: "fp8"`) encaja en un servidor de dos aceleradores para tareas de generacion offline donde prima el rendimiento por token sobre la concurrencia.
- Investigacion sobre alineacion y rechazo: al ser una variante Heretic documentada como eliminacion de rechazos sin entrenamiento, sirve para estudiar como cambia el comportamiento de seguridad de un MoE multimodal tras modificar solo un subconjunto de pesos.
- Evaluacion de cuantizacion MXFP4/MXFP8: el paquete permite medir la perdida de calidad de expertos en 4 bits y pesos densos en 8 bits frente al checkpoint consolidado de origen, si se dispone de el.
- Prototipado de asistentes multimodales con contexto largo en el runtime Basalt: util para equipos que ya usan ese motor y quieren un modelo de ~7B activos con vision y ventana de un millon de tokens.
- Generacion de codigo y matematicas: no disponible como capacidad documentada; la model card no menciona evaluaciones ni soporte especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de benchmarks ni de tasa de rechazo para este paquete.

## Requisitos de hardware

- Tamano en disco del paquete: 55,15 GiB (59.214.119.840 bytes). Secciones internas: expertos 49,63 GB y `gguf` 9,55 GB, mas tokenizer, `experts.layout` y `meta`.
- VRAM estimada para inferencia: no disponible de forma explicita; la configuracion de referencia del autor usa dos GPU en modo peer con `kv: "fp8"`, `vram-reserve-mib: 256`, `ram-reserve-mib: 2048` y `conversation-cache-mib: 768`, lo que implica repartir el modelo entre dos aceleradores.
- GPU recomendadas: no disponible; el autor no indica modelos concretos, solo una configuracion de dos GPU con vision en CPU.
- Encaje en GPU de consumo: no disponible. Con 55,15 GiB de pesos y KV en fp8, no cabe en una unica GPU de consumo de 24 GB sin mecanismos de descarga a RAM no documentados.
- Opciones de despliegue: exclusivamente el runtime Basalt. La model card advierte que el fichero `.basalt` no funciona con Transformers, llama.cpp ni otros cargadores GGUF/safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, y la identidad upstream del checkpoint consolidado no esta registrada, por lo que no es posible establecer una comparativa cuantitativa fiable. Comparativa cualitativa con alternativas de la misma categoria (MoE multimodal de ~95B totales con ~7B activos):

| Modelo | Parametros | Contexto | Formato | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic (Basalt) | 95B totales / ~7B activos | 1.048.576 | `.basalt` (solo runtime Basalt) | Mistral 5 Ecosystem Open-Weight License | no disponible |
| Alternativas MoE multimodal de ~95B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato propietario: el `.basalt` solo se carga con el runtime Basalt; no hay ruta documentada a GGUF, safetensors ni a servidores de inferencia habituales como vLLM, TGI, Ollama o llama.cpp.
- Comportamiento de rechazo reducido: la modificacion Heretic puede hacer que el modelo acepte peticiones que el modelo base rechazaria. El autor recomienda aplicar filtrado de seguridad y controles de acceso propios delante del modelo.
- Ausencia de trazabilidad upstream: la identidad del checkpoint consolidado de origen no esta registrada en el paquete, solo nombres de shard y huellas, lo que dificulta auditar datos de entrenamiento y sesgos.
- Sin benchmarks ni evaluaciones de tasa de rechazo publicadas: no hay evidencia cuantitativa de calidad, alucinacion o regresiones tras la eliminacion de rechazos ni tras la cuantizacion MXFP4/MXFP8.
- Contexto declarado frente a configuracion local: la arquitectura declara 1.048.576 tokens, pero la configuracion de ejemplo limita `max-context` a 262.144; el rendimiento real a contextos muy largos no esta medido.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue concreta.
- Licencia `other` (Mistral 5 Ecosystem Open-Weight License): las condiciones de uso comercial no se detallan en la informacion proporcionada y deben consultarse antes de desplegar en produccion.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo de ~7B parametros activos con vision y contexto muy largo, conviene validar salidas en tareas factuales.
- Sesgos conocidos: no disponible.
- Repositorio sin traccion (0 descargas, 0 likes en el momento de la consulta) y creado en diciembre de 2026: no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/altomek/NemoChonk-Nano-95B-A7B-Heretic-basalt
- Descarga del paquete: `hf download altomek/NemoChonk-Nano-95B-A7B-Heretic-basalt --include "NemoChonk-Nano-95B-A7B-Heretic.basalt"`
- Paper, blog, repositorio del runtime Basalt, repositorio upstream y demos: no disponible en la informacion proporcionada.
