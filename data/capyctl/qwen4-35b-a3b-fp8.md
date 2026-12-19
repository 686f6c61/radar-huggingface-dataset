# capyctl/Qwen4-35B-A3B-FP8

## Resumen

`capyctl/Qwen4-35B-A3B-FP8` es un reempaquetado de compatibilidad del modelo `Qwen/Qwen4-35B-A3B-FP8` de Qwen (Alibaba), publicado por el usuario capyctl. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35 000 millones de parametros nominales y unos 3 000 millones activos por token (segun la nomenclatura A3B), distribuido en cuantizacion FP8. El repositorio contiene 33 shards de safetensors con un total de 56 823 261 843 parametros en los metadatos del Hub y un tamano de 60,2 GB.

El objetivo del reempaquetado no es alterar los pesos, sino hacer que el modelo cargue en versiones estandar de vLLM 0.35.0 y SGLang 1.0.0 sin necesidad de `trust_remote_code`. Para ello se renombran los campos `model_type` y `architectures` en `config.json` y se promocionan los ficheros de tokenizer de la carpeta `tokenizer-compat/` del repositorio original a la raiz, eliminando los ficheros `.py` personalizados.

Es relevante porque permite desplegar un modelo MoE de ultima generacion con cuantizacion FP8 en infraestructura de inferencia estandar sin ejecutar codigo remoto, lo que simplifica auditorias de seguridad y despliegues en produccion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con torre de vision (vision_config) y torre de texto (text_config) |
| Parametros totales | 56 823 261 843 (metadatos del Hub); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3 000 millones (segun nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en FP8); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con dos componentes diferenciados en la configuracion: `text_config` (model_type `qwen4_exp_text` tras el renombrado) y `vision_config` (`qwen4_exp_vision`), lo que indica que la familia Qwen4 incorpora capacidad multimodal. La clase de arquitectura registrada en el reempaquetado es `Qwen4ExpForConditionalGeneration`, correspondiente a un modelo generativo condicional con soporte de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El unico cambio respecto al modelo original es de configuracion y tokenizer: los pesos son una copia byte a byte de los 33 shards originales, sin modificaciones.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con activacion dispersa (aproximadamente 3B parametros activos de 35B nominales).
- Capacidad multimodal: la presencia de `vision_config` sugiere soporte de entrada de imagenes, aunque no se detallan las tareas concretas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Compatibilidad de despliegue: carga nativa en vLLM 0.35.0 y SGLang 1.0.0 sin `trust_remote_code`.

## Casos de uso

- Despliegue en produccion con vLLM 0.35.0: el reempaquetado elimina la necesidad de `trust_remote_code`, por lo que puede integrarse en pipelines de inferencia que exigen ejecucion de codigo remoto deshabilitada. Es adecuado porque la configuracion coincide con el registro nativo del motor.
- Servicio de inferencia con SGLang 1.0.0: la misma ventaja aplica a SGLang, permitiendo servir el modelo con su runtime estandar y aprovechar el batching continuo del motor.
- Auditoria de seguridad en entornos corporativos: al no incluir ficheros `.py` personalizados, el repositorio es mas facil de revisar y aprobar en procesos de compliance que el original con codigo remoto.
- Evaluacion comparativa de modelos MoE FP8: con 60,2 GB de pesos en FP8 y 33 shards, el modelo puede usarse como referencia en estudios de rendimiento de arquitecturas MoE cuantizadas frente a alternativas densas.
- Inferencia multimodal en entornos con GPU de memoria amplia: la presencia de torre de vision permite aplicaciones de comprension de imagen y texto, aunque las tareas concretas no estan documentadas.
- Reproducibilidad de experimentos: al fijar la revision `96ea0a8503cae69ab63ba4710bce595e50d2998e` del modelo original, el repo permite reproducir exactamente el mismo conjunto de pesos en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 60,2 GB en FP8, por lo que se necesita al menos una GPU con 80 GB de memoria (A100 80GB, H100 80GB) o varias GPU en paralelo. Con cuantizacion adicional a 4 bits (no incluida en este repo) el requisito bajaria a unos 30-35 GB, pero no se documenta esa variante.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 48 GB sin cuantizacion adicional no disponible en este repositorio.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 son los motores soportados explicitamente. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion posible es con el modelo original `Qwen/Qwen4-35B-A3B-FP8`, del que este repositorio es una copia byte a byte de pesos con cambios de configuracion y tokenizer.

| Modelo | Parametros | Contexto | Licencia | Despliegue sin codigo remoto |
|---|---|---|---|---|
| capyctl/Qwen4-35B-A3B-FP8 | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | Si (vLLM 0.35.0, SGLang 1.0.0) |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | No documentado (requiere `trust_remote_code` segun el reempaquetado) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveat de produccion: el reempaquetado depende de que los nombres de `model_type` y `architectures` coincidan con el registro interno de vLLM 0.35.0 y SGLang 1.0.0; versiones distintas de estos motores pueden no reconocer el modelo.
- El repositorio tiene solo 37 descargas y 0 likes, por lo que no hay validacion comunitaria amplia del reempaquetado.
- No se documenta soporte de cuantizaciones alternativas (GGUF, AWQ, GPTQ) en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/capyctl/Qwen4-35B-A3B-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revision fijada del modelo original: `96ea0a8503cae69ab63ba4710bce595e50d2998e`
