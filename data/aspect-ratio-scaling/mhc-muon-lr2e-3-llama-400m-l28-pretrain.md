# aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L28-pretrain

## Resumen

`mhc-muon-lr2e-3-llama-400M-L28-pretrain` es un checkpoint de preentrenamiento de un modelo de lenguaje causal de aproximadamente 400 millones de parametros, publicado por el usuario `aspect-ratio-scaling` en Hugging Face. El nombre del repositorio indica una arquitectura tipo Llama con 28 capas (L28), entrenada con el optimizador Muon y una tasa de aprendizaje de 2e-3, dentro de un experimento de investigacion sobre escalado de aspecto (aspect ratio scaling) y profundidad (depthbench). No se trata de un modelo final afinado ni de un artefacto listo para produccion, sino de un volcado crudo de los ficheros de entrenamiento generados con OLMo-core.

El checkpoint corresponde al paso 7600 (`step7600`) del entrenamiento y se distribuye en formato distribuido nativo de OLMo-core, no en safetensors ni GGUF. Esto implica que no se puede cargar con `transformers` mediante `from_pretrained()`; es necesario descargar el repositorio completo y emplear las utilidades de OLMo-core, como `load_model_and_optim_state()`. El tamano total del repositorio es de 2,5 GB, con 110 ficheros seleccionados y un tokenizer incluido en el directorio `tokenizer/`.

Su relevancia es fundamentalmente para investigadores que estudian dinamicas de entrenamiento, optimizadores alternativos a AdamW (Muon) y relaciones entre profundidad, ancho y tasa de aprendizaje en modelos pequenos. No hay informacion publicada sobre licencia, idiomas soportados, pipeline ni resultados de evaluacion, por lo que su uso en produccion no esta respaldado por datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (28 capas, segun nombre del checkpoint) |
| Parametros totales | ~400M (segun nombre del checkpoint; no confirmado en model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de lenguaje causal (`causal-lm`) construido sobre OLMo-core, con 28 capas segun el identificador `L28` y aproximadamente 400M de parametros segun `400M`. El entrenamiento emplea el optimizador Muon con una tasa de aprendizaje de 2e-3 (segun el sufijo `muon-lr2e-3`), lo que sugiere un experimento comparativo frente a AdamW u otras configuraciones. El prefijo `mhc` y el contexto `depthbench` apuntan a un banco de pruebas sobre profundidad y posiblemente sobre conexiones residuales o hiperconexiones (multihyper-connections), aunque no se detalla en la model card.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino posterior. El checkpoint corresponde al paso 7600 y se conserva la estructura original del directorio de entrenamiento para reproducibilidad y conversion posterior. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo causal de 400M preentrenado.
- Razonamiento y conocimiento factual limitados por el tamano y por tratarse de un checkpoint sin ajuste instructivo.
- No hay evidencia de soporte de tool calling ni function calling en la informacion disponible.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso documentadas.
- Capacidades multilingues: no disponibles; no se declara ningun idioma.
- No se documentan modos especiales como thinking mode, vision o audio.
- El tokenizer se incluye en el repositorio, pero no se detalla su vocabulario ni cobertura.

## Casos de uso

- Investigacion sobre optimizadores: comparar Muon frente a AdamW en modelos de ~400M usando el mismo pipeline de OLMo-core y el checkpoint como referencia reproducible del paso 7600.
- Estudios de escalado de profundidad (depthbench): analizar como varia el rendimiento al modificar el numero de capas manteniendo el resto de hiperparametros, usando este checkpoint como punto de partida o control.
- Reproducibilidad de experimentos: el repositorio preserva el layout original del directorio de entrenamiento, lo que permite reanudar o auditar el estado del modelo y del optimizador con `load_model_and_optim_state()`.
- Base para ajuste fino supervisado: al ser un checkpoint de preentrenamiento, puede servir como inicializacion para tareas posteriores (clasificacion, generacion especifica de dominio) una vez convertido a un formato compatible con `transformers`.
- Analisis de dinamicas de entrenamiento: inspeccionar pesos y estados del optimizador en el paso 7600 para estudiar estabilidad, normas de gradiente o evolucion de representaciones.
- Desarrollo de herramientas de conversion: servir como caso de prueba para escribir conversores de checkpoints OLMo-core a safetensors o GGUF, dado que no existe exportacion oficial lista para `from_pretrained()`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,6 GB solo para pesos (400M parametros); en bf16/fp16: ~0,8 GB; en int8: ~0,4 GB. Estas cifras son estimaciones a partir del tamano declarado, no datos oficiales.
- El checkpoint crudo de OLMo-core ocupa 2,5 GB en disco e incluye estado del optimizador, por lo que el espacio en disco requerido supera al de los pesos puros.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM deberia poder alojar los pesos en bf16 una vez convertidos; para entrenamiento o reanudacion con estado del optimizador se recomienda al menos 16-24 GB (RTX 4090, A5000) o GPUs de datacenter (A100, H100) si se escala el batch.
- Cabe en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia tras conversion.
- Opciones de despliegue: OLMo-core para carga nativa; tras conversion a safetensors, `transformers`, vLLM o TGI; tras conversion a GGUF, llama.cpp u Ollama. No hay conversion oficial disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mhc-muon-lr2e-3-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core | Raw checkpoint, requiere OLMo-core |
| OLMo 1B (AllenAI) | ~1B | 2048 | Apache 2.0 | Safetensors | `from_pretrained()` directo |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | Safetensors, GGUF | Amplia, con versiones instruct |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | Safetensors | Suite de checkpoints intermedios |

La comparativa se basa en categorias generales de modelos pequenos de investigacion; no se dispone de datos de rendimiento del modelo evaluado para contrastar numericamente.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint crudo de preentrenamiento sin ajuste instructivo ni alineamiento.
- Requiere herramientas especificas de OLMo-core; no funciona con `from_pretrained()` de `transformers` sin conversion previa.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: se desconoce la cobertura linguistica y el sesgo cultural del dataset de entrenamiento.
- Riesgo elevado de alucinacion y de generar contenido incoherente, propio de un modelo de 400M sin ajuste.
- Longitud de contexto desconocida; no se debe asumir una ventana concreta sin verificacion empirica.
- El checkpoint incluye estado del optimizador, lo que incrementa el tamano y puede exponer informacion del proceso de entrenamiento; no se documenta limpieza de datos.
- No hay garantias de soporte ni mantenimiento del repositorio (0 descargas, 0 likes en el momento de la consulta).
- El identificador sugiere un experimento academico; los resultados no han sido validados por benchmarks publicos.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L28-pretrain
- Repositorio OLMo-core (referencia de la libreria): https://github.com/allenai/OLMo-core
- Documentacion de OLMo-core: https://olmo-core.readthedocs.io/
- No se han encontrado en la busqueda web papers, blogs, repos adicionales ni demos especificos de este checkpoint.
