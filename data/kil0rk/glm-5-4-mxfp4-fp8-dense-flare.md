# kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE

## Resumen

GLM-5.4-MXFP4-FP8-Dense-FLARE es un núcleo de ejecución (runtime core) firmado de Flare para el checkpoint cuantizado willyb23/GLM-5.4-MXFP4-FP8-Dense, a su vez una cuantización MXFP4 en expertos y FP8 en capas densas del modelo zai-org/GLM-5.4. Lo publica el usuario kil0rk y está empaquetado específicamente para un clúster de 4 nodos GB10 (SM121, DGX Spark) con paralelismo tensorial de tamaño 4.

No es un modelo entrenado desde cero, sino un export residente (sin descarga de expertos MoE a disco) dimensionado para el presupuesto de memoria unificada de GB10, con el drafter especulativo Inferact/GLM-5.4-DFlash2 fijado a una revisión concreta. Incluye visión y soporta generación de texto e image-text-to-text.

Su relevancia es de infraestructura: permite servir un modelo de contexto muy largo (techo de 1.048.576 tokens en el core, 300.480 tokens de capacidad KV en servicio) en hardware de escritorio de NVIDIA mediante un export multi-host firmado y reproducible, con métricas de rendimiento medidas en el propio clúster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE (expertos MXFP4) y capas densas FP8; 106 capas objetivo según el drafter; capa MTP 78 sustituida por DFlash2 |
| Parametros totales | No disponible (los pesos residentes ocupan ~99,8 GiB por rank en MXFP4/FP8) |
| Parametros activos | No disponible |
| Longitud de contexto | Techo en el core: 1.048.576 tokens. Capacidad KV en servicio: 300.480 tokens con `--memory-limit=-0Gb` (281.280 con `--memory-limit=-1GiB`); `max_model_len` medido en `/v1/models`: 300.480 |
| Tipos de cuantizacion | MXFP4 (expertos) y FP8 (capas densas), formato compressed-tensors; drafter DFlash2 en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | GLM-5.4 License (`license: other`, `license_name: glm-5.4`) |
| Formato de pesos | 77 shards safetensors en el checkpoint base; export Flare firmado con `publisher.json` |

## Arquitectura y entrenamiento

El core es un export de inferencia construido sobre el checkpoint willyb23/GLM-5.4-MXFP4-FP8-Dense (revisión 0a3c733f5006e6c03afd60acff34099ceb23260f), cuantizado desde zai-org/GLM-5.4 con expertos en MXFP4 y capas densas en FP8. El export se realizó con `ignition export` en modo TP4 multi-host sobre nodos dgx5–dgx8, objetivo `sm_121`, residente y con visión habilitada; la capa MTP 78 se reemplaza por el drafter DFlash2.

La decodificación especulativa usa Inferact/GLM-5.4-DFlash2 (revisión 395bae955efe3bb37d8ad810dc7c2faf61abc1bb), un drafter de 5 capas en BF16 (3.842.893.808 bytes) con taps efectivos sobre las capas `[82, 88, 94, 100, 106]`, bloques de 8 tokens, 7 propuestas y `num_target_layers=106`. Las anchuras de especulación configuradas son 1, 2, 4 y 8, con capacidad de tokens 8. El runtime es Flare reconstruido desde `hyperflare-src` en el commit `682c0947`, con recetas de `hyperflare-recipes` en `286c2f3d`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento de cadena larga (la prueba de humo reporta contenido de razonamiento coherente).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`, visión habilitada en el export, `image-concurrency 4`).
- Decodificación especulativa con DFlash2 para acelerar la generación.
- Contexto extenso: hasta 1.048.576 tokens en el core y 300.480 tokens de KV en servicio.
- Multilingüe limitado a inglés y chino.
- Soporte de concurrencia: receta máxima de 4 peticiones, selección automática de 2.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 300.480 tokens de KV en servicio, el modelo puede ingerir contratos, informes o bases de código completas en una sola petición sin troceado previo.
- Procesamiento de documentación técnica en inglés y chino: la combinación de contexto largo y bilingüe permite traducir, resumir y extraer información de manuales y papers en ambos idiomas.
- Descripción y análisis de imágenes en flujos de inspección: el pipeline image-text-to-text con concurrencia de imagen 4 permite procesar lotes pequeños de capturas o fotografías con preguntas asociadas.
- Razonamiento sobre repositorios de código: el contexto de cientos de miles de tokens y el modo de razonamiento permiten responder preguntas sobre arquitecturas de proyectos completos en un nodo de escritorio.
- Asistente local con privacidad de datos: al ejecutarse en 4 nodos GB10 sin depender de la nube, es adecuado para entornos donde los documentos no pueden salir de la infraestructura propia.
- Evaluación e investigación de decodificación especulativa: el export incluye métricas comparativas entre el baseline MTP MXFP4 y la ruta DFlash2 (por ejemplo, 22,9 frente a 27,5 tok/s a contexto 0), lo que lo convierte en una plataforma de experimentación para técnicas de especulación.

## Benchmarks y rendimiento

Datos medidos por el autor con `lil-bench 1.7.1` en el clúster de 4 GB10:

| Prueba | Configuración | Resultado |
|---|---|---|
| Prefill 8k | quick, `--memory-limit=-0Gb` | 999 tok/s, TTFT 8,195 s |
| Prefill 32k | estándar, `--memory-limit=-1GiB` | 961 tok/s, TTFT 34,082 s |
| Prefill 128k | estándar, `--memory-limit=-1GiB` | 870 tok/s, TTFT 150,68 s |
| Decode C1 @0 | DFlash2, `-1GiB` | 27,5 tok/s |
| Decode C1 @64k | DFlash2, `-1GiB` | 30,0 tok/s |
| Decode C1 @128k | DFlash2, `-1GiB` | 26,1 tok/s |
| Decode C1 @0 / @8k | quick, `-0Gb` | 33,1 / 34,3 tok/s |
| Decode C2 @0 / @8k | quick, `-0Gb` | 37,0 / 38,9 tok/s |
| Baseline MXFP4 MTP, prefill 32k / 128k | clúster idéntico | 937 / 862 tok/s |
| Baseline MXFP4 MTP, decode C1 @0/64k/128k | clúster idéntico | 22,9 / 22,3 / 22,4 tok/s |

La prueba de humo corta registra `draft_n=18`, `draft_n_accepted=12` y 33,2 tok/s de decodificación. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, y la evaluación completa de 109 escenarios de `tool-eval-bench` quedó sin completar.

## Requisitos de hardware

- VRAM/memoria residente: ~99,8 GiB por rank; recursos fijos de dispositivo de 97,42–97,45 GiB por rank, 384,1 MiB de host mapeado por rank y 38 grafos por rank.
- GPU soportadas: únicamente GB10 (SM121) en configuración de 4 nodos DGX Spark (dgx5–dgx8), paralelismo tensorial 4.
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el modelo exige 4 nodos con memoria unificada y el export está compilado para `sm_121`.
- Despliegue: Flare (`flare orbit run --nodes ... --deployment gb10-tp4-cluster`), con arranque local por rank mediante `--gpus 0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 8,195 s a 8k, 34,082 s a 32k y 150,68 s a 128k; decodificación entre 26,1 y 38,9 tok/s según contexto y concurrencia.
- Concurrencia máxima 4 (automática 2); el tamaño de chunk de prefill es 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-MXFP4-FP8-Dense-FLARE (este) | Export Flare residente TP4, MXFP4/FP8, drafter DFlash2 | 1.048.576 en core; 300.480 KV en servicio | GLM-5.4 License | Repositorio Hugging Face con core firmado y receta de ejecución |
| willyb23/GLM-5.4-MXFP4-FP8-Dense | Checkpoint cuantizado MXFP4/FP8 (77 shards safetensors) | No disponible | No disponible | Hugging Face (modelo base de este export) |
| Baseline MXFP4 MTP en el mismo clúster | Mismo checkpoint con decodificación especulativa MTP | Mismo hardware | GLM-5.4 License | Medido por el autor como referencia (22,9 tok/s C1 @0 frente a 27,5 con DFlash2) |
| Inferact/GLM-5.4-DFlash2 | Drafter BF16 de 5 capas, 3.842.893.808 bytes | N/A (componente auxiliar) | No disponible | Hugging Face, revisión fijada |

No se dispone de datos para comparar con alternativas de la misma categoría fuera del ecosistema GLM.

## Limitaciones y advertencias

- Licencia GLM-5.4 License con campo `other`: es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial; Flare puede solicitar la aceptación de términos del espacio de nombres `kil0rk` en el primer uso.
- El export está atado a hardware muy concreto (4 GB10, SM121, TP4); no es portable a otras GPU sin reexportar.
- La capacidad de contexto en servicio (300.480 tokens) es menor que el techo del core (1.048.576) y depende del ajuste `--memory-limit`; con `-1GiB` baja a 281.280 tokens.
- La concurrencia efectiva es de 2 peticiones; no se ejecutaron pruebas C8/C16.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de los modelos de lenguaje; no se aportan evaluaciones de calidad ni de sesgos.
- La prueba `tool-eval-bench` completa no se finalizó, por lo que el soporte fiable de uso de herramientas en producción no está validado.
- El runtime incorpora un parche de compatibilidad local (`b12x.attention.varlen._run_out_fake`) para handles AOT con `SymInt` sin respaldo; conviene auditar su efecto antes de actualizar dependencias.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE
- Rama de despliegue: https://huggingface.co/kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE/tree/gb10-tp4
- Modelo base cuantizado: https://huggingface.co/willyb23/GLM-5.4-MXFP4-FP8-Dense
- Modelo original: https://huggingface.co/zai-org/GLM-5.4
- Drafter especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
- Publicador: publisher.json (incluido en el repositorio)
