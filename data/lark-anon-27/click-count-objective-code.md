# lark-anon-27/click-count-objective-code

## Resumen

`lark-anon-27/click-count-objective-code` no es un modelo de lenguaje, sino un repositorio de código y artefactos de reproducibilidad asociado a un artículo de investigación sobre el aprendizaje de clics en titulares a partir de recuentos de impresiones y clics. Lo publica el usuario anónimo `lark-anon-27` bajo licencia MIT y ocupa 0,1 GB, un tamaño coherente con scripts, ficheros de resultados y cachés de embeddings, no con pesos de un transformer.

El repositorio contiene los scripts de entrenamiento, evaluación y generación de tablas, el protocolo pre-registrado con enmiendas fechadas, los resultados comprometidos que alimentan las tablas del artículo y los pares de titulares derivados del Upworthy Research Archive (CC BY 4.0). Incluye además una caché de embeddings de todos los titulares de Upworthy calculada con `all-mpnet-base-v2` (`data/emb_cache.npz`), con su sha256 en `results/repro_inputs.sha256`, para evitar recodificar.

Es relevante ahora por su carácter de material suplementario anonimizado: permite reproducir los números del lado CPU con `bash scripts/reproduce_cpu.sh --supplement`, que termina imprimiendo `REPRO_OK`. Los adaptadores LoRA entrenados se publican en repositorios separados, no en este. El propio autor advierte que es material de uso exclusivamente investigador y que los clics no equivalen al beneficio del lector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de código, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comentarios de código en coreano; comandos documentados en `README_en.txt`) |
| Licencia | MIT (código); datos con licencias propias: Upworthy CC BY 4.0, adaptadores CC BY 4.0 |
| Formato de pesos | no disponible (contiene `.py`, `.jsonl`, `.npz`, `.sha256`, `.txt`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia; es el andamiaje experimental de un estudio sobre predicción de clics en titulares. La parte de modelado se apoya en adaptadores LoRA sobre Qwen3-8B, publicados aparte (`upworthy-count-objective-qwen3-8b-lora` y `upworthy-suh-kl-qwen3-8b-lora`), y en embeddings de frases precalculados con `all-mpnet-base-v2` para los titulares de Upworthy.

El diseño experimental está pre-registrado en `00_plan/prereg.txt` (original en coreano) con enmiendas fechadas, y su resumen en inglés en `00_plan/prereg_summary_en.txt`. Los datos de entrenamiento y evaluación proceden de titulares emparejados del Upworthy Research Archive (`data/pairs_*.jsonl`, Matias et al. 2021, osf.io/jd64p). Los scripts de entrenamiento, evaluación y tablas están en `scripts/`, con comentarios en coreano y comandos en `README_en.txt`. No se documentan número de tokens, composición completa del dataset ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Reproducción de resultados en CPU mediante `bash scripts/reproduce_cpu.sh --supplement`, con verificación final `REPRO_OK`.
- Ejecución de scripts de entrenamiento, evaluación y generación de tablas del artículo.
- Carga de embeddings precalculados (`data/emb_cache.npz`) con verificación de integridad por sha256.
- Trazabilidad del protocolo pre-registrado con enmiendas fechadas.
- Publicación separada de adaptadores LoRA con sus propias model cards y `score.py`.
- No incluye capacidades de generación de texto, visión, tool calling ni agentes: no es un modelo desplegable.

## Casos de uso

- Reproducción de experimentos: ejecutar `scripts/reproduce_cpu.sh --supplement` para regenerar los números del lado CPU y confirmar `REPRO_OK` antes de citar el artículo.
- Auditoría de pre-registro: revisar `00_plan/prereg.txt` y su resumen en inglés para verificar que las enmiendas fechadas coinciden con los análisis reportados.
- Reutilización de embeddings: cargar `data/emb_cache.npz` en lugar de recodificar los titulares de Upworthy con `all-mpnet-base-v2`, ahorrando tiempo de cómputo y garantizando consistencia con el artículo.
- Extensión del estudio: partir de `data/pairs_*.jsonl` para entrenar o evaluar nuevos objetivos de recuento de clics sobre los mismos pares de titulares.
- Integración de los adaptadores: usar los LoRA publicados por separado (`upworthy-count-objective-qwen3-8b-lora`, `upworthy-suh-kl-qwen3-8b-lora`) junto con su `score.py` para puntuar titulares en un pipeline propio.
- Docencia y revisión por pares: emplear el snapshot anonimizado como material suplementario verificable en un proceso de revisión o en un curso de metodología experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene ficheros de resultados (`results/`) que alimentan las tablas del artículo, pero sus valores no se detallan en la model card.

## Requisitos de hardware

- Inferencia de un LLM: no aplica, el repositorio no contiene pesos.
- Ejecución de la reproducción CPU: no requiere GPU; el script `reproduce_cpu.sh` está diseñado para ejecutarse en CPU.
- Almacenamiento: 0,1 GB para el snapshot completo, incluyendo `data/emb_cache.npz`.
- Para usar los adaptadores LoRA de Qwen3-8B publicados aparte se necesitaría hardware capaz de servir un modelo de 8 000 millones de parámetros; los requisitos concretos no están disponibles en esta información.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada repositorios comparables de código suplementario para el mismo estudio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generación de texto, razonamiento ni tareas de NLP en producción.
- El autor restringe explícitamente el uso a investigación ("Research use only").
- El autor advierte que los clics no equivalen al beneficio del lector; las métricas de clics pueden incentivar titulares engañosos.
- No se incluyen los datos crudos de Upworthy, MIND, MicroLens, KuaiRand ni Open Bandit, ni las respuestas del LLM sobre esos datasets (solo se conservan las de Upworthy en `data/llm_cache_upworthy.jsonl`).
- No se incluyen los adaptadores entrenados sobre MIND ni MicroLens, cuyas licencias reservan la redistribución; los ficheros de resultados de esos datasets solo contienen identificadores de ítem y puntuaciones.
- Los comentarios del código están en coreano y los comandos en `README_en.txt`; los idiomas soportados no se declaran.
- Las licencias son mixtas: MIT para el código, CC BY 4.0 para datos de Upworthy y adaptadores; hay que respetar cada una por separado.
- Riesgo de alucinación y sesgos del modelo subyacente: no evaluables con la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/lark-anon-27/click-count-objective-code
- Adaptador LoRA (objetivo de recuento): https://huggingface.co/lark-anon-27/upworthy-count-objective-qwen3-8b-lora
- Adaptador LoRA (SUH-KL): https://huggingface.co/lark-anon-27/upworthy-suh-kl-qwen3-8b-lora
- Upworthy Research Archive: https://osf.io/jd64p
