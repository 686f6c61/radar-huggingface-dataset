# doth4580/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-Engram

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-Engram es un paquete de despliegue autocontenido publicado por el usuario doth4580 que combina tres piezas: los pesos del modelo DeepSeek-V4.1-Flash-1017 cuantizados en EXL3 a 2,9 bits por peso (bpw) por Mia-AiLab, las tablas de embeddings Engram en FP8 originales de DeepSeek-AI y una serie de manifiestos y hashes precalculados para acelerar el arranque en clústeres veloGB10. No es un modelo nuevo: es un artefacto de empaquetado orientado a producción sobre el modelo base de DeepSeek.

El modelo base, DeepSeek-V4.1-Flash-1017, es un transformer de DeepSeek-AI con 105.247.867.090 parámetros totales (unos 105,2 mil millones) según los safetensors del repositorio. La cuantización EXL3 reduce el checkpoint principal a unos 210,6 GB distribuidos en 39 shards con 2,97 bpw efectivos, dejando el `lm_head` en 6 bits y el drafter DSpark en 4 bits. Las tablas Engram, que se mantienen en FP8 original, añaden unos 190 GB adicionales en dos shards.

La relevancia de este paquete es operativa: evita el hash SHA-256 de cientos de gigabytes en el primer arranque sobre TP2, TP4 y TP8, e integra las tablas Engram de forma que la herramienta `veloGB10` las detecte sin flags adicionales. Está pensado para servir el modelo en clústeres de NVIDIA DGX Spark (GB10) con interconexión RoCEv2 de 200 GbE. La licencia declarada es MIT, heredada del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4.1); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 105.247.867.090 (~105,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,9 bpw (2,97 bpw efectivos); `lm_head` en 6 bits; drafter DSpark en 4 bits; tablas Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (39 shards EXL3 + 2 shards Engram FP8) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. Por los tags y la nomenclatura se trata de un transformer de la familia DeepSeek V4.1, con un componente Engram de tablas de embeddings en FP8 que se distribuye en dos shards independientes (`model-00047-of-00048` y `model-00048-of-00048`) y que en este paquete se mantiene en precisión original. El checkpoint EXL3 incluye además un drafter DSpark cuantizado a 4 bits, lo que sugiere decodificación especulativa o multi-token prediction (MTP), coherente con el flag `--mtp on` de los ejemplos de despliegue.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica documentada en este repositorio es de empaquetado: hashes SHA-256 precalculados de todos los shards fuente, de las 8 cabezas Engram empaquetadas y de los segmentos por rango para TP2, TP4 y TP8, además de manifiestos `engram_head0..7.manifest.json`. Esto elimina el coste de verificación inicial en clústeres multinodo.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017; el repositorio no detalla tareas concretas.
- Decodificación multi-token: el paquete incluye un drafter DSpark a 4 bits y los ejemplos de despliegue activan `--mtp on`.
- Embeddings Engram: tablas dedicadas en FP8 que el runtime `veloGB10` detecta automáticamente.
- Despliegue multinodo: soporte explícito de tensor parallelism en TP2, TP4 y TP8 con segmentos por rango precalculados.
- Tool calling, agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia en clúster DGX Spark: el paquete está diseñado para arrancar directamente con `gb10_inference --server --model-dir ... --tp 8` sobre ocho nodos GB10, sin pasar flags de Engram ni ejecutar hashing inicial. Es el escenario principal para el que se publicó.
- Despliegue en cuatro nodos GB10: los ejemplos del autor incluyen TP4 sobre cuatro DGX Spark, útil para laboratorios con clústeres más pequeños que quieren servir el modelo sin reconfigurar el pipeline de cuantización.
- Arranque rápido en producción: los hashes y manifiestos precalculados reducen el tiempo de primer arranque en despliegues con verificación de integridad obligatoria, al evitar SHA-256 sobre cientos de gigabytes.
- Reproducibilidad y auditoría: `shard_hashes.json` permite verificar la integridad de cada shard fuente y de cada segmento por rango, lo que facilita pipelines de validación en entornos regulados.
- Investigación sobre cuantización extrema: al conservar el checkpoint EXL3 intacto en la raíz, se puede usar con herramientas EXL3 estándar para estudiar el impacto de 2,9 bpw frente a precisiones mayores.
- Evaluación comparativa de Engram en FP8 frente a otras precisiones: al mantener las tablas Engram en FP8 original y el resto en EXL3, sirve para aislar el efecto de la precisión de los embeddings en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 413,7 GB en disco; el checkpoint EXL3 son unos 210,6 GB y las tablas Engram unos 190 GB. La VRAM necesaria depende del grado de tensor parallelism, ya que los pesos se reparten entre nodos.
- GPU recomendadas: NVIDIA DGX Spark (GB10) en configuraciones TP2, TP4 y TP8, según los ejemplos del autor. Otras GPU no están documentadas en este repositorio.
- GPU de consumo: no hay indicios de que quepa en una GPU de consumo individual; el tamaño total y el diseño multinodo apuntan a clústeres dedicados.
- Opciones de despliegue: `gb10_inference` (runtime veloGB10) con `--server`, `--model-dir`, `--port`, `--mtp on` y `--tp {2,4,8}`. El checkpoint raíz es compatible con herramientas EXL3 estándar, pero no se documentan otras integraciones (vLLM, llama.cpp, Ollama, TGI).
- Red: interconexión dual-rail 200GbE RoCEv2 entre nodos en los ejemplos del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doth4580/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-Engram | ~105,2 mil millones | no disponible | EXL3 2,9 bpw + Engram FP8 | MIT | Hugging Face, 73 descargas |
| Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw | no disponible | no disponible | EXL3 2,9 bpw | no disponible en la informacion proporcionada | Hugging Face (modelo base de este paquete) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | pesos originales (incluye Engram FP8) | no disponible en la informacion proporcionada | Hugging Face (modelo base upstream) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas variantes.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: es un empaquetado de pesos cuantizados y tablas Engram; cualquier limitación del modelo base se hereda sin cambios.
- La cuantización EXL3 a 2,9 bpw puede degradar la calidad frente a los pesos originales; el repositorio no incluye evaluaciones que cuantifiquen esa pérdida.
- El paquete está optimizado para `veloGB10` y DGX Spark; fuera de ese stack, la integración de Engram y los manifiestos precalculados pueden no aportar ventaja o requerir ajustes.
- El tamaño total (413,7 GB) y la necesidad de clúster multinodo limitan su uso a infraestructuras dedicadas.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas del modelo base en la información proporcionada.
- La licencia MIT se declara heredada del upstream; conviene verificar el fichero `LICENSE` incluido antes de uso comercial, ya que las condiciones del modelo base pueden imponer restricciones adicionales no reflejadas en el tag.
- El repositorio tiene 0 likes y 73 descargas, con fecha de creación y actualización en noviembre de 2026; es un artefacto reciente y con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doth4580/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-Engram
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantización EXL3 de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
