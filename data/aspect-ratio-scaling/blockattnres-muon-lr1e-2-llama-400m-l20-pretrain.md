# aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L20-pretrain

## Resumen

El modelo `blockattnres-muon-lr1e-2-llama-400M-L20-pretrain` es un checkpoint de investigación publicado por la organización `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal (causal-LM) de aproximadamente 400 millones de parámetros con 20 capas, entrenado desde cero bajo el marco de trabajo OLMo-core. El nombre indica que incorpora una variante arquitectónica denominada "blockattnres" (probablemente atención con residuales por bloques), optimizador Muon con una tasa de aprendizaje de 1e-2 y una configuración tipo Llama. El checkpoint corresponde al paso 7600 de un entrenamiento de preentrenamiento.

Su relevancia es fundamentalmente experimental: no es un modelo listo para producción ni una exportación estándar de Hugging Face, sino un volcado crudo de los ficheros de entrenamiento distribuido. Está pensado para reproducibilidad, análisis de dinámicas de entrenamiento y posible conversión posterior. El repositorio ocupa 1,9 GB e incluye 110 ficheros, entre ellos el tokenizador.

La información disponible sobre el modelo es muy limitada: no hay model card descriptiva más allá de las notas de carga, no se publican resultados de benchmarks, no se especifica la licencia ni los idiomas soportados. Cualquier evaluación de sus capacidades requeriría cargar el checkpoint con las utilidades de OLMo-core y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con variante "blockattnres" (detalles no disponibles) |
| Parametros totales | Aproximadamente 400M (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint crudo, no cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF) |
| Libreria | olmo-core |
| Paso de entrenamiento incluido | step7600 |
| Tamano del repositorio | 1,9 GB (1,77 GiB de ficheros seleccionados) |
| Numero de ficheros | 110 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 20 capas y aproximadamente 400 millones de parámetros, en la línea de las configuraciones Llama. El prefijo "blockattnres" sugiere una modificación en el mecanismo de atención o en las conexiones residuales organizadas por bloques, aunque la model card no detalla en qué consiste exactamente. El sufijo "muon-lr1e-2" indica que el entrenamiento empleó el optimizador Muon con una tasa de aprendizaje de 1e-2, una elección poco habitual frente a AdamW que está ganando tracción en la investigación reciente sobre optimizadores para LLM.

El entrenamiento se realizó dentro del ecosistema OLMo-core, la infraestructura de entrenamiento abierta de AllenAI, y el checkpoint corresponde al paso 7600. No se especifica el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio conserva el diseño original del checkpoint para permitir reproducibilidad y una eventual conversión a formatos estándar.

## Capacidades

- Generación de texto autoregresiva como modelo causal-LM de preentrenamiento.
- Capacidad base de modelado del lenguaje; no se documentan habilidades específicas (código, matemáticas, razonamiento) más allá de lo que emerge del preentrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Al ser un checkpoint crudo, no es directamente consumible por pipelines estándar de Hugging Face; requiere carga con `load_model_and_optim_state()` de OLMo-core.

## Casos de uso

- Reproducción de experimentos de entrenamiento: el checkpoint permite reanudar o auditar el entrenamiento en el paso 7600 con las utilidades de OLMo-core, útil para validar resultados de investigación sobre el optimizador Muon.
- Estudio de optimizadores alternativos: investigadores que comparan Muon frente a AdamW pueden usar este checkpoint como referencia empírica de un modelo de 400M entrenado con lr=1e-2.
- Análisis de la variante blockattnres: permite inspeccionar los pesos y el comportamiento de la modificación arquitectónica propuesta por el grupo aspect-ratio-scaling.
- Conversión a formatos estándar: el repositorio está pensado explícitamente para una conversión posterior a safetensors o GGUF, habilitando su uso en ecosistemas como transformers o llama.cpp una vez transformado.
- Investigación sobre escalado de proporciones (aspect ratio scaling): dado el nombre de la organización, el modelo sirve como punto de datos en estudios sobre relaciones de aspecto y asignación de profundidad frente a anchura.
- Base para ajuste fino experimental: un modelo de 400M es manejable en hardware modesto y puede servir como punto de partida para experimentos de fine-tuning o destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 1,6 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en FP16/BF16: alrededor de 0,8 GB para pesos, más memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en media precisión; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño y adecuadas para entrenamiento o evaluación por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o superiores, siempre que se convierta el checkpoint a un formato cargable.
- Opciones de despliegue: no directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa; requiere OLMo-core para carga nativa y una conversión a safetensors/GGUF para el resto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| blockattnres-muon-lr1e-2-llama-400M-L20-pretrain | ~400M | No disponible | No disponible | Checkpoint OLMo-core | Crudo, requiere conversion |
| OLMo 1B (AllenAI) | ~1B | 2048 | Apache 2.0 | Safetensors | Listo para from_pretrained |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | Safetensors, GGUF | Listo para from_pretrained |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | Safetensors | Listo para from_pretrained |

La comparación es aproximada: los tres modelos alternativos son checkpoints de investigación o modelos pequeños con documentación completa, licencia clara y formatos estándar, mientras que el modelo de aspect-ratio-scaling es un volcado crudo sin benchmarks ni licencia publicada.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido crudo que no se carga con `from_pretrained()`.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- Sin benchmarks publicados: imposible evaluar su calidad frente a alternativas sin pruebas propias.
- Riesgo de alucinación inherente a un modelo causal-LM de preentrenamiento sin alineamiento (no consta RLHF/DPO).
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden anticipar sesgos.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con contexto largo.
- El nombre sugiere una arquitectura experimental (blockattnres) cuya estabilidad y comportamiento no están validados públicamente.
- La organización y el repositorio tienen 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Organización en Hugging Face: https://huggingface.co/aspect-ratio-scaling
