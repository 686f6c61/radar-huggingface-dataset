# mcs87/DeepSeek-V4.1-Flash-1017-oQ2h-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2h-ngram-mtp es un empaquetado híbrido cuantizado del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicado por el usuario mcs87 en Hugging Face el 10 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una recombinación de dos artefactos previos: el backbone cuantizado en formato oQh de Jundot y las tablas Engram de n-gramas en FP8 del repositorio de mlx-community. El objetivo es ofrecer un checkpoint listo para el ecosistema MLX/oMLX que combine la cuantización agresiva del backbone con tablas de n-gramas de mayor precisión.

El modelo declara 246.336.017.618 parámetros en safetensors y un tamaño de repositorio de 392,9 GB, de los cuales el backbone ocupa 190,12 GB y cada una de las dos tablas Engram (capas 1 y 14) aporta 101,38 GB. Está pensado para inferencia en Apple Silicon mediante oMLX 0.8.0 o superior, con soporte de decodificación multi-token (MTP) y descarga de tablas Engram desde SSD cuando la memoria es insuficiente para mantenerlas residentes.

Su relevancia actual radica en que demuestra una estrategia práctica para servir modelos de escala muy grande en hardware de consumo o estaciones de trabajo con memoria unificada moderada, delegando parte del estado en almacenamiento secundario. La licencia MIT, heredada del modelo base, facilita su uso comercial, aunque las limitaciones de hardware y de ecosistema (solo MLX) acotan su aplicabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con tablas Engram de n-gramas y decodificación multi-token (MTP); familia DeepSeek V4.1 |
| Parámetros totales | 246.336.017.618 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Backbone en oQh (oQ2h); tablas Engram en FP8 (F8_E4M3 con escalas F8_E8M0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards de backbone + 2 ficheros de tablas Engram) |
| Tamaño del repositorio | 392,9 GB (backbone 190,12 GB; tablas Engram 101,38 GB por capa) |
| Librería / runtime | MLX / oMLX 0.8.0 o superior |
| Pipeline declarado | image-text-to-text |
| Modalidad | Texto e imagen (según pipeline_tag) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 pertenece a la familia DeepSeek V4.1, que según la nomenclatura del repositorio emplea una arquitectura híbrida con mecanismo de decodificación multi-token (MTP) y tablas Engram de n-gramas. Las tablas Engram son estructuras de memoria asociativa que almacenan n-gramas y se consultan durante la decodificación; en este empaquetado residen en las capas 1 y 14, con 384.006.168 y 384.016.682 filas respectivamente, y se almacenan en FP8 con escalas por tensor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del empaquetado no los detalla y se limita a describir la procedencia y composición de los pesos. La innovación técnica destacable de este checkpoint es la combinación de un backbone cuantizado en oQh con tablas Engram en FP8 de mayor precisión, junto con la capacidad de descargar las tablas desde SSD durante la decodificación (medido entre 65 y 96 MB/s y 4.200-6.100 IOPS generando 500 tokens a unos 60 tok/s). El backbone residente ocupa aproximadamente 177 GiB.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento de imagen y texto conjuntamente, según el pipeline_tag image-text-to-text declarado.
- Decodificación multi-token (MTP) para acelerar la generación.
- Consulta de tablas Engram de n-gramas durante la decodificación, con soporte de descarga desde SSD.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gran capacidad: el checkpoint está diseñado para oMLX 0.8.0+ en máquinas con memoria unificada de 256 GiB, permitiendo ejecutar un modelo de 246.000 millones de parámetros en hardware de estación de trabajo mediante la descarga de tablas Engram desde SSD.
- Investigación sobre cuantización extrema: sirve como banco de pruebas para estudiar el impacto de combinar backbone oQh con tablas Engram FP8 en la calidad de generación, comparándolo con el pack oQ2h original.
- Evaluación de decodificación multi-token en MLX: útil para medir ganancias de throughput de MTP en Apple Silicon con modelos de escala muy grande.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite tareas de descripción, extracción y respuesta sobre imágenes combinadas con instrucciones textuales.
- Reproducción de artefactos cuantizados: la model card documenta la procedencia byte a byte (hardlinks APFS, coincidencia de slices), lo que facilita auditorías de integridad en pipelines de empaquetado de modelos.
- Desarrollo de runtimes alternativos: como referencia para implementar rutas de decodificación MX/FP8 y gestión de tablas no residentes en otros motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento de E/S y generación en el escenario de descarga desde SSD: 65-96 MB/s, 4.200-6.100 IOPS y aproximadamente 60 tok/s generando 500 tokens en una máquina de 256 GiB.

## Requisitos de hardware

- RAM mínima práctica para servir: aproximadamente 180 GiB de backbone residente más margen para prompt y KV cache; las tablas Engram se transmiten desde disco.
- Memoria unificada recomendada: 256 GiB (configuración en la que se midió el modo de descarga SSD forzado por oMLX).
- GPU: no aplica en el sentido tradicional; el runtime es MLX, orientado a Apple Silicon. No se dispone de datos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (392,9 GB) y los requisitos de RAM lo sitúan fuera del alcance de GPU consumer convencionales.
- Opciones de despliegue: oMLX 0.8.0 o superior con `mtp_enabled: true` y `deepseek_v41_engram_ssd_offload: true`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 60 tok/s en el escenario medido; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| mcs87/DeepSeek-V4.1-Flash-1017-oQ2h-ngram-mtp | 246,3 B | no disponible | MIT | MLX/oMLX 0.8.0+ | Hugging Face, 284 descargas |
| Jundot/DeepSeek-V4.1-Flash-1017-oQ2h-mtp | no disponible | no disponible | no disponible | MLX/oMLX | Hugging Face (fuente del backbone) |
| mlx-community/DeepSeek-V4.1-Flash-1017-oQ2e-ngram-mtp | no disponible | no disponible | no disponible | MLX/oMLX | Hugging Face (fuente de las tablas Engram) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

Los datos de los modelos comparables no están disponibles en la información proporcionada; solo se conocen sus identificadores y su relación de procedencia.

## Limitaciones y advertencias

- Requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargar el checkpoint.
- Las tablas Engram no son residentes: en máquinas de 256 GiB oMLX fuerza el modo de descarga desde SSD, lo que introduce dependencia del rendimiento del disco (65-96 MB/s medidos).
- El repositorio ocupa 392,9 GB, lo que exige espacio en disco considerable además de la RAM.
- El ecosistema es exclusivamente MLX/oMLX; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto, por lo que no pueden evaluarse esos aspectos.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y de los artefactos intermedios; conviene verificar las condiciones de los repositorios de origen.
- El pipeline image-text-to-text sugiere capacidades multimodales, pero la model card no detalla el alcance ni la calidad de las mismas.
- Al ser un empaquetado de terceros y no un modelo oficial, la responsabilidad de validación en producción recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mcs87/DeepSeek-V4.1-Flash-1017-oQ2h-ngram-mtp
- Backbone de origen: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2h-mtp
- Tablas Engram de origen: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ2e-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
