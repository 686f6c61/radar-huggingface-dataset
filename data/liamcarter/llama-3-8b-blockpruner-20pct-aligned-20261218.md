# LiamCarter/Llama-3-8B-BlockPruner-20pct-aligned-20261218

## Resumen

Llama-3-8B-BlockPruner-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructural (structured pruning) mediante el metodo BlockPruner, con un objetivo de reduccion del 20 % en el numero de parametros. El autor del repositorio es LiamCarter y el modelo conserva la arquitectura transformer decoder-only de Llama 3, pero con un subconjunto de bloques (ramas de atencion y MLP, junto con sus normalizaciones asociadas) eliminado del camino residual.

El resultado es un modelo de 6.386.012.160 parametros (frente a los aproximadamente 8.030 millones del Llama 3 8B original), lo que supone una reduccion efectiva del 20,4757 %. Se distribuye en formato safetensors fragmentado y requiere reconstruir el decoder enmascarado antes de cargar los shards, aplicando la lista `del_block_list` definida en `blockpruner_config.json`.

Su relevancia es experimental: se trata de un checkpoint de investigacion sobre compresion de modelos, publicado con fecha de evaluacion 2026-12-18, sin descargas ni likes en el momento de la consulta, y pensado para estudiar el impacto de la poda por bloques en el rendimiento de un modelo base de la familia Llama 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con poda estructural por bloques (BlockPruner) |
| Parametros totales | 6.386.012.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors fragmentado (sharded), decoder enmascarado |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Meta-Llama-3-8B, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, y le aplica BlockPruner, una tecnica de poda estructurada que elimina bloques completos del camino residual: ramas de atencion, ramas MLP y las normalizaciones asociadas. El checkpoint corresponde a la variante "original baseline" con un objetivo del 20 %, configurado con `del_block_num=20`, lo que deja el modelo en 6.386.012.160 parametros.

No se indica en la informacion disponible si hubo un proceso de recuperacion (fine-tuning posterior a la poda) ni se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset o el uso de tecnicas como RLHF o DPO. La model card solo documenta el metodo de poda, la configuracion nativa (`del_block_num=20`) y las marcas temporales de guardado de pesos y de evaluacion CS5, ambas en UTC+08:00.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3 8B.
- Razonamiento, codigo y matematicas en la medida en que lo permita la poda aplicada (no se publican evaluaciones especificas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Requiere reconstruir el decoder enmascarado a partir de `blockpruner_config.json` antes de la inferencia; no es un checkpoint cargable directamente con un `AutoModelForCausalLM` estandar sin aplicar la lista de bloques eliminados.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint sirve para medir la degradacion de calidad al eliminar un 20 % de los parametros mediante poda por bloques, comparando frente al Llama 3 8B original en tareas de evaluacion estandar.
- Estudio de eficiencia en inferencia: al reducir el numero de bloques, se puede analizar el ahorro en memoria y en tiempo de computo por token en entornos de laboratorio.
- Generacion de texto experimental en entornos de investigacion: util para probar pipelines de generacion con modelos podados y comparar su comportamiento cualitativo frente al modelo base.
- Evaluacion de tecnicas de recuperacion tras poda: sirve como punto de partida ("original baseline") para experimentos de fine-tuning que intenten recuperar el rendimiento perdido.
- Analisis de robustez de arquitecturas Llama 3: permite estudiar que capas o bloques son mas criticos observando el impacto de su eliminacion.
- Docencia y formacion: ejemplo practico de poda estructurada y de reconstruccion de decoders enmascarados con safetensors fragmentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion CS5 guardada el 2026-12-18, pero no incluye cifras ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6.386.012.160 parametros, en precision completa (fp32) serian unos 25,5 GB, en bf16/fp16 unos 12,8 GB y en cuantizacion de 8 bits unos 6,4 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano, en bf16 requeriria GPUs con al menos 16 GB de VRAM, aunque el autor no lo especifica.
- Opciones de despliegue: no disponible; el checkpoint requiere reconstruir el decoder enmascarado con `blockpruner_config.json`, por lo que no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiamCarter/Llama-3-8B-BlockPruner-20pct-aligned-20261218 | 6.386.012.160 | no disponible | no disponible | llama3 | Hugging Face (0 descargas) |
| meta-llama/Meta-Llama-3-8B | ~8.030 millones | 8.192 tokens (modelo base) | benchmarks publicados por Meta | llama3 | Hugging Face |
| Modelos podados de la familia Llama 3 (otros autores) | variable | no disponible | no disponible | llama3 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La poda estructural del 20 % puede degradar el rendimiento en razonamiento, codigo y matematicas; no se publican evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: inherente a los modelos de la familia Llama 3 y potencialmente mayor tras la poda; no hay datos especificos.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: hereda la Llama 3 Community License, con las restricciones de uso comercial y la politica de uso aceptable de Meta; el repositorio incluye `LICENSE`, `Notice` y `USE_POLICY.md`.
- Caveat de produccion: el checkpoint no es cargable de forma estandar; requiere aplicar `del_block_list` de `blockpruner_config.json` y reconstruir el decoder enmascarado antes de cargar los shards, lo que complica su integracion en pipelines convencionales.
- Repositorio sin descargas ni likes en el momento de la consulta; se trata de un artefacto experimental sin validacion comunitaria.
- No se especifican idiomas soportados ni tipos de cuantizacion probados.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-BlockPruner-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Metadatos del checkpoint: `./provenance.json` (en el repositorio)
- Checksums: `./SHA256SUMS` (en el repositorio)
- Licencia: `./LICENSE` (en el repositorio)
- Aviso legal: `./Notice` (en el repositorio)
- Politica de uso aceptable: `./USE_POLICY.md` (en el repositorio)
- Configuracion de poda: `blockpruner_config.json` (en el repositorio)
