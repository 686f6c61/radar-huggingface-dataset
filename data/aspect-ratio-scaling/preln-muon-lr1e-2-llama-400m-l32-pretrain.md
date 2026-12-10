# aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L32-pretrain

## Resumen

El modelo `preln-muon-lr1e-2-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por el colectivo `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 32 capas (L32), entrenado con el optimizador Muon a una tasa de aprendizaje de 1e-2. El nombre sugiere un estudio sobre el efecto del aspect ratio (proporción entre dimensión de atención y dimensión de feed-forward) en arquitecturas transformer de tipo LLaMA con normalización pre-LayerNorm (preln).

El modelo se distribuye como checkpoint distribuido nativo de OLMo-core, la librería de entrenamiento del Allen Institute for AI. No es un export estándar de Hugging Face `from_pretrained()`: hay que cargarlo con las utilidades de OLMo-core (`load_model_and_optim_state()`). El repositorio contiene 110 ficheros, el directorio `step7600` del entrenamiento y el tokenizador, con un total de 1,67 GiB.

Su relevancia es acotada: no es un modelo de producción, sino un artefacto de investigación para reproducibilidad y para estudiar decisiones de entrenamiento (optimizador Muon, pre-LN, aspect ratio) en modelos pequeños. No hay model card con detalles de dataset, licencia ni benchmarks, por lo que su uso práctico queda restringido a experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (LLaMA-style, pre-LayerNorm) |
| Parametros totales | ~400M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint raw, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (raw, no safetensors ni GGUF) |
| Capas | 32 (L32) |
| Optimizador de entrenamiento | Muon (learning rate 1e-2) |
| Paso de entrenamiento incluido | step7600 |
| Tamano del repo | 1,8 GB (1,67 GiB de ficheros seleccionados) |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo LLaMA con pre-LayerNorm, segun se deduce del prefijo `preln` en el nombre. El sufijo `L32` indica 32 capas. El nombre `aspect-ratio-scaling` sugiere que el experimento estudia como escalar la relacion entre la dimension del modelo y la de las capas feed-forward, o entre cabezas y dimension oculta, en funcion de la profundidad.

El entrenamiento usa el optimizador Muon, un optimizador de segundo orden aproximado basado en ortogonalizacion de gradientes (variante de Newton-Schulz) que ha ganado traccion en la comunidad de investigacion por su eficiencia frente a AdamW en ciertos regimenes. La tasa de aprendizaje indicada es 1e-2. El checkpoint corresponde al paso 7600, pero no se especifica el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de SFT o RLHF. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva (causal language modeling) como tarea base de preentrenamiento.
- Razonamiento y conocimiento general: no hay evaluacion publicada que lo confirme.
- Generacion de codigo y matematicas: no hay evaluacion publicada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Uso previsto: experimentacion e investigacion sobre entrenamiento, no despliegue en produccion.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para continuar o inspeccionar el estado del entrenamiento en el paso 7600.
- Estudio del optimizador Muon: comparar curvas de perdida y calidad de representaciones frente a AdamW en modelos de 400M y 32 capas.
- Investigacion sobre aspect ratio: analizar como la proporcion entre dimensiones afecta a la convergencia y a las capacidades emergentes en modelos pequenos.
- Baseline para ablaciones de arquitectura: usar este checkpoint pre-LN como referencia al probar variantes (post-LN, RMSNorm, etc.).
- Generacion de texto de baja exigencia en entornos controlados: tras convertir el checkpoint a un formato inferible, se podria usar para tareas simples de continuacion de texto en laboratorio.
- Docencia y formacion: ejemplo practico de como se estructura un checkpoint distribuido y como se carga con utilidades especificas de una libreria de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~400M parametros, en fp16/bf16 se necesitan aproximadamente 0,8 GB solo para pesos; en fp32, unos 1,6 GB. Con overhead de activaciones y cache KV, un entorno de 4-8 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) puede alojar el modelo con holgura. Para entrenamiento o carga del checkpoint distribuido, se recomienda al menos una A100 o H100 si se replica el setup original.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 6 GB o mas, una vez convertido a un formato inferible.
- Opciones de despliegue: el checkpoint raw requiere OLMo-core para cargarse. Para inferencia estandar habria que convertirlo a safetensors y usar transformers, vLLM, llama.cpp u Ollama, pero no se proporciona script de conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| preln-muon-lr1e-2-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | OLMo-core raw | Hugging Face (0 descargas) |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | safetensors | Hugging Face, ampliamente usado |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, muy extendido |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | safetensors | Hugging Face, referencia en investigacion |

La comparativa es orientativa: los modelos de referencia tienen documentacion completa, licencia clara y formatos listos para inferencia, mientras que este checkpoint carece de esos elementos y esta pensado solo para investigacion sobre entrenamiento.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint distribuido raw que requiere OLMo-core para cargarse.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Sin model card tecnica: no se documentan dataset, tokens de entrenamiento, contexto maximo ni idiomas.
- Sin benchmarks: no hay evidencia publicada de su calidad.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; sin evaluacion, el riesgo es desconocido pero probablemente alto en un modelo pequeno y poco entrenado.
- Sesgos: desconocidos, al no documentarse la composicion del dataset.
- Limitaciones de contexto e idioma: no disponibles; probablemente entrenado principalmente en ingles.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El nombre del modelo sugiere un experimento de ablacion, no un modelo final; su rendimiento puede ser inferior al de un modelo del mismo tamano entrenado de forma convencional.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L32-pretrain
- OLMo-core (libreria de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
