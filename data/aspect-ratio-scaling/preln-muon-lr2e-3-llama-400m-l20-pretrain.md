# aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L20-pretrain

## Resumen

Este repositorio contiene un checkpoint de entrenamiento (preentrenamiento) de un modelo de lenguaje causal de aproximadamente 400 millones de parametros, con arquitectura tipo LLaMA y 20 capas, entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3. Lo publica la organizacion `aspect-ratio-scaling`, presumiblemente en el contexto de un estudio sobre escalado de la relacion de aspecto (aspect ratio) en transformers. El nombre del checkpoint (`preln-muon-lr2e-3-llama-400M-L20-pretrain`) resume las decisiones de diseno: normalizacion pre-LayerNorm, optimizador Muon, learning rate 2e-3, familia LLaMA, 400M de parametros, 20 capas y fase de preentrenamiento.

No se trata de un modelo listo para usar con `from_pretrained()`, sino de un checkpoint distribuido en bruto (raw checkpoint) en el formato nativo de OLMo-core, con los ficheros del estado del modelo y del optimizador tal como se generaron durante el entrenamiento. El repositorio incluye el tokenizador y el paso `step7600` como ultimo checkpoint disponible, con un total de 110 ficheros y 1,76 GiB.

Su relevancia es fundamentalmente de investigacion: sirve para reproducir experimentos de escalado, estudiar el efecto del optimizador Muon frente a AdamW en modelos pequenos, y como punto de partida para conversiones a formatos estandar (safetensors/GGUF) si el autor o la comunidad lo requieren. No hay informacion publica sobre licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA (pre-LayerNorm), 20 capas |
| Parametros totales | ~400M (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, sin versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo LLaMA con normalizacion previa a cada subcapa (pre-LN), 20 capas y aproximadamente 400 millones de parametros. El identificador indica el uso del optimizador Muon con una tasa de aprendizaje de 2e-3, una combinacion poco habitual en modelos de produccion pero frecuente en experimentos de investigacion sobre optimizadores de segundo orden aproximados o basados en ortogonalizacion. El entrenamiento se realizo con la libreria OLMo-core, el framework del Allen Institute for AI para entrenamiento de modelos de lenguaje a escala.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF/DPO o ajuste fino, ni sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El checkpoint corresponde al paso 7600 y se conserva la estructura de directorios original para facilitar la reproducibilidad y una eventual conversion.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje causal.
- Razonamiento basico y continuacion de texto, limitado por su tamano (~400M) y por no haber pasado por ajuste por instrucciones.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas.
- No dispone de modo thinking, vision ni audio.
- Uso previsto: investigacion y experimentacion, no despliegue en produccion tal cual.

## Casos de uso

- Reproduccion de experimentos de escalado: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para replicar curvas de entrenamiento y comparar el efecto de la relacion de aspecto y del optimizador Muon.
- Estudio comparativo de optimizadores: analizar el comportamiento de Muon con lr 2e-3 frente a AdamW en un modelo de 400M y 20 capas, midiendo perdida de validacion y estabilidad del entrenamiento.
- Base para ajuste fino supervisado: partir de este checkpoint preentrenado para tareas downstream especificas (clasificacion, resumen, generacion de dominio) una vez convertido a un formato cargable.
- Conversion y publicacion de pesos: transformar el checkpoint bruto a safetensors o GGUF para facilitar su uso con librerias estandar (transformers, llama.cpp, vLLM) y su evaluacion por la comunidad.
- Investigacion sobre normalizacion pre-LN: usar el modelo como sujeto de estudio para medir estabilidad de gradientes y comportamiento de activaciones en profundidad moderada (20 capas).
- Benchmarking interno de infraestructura: emplear el checkpoint como carga de trabajo de tamano medio para validar pipelines de entrenamiento distribuido y utilidades de OLMo-core.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 0,8-1,0 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no documentada).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4-0,5 GB; en 4 bits, alrededor de 0,2-0,3 GB (estimaciones teoricas, no hay versiones cuantizadas publicadas).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia; para reentrenamiento o ajuste fino se recomienda A100/H100 o GPUs con al menos 16-24 GB.
- Cabe holgadamente en GPU consumer, incluso en modelos con 8 GB de VRAM.
- Opciones de despliegue: el checkpoint requiere OLMo-core para su carga nativa; para usar vLLM, llama.cpp, Ollama o TGI seria necesaria una conversion previa a safetensors/GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| preln-muon-lr2e-3-llama-400M-L20-pretrain | ~400M | no disponible | no disponible | Checkpoint bruto OLMo-core |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos safetensors en HF, versiones ajustadas |
| GPT-2 medium | 355M | 1024 | MIT | Pesos safetensors en HF |
| OLMo-1B (referencia de la familia) | 1.2B | 2048 | Apache 2.0 | Pesos safetensors en HF |

La comparativa es orientativa: el checkpoint aqui descrito no es directamente intercambiable con estos modelos por su formato bruto y por la ausencia de datos de evaluacion publicados.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint bruto que requiere OLMo-core y utilidades especificas para cargarse.
- No ha pasado por ajuste por instrucciones ni por RLHF/DPO, por lo que no sigue instrucciones de forma fiable.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier uso fuera de investigacion.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta.
- Riesgo de alucinacion y sesgos inherente a un modelo preentrenado de este tamano, agravado por la falta de evaluaciones publicadas.
- El repositorio no incluye los logs de wandb ni informacion sobre la composicion del dataset, lo que limita la reproducibilidad completa.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Documentacion de OLMo-core: https://olmo-core.readthedocs.io/
