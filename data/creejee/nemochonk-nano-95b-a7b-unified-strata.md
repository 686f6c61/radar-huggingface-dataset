# CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Unified-Strata es un repositorio unificado de pesos y artefactos del modelo NemoChonk-Nano-95B-A7B, derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview y de strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata, mantenido por el usuario CreeJee. Es un modelo de tipo MoE de 95B de parametros totales con 7B activos (segun la nomenclatura del identificador) preparado para el motor de inferencia Strata 0.2.42+ y distribuido en dos variantes de alineacion: Derisked (alineamiento estandar de Mistral mas ajuste de concision) y Heretic-Uncensored (variante con baja tasa de falsos rechazos).

El repositorio se optimiza via Xet para deduplicar blobs compartidos entre variantes y entre niveles de compresion (Compact y Ultra), lo que permite una sola descarga unica para multiples motores y tracks. Incluye manifiestos con la clave `arch` ya parcheada para importacion directa por carpeta en la GUI de Strata, reduciendo friccion operativa.

Es relevante ahora por su empaquetado "turnkey" orientado a despliegues locales: combina un modelo mixto Mistral de gran tamano con una distribucion multi-motor (GGUF, MLX, Strata, Basalt) que permite a desarrolladores desplegar sin re-configurar el pipeline de pesos. Publicado el 26 de diciembre de 2026, no presenta aun descargas ni likes publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) tipo Transformer (familia Mistral NemoChonk), segun nomenclatura del identificador |
| Parametros totales | 95B (segun nombre del modelo; no disponible detalle por capas) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compact (.strata, 38,15 GB) y Ultra (.strata, 50,70 GB); en el repositorio hermano Unified-GGUF se listan IQ2_XXS–IQ2_XS, IQ2_S–MXFP4_MOE y UD-Q8_K_XL; en oMLX: oQ2e-mtp, oQ2.5e-mtp, oQ3e-mtp, oQ3.5e-mtp, oQ4e-mtp |
| Idiomas soportados | no disponibles (la model card solo menciona "multilingual" como caso de uso derivado) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | .strata (Strata 0.2.42+), con ficheros DMTP5 y Vision asociados; tokenizer en `tekken.json`; en repositorios hermanos: GGUF, MLX y Basalt |

## Arquitectura y entrenamiento

La informacion disponible describe NemoChonk-Nano-95B-A7B como un modelo MoE de la familia Mistral con 95B de parametros totales y 7B activos. La model card hace referencia a 56 expertos en la capa MoE ("0/56 MoE experts modified" en las ediciones Derisked y Heretic-Uncensored), lo que confirma que las modificaciones realizadas por el autor del empaquetado se aplican sobre el tronco denso y no sobre los expertos enrutados. Se menciona tambien un "dense-trunk edit" en la variante Heretic-Uncensored (denominado Arm H4), asi como un ajuste de concision del razonamiento ("Concise v2", con un parametro beta*=1.00 declarado), que reduce entre un 45% y un 54% la longitud de los bucles de razonamiento en las etiquetas think y mejora la tasa de completado con presupuesto de 4K tokens.

El repositorio incluye artefactos adicionales DMTP5 (probablemente decodificacion especulativa o multi-token prediction, segun la abreviatura usada en la model card) y Vision (componente multimodal de proyeccion), ambos con basenames canonicos. No se proporcionan cifras de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion mas alla del alineamiento estandar de Mistral mencionado para la variante Derisked.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de pensamiento controlado (etiquetas think) y ajuste Concise v2 que reduce la verbosidad del razonamiento.
- Generacion de codigo, matematicas y tareas de programacion segun la model card ("general coding, math, multilingual, and everyday use").
- Capacidades multilingues: el autor las menciona como caso de uso en la variante Derisked, pero no se detallan idiomas concretos.
- Multimodalidad: el repositorio incluye un artefacto `Vision` (1,74 GB), lo que sugiere soporte de entrada de imagen, aunque no se describen tareas concretas de vision en la model card.
- Modo sin restricciones (uncensored) en la variante Heretic-Uncensored, orientado a red-teaming, investigacion de seguridad y escritura creativa sensible.
- Compatibilidad con tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada.
- Decodificacion especulativa / multi-token prediction: artefacto `DMTP5` incluido, aunque no se dan detalles del protocolo.
- Razonamiento con presupuesto de tokens: mejora de tasa de completado con presupuesto de 4K tokens declarada para Concise v2.

## Casos de uso

- Asistente de programacion local: la variante Derisked esta alineada con el comportamiento estandar de Mistral y con Concise v2, lo que reduce la latencia percibida en bucles de razonamiento de codigo. Adecuado para entornos de desarrollo que requieren ejecucion en GPU con 64 GB o mas de memoria.
- Red-teaming y auditoria de seguridad: la variante Heretic-Uncensored (Arm H4) esta orientada a evaluar sistemas de defensa frente a prompts adversarios, permitiendo estudiar falsos rechazos y comportamiento en dominios sensibles sin modificar los expertos MoE.
- Investigacion sobre alineacion y concision: el ajuste Concise v2 con beta*=1.00 y la reduccion del 45-54% de bucles de pensamiento permite comparar experimentalmente politicas de razonamiento controlado frente a la linea base Mistral.
- Escritura creativa de ficcion y contenido sensible: la variante sin censura soporta generacion libre de contenido creativo que otras variantes rechazarian, con la salvedad de que el operador asume la responsabilidad del filtrado posterior.
- Despliegue multimodal en aplicaciones de vision: la inclusion del artefacto Vision (1,74 GB) permite alimentar imagenes al modelo junto a texto; util para tareas de descripcion o analisis visual en pipelines locales.
- Despliegue unificado multi-motor: gracias al repositorio Xet deduplicado y a las variantes GGUF, MLX, Strata y Basalt, un equipo puede mantener un solo modelo en produccion sirviendolo a traves de llama.cpp, Ollama, LM Studio, Apple Silicon o GPU NVIDIA Blackwell sin reempaquetar pesos.
- Evaluacion comparativa de cuantizaciones: los escalones Compact (41,0 GB) y Ultra (53,6 GB) junto a los ocho tiers GGUF permiten medir la perdida de calidad frente a memoria con un mismo protocolo de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: la model card indica como minimo 64 GB+ para la variante Compact (descarga total 41,0 GB) y 96-128 GB+ para Ultra (descarga total 53,6 GB). Valores orientativos basados en el tamano de los packs y no en mediciones publicadas.
- GPU recomendadas: por el perfil de memoria, GPUs profesionales tipo A100 80 GB o H100 80 GB son las opciones tipicas para cargar los packs Compact y Ultra sin offloading agresivo. En gama consumer, el pack Compact (41 GB de descarga) podria cargarse en configuraciones con 64 GB+ de VRAM o en sistemas con memoria unificada de 64 GB+ (Mac con Apple Silicon).
- Cabe en consumer GPU: si, en equipos con 64 GB o mas de VRAM o memoria unificada (por ejemplo Apple Silicon M2/M3/M4 Ultra con 64-128 GB). En GPUs consumer con 24 GB (RTX 4090) no cabe el pack Compact completo, pero los tiers GGUF de menor bit (IQ2_XXS, IQ2_XS, IQ2_S) del repositorio hermano Unified-GGUF estan orientados a este tipo de memoria.
- Opciones de despliegue: Strata 0.2.42+ (GUI o CLI `strata install --family nemochonk --gguf-dir ./nemochonk-strata/Derisked`); repositorios hermanos con GGUF para llama.cpp, LM Studio y Ollama; MLX/oMLX para Apple Silicon; Basalt para NVIDIA Blackwell. No se menciona compatibilidad con vLLM, TGI ni SGLang en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata (este) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, Xet, empaquetado para Strata 0.2.42+ | Dos variantes de alineacion (Derisked, Heretic-Uncensored), DMTP5 y Vision incluidos |
| CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF | 95B / 7B | no disponible | misma licencia | Hugging Face | 8 tiers GGUF (IQ2_XXS–UD-Q8_K_XL), MTP y mmproj compartidos |
| CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX | 95B / 7B | no disponible | misma licencia | Hugging Face | 9 builds para Apple Silicon (oQ2e-mtp a oQ4e-mtp) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B (segun nombre) | no disponible | no disponible | Hugging Face | Modelo base referenciado |

## Limitaciones y advertencias

- Repositorio publicado el 26 de diciembre de 2026 sin descargas ni likes: sin evidencia comunitaria de calidad ni validacion independiente.
- La variante Heretic-Uncensored reduce los rechazos de forma deliberada; el usuario debe implementar filtros y moderacion en produccion.
- La etiqueta de licencia es `other` con nombre `mistral-5-ecosystem-open-weight-license`. Es obligacion del operador leer `LICENSE.md` para verificar restricciones de uso comercial, redistribucion y derivados; no se dispone del texto integro en la informacion proporcionada.
- El arbol de ficheros debe descargarse con `--include` por track y tier; errores en el filtro descargan el conjunto completo (91,73 GB para Derisked), lo que puede ser prohibitivo.
- La clave `arch` ya esta parcheada para Strata 0.2.42+; versiones anteriores requieren aplicar `scripts/patch_strata_arch.py`. Sin este paso la importacion GUI puede fallar.
- El modelo base es un "Preview"; pueden existir cambios incompatibles en la version estable que rompan prompts, plantillas de chat o artefactos DMTP5/Vision.
- Riesgo de alucinacion: no disponible en la model card; por el tipo de modelo (MoE generativo) es esperable, pero no hay datos publicados.
- Idiomas y contexto no especificados: no es posible garantizar cobertura multilingue concreta ni ventanas superiores a las habituales.
- Los tamanos de los packs .strata y los requisitos de memoria indicados por el autor no estan respaldados por benchmarks publicos; deben verificarse en el entorno destino.
- Los expertos MoE no han sido modificados (0/56) en ambas variantes; las ediciones se limitan al tronco denso, por lo que el comportamiento de enrutamiento hereda el del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata
- Repositorio GGUF: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Repositorio MLX/oMLX: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX
- Repositorio Basalt: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card, sin URL directa en la informacion)
- Base Strata: strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata (referenciado en la model card, sin URL directa en la informacion)
- Script de parcheo: `./scripts/patch_strata_arch.py` incluido en el repositorio
