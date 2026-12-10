# aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L28-pretrain

## Resumen

El modelo `fullattnres-muon-lr2e-3-llama-400M-L28-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 28 capas (indicado por el sufijo `L28`), entrenado desde cero en un experimento de preentrenamiento. El nombre sugiere el uso de una variante arquitectónica denominada "full attention residual" junto con el optimizador Muon y una tasa de aprendizaje de 2e-3.

El repositorio no contiene un export estándar de Hugging Face, sino los ficheros de checkpoint distribuido en formato nativo de OLMo-core, la librería de entrenamiento del Allen Institute for AI. Esto significa que no puede cargarse con `from_pretrained()` de Transformers, sino que requiere las utilidades de OLMo-core (`load_model_and_optim_state()`) para reconstruir el modelo.

El modelo es relevante para investigadores interesados en reproducir experimentos de escalado de proporciones (aspect ratio) y en comparar variantes arquitectónicas y de optimización durante el preentrenamiento. No es un modelo orientado a producción ni a uso general: es un artefacto de investigación con cero descargas y sin model card descriptiva más allá de las instrucciones de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), variante "full attention residual", segun el nombre del repositorio |
| Parametros totales | Aproximadamente 400M (segun el identificador del modelo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en precision de entrenamiento, sin versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (110 ficheros, 1.71 GiB); no es safetensors ni GGUF |
| Capas | 28 (sufijo L28 del identificador) |
| Optimizador | Muon, con learning rate 2e-3 (segun el identificador) |
| Paso de entrenamiento incluido | step7600 |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo decoder-only, etiquetado como `causal-lm`. El identificador indica una variante denominada "full attention residual" (fullattnres), que presumiblemente modifica el esquema de conexiones residuales en torno a los bloques de atención, aunque la model card no detalla en qué consiste exactamente dicha modificación. El modelo tiene 28 capas y aproximadamente 400 millones de parámetros.

El entrenamiento se realizó con el optimizador Muon, una elección relevante porque Muon aplica ortogonalización a las actualizaciones de los parámetros matriciales y se ha popularizado en experimentos de preentrenamiento a pequeña y mediana escala. La tasa de aprendizaje fue de 2e-3. El checkpoint publicado corresponde al paso 7600 del preentrenamiento. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases posteriores de ajuste (SFT, RLHF o DPO). El repositorio incluye el directorio del tokenizador, pero no se documenta qué tokenizador es ni su vocabulario.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje causal.
- Capacidad de continuar texto y modelar probabilidades de secuencias, propia de un modelo preentrenado sin ajuste instructivo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declara ningún idioma).
- No se documentan capacidades especiales (modo thinking, visión, audio).
- Al ser un checkpoint de preentrenamiento sin ajuste, no cabe esperar comportamiento de instrucciones ni formato conversacional.

## Casos de uso

- Investigación en optimizadores: el checkpoint permite reproducir y analizar el efecto del optimizador Muon con learning rate 2e-3 en un modelo de 400M, comparándolo con variantes entrenadas con AdamW u otros optimizadores.
- Estudio de variantes arquitectónicas: sirve para evaluar empíricamente la variante "full attention residual" frente a arquitecturas transformer convencionales del mismo tamaño.
- Experimentos de escalado de proporciones (aspect ratio): el prefijo del repositorio sugiere que el modelo forma parte de una familia de experimentos sobre la relación entre profundidad, anchura y número de parámetros; este checkpoint sería una de las configuraciones de referencia.
- Punto de partida para fine-tuning: al ser un modelo de 400M, puede ajustarse en una sola GPU consumer para tareas downstream específicas, siempre que se convierta primero el checkpoint a un formato cargable.
- Reproducibilidad de pipelines de OLMo-core: útil para validar flujos de carga con `load_model_and_optim_state()` y para verificar la integridad de checkpoints distribuidos.
- Análisis de tokenizador y del estado de entrenamiento en el paso 7600: permite inspeccionar la evolución del modelo a mitad de entrenamiento y comparar con checkpoints posteriores si se publican.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 400M parámetros, en fp16 o bf16 se requieren aproximadamente 0.8 GB solo para los pesos; en fp32, unos 1.6 GB. La VRAM real dependerá de la longitud de contexto y del tamaño de lote, no documentados.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; una RTX 3060 o superior sería suficiente en términos de memoria.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más, aunque no se ha verificado con el checkpoint real.
- Opciones de despliegue: el checkpoint no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; requiere OLMo-core para cargarlo y, presumiblemente, una conversión previa a safetensors para usarlo con otras herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| fullattnres-muon-lr2e-3-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | checkpoint OLMo-core | 0 descargas, investigación |
| OLMo 1B (Allen Institute for AI) | ~1B | 2048 tokens (version original) | Apache 2.0 | safetensors, GGUF | pública y ampliamente usada |
| Pythia-410M (EleutherAI) | ~410M | 2048 tokens | Apache 2.0 | safetensors | pública, referencia en investigación |
| TinyLlama-1.1B | ~1.1B | 2048 tokens | Apache 2.0 | safetensors, GGUF | pública, orientada a uso práctico |

La comparación es aproximada: los tres modelos alternativos son checkpoints de investigación o modelos pequeños ampliamente documentados, mientras que el modelo analizado carece de model card descriptiva, licencia declarada y formato estándar, lo que limita cualquier comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- No es un export de Hugging Face: no funciona con `from_pretrained()` ni con la mayoría de frameworks de inferencia sin conversión previa.
- Licencia no declarada: no se puede asumir uso comercial permitido; la ausencia de licencia es un riesgo legal relevante.
- Modelo de preentrenamiento sin ajuste: no sigue instrucciones y puede generar contenido incoherente o inapropiado en diálogo.
- Riesgo de alucinación inherente a un modelo de 400M entrenado solo con objetivo de modelado de lenguaje.
- Sin información sobre sesgos, composición del dataset ni filtrado de datos.
- Idiomas soportados no declarados; no se puede garantizar calidad en castellano ni en ningún otro idioma.
- Longitud de contexto desconocida, lo que impide planificar su uso en tareas de contexto largo.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- El checkpoint corresponde al paso 7600, no necesariamente al final del entrenamiento; su calidad puede ser inferior a la de un modelo completamente entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L28-pretrain
- Librería OLMo-core (referenciada en la model card): no se proporciona enlace directo en la información disponible
- Paper o blog del experimento: no disponible
- Demo: no disponible
