# domain-specific-clts/l1b-code-fft-40m-ck15m-forge-fp32

## Resumen

Este repositorio contiene un checkpoint de un transcoder entre capas (cross-layer transcoder, CLT) entrenado sobre el modelo base `meta-llama/Llama-3.2-1B` mediante fine-tuning completo (full fine-tune) sobre datos de codigo, tras 15 000 576 tokens de entrenamiento. Lo publica la organizacion `domain-specific-clts` y se distribuye como cuatro shards de pesos en formato safetensors junto con un fichero de configuracion `clt_cfg.json`. No es un modelo de lenguaje generativo al uso, sino un artefacto de interpretabilidad: un transcoder que aproxima el comportamiento de las capas del transformer subyacente para analizar circuitos internos.

El checkpoint se almacena en precision FP32, con encoder, decoder, sesgos y umbrales de log almacenados en ese formato, aunque la configuracion original registra `bfloat16` como dtype de computo. No incluye estado del optimizador. El tamano del repositorio es de 40,8 GB, lo que refleja el coste de mantener los pesos en FP32 frente a la variante de exportacion para evaluacion en `circuit-tracer`.

Es relevante ahora porque los transcoders entre capas son una herramienta emergente para interpretabilidad mecanicista de modelos abiertos, y este repositorio documenta un caso concreto de especializacion de dominio (codigo) sobre un modelo pequeno de 1B parametros, lo que facilita experimentos reproducibles en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre `meta-llama/Llama-3.2-1B` |
| Parametros totales | no disponible (el modelo base tiene 1B; el CLT no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se almacenan en FP32 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`rank*_clt_weights.safetensors`, cuatro shards) + `clt_cfg.json` |
| Dtype de computo | bfloat16 (segun configuracion original); pesos en FP32 |
| Tokens de entrenamiento | 15 000 576 |
| Estado del optimizador | ausente |

## Arquitectura y entrenamiento

El artefacto es un transcoder entre capas (CLT) entrenado con fine-tuning completo sobre `meta-llama/Llama-3.2-1B`, un transformer decoder-only de 1B parametros. Un CLT aprende a aproximar las activaciones de salida de las capas del modelo base a partir de las activaciones de entrada, descomponiendo la representacion en caracteristicas interpretables. El checkpoint se ha especializado en datos de codigo durante 15 000 576 tokens, y se almacena en cuatro shards safetensors con encoder, decoder, sesgos y umbrales de log en FP32.

La configuracion original registra `bfloat16` como dtype de computo, pero los pesos se han persistido en FP32, lo que explica el tamano de 40,8 GB del repositorio. No se documentan en la informacion disponible la composicion del dataset de codigo, el esquema de optimizacion, ni si hubo tecnicas adicionales como RLHF o DPO (en un CLT no son habituales). Para evaluar el checkpoint en `circuit-tracer` debe usarse la exportacion correspondiente publicada en el mismo autor.

## Capacidades

- Interpretabilidad mecanicista: aproxima el comportamiento interno de `meta-llama/Llama-3.2-1B` para analizar circuitos y caracteristicas.
- Especializacion en dominio de codigo: entrenado sobre 15 000 576 tokens de codigo, por lo que las caracteristicas aprendidas reflejan ese dominio.
- Evaluacion en `circuit-tracer`: el checkpoint esta pensado para cargarse en esa herramienta mediante la exportacion asociada.
- No es un modelo generativo: no produce texto, codigo ni respuestas por si mismo.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de circuitos en modelos abiertos: cargar el CLT en `circuit-tracer` para identificar que caracteristicas de `Llama-3.2-1B` se activan ante tokens de codigo y como se combinan entre capas.
- Estudio de especializacion de dominio: comparar este checkpoint (entrenado sobre codigo) con la exportacion base para medir que caracteristicas cambian tras el fine-tune sobre 15 000 576 tokens.
- Investigacion de interpretabilidad reproducible: al partir de un modelo de 1B parametros, permite replicar experimentos de transcoders entre capas en hardware de una sola GPU.
- Auditoria de comportamiento en codigo: inspeccionar que representaciones internas se asocian a construcciones de codigo concretas (bucles, llamadas a funciones, errores) para entender fallos del modelo base.
- Docencia y formacion: usar el checkpoint como ejemplo practico de CLT y de evaluacion con `circuit-tracer` en cursos de interpretabilidad.
- Desarrollo de herramientas de interpretabilidad: integrar los pesos FP32 como referencia para validar implementaciones propias de transcoders entre capas frente a la exportacion oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 40,8 GB en FP32; cargar los cuatro shards completos requiere al menos esa cantidad de memoria, mas el modelo base `Llama-3.2-1B` (unos 2 GB en bfloat16) si se evalua junto a el.
- GPU recomendadas: A100 80 GB o H100 80 GB para cargar el checkpoint FP32 completo; en GPUs de 24 GB (RTX 4090) no cabe en FP32 sin conversiones o carga parcial.
- Cabe en consumer GPU: no en FP32 completo; requeriria conversion a bfloat16 o fp16 (reduciendo a unos 20 GB) o carga por shards, lo que sigue superando 24 GB en la mayoria de casos.
- Opciones de despliegue: carga directa con `safetensors` y evaluacion en `circuit-tracer`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `l1b-code-fft-40m-ck15m-forge-fp32` (este) | Llama-3.2-1B | no disponible | no disponible | no disponible | safetensors FP32 (4 shards) |
| `l1b-code-fft-40m-ck15m` (exportacion del autor) | Llama-3.2-1B | no disponible | no disponible | no disponible | no disponible |
| CLT sobre Llama-3.2-1B sin fine-tune de dominio | Llama-3.2-1B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de rendimiento ni de otros CLT comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generacion de texto o codigo, solo para analisis de interpretabilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base `meta-llama/Llama-3.2-1B` y la del propio repositorio.
- El checkpoint esta en FP32 (40,8 GB), lo que dificulta su carga en GPUs de consumo sin conversion previa.
- Requiere descargar conjuntamente `clt_cfg.json` y los cuatro `rank*_clt_weights.safetensors`; una carga parcial produce un CLT inconsistente.
- No incluye estado del optimizador, por lo que no es reanudable para entrenamiento sin reinicializarlo.
- La especializacion en codigo implica que las caracteristicas aprendidas pueden no transferirse a otros dominios.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma; al no ser generativo, estos riesgos aplican al modelo base con el que se use, no al CLT en si.
- Para evaluacion en `circuit-tracer` debe usarse la exportacion `l1b-code-fft-40m-ck15m`, no estos pesos FP32 directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/domain-specific-clts/l1b-code-fft-40m-ck15m-forge-fp32
- Exportacion para evaluacion en `circuit-tracer`: https://huggingface.co/domain-specific-clts/l1b-code-fft-40m-ck15m
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
