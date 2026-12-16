# bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_9382092d

## Resumen

NovoMolGen_qwen3_157m_safe_atomwise_9382092d es un punto de control preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo generativo de moleculas basado en la arquitectura Qwen3 (transformer causal) con 158.240.256 parametros, orientado a la generacion de texto en el dominio de la quimica y, mas concretamente, a la generacion molecular atomo a atomo ("atomwise") bajo la variante "safe".

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que impone una escala de lectura de logits concreta (logit_mult = 384 / d_model = 0,5 para este checkpoint con d_model = 768). Es relevante ahora porque demuestra la aplicacion de tecnicas de escalado muP a modelos de dominio cientifico de tamano medio (157M), un nicho donde los LLM genericos no ofrecen representaciones quimicas fiables y donde los modelos especializados con licencia permisiva (Apache 2.0) son escasos.

La ficha se elabora a partir de los metadatos del Hub y de la model card disponible; no hay informacion publicada sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion BF16/FP16 presumible pero no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Parametrizacion | muP (d_base = 384, logit_mult = 0,5) |
| Tamano del repositorio | 6,3 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer causal de la familia Qwen3 con 158,2 millones de parametros y anchura d_model = 768. El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que requiere aplicar un multiplicador de lectura de logits de 384 / d_model = 0,5. Este detalle es critico: si se carga el modelo directamente con `AutoModelForCausalLM` sin aplicar el factor muP, la temperatura efectiva de muestreo sera incorrecta. El autor recomienda cargar siempre mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

La variante se denomina "safe_atomwise", lo que sugiere un entrenamiento orientado a la generacion de moleculas atomo a atomo con algun mecanismo de seguridad quimica (validez o restricciones estructurales), aunque la model card no detalla el procedimiento de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo ajuste por RLHF o DPO. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico y generacion de moleculas en representacion atomo a atomo ("atomwise").
- Modelo de lenguaje causal apto para completar secuencias de tokens quimicos.
- Variante etiquetada como "safe", orientada a reducir salidas invalidas o no seguras en generacion molecular (mecanismo exacto no documentado).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear estructuras atomo a atomo como punto de partida para cribado virtual, aprovechando su especializacion quimica y su licencia Apache 2.0 para uso comercial.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo de 157M parametros, puede ejecutarse en GPU de consumo para generar grandes lotes de moleculas y filtrarlas por propiedades antes de pasar a simulacion o sintesis.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de actividad.
- Integracion en pipelines de quimica computacional: el checkpoint se carga con `load_novomolgen` y puede envolverse en un servicio de inferencia (TGI o endpoints compatibles) para generar moleculas bajo demanda desde un orquestador.
- Investigacion en escalado muP: sirve como caso de estudio reproducible de como aplicar muP a modelos de dominio cientifico de tamano medio, con un multiplicador de lectura documentado.
- Exploracion de generacion "safe": permite evaluar en produccion o en investigacion la tasa de moleculas validas y seguras frente a variantes no "safe" del mismo modelo.
- Fine-tuning especifico de dominio: con 157M parametros y licencia permisiva, es viable reentrenar o adaptar el modelo a familias quimicas concretas (por ejemplo, peptidos o compuestos organicos) en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 0,32 GB solo para pesos (158,2M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB para pesos; en 4 bits, aproximadamente 0,08 GB (cuantizacion no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, siendo las consumer las mas adecuadas por el tamano del modelo.
- Cabe holgadamente en GPU de consumo (RTX 3060 6 GB o superior, e incluso en GPUs integradas con suficiente memoria).
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_safe_atomwise | 158,2M | no disponible | Quimica / generacion molecular | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Modelos Qwen3 de menor tamano (p. ej. Qwen3-0.6B) | ~600M | no disponible en esta ficha | Texto general | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Modelos quimicos generativos de dominio (p. ej. variantes de MolGPT o ChemGPT) | decenas a cientos de millones | no disponible | Quimica / moleculas | variable | Hugging Face / repositorios academicos |

La comparativa se limita a referencias de categoria; no se dispone de datos de benchmarks ni de contexto para establecer una comparacion cuantitativa rigurosa. El principal diferenciador de este checkpoint es la combinacion de arquitectura Qwen3, entrenamiento muP documentado y licencia Apache 2.0.

## Limitaciones y advertencias

- El escalado muP es obligatorio: cargar el modelo con `AutoModelForCausalLM` sin aplicar `logit_mult = 0,5` produce logits con temperatura efectiva incorrecta y degrada la calidad de las muestras.
- No hay informacion publicada sobre sesgos, tasa de alucinacion ni validez quimica de las moleculas generadas.
- La longitud de contexto no esta documentada, lo que impide planificar tareas que requieran secuencias largas.
- Los idiomas soportados no estan disponibles; el modelo esta orientado a representaciones quimicas, no a texto natural multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la seguridad quimica de las moleculas generadas; la etiqueta "safe" no sustituye una validacion experimental.
- El checkpoint tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, por lo que no existe validacion comunitaria ni evidencia de uso en produccion.
- El tamano del repositorio (6,3 GB) es muy superior al de los pesos (0,32 GB en BF16), lo que sugiere la presencia de artefactos adicionales no documentados; conviene revisar el contenido del repo antes de desplegar.
- No se documentan opciones de cuantizacion ni formatos GGUF; el despliegue en llama.cpp u Ollama requeriria conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_9382092d
- Repositorio del autor en el Hub: https://huggingface.co/bisectgroup
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
