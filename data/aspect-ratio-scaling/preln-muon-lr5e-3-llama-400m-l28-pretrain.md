# aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L28-pretrain

## Resumen

`preln-muon-lr5e-3-llama-400M-L28-pretrain` es un punto de control (checkpoint) de un modelo de lenguaje causal de aproximadamente 400 millones de parametros, entrenado desde cero por el grupo `aspect-ratio-scaling`. El nombre codifica las decisiones de diseno del experimento: normalizacion pre-LN, optimizador Muon con tasa de aprendizaje 5e-3, arquitectura tipo Llama, 400M de parametros y 28 capas. El checkpoint corresponde al paso 7600 de un entrenamiento de preentrenamiento puro, sin ajuste fino posterior.

No se trata de un modelo listo para usar con `from_pretrained()`, sino de un volcado de los ficheros de entrenamiento distribuido en formato nativo de OLMo-core. Esto lo convierte en material de investigacion reproducible mas que en un modelo de produccion: sirve para analizar dinamicas de entrenamiento, comparar configuraciones de optimizador y profundidad, o como base para conversiones y experimentos posteriores.

Su relevancia es acotada y muy especifica: forma parte de un barrido experimental sobre escalado de relaciones de aspecto (aspect ratio) en transformers, y su valor esta en la trazabilidad del entrenamiento y en la posibilidad de reproducir o extender esos resultados, no en capacidades de inferencia inmediatas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama, pre-LN |
| Parametros totales | ~400M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (raw-checkpoint), no safetensors ni GGUF |
| Optimizador | Muon, learning rate 5e-3 |
| Numero de capas | 28 |
| Paso de entrenamiento | 7600 |
| Tamano del repositorio | 1,8 GB |
| Numero de ficheros | 110 |
| Tokenizer incluido | si, directorio `tokenizer/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con normalizacion previa a cada subcapa (pre-LN), siguiendo el esquema de Llama, con 28 capas y aproximadamente 400 millones de parametros totales. El entrenamiento emplea el optimizador Muon, una variante de descenso por gradiente con ortogonalizacion de actualizaciones pensada para matrices de pesos, con una tasa de aprendizaje de 5e-3. El checkpoint corresponde al paso 7600 de un preentrenamiento sin etapas posteriores de RLHF ni DPO documentadas.

El modelo forma parte de un estudio sobre escalado de relaciones de aspecto (aspect ratio scaling) en transformers, de ahi el nombre del autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El checkpoint conserva el diseno original de directorios de OLMo-core para permitir su carga mediante `load_model_and_optim_state()` y su posterior conversion si fuera necesario.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje causal.
- Modelado de lenguaje base (preentrenamiento), sin ajuste instructivo documentado.
- Tokenizer propio incluido en el repositorio.
- Compatibilidad con el ecosistema OLMo-core para carga de pesos y estado del optimizador.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modos de razonamiento explicito.
- Capacidades multilingues: no disponibles (no se especifica la composicion del corpus).

## Casos de uso

- Reproduccion de experimentos de escalado: cargar el checkpoint con OLMo-core y comparar curvas de perdida frente a otras configuraciones del barrido de relaciones de aspecto.
- Investigacion sobre optimizadores: analizar el efecto de Muon con lr 5e-3 frente a AdamW en modelos de ~400M y 28 capas, usando este checkpoint como referencia entrenada.
- Punto de partida para ajuste fino: servir como inicializacion para tareas downstream tras convertir los pesos a un formato estandar (safetensors).
- Estudio de profundidad vs. anchura: al fijar 28 capas y ~400M de parametros, permite aislar el efecto de la relacion de aspecto en la arquitectura.
- Conversion y publicacion de pesos: usar el checkpoint raw como origen para generar una version `from_pretrained()` compatible con Hugging Face Transformers.
- Docencia y formacion: ejemplo real de estructura de checkpoint distribuido de OLMo-core para explicar flujos de entrenamiento a gran escala.
- Analisis de tokenizer: estudiar el tokenizer incluido en el contexto del corpus de preentrenamiento del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,8-1 GB solo para pesos (400M parametros), mas overhead de activaciones y KV cache.
- VRAM estimada en fp32: aproximadamente 1,6 GB para pesos.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras, con margen amplio.
- Para carga del checkpoint raw se requiere el flujo de OLMo-core (`load_model_and_optim_state()`), no basta con `transformers`.
- Opciones de despliegue tras conversion: llama.cpp, Ollama, vLLM o TGI, siempre que se conviertan previamente los pesos a safetensors/GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| preln-muon-lr5e-3-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | checkpoint raw OLMo-core | Experimental, preentrenamiento puro |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF, ampliamente usado | Mayor tamano, ecosistema maduro |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | safetensors, GGUF | Tamano comparable, listo para produccion |
| Pythia-410M | 410M | 2048 | Apache 2.0 | safetensors | Referencia academica de preentrenamiento |

La comparacion es orientativa: los tres alternativos estan pensados para uso directo, mientras que este checkpoint es material de investigacion sin conversion publicada.

## Limitaciones y advertencias

- No es un modelo listo para produccion: requiere OLMo-core y conversion manual de pesos.
- No se documenta licencia; el uso comercial queda sin garantias hasta confirmacion del autor.
- Ausencia de ajuste instructivo: no sigue instrucciones ni esta alineado con preferencias humanas.
- Riesgo elevado de alucinacion y salidas incoherentes por ser un modelo de 400M preentrenado.
- Idiomas soportados y composicion del corpus no documentados; el sesgo linguistico es desconocido.
- Longitud de contexto no especificada; no debe asumirse una ventana concreta.
- Sin datos de benchmarks: no es posible evaluar su calidad relativa de forma objetiva.
- El repositorio incluye solo el paso 7600; no hay historial completo de checkpoints en este volcado.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L28-pretrain
- Repositorio OLMo-core (referencia de carga): no disponible en la informacion proporcionada
- Paper o blog del proyecto aspect-ratio-scaling: no disponible en la informacion proporcionada
