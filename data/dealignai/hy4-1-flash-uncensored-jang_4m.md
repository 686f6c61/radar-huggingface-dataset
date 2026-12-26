# dealignai/Hy4.1-flash-UNCENSORED-JANG_4M

## Resumen

Hy4.1-flash-UNCENSORED-JANG_4M es una cuantizacion mixta calibrada de precision variable (perfil JANG v2 `JANG_4M`) del modelo multimodal Hy4.1-flash-UNCENSORED de lyber-ai, publicada por dealignai. El modelo resuelve el problema de ejecutar un modelo MoE de gran tamano con vision, decodificacion especulativa y tablas Engram de gran volumen en hardware de consumo: 128 GB de Apple Silicon o GPUs CUDA, manteniendo las tablas Engram (118,02 GiB en BF16) exclusivamente en SSD y 89,60 GiB residentes en GPU.

La arquitectura combina un transformer MoE con atencion MLA (42 capas), codificador de vision ViT de 27 capas, tablas Engram externas, indexadores comprimidos DSA y un modulo de decodificacion especulativa inline DFly2.1 de 5 capas. El modelo base esta orientado a razonamiento multimodal, generacion de codigo, uso de herramientas y agentes, con un perfil "uncensored" que reduce las restricciones de rechazo del modelo original.

Es relevante ahora porque demuestra una estrategia de despliegue hibrida RAM/SSD para modelos MoE de muy gran tamano, con una tasa efectiva residente de 4,91 bits por peso, en un momento en el que la memoria de GPU es el cuello de botella principal para servir modelos multimodales y de razonamiento de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA (42 capas), ViT de 27 capas, tablas Engram, indexadores DSA y modulo especulativo DFly2.1 (5 capas) |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible (arquitectura MoE, cifra no publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | JANG v2 `JANG_4M` (pesos en formato `jang_affine`): BF16/FP32 sin perdida, 8 bits calibrado `g64`, 6 bits `g64` y 4 bits `g32`/`g64` para expertos enrutados; GPTQ aplicado con calibracion Hessiana; bitrate residente efectivo de 4,91 bpw |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Other (con `license_link` al fichero LICENSE del repositorio) |
| Formato de pesos | Safetensors (formato `jang_affine`), libreria MLX; 49 shards APFS alineados a 16 KiB (`model-00001..00004` para Engram en SSD y `00005..00049` residentes) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada del checkpoint `lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4`, que a su vez procede de Hy4.1-flash. La arquitectura es un transformer MoE con atencion multicabecera latente (MLA) en 42 capas, expertos compartidos y expertos enrutados almacenados en proyecciones 3D apiladas (`experts.gate_up_proj` y `experts.down_proj`). Incluye un codificador de vision ViT de 27 capas con secciones `vit.embeddings`, `vit.perceive` y `vit.layers`, que permite procesado de texto, imagen y video. Se anaden tablas Engram de 118,02 GiB en BF16, mantenidas en SSD con 0 GiB de RAM residente, y un modulo de decodificacion especulativa inline DFly2.1 de 5 capas con `mtp_fusion`, `confidence_head` y `logit_correction`. La model card menciona tambien un bloque de "4-stream iHC" y routers MoE entre las secciones conservadas en BF16/FP32.

El proceso de cuantizacion aplica precision variable selectiva: `lm_head`, la MLP densa de la capa 0, las cuatro tablas Engram y sus proyecciones, los indexadores comprimidos DSA, los routers MoE, el bloque iHC, parte de las capas ViT y las cabezas del modulo especulativo se conservan en BF16/FP32 sin perdida. Todas las capas de atencion MLA, los expertos compartidos, las proyecciones latentes, `embed_tokens`, las capas ViT de atencion y up-projection y las capas de atencion y MLP de DFly2.1 se cuantizan a 8 bits calibrados (`g64`). Los expertos enrutados usan 6 bits (`g64`) en las capas de borde (L01, L02, L40, L41), 4 bits (`g32`) en las capas cercanas al borde (L03, L04, L38, L39) y 4 bits (`g64`) en el bloque central (L05..L37). La calibracion combina GPTQ con informacion de Hessian sobre trazas de codigo multilingue, agentes SWE, operaciones de terminal, revision de codigo de seguridad, escritura creativa, modos de razonamiento dual (`reasoning_effort:high` y `no_think`) e imagenes reales. No se dispone de datos sobre el volumen ni la composicion del dataset de preentrenamiento original, ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo normal y en modo extendido de razonamiento (`reasoning_effort:high` frente a `no_think`).
- Procesado multimodal de imagen y video mediante el codificador ViT de 27 capas (pipeline `image-text-to-text`).
- Uso de herramientas y llamadas a funciones (tool calling), segun las etiquetas del modelo.
- Flujos de agente y razonamiento multietapa, con trazas calibradas para tareas de agentes SWE.
- Generacion y revision de codigo, operaciones de terminal/CLI y revision de seguridad de codigo, con calibracion especifica en el proceso de cuantizacion.
- Soporte multilingue con enfasis en ingles y chino.
- Decodificacion especulativa integrada (DFly2.1) para acelerar la generacion.
- Comportamiento "uncensored" que reduce los rechazos en peticiones sensibles.
- Acceso a memoria externa mediante tablas Engram ubicadas en SSD.

## Casos de uso

- **Asistente de codigo en local en Apple Silicon**: el modelo puede ejecutarse en un Mac de 128 GB con el runtime `trex` y Metal, manteniendo las tablas Engram en SSD. Es adecuado para entornos de desarrollo sin acceso a la nube o con requisitos de privacidad sobre el codigo.
- **Agente de operaciones de terminal y CLI**: la cuantizacion se ha calibrado con trazas de terminal y CLI, por lo que puede orientarse a tareas de automatizacion de comandos, diagnostico y remediacion, con soporte de tool calling para invocar herramientas.
- **Revision de codigo y analisis de seguridad**: el proceso de calibracion incluye revision de seguridad de codigo, de modo que el modelo puede usarse como primera pasada de deteccion de patrones inseguros en commits o pull requests, integrado en pipelines de CI.
- **Agentes SWE sobre repositorios**: el soporte de razonamiento multietapa y de tool calling permite construir agentes que planifican cambios, aplican parches y verifican tests, siempre reservando el computo a hardware con capacidad suficiente para 89,60 GiB residentes.
- **Analisis de imagenes y video con razonamiento**: el codificador ViT permite describir, resumir o razonar sobre contenido visual; la combinacion con modo de razonamiento extendido es util para tareas de inspeccion tecnica de capturas o fotogramas.
- **Generacion creativa sin filtros restrictivos**: el perfil "uncensored" elimina gran parte de los rechazos, lo que puede interesar en escritura de ficcion o guiones con tematicas adultas, siempre respetando la normativa aplicable.
- **Estaciones de trabajo de investigacion con GPU CUDA**: la model card indica soporte previsto para `janght-cuda` y `vmlx`, lo que permitiria usarlo en servidores CUDA con VRAM suficiente, aunque no se especifica la disponibilidad al momento de la ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM residente estimada: 89,60 GiB (96,21 GB) en GPU, mas 118,02 GiB en SSD para las tablas Engram (0 GiB en RAM); tamano total del repositorio de 222,8 GB.
- Recomendado: Apple Silicon con 128 GB de memoria unificada (el modelo esta disenado expresamente para Macs de 128 GB); GPUs CUDA de gama alta con al menos 96 GB de VRAM (H100 80 GB no seria suficiente para la parte residente; se requiere A100/H100 de 80 GB en configuraciones multiples o GPU con >=96 GB).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB), por el volumen de pesos residentes.
- Runtime nativo: `trex` en Apple Silicon Metal, con aceleracion INT8 NAX en M5 Max y Engram en SSD. La model card indica que `janght-cuda` y `vmlx` estaran disponibles en unas 24 horas. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modulo DFly2.1 de decodificacion especulativa se disena para reducir la latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-UNCENSORED-JANG_4M (este) | No disponible (MoE) | No disponible | Sin benchmarks publicados | Other | Hugging Face, runtime `trex` |
| lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4 (base) | No disponible | No disponible | Sin datos en la informacion | No disponible | Hugging Face |
| Hy4.1-flash | No disponible | No disponible | Sin datos en la informacion | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas de otros autores; los datos de parametros, contexto y benchmarks no estan publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El perfil "uncensored" reduce los rechazos por contenido sensible, lo que implica riesgo de generar contenido inapropiado o danino; no resulta adecuado para despliegues cara al publico sin filtrado adicional.
- Riesgo de alucinacion propio de modelos de lenguaje y de razonamiento, agravado por la cuantizacion a 4 bits en el bloque central de expertos enrutados; este efecto puede ser mayor en tareas especializadas que no estaban cubiertas por la calibracion.
- La cuantizacion es mixta y selectiva; la precision efectiva varia por capa, por lo que los resultados no son equivalentes al modelo en BF16.
- La licencia es "other" con enlace al fichero LICENSE del repositorio; no se especifican los terminos de uso comercial en la informacion disponible. El autor solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar del modelo.
- El soporte CUDA es solo un anuncio ("on the way within 24 hours"); en el momento de la ficha, el despliegue depende de `trex` en Apple Silicon.
- Los idiomas documentados son ingles y chino, con etiqueta generica "multilingual"; no hay evaluacion publicada de calidad en otros idiomas.
- No se conocen los parametros totales ni activos, ni la longitud de contexto, lo que dificulta el dimensionamiento en produccion.
- El modelo depende de almacenamiento SSD con los shards Engram; el rendimiento puede degradarse si el SSD es lento o si no se ejecuta con la opcion `--ngram-tables ssd`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de calidad ni de estabilidad en uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/Hy4.1-flash-UNCENSORED-JANG_4M
- Modelo base: https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4
- Organizacion del autor: https://huggingface.co/dealignai
- Perfil en X del autor: https://x.com/dealignai
