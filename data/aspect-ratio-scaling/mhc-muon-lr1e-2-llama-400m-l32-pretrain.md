# aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L32-pretrain

## Resumen

El modelo `mhc-muon-lr1e-2-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por la organización `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros con arquitectura tipo Llama de 32 capas, entrenado desde cero en fase de preentrenamiento con el optimizador Muon y una tasa de aprendizaje de 1e-2. El nombre del repositorio sugiere que forma parte de un estudio comparativo sobre escalado de ratios de aspecto (aspect ratio scaling) y sobre el efecto del optimizador Muon frente a AdamW en modelos pequeños.

El checkpoint corresponde al paso 7600 de entrenamiento y se distribuye en formato nativo de OLMo-core, no como exportación estándar de Hugging Face. Esto significa que no puede cargarse con `from_pretrained()` de transformers de forma directa, sino que requiere las utilidades de OLMo-core para reconstruir el estado del modelo y del optimizador. El repositorio ocupa 2,5 GB e incluye 110 ficheros entre pesos distribuidos (shards), estado del optimizador y tokenizador.

Su relevancia es principalmente académica: sirve como artefacto reproducible para estudiar dinámicas de entrenamiento, elección de optimizador y configuraciones de profundidad en modelos pequeños. No está pensado como modelo de producción ni como base para aplicaciones finales, y de hecho no se ha publicado información sobre licencia, idiomas o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (32 capas) |
| Parametros totales | ~400M (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (no safetensors estándar, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con 32 capas y aproximadamente 400 millones de parámetros, siguiendo el diseño Llama (atención multi-cabeza con RoPE, capas pre-norm, SwiGLU en el FFN). El entrenamiento se realizó con OLMo-core, el framework de entrenamiento del proyecto OLMo de AI2, e incluye el estado del optimizador en el checkpoint, lo que permite reanudar el entrenamiento de forma exacta.

El optimizador empleado es Muon con tasa de aprendizaje 1e-2, una elección poco habitual en modelos Llama estándar (que suelen usar AdamW) y que apunta a un experimento comparativo sobre optimizadores ortogonales. El nombre "mhc" podría referirse a una variante de configuración interna del experimento (no documentada en la model card). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del uso de Muon y del estudio de aspect ratio scaling.

## Capacidades

- Generación de texto autoregresiva básica (modelo causal de lenguaje).
- Razonamiento y conocimiento factual limitados por su tamaño y por tratarse de un checkpoint de preentrenamiento sin ajuste fino.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- No dispone de modo thinking, visión ni audio.
- Utilizable como base para experimentos de ajuste fino e investigación sobre dinámicas de entrenamiento.

## Casos de uso

- Investigación sobre optimizadores: permite reproducir y analizar el efecto de Muon con lr=1e-2 frente a AdamW en un transformer de 400M, reanudando el entrenamiento desde el paso 7600 con el estado del optimizador incluido.
- Estudios de escalado de ratios de aspecto: sirve como punto de comparación dentro de la familia de experimentos de `aspect-ratio-scaling` para medir cómo varía la pérdida y la calidad con la profundidad y el ancho del modelo.
- Reproducibilidad de pipelines OLMo-core: útil para validar flujos de carga con `load_model_and_optim_state()` y conversión posterior a formatos estándar.
- Base para ajuste fino supervisado: al ser un modelo pequeño, puede ajustarse en una sola GPU para tareas de clasificación, generación controlada o experimentos de destilación.
- Benchmarking interno de infraestructura: su tamaño (~400M, 2,5 GB) lo hace adecuado para probar throughput de frameworks de entrenamiento e inferencia en hardware modesto.
- Docencia y formación: ejemplo práctico de checkpoint distribuido y de diferencias entre formato nativo de framework y exportación Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~400M en fp16 se estiman en torno a 1 GB de pesos más overhead de activaciones, aunque al ser un checkpoint OLMo-core requiere conversión previa.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia tras conversión; A100/H100 no necesarias por tamaño, pero útiles para reentrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares, una vez convertido a un formato estándar.
- Opciones de despliegue: OLMo-core para carga nativa; tras conversión, vLLM, llama.cpp u Ollama serían viables, aunque no hay scripts de conversión publicados en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mhc-muon-lr1e-2-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | checkpoint OLMo-core |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | pesos HF estándar |
| TinyLlama 1.1B | ~1.1B | 2048 | Apache 2.0 | pesos HF estándar |
| Pythia 410M | ~410M | 2048 | Apache 2.0 | pesos HF estándar |

La comparación es aproximada: los tres modelos alternativos son exportaciones estándar con licencia permisiva y evaluación publicada, mientras que este checkpoint no ofrece ninguno de esos elementos. Su valor diferencial es el experimento de optimizador y la reproducibilidad del entrenamiento, no el rendimiento final.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint de preentrenamiento sin ajuste fino ni evaluación.
- Requiere OLMo-core para cargarse; no funciona con `from_pretrained()` de transformers.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Riesgo elevado de alucinación y salidas incoherentes por falta de alineación (sin RLHF/DPO).
- Sesgos desconocidos al no documentarse la composición del dataset de entrenamiento.
- Longitud de contexto no publicada, lo que impide planificar aplicaciones de contexto largo.
- Sin benchmarks publicados: imposible comparar su calidad de forma objetiva.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L32-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo (AI2): https://allenai.org/olmo
