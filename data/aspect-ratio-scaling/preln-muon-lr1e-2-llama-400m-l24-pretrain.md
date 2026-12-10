# aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L24-pretrain

## Resumen

`preln-muon-lr1e-2-llama-400M-L24-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de tipo LLaMA con aproximadamente 400 millones de parámetros y 24 capas, entrenado con el framework OLMo-core. Su nombre indica que emplea normalización pre-LN, el optimizador Muon y una tasa de aprendizaje de 1e-2, lo que lo sitúa en la línea de experimentos sobre optimizadores alternativos a AdamW para el entrenamiento de transformers.

El repositorio no contiene un modelo listo para usar con `from_pretrained()`, sino un checkpoint distribuido en formato nativo de OLMo-core, con el estado del modelo y del optimizador en el paso 7600. Esto lo convierte en material de reproducibilidad para investigadores interesados en dinámicas de entrenamiento, no en un modelo desplegable para aplicaciones de producción.

Su relevancia es acotada y experimental: no hay model card descriptiva, ni datos de benchmarks, ni licencia declarada, ni idiomas especificados. Debe tratarse como un artefacto de investigación reproducible más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA (pre-LN), framework OLMo-core |
| Parametros totales | ~400M (indicado en el nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de estilo LLaMA con normalización pre-LN y 24 capas, según se desprende del identificador `llama-400M-L24`. El entrenamiento se realizó con OLMo-core, la librería de entrenamiento del proyecto OLMo de AI2, y emplea el optimizador Muon con una tasa de aprendizaje de 1e-2. El checkpoint corresponde al paso 7600 de un proceso de preentrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases posteriores de ajuste (SFT, RLHF o DPO). Tampoco se documentan innovaciones adicionales más allá del uso de Muon como optimizador. El repositorio conserva el layout original del checkpoint para permitir reproducibilidad y una eventual conversión posterior.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje entrenado con objetivo de modelado causal, puede generar texto autocompletado.
- Capacidades específicas (razonamiento, código, matemáticas) no documentadas ni evaluadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre optimizadores: el checkpoint permite reproducir y analizar el comportamiento de Muon frente a AdamW en modelos de 400M, comparando curvas de pérdida y estabilidad del entrenamiento.
- Estudios de escalado de aspect ratio: el prefijo `aspect-ratio-scaling` sugiere que el modelo forma parte de una batería experimental sobre relaciones de aspecto en arquitecturas transformer; sirve como punto de comparación dentro de esa serie.
- Reproducibilidad de experimentos: al conservar el layout original y el estado del optimizador en el paso 7600, permite reanudar o auditar el entrenamiento con utilidades de OLMo-core.
- Fine-tuning académico: puede servir como inicialización para tareas downstream en entornos con recursos limitados, dado su tamaño de 400M.
- Baseline en evaluación de frameworks: útil para validar pipelines de carga y conversión de checkpoints OLMo-core frente a otros formatos (safetensors, GGUF).
- Docencia y formación: ejemplo práctico de checkpoint distribuido y de las diferencias entre un artefacto de entrenamiento y un modelo publicado para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~400M en FP16 se estiman en torno a 1-2 GB de pesos, aunque al tratarse de un checkpoint de entrenamiento con estado del optimizador el espacio en disco es de 1,8 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí para inferencia en FP16/BF16 tras conversión, aunque no está documentado.
- Opciones de despliegue: no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin una conversión previa desde el formato OLMo-core. Requiere `load_model_and_optim_state()` de OLMo-core.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| preln-muon-lr1e-2-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core, no `from_pretrained()` |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Safetensors, ampliamente soportado |
| OLMo-1B | 1,2B | 2048 | Apache 2.0 | Safetensors + OLMo-core |
| Qwen2.5-0.5B | ~500M | 32768 | Apache 2.0 | Safetensors, GGUF, múltiples runtimes |

La comparación es orientativa: el modelo de `aspect-ratio-scaling` es un artefacto de investigación sin datos públicos de rendimiento, mientras que las alternativas son modelos publicados con evaluación y soporte de despliegue.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido que requiere OLMo-core para su carga.
- No se declara licencia, por lo que el uso comercial queda sin marco legal claro.
- No hay información sobre sesgos, alucinaciones ni comportamiento en idiomas distintos del inglés (si acaso fue entrenado en inglés).
- No se documentan datos de entrenamiento, lo que impide evaluar procedencia, calidad y posibles contaminaciones.
- El checkpoint incluye estado del optimizador, lo que incrementa el tamaño y no es óptimo para inferencia.
- Sin benchmarks ni evaluaciones publicadas, no es posible comparar su calidad con modelos equivalentes.
- El identificador sugiere un contexto experimental (depthbench, aspect ratio scaling); no debe asumirse que sea un modelo final o validado.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L24-pretrain
- OLMo-core (repositorio oficial): https://github.com/allenai/OLMo-core
- Proyecto OLMo de AI2: https://allenai.org/olmo
