# jnjn/MiniCPM-o-5_5-AWQ-Spark

## Resumen

MiniCPM-o-5_5-AWQ-Spark es un repositorio de despliegue, no un modelo nuevo: empaqueta los pesos cuantizados en AWQ (W4A16) de `openbmb/MiniCPM-o-5_5-AWQ` (licencia Apache-2.0) junto con una pila de ejecución ajustada para voz full-duplex sobre NVIDIA DGX Spark (SoC GB10, SM121, arquitectura aarch64, ~128 GB de memoria unificada). El checkpoint de pesos es una copia sin modificar del repositorio upstream; el valor anadido esta en la configuracion de despliegue, los servicios systemd, el instalador y un autotest de voz de extremo a extremo.

El objetivo tecnico es doble. Por un lado, exprimir el hardware GB10 con una cache KV en formato NVFP4 y un presupuesto de KV fijado en la configuracion de despliegue. Por otro, mantenerse compatible con las builds nightly de vLLM, que no se fijan a ninguna version concreta: la compatibilidad se resuelve mediante el plugin `minicpmo-spark` (entry point `vllm_omni.general_plugins` mas alias `.pth` en `site-packages`) y se verifica con una puerta de instalacion fail-closed (`plugin/verify_install.py`).

Es relevante porque cubre un nicho muy concreto: despliegue de un modelo omni-modal (voz duplex) cuantizado en un nodo ARM con memoria unificada, sin parchear archivos de la libreria en `site-packages`, y con actualizaciones de nightly automatizadas y verificadas. El repositorio pesa 0,2 GB y no registra descargas ni likes en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de MiniCPM-o 5.5 (modelo base `openbmb/MiniCPM-o-5_5-AWQ`); no se detalla en la model card del repositorio |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ W4A16 en los pesos; cache KV en NVFP4 (via FlashInfer en SM12x) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explicitamente (checkpoint copiado tal cual del repositorio upstream) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento: solo documenta la lineage y la pila de ejecucion. Segun esa documentacion, los pesos y archivos de modelo son una copia sin modificar de `openbmb/MiniCPM-o-5_5-AWQ`, verificada archivo por archivo, y la model card inglesa original se conserva literalmente en `docs/upstream_model_card.md`. Los tags indican que se trata de un modelo omni-modal con capacidad de voz full-duplex (`minicpmo`, `duplex`, `voice`).

La capa anadida es de runtime. Se apoya en `vllm-project/vllm-omni` en el commit fijado `58e826b59749e3abc4a28fea95b4d8093e492355`, mas vLLM nightly (resuelto desde `https://wheels.vllm.ai/nightly/cu132`, deliberadamente sin fijar) y el plugin `minicpmo-spark`. El soporte de cache KV NVFP4 es nativo aguas arriba en SM12x mediante FlashInfer, sin parches. El plugin aplica dos mecanismos: alias de arranque cargados como archivo `.pth` para rutas de modulo que las builds nightly de vLLM han movido (`vllm.v1.spec_decode.metrics`, `vllm.v1.sample.ops.topk_topp_sampler`), y sobrescrituras en tiempo de ejecucion registradas por entry point, entre ellas la reescritura de `allocate_slots` para reenviar `**kwargs`, el shim de `NewRequestData` que convierte `block_ids=` en `packed_block_ids=` (tuplas de `array("i")`), la reabsorcion del argumento `num_dummy_reqs` en `execute_model`, y el borrado de la configuracion de cuantizacion heredada en el talker de TTS (el backbone del talker es un `LlamaConfig` sintetico y todos los pesos `tts.*` van sin cuantizar).

No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Voz full-duplex: el modelo permite interaccion de audio bidireccional simultanea, segun los tags y el proposito declarado del despliegue.
- Generacion de voz (TTS) mediante el componente talker del modelo omni-modal.
- Procesamiento multimodal: los tags apuntan a un modelo omni-modal; la model card del repositorio no detalla que modalidades concretas admite.
- Integracion con vLLM mediante vllm-omni para servido de modelos omni-modales.
- Ejecucion con cache KV en NVFP4 sobre SM12x desde FlashInfer.
- Autotest de voz de extremo a extremo con archivos WAV incluidos en `tools/selftest/`.
- Gestión de memoria previa al arranque mediante `deploy/free_caches.sh`.
- Actualizacion automatizada de vLLM nightly con puerta de verificacion fail-closed.
- Tool calling, function calling, agentes, razonamiento multi-paso y cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz full-duplex en un nodo DGX Spark: el modelo permite entrada y salida de audio simultaneas y el despliegue incluye configuracion de tres etapas en `deploy/minicpmo_5_5_gb10.yaml`, servicios systemd y un autotest de voz que valida el ciclo completo antes de exponer el servicio.
- Puesto de desarrollo con memoria unificada: encaja en un equipo GB10 aarch64 sin GPU discreta aparte, ya que el repositorio esta ajustado a SM121 y a la cache KV NVFP4 para aprovechar la memoria unificada.
- Eliminación de latencia de voz como servicio: el sondeo continuo con voz bidireccional se sirve desde vLLM con vllm-omni, y la configuracion fija un presupuesto de KV para evitar desbordes de memoria en ejecucion.
- Entornos que consumen builds nightly de vLLM: el script `deploy/upgrade_nightly.sh` resuelve la nightly mas reciente desde el indice y la puerta `plugin/verify_install.py` aborta en caso de incompatibilidad, lo que permite mantener el entorno al dia sin romper servicio.
- Despliegue reproducible y auditable: el instalador `deploy/install_spark.sh` es fail-closed y el plugin evita modificar archivos de la libreria en `site-packages`, lo que simplifica recrear o revertir el entorno.
- Servicio gestionado por systemd en infraestructura ARM: las plantillas de unidad permiten arrancar el servidor al inicio, y `deploy/free_caches.sh` reclama caches antes del arranque para liberar memoria unificada.
- Pruebas de integracion de audio continuo: los WAV de `tools/selftest/` sirven como prueba de regresion tras cada actualizacion nightly.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones del repositorio provienen de los registros del servicio en un DGX Spark real (GB10), pero no incluye cifras concretas en los datos suministrados.

## Requisitos de hardware

- VRAM/memoria unificada: el destino es NVIDIA DGX Spark (GB10, SM121, aarch64) con ~128 GB de memoria unificada. El tamano del checkpoint AWQ W4A16 no se indica en la model card; el repositorio ocupa 0,2 GB, lo que no permite inferir el tamano de los pesos.
- GPU objetivo: GB10 (DGX Spark). El repositorio no documenta compatibilidad con otras GPU, aunque el uso de NVFP4 en cache KV con FlashInfer esta indicado para SM12x.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM nightly desde `https://wheels.vllm.ai/nightly/cu132`, vllm-omni en el commit fijado, plugin `minicpmo-spark`, servicios systemd como plantillas, script de instalacion y script de actualizacion. Hay ademas una rueda (wheel) opcional de vLLM nightly en `wheels/` como respaldo offline, no como fijacion de version.
- Latencia y throughput: no disponibles; la model card menciona registros de servicio medidos en un DGX Spark pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `openbmb/MiniCPM-o-5_5-AWQ` | Modelo base (upstream) | No disponible | No disponible | Apache-2.0 (tiempo inferido) | Mismos pesos; sin pila de despliegue GB10 |
| Alternativas de despliegue en vllm-omni | No disponible | No disponible | No disponible | No disponible | La model card no compara con otros modelos |

No se ofrecen modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no aporta informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion: no disponible; el modelo es omni-modal y el repositorio no documenta evaluaciones de fidelidad.
- No se especifican longitudes de contexto ni parametros, lo que dificulta dimensionar despliegues fuera del hardware objetivo.
- La ruta principal depende de vLLM nightly, que es una version rodante por diseno; una nightly nueva puede romper compatibilidad y el fallo se detecta solo cuando se ejecuta la puerta de verificacion.
- La cache KV NVFP4 con FlashInfer se documenta para SM12x; su uso en otros hardware no esta respaldado por el repositorio.
- Parte de las correcciones antiguas existe solo como parches de codigo fuente en `patches/`, marcados como referencia o respaldo; el instalador sigue aplicando `0002-realtime-web-ssl.patch`.
- Las unidades systemd son plantillas con marcadores de posicion, por lo que requieren completarse antes de usarse en produccion.
- La licencia Apache-2.0 permite uso comercial; el repositorio no impone restricciones adicionales sobre los pesos.
- No hay datos publicados de evaluaciones de calidad, latencia ni consumo, por lo que cualquier dimensionamiento de servicio es una estimacion.
- El repositorio no registra descargas ni likes en la fecha de consulta, y su autoria es un usuario individual (`jnjn`), no el equipo de OpenBMB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jnjn/MiniCPM-o-5_5-AWQ-Spark
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ
- Model card upstream (copia local): `docs/upstream_model_card.md`
- Runtime vllm-omni: https://github.com/vllm-project/vllm-omni (commit fijado `58e826b59749e3abc4a28fea95b4d8093e492355`)
- Indice de ruedas nightly de vLLM: https://wheels.vllm.ai/nightly/cu132
