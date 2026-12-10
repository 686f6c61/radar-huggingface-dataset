# aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L16-pretrain

## Resumen

`hc-muon-lr1e-3-llama-400M-L16-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal con arquitectura tipo Llama de aproximadamente 400 millones de parámetros y 16 capas (L16), entrenado desde cero en fase de preentrenamiento con el optimizador Muon y una tasa de aprendizaje de 1e-3. El nombre codifica las decisiones de entrenamiento: `hc` (probablemente head count o configuración de cabezas), `muon` (optimizador), `lr1e-3` (learning rate) y `L16` (número de capas).

El propósito del repositorio no es ofrecer un modelo listo para producción, sino preservar el estado bruto de un experimento dentro de un estudio de escalado de proporciones (aspect ratio scaling). Forma parte de una familia de checkpoints comparables que probablemente se usan para analizar cómo afectan las decisiones de arquitectura y optimización al rendimiento en un régimen de cómputo pequeño. El checkpoint corresponde al paso 7600 de entrenamiento.

La relevancia es acotada y experimental: no es un modelo destinado a uso general, no incluye pesos en formato `safetensors` estándar ni un export compatible con `from_pretrained()`, y no se publican resultados de evaluación ni detalles del dataset. Su interés reside en la reproducibilidad de experimentos de investigación sobre optimizadores (Muon frente a AdamW) y proporciones de arquitectura en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (16 capas) |
| Parametros totales | ~400M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint bruto, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo Llama con 16 capas y aproximadamente 400 millones de parámetros. El entrenamiento se realizó con el framework OLMo-core y el optimizador Muon, una variante de descenso por gradiente con actualizaciones ortogonalizadas pensada para mejorar la estabilidad y la eficiencia del entrenamiento. La tasa de aprendizaje empleada fue de 1e-3, un valor relativamente alto que sugiere un régimen experimental orientado a comparar dinámicas de convergencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases posteriores de ajuste fino (SFT, RLHF o DPO). El checkpoint publicado corresponde al paso 7600 y se conserva en el formato distribuido original de OLMo-core, con 110 ficheros y 2,29 GiB, incluyendo el directorio del tokenizador. No se incluye el directorio `wandb/`, por lo que los registros de entrenamiento no están disponibles en el repositorio.

## Capacidades

- Generación de texto causal autoregresiva, como modelo de lenguaje base.
- No se documentan capacidades específicas de razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el dataset de entrenamiento es desconocido.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Al ser un checkpoint de preentrenamiento sin ajuste instructivo, no se espera que siga instrucciones de forma fiable.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con las utilidades de OLMo-core (`load_model_and_optim_state()`) para replicar o continuar el entrenamiento en el paso 7600 y comparar con otras configuraciones de la familia.
- Estudio del optimizador Muon: analizar la dinámica de convergencia y la estabilidad del entrenamiento con tasa de aprendizaje 1e-3 frente a variantes con AdamW u otras tasas.
- Análisis de escalado de proporciones: comparar este modelo de 400M y 16 capas con otros checkpoints del mismo autor para estudiar cómo la relación profundidad/ancho afecta a las métricas de validación.
- Punto de partida para ajuste fino experimental: usar el checkpoint como inicialización en tareas downstream de investigación, tras convertir el formato distribuido a un formato estándar.
- Extracción de representaciones internas: inspeccionar activaciones y atención en un modelo pequeño para estudios de interpretabilidad con bajo coste computacional.
- Docencia y formación: servir como ejemplo práctico de pipeline de entrenamiento con OLMo-core y de gestión de checkpoints distribuidos en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,6 GB solo para pesos (400M × 4 bytes), más overhead de activaciones.
- VRAM estimada en bf16/fp16: aproximadamente 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precisión reducida; para entrenamiento o carga del checkpoint completo con estado del optimizador se recomienda una GPU con 16 GB o más (por ejemplo, RTX 4090, A100).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, siempre que se convierta el checkpoint a un formato cargable.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI mientras no se convierta el checkpoint; la carga requiere las utilidades de OLMo-core.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hc-muon-lr1e-3-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core | Repositorio de investigación |
| Pythia-410M | 410M | 2048 | Apache 2.0 | safetensors | Público y ampliamente usado |
| OPT-350M | 350M | 2048 | OPT-175B license | safetensors | Público |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Público, listo para inferencia |

La comparación es orientativa: los modelos alternativos son exportables y utilizables directamente, mientras que este checkpoint requiere conversión y está pensado exclusivamente para investigación.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint bruto distribuido que no se carga con `from_pretrained()`.
- No se ha publicado información sobre sesgos, dataset de entrenamiento ni evaluación de seguridad.
- Riesgo elevado de alucinación y de respuestas incoherentes al no haber pasado por ajuste instructivo.
- Longitud de contexto e idiomas soportados desconocidos; no se puede garantizar un comportamiento multilingüe.
- Licencia no especificada: no se puede asumir uso comercial permitido sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni mantenimiento documentado.
- La fecha de creación indicada (2026-12-10) es futura respecto a la mayoría de referencias, lo que conviene verificar antes de citarlo.
- No se incluyen registros de `wandb/`, lo que dificulta auditar el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L16-pretrain
- Repositorio OLMo-core: https://github.com/allenai/OLMo-core
- Documentación de Hugging Face Hub para `snapshot_download`: https://huggingface.co/docs/huggingface_hub/guides/download
