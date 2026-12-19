# capyctl/MiMo-V2.6-Flash-RL-MXFP4

## Resumen

MiMo-V2.6-Flash-RL-MXFP4 es un reempaquetado de compatibilidad del modelo XiaomiMiMo/MiMo-V2.6-Flash-RL, un modelo de lenguaje de la familia MiMo desarrollada por Xiaomi. El repositorio, publicado por el usuario capyctl bajo el nombre shardiolabs, no modifica los pesos del modelo original: los reproduce byte a byte en formato MXFP4/FP8 y ajusta únicamente la configuración para que sea cargable de forma nativa por transformers, vLLM 0.35.0 y SGLang 1.0.0 sin necesidad de ejecutar código remoto (`trust_remote_code=False`).

El problema que resuelve es de despliegue: el modelo original requiere código personalizado (`configuration_mimo_v2.py`, `modeling_mimo_v2.py`) para cargarse, lo que complica su integración en pilas de inferencia estándar. Este reempaquetado elimina esa dependencia cambiando `model_type` de `mimo_v2` a `mimo_v2_flash` y retirando `auto_map`, manteniendo intactos los 64 shards de pesos de texto, el archivo `model_mtp.safetensors` y el índice de pesos.

Es relevante para desarrolladores que quieran desplegar MiMo-V2.6-Flash-RL en infraestructura de producción con vLLM o SGLang sin parches ni código de confianza. El repositorio ocupa 172,9 GB y se distribuye bajo licencia MIT. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (model_type `mimo_v2_flash`; pesos en 64 shards de texto MXFP4/FP8) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 y FP8 (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (64 shards de texto + `model_mtp.safetensors` + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el proceso de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO en la documentación disponible. El nombre del modelo base (`MiMo-V2.6-Flash-RL`) sugiere una variante ajustada con refuerzo (RL), pero no hay detalles verificables en la información proporcionada.

Lo que sí está documentado es la estructura del reempaquetado: los pesos se distribuyen en 64 shards de texto (`model_pp0_ep0_shard0.safetensors` a `model_pp0_ep63_shard0.safetensors`), un archivo `model_mtp.safetensors` (posiblemente asociado a multi-token prediction, aunque no se confirma) y un índice `model.safetensors.index.json`. Los pesos son una copia byte a byte del modelo original en revisión `9ab15d2b55a7c40b0886b26ca22ef3b52f1d9f92`. Se excluyeron `configuration_mimo_v2.py`, `modeling_mimo_v2.py`, `dflash/`, `audio_tokenizer/` y archivos de documentación multimedia, lo que indica que el modelo original incluía componentes de audio y decodificación especulativa (dflash) que no están presentes en este reempaquetado.

## Capacidades

- Generación de texto: capacidad básica inferida de un modelo de lenguaje, aunque no se detallan tareas específicas en la documentación.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible; los archivos multimedia y el tokenizador de audio fueron excluidos del reempaquetado.
- Audio: no disponible; `audio_tokenizer/` fue excluido.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking): no disponible.
- Decodificación especulativa: el archivo `model_mtp.safetensors` está presente, pero no se documenta su función ni si habilita decodificación especulativa en vLLM o SGLang.

## Casos de uso

- Despliegue en vLLM 0.35.0 sin código remoto: el reempaquetado permite cargar el modelo con `trust_remote_code=False`, lo que simplifica la integración en entornos de producción con políticas de seguridad estrictas que prohíben ejecutar código del repositorio.
- Despliegue en SGLang 1.0.0: al eliminar `auto_map` y ajustar `model_type`, el modelo se carga de forma nativa en SGLang, facilitando su uso en pipelines de inferencia de alta concurrencia.
- Evaluación comparativa de cuantizaciones MXFP4/FP8: investigadores pueden usar este repositorio para medir el impacto de la cuantización MXFP4/FP8 frente al modelo original en tareas de generación de texto, siempre que dispongan de la infraestructura adecuada (172,9 GB de pesos).
- Integración en entornos con requisitos de reproducibilidad: al ser una copia byte a byte de los pesos con una revisión fijada (`9ab15d2b55a7c40b0886b26ca22ef3b52f1d9f92`), el repositorio sirve como referencia reproducible para auditorías o validaciones de modelos.
- Base para fine-tuning o destilación: los pesos en safetensors pueden servir como punto de partida para ajuste fino en tareas específicas, aunque no se documentan recetas de entrenamiento.
- Uso en investigación académica: bajo licencia MIT, el modelo puede utilizarse en proyectos de investigación sin restricciones comerciales, siempre que se respete la atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 172,9 GB en disco, pero no se especifica el número de parámetros ni la VRAM necesaria para cargar los pesos en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (172,9 GB) sugiere que no cabe en GPU de consumo convencionales, pero no se confirma.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 con `trust_remote_code=False`; también transformers (según la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este modelo con alternativas de la misma categoría. El modelo base es XiaomiMiMo/MiMo-V2.6-Flash-RL, que sería el comparable más directo, pero no se han proporcionado datos de parámetros, contexto ni rendimiento de ninguno de los dos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| capyctl/MiMo-V2.6-Flash-RL-MXFP4 | no disponible | no disponible | MIT | safetensors (MXFP4/FP8) | Reempaquetado para vLLM/SGLang sin código remoto |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | no disponible | Modelo base original |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base podría tener condiciones adicionales no reflejadas en este reempaquetado; se recomienda verificar la licencia del modelo original.
- Componentes eliminados: el reempaquetado excluye `dflash/`, `audio_tokenizer/` y archivos multimedia, por lo que cualquier capacidad de audio o decodificación especulativa del modelo original no está disponible aquí.
- Dependencia de versiones: la compatibilidad está fijada para vLLM 0.35.0 y SGLang 1.0.0; versiones distintas pueden requerir ajustes.
- Tamaño del repositorio: 172,9 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Repositorio con pocas descargas (31) y sin likes: no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/capyctl/MiMo-V2.6-Flash-RL-MXFP4
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Revisión fijada del modelo base: `9ab15d2b55a7c40b0886b26ca22ef3b52f1d9f92`
