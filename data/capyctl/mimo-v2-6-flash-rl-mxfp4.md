# capyctl/MiMo-V2.6-Flash-RL-MXFP4

## Resumen

capyctl/MiMo-V2.6-Flash-RL-MXFP4 es un reempaquetado de compatibilidad del modelo XiaomiMiMo/MiMo-V2.6-Flash-RL, publicado por el usuario capyctl. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son una copia byte a byte de los 64 shards de texto MXFP4/FP8 del modelo original, junto con el fichero de índices y el módulo MTP, sin ninguna modificación de pesos.

El propósito del repositorio es permitir que el modelo cargue en versiones estándar de vLLM 0.35.0 y SGLang 1.0.0 con `trust_remote_code=False`. Para ello se cambia el `model_type` de `mimo_v2` a `mimo_v2_flash` en `config.json` y se elimina el bloque `auto_map`, de modo que no se ejecute el código Python de configuración del repositorio original. También se omiten ficheros auxiliares como `configuration_mimo_v2.py`, `modeling_mimo_v2.py`, `dflash/`, `audio_tokenizer/` y la documentación multimedia.

El modelo base pertenece a la familia MiMo-V2.6-Flash de XiaomiMiMo, orientada a inferencia eficiente en formato cuantizado MXFP4/FP8, con licencia MIT. El repositorio ocupa 172,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (model_type `mimo_v2_flash`, derivado de `mimo_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 y FP8 (pesos pre-cuantizados en origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (64 shards `model_pp0_ep0_shard0.safetensors` a `model_pp0_ep63_shard0.safetensors`, mas `model_mtp.safetensors` e indice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de capas, cabezas de atención o dimensión de los estados ocultos. El identificador de tipo `mimo_v2`/`mimo_v2_flash` y la presencia de un módulo `model_mtp.safetensors` sugieren soporte de predicción multi-token (MTP), habitual en esquemas de decodificación especulativa, pero no se confirma en la documentación proporcionada.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO, más allá del sufijo `-RL` en el nombre del modelo base, que apunta a un ajuste por refuerzo. El reempaquetado de capyctl no altera los pesos: los 64 shards MXFP4/FP8 son idénticos byte a byte a los del repositorio original fijado en la revisión `9ab15d2b55a7c40b0886b26ca22ef3b52f1d9f92`. Los únicos cambios son de configuración (`model_type` y eliminación de `auto_map`) y la exclusión de código Python y activos multimedia.

## Capacidades

- Generación de texto en el modelo base; las capacidades específicas no están documentadas en la información disponible.
- No se confirma soporte de tool calling o function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- El repositorio omite `audio_tokenizer/` y `dflash/`, por lo que las capacidades de audio y los módulos asociados a `dflash` no están incluidas en este reempaquetado.
- Compatibilidad de carga verificada con vLLM 0.35.0 y SGLang 1.0.0 sin ejecución de código remoto (`trust_remote_code=False`).

## Casos de uso

- Despliegue en producción con vLLM 0.35.0: el repositorio permite servir el modelo con la versión estándar de vLLM sin necesidad de `trust_remote_code=True`, lo que simplifica el cumplimiento de políticas de seguridad en entornos corporativos.
- Despliegue con SGLang 1.0.0: misma ventaja para equipos que utilicen SGLang como motor de inferencia y requieran cargar la configuración de forma nativa.
- Entornos con restricciones de ejecución de código remoto: al eliminar `auto_map` y los ficheros `modeling_mimo_v2.py` y `configuration_mimo_v2.py`, el modelo se puede cargar en pipelines que prohíben ejecutar código Python descargado del hub.
- Evaluación de modelos cuantizados MXFP4/FP8: útil para investigadores que quieran medir el impacto de la cuantización de 4 y 8 bits en el modelo base sin tener que reproducir el proceso de cuantización.
- Integración en infraestructuras de inferencia existentes: al mantener los pesos idénticos al original, los resultados de inferencia deberían coincidir con los del modelo base, lo que facilita migraciones y comparativas A/B.
- Uso comercial bajo licencia MIT: la licencia permisiva permite integrar el modelo en productos propietarios, siempre que se respeten las condiciones de atribución de la licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 172,9 GB, lo que da una cota inferior del almacenamiento necesario para descargar los pesos.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos MXFP4/FP8 el requisito mínimo rondaría el tamaño del repositorio más el espacio para el KV cache, pero no se confirma en la documentación.
- GPU recomendadas: no disponibles. Por el volumen de pesos, el modelo no cabe en GPUs de consumo habituales (RTX 4090 con 24 GB) en una sola unidad; se requerirían configuraciones multi-GPU o GPUs de centro de datos (A100, H100) con sharding, sin que la información proporcione cifras concretas.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 son los motores explícitamente soportados por este reempaquetado. No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| capyctl/MiMo-V2.6-Flash-RL-MXFP4 | no disponible | no disponible | MIT | safetensors MXFP4/FP8 | Reempaquetado de compatibilidad |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible | no disponible | MIT (según el reempaquetado) | safetensors | Modelo base original; requiere `trust_remote_code` en versiones estándar |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información de alternativas comparables |

La única comparación directa posible es con el modelo base XiaomiMiMo/MiMo-V2.6-Flash-RL: comparten pesos idénticos y licencia, y difieren únicamente en la configuración de carga y en los ficheros auxiliares incluidos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: MIT, permisiva para uso comercial con atribución.
- El reempaquetado excluye `audio_tokenizer/`, `dflash/` y los ficheros de modelado y configuración originales; cualquier funcionalidad que dependa de esos módulos no estará disponible.
- El cambio de `model_type` a `mimo_v2_flash` y la eliminación de `auto_map` pueden provocar incompatibilidades con versiones de vLLM o SGLang distintas de las indicadas (0.35.0 y 1.0.0).
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación del reempaquetado.
- La ausencia de datos de benchmarks impide garantizar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/capyctl/MiMo-V2.6-Flash-RL-MXFP4
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Revisión fijada del modelo base: `9ab15d2b55a7c40b0886b26ca22ef3b52f1d9f92`
