# kil0rk/GLM-5.4-Xylolabs-NVFP4-FLARE

## Resumen

GLM-5.4-Xylolabs-NVFP4-FLARE es un núcleo de ejecución ("Flare core") firmado en producción del checkpoint cuantizado `Xylolabs/GLM-5.4-NVFP4`, a su vez derivado de `zai-org/GLM-5.4-BF16`. Lo publica el usuario `kil0rk` y no es un modelo entrenado desde cero, sino un paquete de despliegue optimizado para un clúster concreto: cuatro nodos DGX Spark con GPU GB10 (arquitectura SM121) en paralelo tensorial de tamaño 4 (TP4).

El artefacto está pensado para servir el modelo GLM-5.4 multimodal (texto e imagen) con pesos cuantizados en NVFP4 mediante ModelOpt y una exportación "resident" sin offload de las capas MoE a disco, ajustada al presupuesto de memoria unificada de cada GB10 (~100,4 GiB de pesos por rango). El techo de contexto del núcleo es de 1.048.576 tokens, aunque la capacidad real de KV en servicio se limita a unos 182.208 tokens con el ajuste `--memory-limit=-1GiB`.

Su relevancia es práctica: documenta una configuración reproducible con decodificación especulativa MTP (profundidad 5), cifras medidas de prefill y decode, y validaciones de salud y de tool calling, lo que permite evaluar si el clúster es capaz de servir la carga objetivo antes de invertir en despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.4 con capas MoE (medido por la referencia a "no MoE disk offload") y torre de visión habilitada; detalle de arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE segun la model card, sin cifra publicada) |
| Longitud de contexto | 1.048.576 tokens en el nucleo; 182.208 tokens de capacidad KV en servicio con `--memory-limit=-1GiB`; `max_model_len` medido en `/v1/models`: 182.144 tokens |
| Tipos de cuantizacion | NVFP4 (metadata ModelOpt); BF16 como origen (`zai-org/GLM-5.4-BF16`) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | GLM-5.4 License (`license: other`, `license_name: glm-5.4`) |
| Formato de pesos | safetensors (88 shards, ~434 GiB en el checkpoint de origen); export Flare resident de ~100,4 GiB por rango |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento del modelo base GLM-5.4 en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO): no disponible. La model card indica únicamente la ascendencia del artefacto: `zai-org/GLM-5.4-BF16` → `Xylolabs/GLM-5.4-NVFP4` (revisión `63e5d799090451d37c5e38696e42bb589de0d75f`, cuantizado con ModelOpt NVFP4) → este export Flare.

La innovación destacable está en la capa de serving, no en el entrenamiento: exportación multi-host TP4 sobre nodos `sm_121` con MTP-5 (capa MTP integrada, profundidad 5, anchuras 1, 2, 4 y 6, capacidad de 8 tokens), sin offload de disco, con chunk de prefill de 4.096 tokens, concurrencia máxima de receta 4 (2 auto-seleccionadas con reserva de 1 GiB), y un parche de plantilla de chat de Xylolabs seleccionado por SHA-256. El runtime Flare se reconstruyó desde `hyperflare-src` en `682c0947` con un parche local de compatibilidad `b12x.attention.varlen._run_out_fake` para handles AOT de `SymInt` sin respaldo durante la exportación.

## Capacidades

- Generación de texto multilingüe en inglés y chino.
- Comprensión de imagen y texto (pipeline `image-text-to-text`): se superó una prueba de humo de descripción de imágenes.
- Tool calling / function calling: la suite `tool-eval-bench` v3.2.0 en modo hardmode superó 15/15 escenarios del núcleo (`TC-01`..`TC-15`, 30/30 puntos) y las pruebas de humo `TC-01` y `TC-60`.
- Decodificación especulativa integrada mediante MTP-5 para acelerar la generación.
- Modo servicio HTTP compatible con API de modelos (`/v1/models`, `/health`).
- Capacidades de agente multi-paso: no validadas explícitamente en la información disponible (la model card solo reporta los escenarios de tool calling mencionados).
- Modo de razonamiento ("thinking"): no disponible.

## Casos de uso

- Atención al cliente automatizada multilingüe (inglés y chino): con hasta 182.144 tokens de ventana en servicio, el modelo puede mantener conversaciones de muchas vueltas con historial extenso y documentos adjuntos sin reentrenar ni truncar agresivamente.
- Descripción y análisis de imágenes en canal de soporte: la torre de visión permite adjuntar capturas o fotos y obtener texto descriptivo o diagnóstico; el pipeline `image-text-to-text` cubre este flujo directamente.
- Copiloto interno con tool calling: el 15/15 del núcleo de `tool-eval-bench` hardmode indica fiabilidad en invocación de herramientas, adecuado para agentes que consultan APIs internas.
- Procesamiento de documentos largos (informes, normativas, expedientes): el prefill medido de 705 tok/s a 128k y la ventana de ~182k permiten cargar documentos extensos en una sola petición.
- Asistente de código para un equipo pequeño: con concurrencia de 2 y decodificación de 16,9–23,0 tok/s por petición, encaja en un uso interactivo de baja concurrencia sobre el clúster local.
- Pruebas de integración de despliegues LLM en infraestructura propia: el paquete incluye verificación de `publisher.json`, validaciones de `/health` y `/v1/models`, y cifras de referencia reproducibles con `lil-bench`, útiles para comparar configuraciones (reserva de memoria, MTP, TP8).
- Inferencia privada en local con datos sensibles: al ejecutarse en nodos DGX Spark on-premise sin dependencia de API externa, es apto para cargas con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados medidos en la model card con `lil-bench 1.7.1` (modo estándar) y validaciones de herramientas:

| Prueba | Resultado |
|---|---|
| Prefill 32k | 643 tok/s; TTFT 50,9 s |
| Prefill 128k | 705 tok/s; TTFT 186,0 s |
| Decode C1 @ ctx 0 | 16,9 tok/s |
| Decode C1 @ ctx 64k | 23,0 tok/s |
| Decode @ 128k | marcado `capacity_limited` (el timeout de warmup de 180 s es menor que el prefill en frío de 186 s) |
| Concurrencia C8/C16 | omitida: la concurrencia del servidor es 2 |
| `tool-eval-bench` v3.2.0 hardmode | 15/15 escenarios del núcleo (`30/30` puntos); run completo de 109 escenarios no completado |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks de calidad en esta información.

## Requisitos de hardware

- VRAM/unified memory: ~100,4 GiB de pesos residentes por rango en TP4; con `--memory-limit=-1GiB` quedan solo ~0,9–1,6 GiB libres por nodo GB10 para KV y activaciones.
- Hardware objetivo: 4 nodos DGX Spark con 1 GPU GB10 cada uno (arquitectura SM121), ejecutando un clúster TP4 (`gb10-tp4-cluster`, 4 rangos, 4 hosts).
- No cabe en GPU de consumo (RTX 4090, 5090, etc.): el presupuesto de memoria por rango supera ampliamente las 24–32 GiB de estas tarjetas.
- Despliegue: runtime Flare (`flare orbit run` o lanzamiento local por rango con `--deployment gb10-tp4-cluster --gpus 0`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput medidos: TTFT 50,9 s a 32k y 186,0 s a 128k; decode de 16,9 tok/s (ctx 0) y 23,0 tok/s (ctx 64k) con concurrencia 1; concurrencia máxima de receta 4 y 2 en la configuración con reserva de 1 GiB.
- Para ampliar capacidad KV sería necesario re-exportar con menos funcionalidades (`--no-mtp`, `--language-model-only`, `--host-embedding`), usar TP8 o una cuantización más pequeña.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.4-Xylolabs-NVFP4-FLARE (este) | no disponible | 1.048.576 en núcleo; ~182k en servicio | GLM-5.4 License | Hugging Face, branch `gb10-tp4` | Export resident TP4 para 4×GB10/SM121 con MTP-5 |
| Xylolabs/GLM-5.4-NVFP4 | no disponible | no disponible | no disponible | Hugging Face | Checkpoint de origen cuantizado (88 shards, ~434 GiB) |
| zai-org/GLM-5.4-BF16 | no disponible | no disponible | no disponible | Hugging Face | Modelo base en BF16, referencia de arquitectura |
| Versión hermana de 1M de contexto | no disponible | 1M | GLM-5.4 License | no disponible en esta información | Usa offload a disco y es considerablemente más lenta |

No se dispone de datos de modelos comparables en rendimiento, parámetros o contexto en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible; la cobertura de idiomas se limita a inglés y chino.
- Riesgo de alucinación: no evaluado en la model card; no hay resultados de benchmarks de calidad general (MMLU, HumanEval, GSM8K) que respalden el nivel real de fiabilidad.
- Capacidad de contexto efectiva inferior a la nominal: el export resident ofrece ~182k tokens KV frente al techo de 1M del núcleo; usar el techo mayor exige la variante con offload a disco, considerablemente más lenta.
- Invalidación del contexto largo: el timeout de warmup de 180 s de `lil-bench` ya es insuficiente para un prefill en frío de 128k (186 s), lo que indica que las peticiones de contexto muy largo pueden chocar con límites temporales de producción.
- Concurrencia baja: máximo 4 por receta y 2 con la reserva de 1 GiB; no se han realizado pruebas sostenidas de decodificación en alta concurrencia.
- Validación incompleta: el run completo de 109 escenarios de `tool-eval-bench` no se completó (4,6–23,8 minutos por escenario en TP4 resident); no se reclama puntuación `/109`.
- Restricciones de licencia: GLM-5.4 License (`license: other`), requiere revisar `LICENSE` y `NOTICE`; en el primer uso, Flare solicita aceptar el espacio de nombres del publicador `kil0rk` y los términos de la licencia.
- Riesgo operativo: entre 0,9 y 1,6 GiB libres por nodo con la configuración `-1GiB`; cualquier pico de memoria puede provocar fallos, por lo que conviene monitorizar y valorar re-exportar con menos funcionalidades.
- Especificidad de hardware y runtime: está atado a GB10/SM121, TP4 y al runtime Flare con sus parches locales; su portabilidad a otros aceleradores o servidores no está establecida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kil0rk/GLM-5.4-Xylolabs-NVFP4-FLARE
- Rama de despliegue `gb10-tp4`: https://huggingface.co/kil0rk/GLM-5.4-Xylolabs-NVFP4-FLARE/tree/gb10-tp4
- Licencia: https://huggingface.co/kil0rk/GLM-5.4-Xylolabs-NVFP4-FLARE/blob/main/LICENSE
- Declaración de procedencia del contenido: https://huggingface.co/kil0rk/GLM-5.4-Xylolabs-NVFP4-FLARE/blob/main/NOTICE
- Checkpoint base cuantizado: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4
- Modelo base en BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
