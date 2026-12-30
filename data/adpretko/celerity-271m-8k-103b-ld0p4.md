# adpretko/celerity-271m-8k-103b-ld0p4

## Resumen

Celerity 271M 8K es un punto de control (checkpoint) experimental del modelo Celerity de 271 millones de parámetros, publicado en Hugging Face por el usuario adpretko. La denominación `8k` indica una longitud máxima de secuencia de 8K tokens (lo que sugiere ventana de contexto de hasta 8192 tokens), mientras que `103b` hace referencia a un conjunto de datos de entrenamiento de 103 mil millones de tokens. El experimento se identifica en la model card como `cp_271_msl8k_103b/ld_0.4_cbcore2.6.0`.

El repositorio corresponde a un checkpoint de investigación (`checkpoint_13773.mdl`) convertido a bfloat16 para su uso en inferencia. Se trata de un modelo de arquitectura personalizada, dado que requiere `trust_remote_code=True` para cargarse, y se enmarca en la categoría de modelos lingüísticos pequeños (sub-1B) entrenados desde cero. La fecha de creación es el 30 de diciembre de 2026.

El interés de esta ficha radica en que documenta un experimento reproducible sobre escalado de longitud de contexto y número de tokens de entrenamiento en un modelo compacto. No obstante, la información pública disponible es mínima: no hay licencia declarada, ni idiomas confirmados, ni benchmarks, ni pipeline definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado (carga con `trust_remote_code=True`; detalles internos no disponibles) |
| Parametros totales | 271 millones (según nomenclatura del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (según nomenclatura `8k`; valor exacto no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos convertidos a bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (`custom_code`) convertidos a bfloat16; tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento

La model card es muy escueta. Indica que se trata del experimento `cp_271_msl8k_103b/ld_0.4_cbcore2.6.0`, donde `271` corresponde al tamaño de 271M parámetros, `msl8k` a una longitud máxima de secuencia de 8K y `103b` a los 103 mil millones de tokens de entrenamiento. Se especifica que durante el entrenamiento se empleó `LD 0.4` y que los valores de ILD denotan probabilidades máximas de dropout. No se documenta la arquitectura interna (tipos de atención, capas, cabezas), la composición del dataset, si hubo ajuste por RLHF o DPO, ni innovaciones técnicas concretas más allá de la referencia a `cbcore2.6.0` y al dropout.

El checkpoint final corresponde a `checkpoint_13773.mdl` y se convirtió a bfloat16 para inferencia con la revisión del convertidor `0e3d5d375695293479df9d2a3717f05f71a345b4`. La model card remite a `training_provenance.json` para obtener más detalles, aunque dicho archivo no se ha incluido en la información proporcionada. Por todo ello, los datos de entrenamiento que no aparecen aquí deben considerarse no disponibles.

## Capacidades

- Generación de texto autorregresiva (modelo de lenguaje causal), asumida por su naturaleza de LLM; no se detallan tareas concretas.
- Capacidad de procesar secuencias de hasta 8K tokens, según la nomenclatura del experimento.
- Carga mediante código personalizado (`trust_remote_code=True`), con `model.eval()` recomendado para inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas sin especificar).
- Capacidades especiales (modo pensamiento, visión, audio): no constan.

## Casos de uso

- **Investigación en escalado de contexto**: el modelo sirve como punto de control para estudiar el efecto de secuencias de 8K frente a ventanas más cortas en un modelo de 271M parámetros, dentro de la línea de experimentos `cp_271_msl8k_103b`.
- **Estudios de leyes de escalado de datos (data scaling)**: al estar entrenado con 103B tokens para solo 271M de parámetros (ratio de aproximadamente 380 tokens por parámetro, muy por encima del clásico 20:1), puede emplearse para medir el retorno marginal de entrenar modelos pequeños con enormes volúmenes de datos.
- **Evaluación de regularización por dropout (LD/ILD)**: el experimento declara `LD 0.4` e ILD como probabilidades máximas de dropout, por lo que es útil para reproducir y comparar configuraciones de regularización en modelos compactos.
- **Prototipado de inferencia local en GPU de gama media**: con 271M parámetros y pesos bfloat16 (0,5 GB de repositorio), cabe holgadamente en GPUs de consumo, lo que permite experimentar con la carga vía `trust_remote_code` antes de escalar a modelos mayores.
- **Pruebas de pipelines de conversión de checkpoints**: el repo documenta la conversión desde `checkpoint_13773.mdl` a bfloat16 con una revisión de convertidor concreta, lo que lo hace útil como caso de prueba reproducible de cadenas de conversión de pesos.
- **Ablaciones de longitud de secuencia**: la nomenclatura `msl8k` permite usarlo como brazo experimental en comparaciones controladas de modelos con diferentes `msl`, manteniendo el resto de condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,55 GB para los pesos (271M × 2 bytes) más la caché KV y los activos por léxico espaciado; en la práctica, cabe en cualquier GPU con 2 GB o más en la configuración no cuantizada.
- Cuantización a 8 bits (int8): en torno a 0,3 GB de pesos; a 4 bits (int4): en torno a 0,15 GB, ambas estimaciones aproximadas al no estar soportada oficialmente la cuantización en la documentación disponible.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060/4060/4090, A10, A100, H100; también es viable en CPU y en placas con NPU si el código personalizado lo permite.
- Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no disponible; el repo usa `custom_code`, por lo que la integración en estos motores no está garantizada sin conversión adicional a formatos estándar (GGUF, safetensors estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Celerity 271M 8K (este) | 271M | 8K (según nomenclatura) | No disponible | Hugging Face, código personalizado | No disponible |
| SmolLM2-135M | 135M | 8K | Apache 2.0 (Según publicación) | Hugging Face, transformers estándar | Benchmarks públicos |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 (Según publicación) | Hugging Face, transformers estándar | Benchmarks públicos |
| Pythia-410M | 410M | 2K | Apache 2.0 (Según publicación) | Hugging Face, transformers estándar | Benchmarks públicos |

Nota: los datos de los modelos comparables proceden de conocimiento general de la familia; no se han verificado en la información de búsqueda proporcionada. La principal desventaja del modelo evaluado frente a los comparables es la ausencia de licencia declarada, de idiomas especificados y de benchmarks públicos.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse permiso de uso comercial ni de redistribución; cualquier uso en producción debe consultarse previamente con el autor.
- Ausencia total de benchmarks públicos, lo que impide estimar su calidad real frente a modelos equivalentes.
- Idiomas soportados no declarados: no se puede garantizar su rendimiento en castellano ni en otros idiomas distintos del inglés.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor al cargar el modelo; es un riesgo de seguridad en entornos de producción.
- Tamaño muy reducido (271M parámetros): riesgo elevado de alucinaciones en conocimiento factual y baja fiabilidad en tareas de razonamiento complejo o matemático.
- Ciégos y sesgos: al no existir ficha de uso responsable, dataset documentado ni filtros declarados, son desconocidos.
- Longitud de contexto de 8K basada en la nomenclatura del experimento, sin confirmación explícita en la model card.
- El repositorio tiene un tamaño de 0,5 GB y el checkpoint final es `checkpoint_13773.mdl`; no se detalla si existe tokenizador o configuración estándar, por lo que la portabilidad a motores de inferencia es incierta.
- Publicado con 0 descargas y 0 likes en el momento de la consulta: no existe validación de la comunidad ni historial de depreciación.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p4
- Model card (README del repositorio): https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p4/blob/main/README.md
- Referencia interna citada en la model card: `training_provenance.json` (no se ha facilitado URL directa)
- No se han encontrado paper, blog, repositorio de código ni demo asociados en la información disponible.
