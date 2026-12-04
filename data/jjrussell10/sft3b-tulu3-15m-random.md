# jjrussell10/sft3b-tulu3-15M-random

## Resumen

`jjrussell10/sft3b-tulu3-15M-random` es un modelo de lenguaje de tipo decoder-only construido sobre la arquitectura OLMo 2 con aproximadamente 3.500 millones de parametros (3.503.016.192 exactos segun los pesos en safetensors). Lo desarrolla el usuario independiente jjrussell10 y se distribuye como un ajuste fino supervisado (SFT) de su propio modelo base `jjrussell10/pt3b-random`, entrenado sobre una porcion del dataset Tulu 3 (15 millones de ejemplos, segun el nombre del repositorio). El resultado es un modelo conversacional de generacion de texto.

La relevancia de esta publicacion es acotada y de caracter experimental. El nombre del modelo base (`pt3b-random`) sugiere que los pesos de partida son inicializaciones aleatorias, no un modelo preentrenado con corpus real, y el ajuste SFT se ha realizado sobre una fraccion reducida del dataset Tulu 3. Esto lo convierte en un artefacto util para estudiar el comportamiento de pipelines de SFT y de la arquitectura OLMo 2 en condiciones controladas, pero no en un modelo apto para produccion. El repositorio es de acceso restringido (gated), no acumula descargas ni likes y no declara idiomas soportados.

El modelo se publica bajo licencia "other" (no estandar), con pesos en formato safetensors y compatibilidad con la libreria transformers y con endpoints. No se han publicado resultados de benchmarks ni documentacion tecnica adicional en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 (transformer decoder-only) |
| Parametros totales | 3.503.016.192 (~3,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (no estandar, requiere revision) |
| Formato de pesos | safetensors |
| Modelo base | jjrussell10/pt3b-random |
| Tamano del repositorio | 14,0 GB |
| Pipeline | text-generation |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura OLMo 2, una familia de transformers decoder-only desarrollada por el Allen Institute for AI. La etiqueta `olmo2` en Hugging Face confirma la familia arquitectonica, aunque no se detalla en la informacion disponible la configuracion exacta de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones propias de OLMo 2 como la normalizacion post-norm con reordenamiento de RMSNorm o la atencion con QK-Norm.

El entrenamiento consiste en un ajuste fino supervisado sobre el dataset Tulu 3, segun indica el nombre del repositorio (15M ejemplos). El modelo base `jjrussell10/pt3b-random` parece ser una inicializacion con pesos aleatorios de ~3,5 B de parametros, lo que implica que el SFT se aplica sobre una red sin conocimiento previo del lenguaje. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto condicionada por instrucciones, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Formato conversacional multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Dado que el modelo base parece ser una inicializacion aleatoria, no es razonable esperar capacidades linguisticas o de razonamiento fiables pese a las etiquetas del repositorio.

## Casos de uso

- Investigacion de pipelines de SFT: sirve como caso de estudio para analizar como se comporta un ajuste supervisado sobre una inicializacion aleatoria con la arquitectura OLMo 2, comparando curvas de perdida y calidad de generacion frente a modelos preentrenados.
- Pruebas de infraestructura de inferencia: al ser un modelo de 3,5 B en safetensors, permite validar despliegues con transformers o endpoints sin depender de pesos con licencia restrictiva adicional.
- Reproducibilidad de experimentos academicos: el par base + SFT permite reproducir y auditar el proceso de entrenamiento paso a paso, algo util en docencia o en investigacion sobre metodologia de fine-tuning.
- Validacion de formatos conversacionales: util para comprobar como el template de chat de Tulu 3 se aplica sobre un modelo con la arquitectura OLMo 2 y verificar el parseo de turnos.
- Benchmarking de herramientas de cuantizacion: permite medir el impacto de cuantizar un modelo de 3,5 B en distintos formatos (si se generan GGUF a partir de los safetensors) sobre la perplejidad, aunque los resultados no seran extrapolables a modelos preentrenados.
- Analisis de sesgos de inicializacion: estudiar que tipo de sesgos y patrones emergen de un SFT sobre pesos aleatorios, como referencia para discutir el papel del preentrenamiento en la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7 GB solo para pesos (3,5 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: unos 3,5-4 GB de pesos; en 4 bits, unos 2 GB, aunque no se confirman formatos de cuantizacion publicados.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en precision completa; GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti, L4) suficientes con cuantizacion.
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM en FP16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jjrussell10/sft3b-tulu3-15M-random | ~3,5 B | no disponible | other | gated, 0 descargas | SFT sobre base aleatorio |
| OLMo 2 7B (Allen Institute for AI) | ~7 B | 4.096 tokens (referencia de la familia) | Apache 2.0 | publico | Modelo preentrenado completo con datos reales |
| Llama 3.2 3B (Meta) | ~3,2 B | 128 K tokens (referencia) | Llama 3.2 Community License | publico | Modelo preentrenado e instruido |
| Qwen2.5 3B (Alibaba) | ~3,1 B | 32 K tokens (referencia) | Apache 2.0 | publico | Modelo preentrenado e instruido |

Nota: los datos de los modelos comparativos corresponden a sus fichas publicas de referencia; no se dispone de mediciones directas frente a este modelo.

## Limitaciones y advertencias

- El modelo base parece ser una inicializacion aleatoria (`pt3b-random`), por lo que el ajuste SFT no parte de conocimiento linguistico preentrenado; la calidad de generacion sera muy inferior a la de cualquier modelo preentrenado de tamano similar.
- Riesgo elevado de alucinacion y de texto incoherente, incluso mayor que en modelos preentrenados, al no haber adquirido representaciones del lenguaje en una fase previa.
- No se declaran idiomas soportados; no hay garantia de comportamiento correcto en castellano ni en ningun otro idioma.
- Licencia "other" no estandar: es imprescindible revisar los terminos antes de cualquier uso comercial o redistribucion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automatica en pipelines.
- Sin benchmarks publicados ni documentacion de entrenamiento; no es posible verificar el rendimiento real.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No recomendado para produccion, atencion al cliente ni generacion de codigo en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjrussell10/sft3b-tulu3-15M-random
- Modelo base: https://huggingface.co/jjrussell10/pt3b-random
- Dataset Tulu 3 (referencia del nombre): https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Familia OLMo 2 (Allen Institute for AI): https://huggingface.co/allenai/OLMo-2-1124-7B
- Repositorio OLMo en GitHub: https://github.com/allenai/OLMo
