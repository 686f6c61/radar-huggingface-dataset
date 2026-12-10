# aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L20-pretrain

## Resumen

`fullattnres-muon-lr2e-3-llama-400M-L20-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros con 20 capas (L20), entrenado desde cero con la librería OLMo-core. El nombre indica que emplea atención completa con residuales ("fullattnres"), el optimizador Muon con una tasa de aprendizaje de 2e-3, y una arquitectura basada en Llama.

El repositorio no contiene un export estándar de Hugging Face, sino los ficheros crudos del checkpoint distribuido generado por el entrenamiento (raw checkpoint). Esto significa que no puede cargarse con `from_pretrained()` y requiere las utilidades de OLMo-core (`load_model_and_optim_state()`) para su uso. El checkpoint corresponde al paso 7600 de entrenamiento e incluye el tokenizador.

Por su naturaleza (checkpoint crudo de un experimento de preentrenamiento, sin model card descriptiva, sin licencia declarada y sin métricas publicadas), está orientado a reproducibilidad de investigación y experimentación con configuraciones de entrenamiento, no a uso en producción. Es relevante para quienes estudian el efecto de escalado de ratios de aspecto, el optimizador Muon o variantes de atención/residuales en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama), con atención completa y residuales ("fullattnres") |
| Parametros totales | ~400M (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint crudo OLMo-core (110 ficheros, ~1,77 GiB); no safetensors ni GGUF estándar |
| Capas | 20 (L20) |
| Optimizador | Muon, learning rate 2e-3 |
| Paso de entrenamiento | step7600 |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama con 20 capas y aproximadamente 400 millones de parámetros. El nombre sugiere el uso de atención completa con una variante de conexiones residuales ("fullattnres"), aunque la model card no detalla la innovación arquitectónica concreta. El entrenamiento se realizó con OLMo-core, el framework de entrenamiento de AI2, empleando el optimizador Muon con tasa de aprendizaje 2e-3.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El checkpoint publicado corresponde al paso 7600 y se conserva en su formato distribuido original para reproducibilidad. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal (modelo de lenguaje base, sin ajuste de instrucciones documentado).
- Razonamiento y generación de código: capacidades esperables de un LM base de 400M, sin evaluación publicada.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de entrenamiento: cargar el checkpoint con OLMo-core para replicar o continuar el preentrenamiento en el paso 7600, verificando configuraciones de Muon y atención.
- Estudio del optimizador Muon: comparar el comportamiento de este modelo frente a variantes entrenadas con AdamW para analizar convergencia y calidad en modelos pequeños.
- Investigación sobre ratios de aspecto y residuales: usar el checkpoint como base para analizar el efecto de la configuración "fullattnres" en tareas de modelado de lenguaje.
- Fine-tuning académico: partir de un LM base de 400M para ajuste supervisado en dominios concretos, con requisitos de hardware moderados.
- Evaluación comparativa de checkpoints intermedios: emplear el paso 7600 como referencia en estudios de dinámica de entrenamiento.
- Desarrollo de pipelines de conversión: usar el checkpoint crudo para probar herramientas de conversión a safetensors o GGUF y validar flujos de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~400M parámetros en fp16 requiere aproximadamente 0,8 GB de pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es suficiente para inferencia; A100/H100 no son necesarias salvo para entrenamiento.
- Cabe en GPU consumer: sí, en la mayoría de GPU con 8 GB o más.
- Opciones de despliegue: no hay export estándar; requiere OLMo-core para carga. Para inferencia práctica habría que convertir los pesos a safetensors/GGUF y usar llama.cpp, vLLM o TGI tras la conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fullattnres-muon-lr2e-3-llama-400M-L20-pretrain | ~400M | no disponible | no disponible | Checkpoint crudo OLMo-core |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente soportado |
| OLMo-1B | 1B | 2048 | Apache 2.0 | Pesos estándar, ecosistema OLMo |
| Llama-3.2-1B | 1,2B | 128k | Llama 3.2 Community License | Pesos estándar, muy extendido |

La comparación es orientativa: este checkpoint es un artefacto de investigación sin export estándar ni licencia declarada, mientras que las alternativas son modelos publicados con pesos listos para producción.

## Limitaciones y advertencias

- No es un export de Hugging Face: no funciona con `from_pretrained()`; requiere OLMo-core y utilidades específicas.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin model card descriptiva: no hay información sobre datos de entrenamiento, sesgos o evaluación.
- Riesgo de alucinación: como todo LM base sin ajuste, no está alineado ni calibrado para respuestas fiables.
- Idiomas y contexto no documentados: no se puede garantizar comportamiento multilingüe ni ventanas largas.
- Checkpoint intermedio (paso 7600): puede no representar el estado final óptimo del entrenamiento.
- Sin benchmarks: no hay evidencia pública de calidad frente a alternativas.
- Uso en producción desaconsejado sin conversión, evaluación y revisión de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
