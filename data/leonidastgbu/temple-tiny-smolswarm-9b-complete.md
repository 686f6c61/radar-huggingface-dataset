# LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete

## Resumen

Temple-Tiny-SmolSwarm-9B-Complete es un paquete de publicación completo (pesos, parches de motor de inferencia, sidecar de "engrams" y manifiesto de integridad SHA-256) de un modelo de generación de texto de ~8,95 mil millones de parámetros publicado por el usuario LeonidasTGBU el 25 de diciembre de 2026. El modelo se empaqueta con arquitectura `Qwen3_5ForCausalLM` (tipo `qwen3_5_text`), no MoE, con 32 capas, 16 cabezas de atención, 4 cabezas KV, `head_dim` de 256 y una ventana máxima de posición de 262.144 tokens, lo que lo sitúa en la categoría de modelos densos de rango 9B con contexto muy extendido.

El interés del lanzamiento no radica solo en los pesos, sino en la ingeniería de servicio incluida: un plugin de vLLM (`temple_vllm_plugin`), kernels de serving, un esquema de compresión KV con "MLA sub-4" que reduce el consumo de KV cache en un factor de ~31x (de 32.768 a 1.056 bytes por token) y sidecars de "engram" que reportan ganancias de NLL sobre la línea base (de 2,918 a 0,312 en el cartucho v2). La model card incluye además un recibo de evaluación de IFEval y GSM8K y una comprobación de aguja en pajar (needle-in-a-haystack) a 200.000 tokens con recuperación del 100%.

Es relevante ahora porque combina un modelo denso de 9B con contexto de 262K y una ruta de despliegue optimizada para vLLM, algo poco común en el ecosistema abierto, aunque conviene tratar muchas de las afirmaciones como no verificadas de forma independiente dado que el repositorio no tiene descargas ni likes y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal, tipo `qwen3_5_text` (`Qwen3_5ForCausalLM`), 32 capas (8 de atención), hidden size 4096, 16 cabezas de atención y 4 cabezas KV, `head_dim` 256, RoPE con `rope_theta` 1.000.000 |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE; `is_moe: false`, activos reportados 8,954B) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`); configurado a 200.000 en la prueba NIAH de la model card y a 16.384 en el ejemplo de vLLM |
| Tipos de cuantizacion | No disponible (el paquete solo documenta pesos en `bfloat16`; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el tag `conversational` no especifica cobertura) |
| Licencia | No disponible (la model card no declara licencia y el campo del Hub figura como no disponible) |
| Formato de pesos | `safetensors` (1 shard, 16,68 GiB / ~18,4 GB de tamaño de repositorio); pesos en `bfloat16` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con mecanismo de atención convencional (no MoE), con una relación 4:1 entre cabezas de atención y cabezas KV (16 frente a 4), `head_dim` de 256 y RoPE con theta de 1.000.000, lo que es coherente con su ventana de 262.144 posiciones. La model card describe 8 "capas de atención" (`num_attn_layers: 8`) dentro de las 32 capas totales, lo que sugiere que el resto de capas son de otro tipo, pero no se detalla cuáles ni su función; el dato se deja como está documentado. El vocabulario es de 248.320 tokens y el modelo no tiene parte de visión: el propio tag de arquitectura es `qwen3_5_text`.

El entrenamiento no está documentado en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es una parafernalia de "engrams" (sidecars de memoria/adaptación) con métricas de NLL: el cuadruplete/tridonante parte de `base_nll` 3,7825 y llega a `true_engram_nll` 3,3017 (con `shuffled_hash_nll` 3,7496 como control), y el cartucho Engram v2 (Cuckoo) baja de `base_nll` 2,9181 a `plugged_nll` 0,3122, con una ganancia de NLL de 2,606. También se incluye un kernel `packed_5trit_kernel.py`, un script `dual_engram_coadapt.py` y una configuración `runa/flags.toml`, todo dentro de los parches de motor. No se describe la innovación arquitectónica subyacente del modelo en sí más allá de esos artefactos.

Las innovaciones técnicas destacables documentadas en el recibo de serving son: compresión de KV mediante "MLA sub-4" (`k4v2_g128`) que reduce los bytes por token de 32.768 en BF16 a 1.056, con un factor de compresión de 31,03x y error máximo absoluto de absorción de 6e-8; y una prueba NIAH a 200.000 tokens con 4/4 aciertos en profundidades 0,1 / 0,4 / 0,7 / 0,95 y posiciones 20.000 / 80.000 / 140.000 / 190.000, con factor YaRN de 1,0 y error de FP64 en RoPE de ~1,19e-7.

## Capacidades

- Generación de texto conversacional en modo instrucción (tag `conversational`), con un ejemplo de arranque basado en explicar por qué 17 es primo.
- Aritmética y resolución de problemas matemáticos de nivel escolar, evidenciada por la evaluación GSM8K (exact match flexible de 0,8165).
- Seguimiento de instrucciones con formato y restricciones, evidenciado por IFEval (exactitud estricta a nivel de prompt de 0,4677 y a nivel de instrucción de 0,5719).
- Manejo de contexto muy largo: ventana nominal de 262.144 tokens, con prueba de recuperación de aguja en pajar a 200.000 tokens con 100% de acierto.
- Integración con motores de inferencia: soporte de `transformers` (con `trust_remote_code`) y de vLLM mediante el plugin incluido `engine_patches/temple_vllm_plugin`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo "pensamiento"; la model card no menciona etiquetas think ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Atención al cliente con conversaciones largas: el modelo admite hasta 262.144 tokens de contexto, por lo que permite arrastrar historiales extensos o documentación de producto en un único turno sin truncar; resulta adecuado si se despliega con vLLM, aunque la licencia no declarada obliga a resolver antes el aspecto legal.
- Generación de código y asistencia técnica de corto alcance: los tags de `text-generation` y el modo conversacional lo hacen apto para completar y explicar fragmentos, pero al no constar tool calling hay que validar la salida en un paso externo.
- Resolución de problemas matemáticos de nivel escolar en aplicaciones educativas: los resultados de GSM8K (exact match flexible de 0,8165) son suficientes para un asistente tutor en problemas de primaria y secundaria, siempre que se valide la aritmética con un verificador externo.
- Procesado de documentos extensos y resumen: la ventana de 262K permite cargar contratos, informes o expedientes largos y generar resúmenes o extracciones sin trocear el contenido.
- Búsqueda semántica dentro de corpus largos (recuperación tipo needle-in-a-haystack): la prueba NIAH a 200.000 tokens con 100% de recuperación valida este patrón para preguntas sobre documentos muy extensos.
- Despliegue de bajo coste en servidores propios: con 8,95B de parámetros densos y una compresión de KV de ~31x (1.056 bytes/token), el modelo reduce mucho la memoria de KV cache en despliegues vLLM con muchos usuarios concurrentes y contexto largo.
- Prototipado en entornos de investigación sobre adaptadores externos ("engrams"): el paquete incluye scripts (`engram_cartridge_v2.py`, `dual_engram_coadapt.py`) y métricas de referencia, lo que permite reproducir y auditar la ganancia de NLL de los sidecars.

## Benchmarks y rendimiento

Resultados reportados en el "Verified Evaluation Receipt" de la model card (no hay datos de MMLU ni HumanEval):

| Benchmark | Metrica | Valor | Tamaño de muestra |
|---|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,4677 (±0,0215) | 541 |
| IFEval | Instruction-level strict accuracy | 0,5719 | 541 |
| IFEval | Prompt-level loose accuracy | 0,4898 (±0,0215) | 541 |
| IFEval | Instruction-level loose accuracy | 0,5887 | 541 |
| GSM8K | Exact match (strict-match) | 0,3776 (±0,0134) | 1.319 |
| GSM8K | Exact match (flexible-extract) | 0,8165 (±0,0107) | 1.319 |

Datos de la prueba NIAH a 200.000 tokens: 4 aciertos de 4 (`needle_recall` 1,0) en profundidades 0,1 / 0,4 / 0,7 / 0,95 y posiciones 20.000 / 80.000 / 140.000 / 190.000. El recibo de serving también declara un check de "3x tok/s roofline" cuyo resultado queda truncado en la información disponible.

No se aportan comparaciones con modelos de referencia, y el recibo no lleva firma ni enlace a un harness reproducible, por lo que los números deben considerarse declarados por el autor.

## Requisitos de hardware

- VRAM para inferencia en `bfloat16`: los pesos ocupan 17.907.656.616 bytes (~16,68 GiB), por lo que se necesita del orden de 18-20 GB solo para pesos; con 16.384 tokens de contexto y KV cache comprimida (1.056 bytes/token en sub-4) el coste adicional es bajo, pero sin compresión el KV cache en BF16 a 200.000 tokens se documenta como ~6,1 GiB.
- GPU orientativas: cabe en tarjetas de 24 GB o más (RTX 4090, L4 de 24 GB, A10G de 24 GB) en BF16 con cuantización o con contextos moderados; para contexto de 200K y concurrencia alta se recomienda A100/H100 de 40-80 GB, con el perfil sub-4 de KV comprimido.
- En GPU de consumo: sí, en una RTX 4090 o similar de 24 GB, siempre que el contexto configurado sea moderado (el ejemplo oficial de vLLM usa `--max-model-len 16384`) o se apliquen cuantizaciones, que no vienen publicadas en el repositorio.
- Opciones de despliegue: vLLM mediante `pip install -e ./engine_patches/temple_vllm_plugin` (ejemplo oficial con `--dtype bfloat16 --trust-remote-code --max-model-len 16384 --gpu-memory-utilization 0.85`); `transformers` con `device_map="auto"` y `trust_remote_code=True`. No se documenta soporte de llama.cpp, Ollama ni TGI; al no publicarse GGUF, llama.cpp no es una vía directa.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la información disponible (el check de roofline queda truncado). El perfil KV sub-4 se declara con un factor de compresión de contexto de 31,03x (6,104 GiB → 0,1967 GiB a 200K tokens).

## Comparativa con modelos similares

No hay datos de otros modelos en la información proporcionada, por lo que la comparación numérica no está disponible. Como referencia cualitativa, este es un modelo denso de ~9B con contexto de 262.144 tokens, `safetensors` en BF16 y licencia sin declarar, lo que normalmente lo situaría frente a otros modelos abiertos de rango 8-9B con ventanas de 128K-256K; sin embargo, no se puede establecer qué modelos tienen el mismo alcance de contexto ni comparar rendimiento, licencia o disponibilidad porque la información no incluye metadatos de terceros.

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-SmolSwarm-9B-Complete | ~8,95B densos | 262.144 | IFEval y GSM8K (recibo del autor) | No disponible | Hub, 0 descargas / 0 likes |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia sin declarar: no se especifica licencia ni términos de uso; no se puede asumir uso comercial libre sin consultar al autor.
- Idiomas soportados sin declarar: no se puede garantizar calidad fuera del inglés, idioma en el que están formuladas las evaluaciones.
- Datos de entrenamiento ausentes: no se documentan tokens, composición del dataset ni proceso de alineación, lo que impide evaluar procedencia y posibles contaminaciones.
- Métricas no verificadas de forma independiente: IFEval y GSM8K proceden de un recibo generado por el propio autor y el repositorio tiene 0 descargas y 0 likes; el recibo llega truncado y no incluye los parámetros completos de configuración del harness.
- Riesgo de alucinación: en GSM8K la modalidad estricta cae al 37,8% frente al 81,7% flexible, lo que indica sensibilidad al formato de extracción y un riesgo relevante de razonamiento incorrecto en problemas de más de un paso; conviene verificar las respuestas matemáticas con herramientas externas.
- Instrucciones no siempre respetadas: IFEval se queda en 0,47 en exactitud estricta a nivel de prompt, de modo que no es un modelo fiable para pipelines que dependen de cumplimiento estricto de formato.
- Código remoto: la carga exige `trust_remote_code=True`, y el paquete incluye kernels y scripts personalizados (`temple_vllm_plugin`, `serving_kernels`, `engram_cartridge_v2.py`, `packed_5trit_kernel.py`) que deben auditarse antes de ejecutarlos en producción.
- Ventana real frente a nominal: la ventana máxima es de 262.144 tokens, pero la propia evaluación de NIAH se realizó a 200.000 y el ejemplo oficial de vLLM recorta a 16.384; el comportamiento más allá de 200K no está documentado.
- Sin tool calling documentado: no es una opción directa para flujos de agentes con llamadas a herramientas ni para razonamiento multi-paso con acción externa.
- Artefactos no convencionales: los "engrams" y sus métricas de NLL, así como el perfil KV sub-4, son afirmaciones del autor difíciles de reproducir sin el entorno original; el bundle, de 18,4 GB, requiere descarga completa y verificación con `sha256sum -c SHA256SUMS.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete
- No se han encontrado paper, blog, repositorio de código ni demo adicionales en la información disponible.
