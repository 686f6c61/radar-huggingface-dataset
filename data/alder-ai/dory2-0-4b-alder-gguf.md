# alder-ai/Dory2.0-4B-Alder-GGUF

## Resumen

Dory2.0-4B-Alder-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B (referencia original en BF16), redistribuida por el usuario alder-ai. El modelo original lo desarrolla NVIDIA Corporation a traves de Nemotron Labs y cuenta con 4.116.202.816 parametros (aproximadamente 4.100 millones), lo que lo situa en la categoria de modelos pequenos de uso local. La cuantizacion se ha realizado especificamente para inferencia local en Apple Silicon con el runtime Alder, empleando los esquemas de cuantizacion ALDER_PV2 y VPTQ2D.

La relevancia de esta publicacion radica en que ofrece pesos GGUF ya preparados para ejecuciones en hardware de consumo con memoria unificada, manteniendo la licencia permisiva OpenMDW-1.1 del modelo upstream. El repositorio ocupa 1,5 GB, lo que corresponde a una cuantizacion agresiva respecto a los ~8 GB que ocuparia el BF16 original. El modelo esta etiquetado como conversacional y es compatible con endpoints estandar, aunque la model card no detalla arquitectura, contexto, idiomas ni datos de entrenamiento.

Se trata de una publicacion reciente (creada el 26 de diciembre de 2026, actualizada el 28 de diciembre de 2026) con 99 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de NVIDIA-Nemotron-Labs-Dory2.0-4B; no se detalla en la informacion disponible) |
| Parametros totales | 4.116.202.816 (~4,1 B) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ALDER_PV2 y VPTQ2D (formatos GGUF cuantizados por Alder) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW-1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | GGUF |

Datos adicionales del Hub: tamano del repositorio 1,5 GB; modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`; etiquetas `gguf`, `alder`, `nvidia`, `nemotron-labs`, `dory`, `endpoints_compatible`, `region:us`, `conversational`.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones de embedding ni funcion de activacion). Lo unico conocido es que se trata de una cuantizacion GGUF de un modelo de 4,1 B parametros originalmente distribuido en BF16 por NVIDIA Nemotron Labs, y que esa cuantizacion emplea dos esquemas propietarios o especificos del runtime Alder llamados ALDER_PV2 y VPTQ2D.

Tampoco se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card de esta publicacion se limita a la atribucion, la licencia y la descripcion del proceso de cuantizacion. Para obtener datos de arquitectura y entrenamiento habria que consultar la model card del modelo base en NVIDIA.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints estandar (`endpoints_compatible`), lo que permite integracion con APIs de inferencia que consumen GGUF.
- Ejecucion local en Apple Silicon mediante el runtime Alder.
- Modelo base generico de NVIDIA Nemotron Labs Dory 2.0 de 4 B parametros; las capacidades especificas (codigo, matematicas, razonamiento, tool calling, agentes, vision, modo de razonamiento con etiquetas think) no se detallan en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local en portatiles y equipos Apple Silicon: con cuantizacion GGUF de 1,5 GB, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con chip M-series, permitiendo ejecutar un modelo conversacional de 4 B sin GPU dedicada ni conexion a la nube.
- Prototipado rapido y entornos sin internet: al ser un archivo GGUF autocontenido, sirve para desarrollo offline en portatiles, entornos air-gapped o demos en ferias donde no hay conectividad.
- Asistentes conversacionales ligeros en aplicaciones de escritorio: la etiqueta `conversational` y su tamano reducido lo hacen adecuado para integrar un chatbot basico en herramientas locales sin costes recurrentes de API.
- Evaluacion comparativa de cuantizaciones: el repositorio publica dos esquemas (ALDER_PV2 y VPTQ2D) frente al BF16 de NVIDIA, lo que permite medir degradacion de calidad versus ahorro de memoria en estudios de cuantizacion.
- Pruebas de pipelines con endpoints compatibles: al marcarse como `endpoints_compatible`, puede cargarse en servidores de inferencia que exponen una API compatible con OpenAI para pruebas de integracion.
- Uso educativo y de investigacion en entornos de recursos limitados: 4,1 B parametros en ~1,5 GB es util para experimentos de fine-tuning o prompting en laboratorios academicos con presupuesto de hardware reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB de pesos en disco/memoria para la cuantizacion publicada, mas las reservas del runtime y el espacio para la KV cache (variable segun la longitud de contexto efectiva, no disponible).
- Orientado por el autor a inferencia local en Apple Silicon con el runtime Alder, aprovechando la memoria unificada de los chips M-series.
- En GPU NVIDIA: compatible con servidores GGUF genericos como llama.cpp o vLLM (si soporta GGUF); al ser cuantizacion propietaria de Alder (ALDER_PV2, VPTQ2D), la ejecucion fuera de Alder puede no ser posible sin conversion previa, dato no confirmado en la documentacion.
- Cabe en GPU de consumo: por tamano (~1,5 GB) deberia caber en cualquier GPU con 4 GB o mas de VRAM, aunque no se publican requisitos oficiales.
- Opciones de despliegue: runtime Alder (oficial segun la model card), potencialmente otras herramientas GGUF si los esquemas de cuantizacion son estandar, aunque los nombres ALDER_PV2 y VPTQ2D sugieren formatos especificos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-Alder-GGUF | ~4,1 B | no disponible | OpenMDW-1.1 | GGUF (ALDER_PV2 / VPTQ2D) | Cuantizado para Alder / Apple Silicon |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4,1 B | no disponible | OpenMDW-1.1 | BF16 | Modelo base original de NVIDIA |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | ~4,1 B | no disponible | OpenMDW-1.1 | GGUF | Version oficial GGUF de NVIDIA |

No se dispone de benchmarks que permitan comparar el rendimiento real con modelos similares de otras familias (Llama, Qwen, Gemma de ~4 B), por lo que la comparativa se limita a las variantes del propio modelo Dory 2.0.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no documentado; al ser un modelo de 4 B, es esperable una capacidad de razonamiento limitada, aunque no hay datos cuantitativos.
- Longitud de contexto e idiomas soportados no publicados; conviene verificarlos antes de usarlo en produccion con prompts longos o idiomas distintos del mayoritario del entrenamiento.
- La cuantizacion propietaria (ALDER_PV2, VPTQ2D) puede implicar perdida de calidad respecto al BF16 original; no hay evaluaciones publicadas que la cuantifiquen.
- Compatibilidad de herramientas: el formato parece especifico de Alder; no es seguro que sea cargable por llama.cpp estandar, Ollama o vLLM sin soporte explicito para esos esquemas.
- Licencia OpenMDW-1.1: es una licencia permisiva, pero conviene revisar sus terminos exactos para usos comerciales (en https://openmdw.ai/license/1-1/).
- Publicacion con bajo numero de descargas (99) y 0 likes en el momento de redactar; no cuenta con validacion de la comunidad.
- El modelo no incluye informacion de seguridad ni mitigaciones documentadas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alder-ai/Dory2.0-4B-Alder-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
