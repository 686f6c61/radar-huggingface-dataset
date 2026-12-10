# aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L24-pretrain

## Resumen

El modelo `fullattnres-muon-lr2e-3-llama-400M-L24-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros con 24 capas, entrenado desde cero (pretrain) con la librería OLMo-core. El nombre del repositorio sugiere el uso del optimizador Muon con una tasa de aprendizaje de 2e-3 y una variante arquitectónica denominada "fullattnres", presumiblemente relacionada con mecanismos de atención con residuales.

El modelo no es un artefacto listo para producción: el propio autor lo describe como un *raw distributed checkpoint* (checkpoint distribuido en bruto), no un export compatible con `from_pretrained()`. Para cargarlo es necesario descargar el repositorio completo y emplear las utilidades de OLMo-core, como `load_model_and_optim_state()`. El checkpoint incluido corresponde al paso de entrenamiento `step7600` y ocupa 1,72 GiB.

Su relevancia es fundamentalmente experimental: forma parte de un barrido de entrenamiento (probablemente un estudio sobre escalado de proporciones de aspecto o profundidad, dado el prefijo "depthbench" en la ruta de origen) y sirve como material reproducible para investigadores interesados en dinámicas de entrenamiento con Muon y arquitecturas alternativas de atención. No hay información pública sobre el dataset, el número de tokens vistos ni evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con variante "fullattnres"; detalles no disponibles |
| Parametros totales | ~400M (deducido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, sin GGUF ni safetensors estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (110 archivos, 1,72 GiB); no es safetensors ni GGUF |
| Capas | 24 (indicado en el nombre: L24) |
| Optimizador | Muon (indicado en el nombre) |
| Learning rate | 2e-3 (indicado en el nombre) |
| Paso de entrenamiento incluido | step7600 |
| Tokenizer | incluido en el directorio `tokenizer/` |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

La información disponible es muy limitada. El nombre del modelo indica una arquitectura transformer causal con 24 capas y aproximadamente 400 millones de parámetros, entrenada con OLMo-core, el framework de entrenamiento del proyecto OLMo de Allen AI. El sufijo "fullattnres" apunta a una modificación del bloque de atención con conexiones residuales ("attention residuals"), aunque la model card no detalla en qué consiste exactamente ni cómo difiere de un transformer estándar.

El entrenamiento emplea el optimizador Muon (una variante de optimización con actualizaciones ortogonalizadas, popularizada en experimentos recientes de escalado) con una tasa de aprendizaje de 2e-3. El checkpoint corresponde al paso 7600, pero no se especifica el número total de tokens procesados, la composición del dataset, ni si hubo fases posteriores de ajuste fino (SFT, RLHF o DPO). No se documentan innovaciones como decodificación especulativa o atención lineal más allá del mencionado "attnres". La ruta de origen (`/fast/wangk/ckpt/depthbench/...`) sugiere que el modelo forma parte de un benchmark interno sobre profundidad o proporciones arquitectónicas.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje causal preentrenado, puede generar texto autoregresivamente, aunque sin ajuste instructivo no está alineado para seguir instrucciones.
- Razonamiento y conocimiento general: capacidades esperables de un modelo de 400M parámetros preentrenado, presumiblemente limitadas en comparación con modelos de mayor escala.
- Código y matemáticas: no hay evidencia publicada de rendimiento en estas áreas.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; el modelo no está ajustado para uso agéntico.
- Capacidades multilingües: no disponible; no se especifican idiomas del tokenizer ni del corpus.
- Capacidades especiales (thinking mode, visión, audio): no disponible; no se documentan.

## Casos de uso

- Reproducción de experimentos de entrenamiento: el checkpoint permite a investigadores reproducir o continuar el entrenamiento desde el paso 7600 usando OLMo-core, útil para estudiar dinámicas del optimizador Muon.
- Estudio de arquitecturas de atención alternativas: el sufijo "fullattnres" sugiere una modificación en las conexiones residuales de atención; el checkpoint sirve para analizar su comportamiento frente a transformadores estándar.
- Base para ajuste fino experimental: al ser un modelo de 400M parámetros, puede servir como punto de partida para experimentos de SFT o DPO en entornos con recursos limitados, aunque requiere conversión previa del checkpoint.
- Benchmark de profundidad arquitectónica: la ruta de origen ("depthbench") indica que el modelo forma parte de una comparativa de profundidades; puede usarse para replicar dichos estudios.
- Investigación sobre tokenizers: el repositorio incluye el directorio `tokenizer/`, lo que permite analizar el vocabulario y la tokenización empleados en el preentrenamiento.
- Docencia y formación: como ejemplo didáctico de un checkpoint distribuido de OLMo-core y de flujos de carga con `load_model_and_optim_state()`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~400M parámetros en precisión FP16 ocuparía aproximadamente 0,8 GB solo en pesos; en FP32, unos 1,6 GB. Estas cifras son estimaciones basadas en el tamaño paramétrico, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmación oficial.
- Cabe en consumer GPU: probablemente sí, dado el tamaño, aunque el formato de checkpoint distribuido complica la carga directa.
- Opciones de despliegue: OLMo-core (carga mediante `load_model_and_optim_state()`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; sería necesario convertir los pesos a un formato estándar (safetensors/GGUF) previamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fullattnres-muon-lr2e-3-llama-400M-L24-pretrain | ~400M (24 capas) | no disponible | no disponible | checkpoint OLMo-core | Checkpoint de investigación, no listo para uso directo |
| OLMo-2 1B (Allen AI) | ~1B | 4K (aprox.) | Apache 2.0 | safetensors, GGUF | Modelo abierto con ajuste instructivo y evaluaciones publicadas |
| Pythia-410M (EleutherAI) | 410M | 2K | Apache 2.0 | safetensors | Suite de investigación con checkpoints intermedios y benchmarks |
| SmolLM-360M (Hugging Face) | 360M | 2K | Apache 2.0 | safetensors, GGUF | Modelo pequeño alineado para instrucciones |

La comparación es aproximada: el modelo de `aspect-ratio-scaling` es un checkpoint en bruto sin evaluaciones ni licencia declarada, por lo que no es directamente equiparable en disponibilidad o rendimiento a las alternativas citadas.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido en bruto que requiere OLMo-core para cargarse; no funciona con `from_pretrained()` de Transformers.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Se debe contactar con el autor antes de cualquier uso.
- Sin información sobre sesgos: no hay documentación sobre sesgos del dataset ni evaluaciones de seguridad.
- Riesgo de alucinación: como todo modelo de lenguaje preentrenado sin alineación, puede generar contenido factualmente incorrecto.
- Capacidades limitadas por escala: con ~400M parámetros, el conocimiento y el razonamiento serán inferiores a modelos más grandes; no se han publicado evaluaciones que lo confirmen.
- Idiomas y contexto desconocidos: no se especifican la longitud de contexto ni los idiomas del tokenizer, lo que limita su uso en aplicaciones multilingües o de contexto largo.
- Sin ajuste instructivo: no está alineado para seguir instrucciones ni para uso conversacional directo.
- Reproducibilidad parcial: el checkpoint incluye solo el paso 7600 y no los logs de wandb, lo que dificulta la replicación completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L24-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo (Allen AI): https://allenai.org/olmo
- Muon optimizer (referencia general): https://github.com/KellerJordan/Muon
