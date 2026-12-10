# aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L24-pretrain

## Resumen

`preln-muon-lr5e-3-llama-400M-L24-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 24 capas (L24), entrenado desde cero mediante preentrenamiento sobre un corpus no especificado. El nombre indica el uso de normalización pre-LN, el optimizador Muon y una tasa de aprendizaje de 5e-3, lo que lo sitúa en la línea de trabajos experimentales sobre optimizadores alternativos a AdamW en modelos pequeños.

El repositorio no contiene un export estándar de Hugging Face, sino un checkpoint distribuido en bruto (raw checkpoint) generado con la librería `olmo-core`. Esto significa que no puede cargarse con `from_pretrained()` de Transformers y requiere utilidades específicas de OLMo-core para su carga. El checkpoint corresponde al paso 7600 de entrenamiento e incluye el tokenizador utilizado.

Por su naturaleza, no es un modelo pensado para uso en producción ni para aplicaciones finales, sino un artefacto de reproducibilidad para estudiar el efecto de decisiones de arquitectura y optimización (Muon, pre-LN, escalado de aspect ratio) en modelos de lenguaje de escala reducida. La información pública disponible es muy limitada: no se detallan datos de entrenamiento, licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (pre-LN), según nomenclatura del nombre del modelo |
| Parámetros totales | ~400M (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido en bruto de OLMo-core (no safetensors estándar ni GGUF) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura tipo Llama con 24 capas y normalización pre-LN, entrenada con el optimizador Muon a una tasa de aprendizaje de 5e-3. Muon es un optimizador basado en ortogonalización de actualizaciones mediante iteraciones de Newton-Schulz, propuesto como alternativa a AdamW para el entrenamiento de redes neuronales, y su uso aquí sugiere un experimento comparativo sobre estabilidad y convergencia en modelos pequeños. El prefijo `preln` confirma el uso de LayerNorm aplicado antes de cada subcapa.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino supervisado o RLHF. El checkpoint corresponde al paso 7600 (`step7600`) y se distribuye en el formato nativo de OLMo-core, preservando la estructura original del directorio de entrenamiento para facilitar la reproducibilidad y una eventual conversión. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal: el modelo es un LM causal entrenado desde cero, por lo que su capacidad generativa depende enteramente de los datos de preentrenamiento, no documentados.
- Razonamiento y matemáticas: no disponible evidencia de capacidades específicas.
- Generación de código: no disponible evidencia de capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el tokenizador incluido podría permitir inferir el vocabulario, pero no se detalla.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos sobre optimizadores: el checkpoint permite reproducir el entrenamiento con Muon a lr=5e-3 y comparar curvas de pérdida frente a AdamW en un modelo de 400M y 24 capas.
- Estudio del efecto de pre-LN en estabilidad del entrenamiento: al ser un checkpoint intermedio (paso 7600), permite analizar gradientes y activaciones en un punto concreto del entrenamiento.
- Investigación sobre escalado de aspect ratio: el prefijo `aspect-ratio-scaling` del autor sugiere que el modelo forma parte de un barrido sobre relaciones de aspecto (profundidad vs. anchura); el checkpoint sirve como punto de comparación en dicho barrido.
- Conversión y publicación de checkpoints: el repositorio documenta el flujo de carga con `load_model_and_optim_state()` de OLMo-core, útil como referencia para quienes necesiten convertir checkpoints distribuidos a formatos estándar.
- Evaluación de tokenizadores: el directorio `tokenizer/` incluido permite analizar el vocabulario y la tokenización empleados en el preentrenamiento.
- Docencia y experimentación en entornos académicos: un modelo de 400M en formato bruto es adecuado para prácticas de carga de checkpoints distribuidos y análisis de estados de optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~400M en precisión fp16 se estiman del orden de 1-2 GB solo de pesos, aunque el checkpoint incluye estado del optimizador y requiere conversión previa para inferencia estándar.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer con 8-16 GB sería suficiente una vez convertido el checkpoint.
- ¿Cabe en GPU consumer?: probablemente sí tras la conversión, aunque no hay confirmación oficial.
- Opciones de despliegue: OLMo-core para carga del checkpoint bruto; para inferencia tras conversión podrían emplearse vLLM, llama.cpp o TGI, aunque no se documenta ningún flujo de conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| preln-muon-lr5e-3-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core | Repo de investigación |
| OLMo 1B (AllenAI) | ~1B | 2048 | Apache 2.0 | Safetensors | Público |
| TinyLlama 1.1B | ~1.1B | 2048 | Apache 2.0 | Safetensors, GGUF | Público |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | Safetensors | Público |

La comparación es aproximada: los modelos alternativos son exports estándar con licencia y documentación completas, mientras que este checkpoint es un artefacto de investigación sin licencia declarada ni formato de carga estándar.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint bruto que requiere utilidades de OLMo-core para su carga.
- Licencia no especificada: no puede asumirse uso comercial permitido.
- Sin documentación de datos de entrenamiento: se desconocen sesgos, composición del corpus e idiomas cubiertos.
- Riesgo elevado de alucinación y baja calidad generativa esperable en un modelo de 400M preentrenado sin ajuste fino.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar.
- Estado del optimizador incluido: el tamaño del repositorio (1.8 GB) sugiere que contiene pesos y posiblemente estados del optimizador, lo que complica la conversión a formatos de inferencia.
- Fecha de creación futura en los metadatos (2026): conviene verificar la autenticidad y el contexto del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L24-pretrain
- OLMo-core (librería de entrenamiento): https://github.com/allenai/OLMo-core
- Muon (optimizador): no disponible enlace oficial en la información proporcionada.
