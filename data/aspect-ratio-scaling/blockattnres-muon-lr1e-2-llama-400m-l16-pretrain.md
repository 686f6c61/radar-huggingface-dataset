# aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L16-pretrain

## Resumen

El modelo `blockattnres-muon-lr1e-2-llama-400M-L16-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros y 16 capas, entrenado desde cero en régimen de preentrenamiento (pretrain) mediante la librería OLMo-core. El nombre indica que incorpora una variante arquitectónica denominada "blockattnres" (probablemente atención por bloques con conexiones residuales) y un optimizador Muon con una tasa de aprendizaje de 1e-2.

El repositorio no contiene un export estándar tipo `from_pretrained()`, sino los ficheros crudos de un checkpoint distribuido correspondientes al paso 7600 del entrenamiento. Esto lo convierte en material de interés para investigadores que quieran reproducir o auditar experimentos de escalado de proporciones (aspect ratio scaling) y comparar variantes arquitectónicas sobre una base tipo Llama.

Dado que es un checkpoint de investigación sin model card descriptiva más allá de las instrucciones de carga, no hay información publicada sobre composición del dataset, idiomas, licencia ni resultados de evaluación. Su relevancia es, por tanto, experimental y de reproducibilidad, no de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base tipo Llama) con variante "blockattnres"; 16 capas (L16) |
| Parametros totales | ~400M (según el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, sin pesos GGUF ni safetensors cuantizados publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF estándar); incluye directorio `tokenizer/` |

## Arquitectura y entrenamiento

El nombre del modelo sugiere una arquitectura transformer causal de 16 capas y ~400M de parámetros, con una modificación de atención denominada "blockattnres" y entrenada con el optimizador Muon a una tasa de aprendizaje de 1e-2. La base declarada es tipo Llama, y el framework de entrenamiento es OLMo-core, la pila de código abierto de AI2 para entrenar modelos OLMo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO o técnicas de alineación, ni sobre innovaciones adicionales (decodificación especulativa, atención lineal, etc.). El checkpoint corresponde al paso 7600 (`step7600`) y se publica como material de reproducibilidad, preservando la estructura original del directorio de entrenamiento. No se incluye el directorio `wandb/`.

## Capacidades

- Generación de texto causal: es un modelo de lenguaje autorregresivo entrenado para predecir el siguiente token.
- Razonamiento y generación de código: capacidad esperable por su naturaleza de LLM, pero no documentada ni evaluada en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Carga mediante utilidades OLMo-core (`load_model_and_optim_state()`), no mediante la API estándar de Transformers.

## Casos de uso

- Reproducción de experimentos de escalado: sirve para replicar el entrenamiento con la configuración exacta (Muon, lr 1e-2, L16, 400M) y comparar curvas de pérdida frente a otras variantes del mismo proyecto.
- Investigación en arquitecturas de atención: permite estudiar el comportamiento de la variante "blockattnres" frente a atención estándar en un modelo pequeño y controlado.
- Ablaciones de optimizadores: útil para analizar el efecto del optimizador Muon frente a AdamW en modelos de ~400M de parámetros.
- Base para fine-tuning experimental: al ser un checkpoint de preentrenamiento, puede servir como punto de partida para ajustes posteriores en dominios concretos, siempre que se convierta a un formato compatible con las herramientas de entrenamiento habituales.
- Auditoría de checkpoints distribuidos: caso de uso técnico para estudiar el formato de checkpoint de OLMo-core y practicar su conversión a safetensors u otros formatos.
- Docencia e investigación académica: modelo de tamaño contenido (1.9 GB) adecuado para experimentos en entornos con recursos limitados dentro de un grupo de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~400M de parámetros en fp16 se estiman del orden de 1-2 GB de pesos, más memoria para activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPU consumer (RTX 3060/4060 en adelante) si se convierte a un formato inferible.
- Cabe en GPU consumer: previsiblemente sí, sujeto a conversión del checkpoint.
- Opciones de despliegue: el checkpoint crudo requiere OLMo-core (`load_model_and_optim_state()`); para inferencia estándar sería necesaria una conversión previa a safetensors/GGUF y su uso con vLLM, llama.cpp, Ollama o TGI (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| blockattnres-muon-lr1e-2-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | Checkpoint crudo OLMo-core |
| OLMo 2 1B (AI2) | ~1B | 4096 (aprox.) | Apache 2.0 | Pesos safetensors en HF |
| Llama 3.2 1B | ~1.2B | 128k | Llama 3.2 Community License | Pesos safetensors en HF |
| SmolLM2 360M | ~360M | 8192 | Apache 2.0 | Pesos safetensors en HF |

La comparación con alternativas de tamaño similar se ve limitada porque el modelo aquí descrito es un checkpoint de investigación sin evaluación publicada ni formato de pesos estándar; los datos de los modelos comparables se ofrecen solo como referencia de categoría.

## Limitaciones y advertencias

- No es un export `from_pretrained()`: requiere OLMo-core y utilidades específicas para cargarlo.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin información sobre dataset, idiomas ni sesgos: no es posible evaluar riesgos de sesgo o alucinación de forma fundamentada.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas.
- Checkpoint intermedio (paso 7600): puede no corresponder al estado final óptimo del entrenamiento.
- No incluye `wandb/` ni otros artefactos de seguimiento, lo que limita la reproducibilidad completa del experimento.
- No apto para producción sin conversión, evaluación y revisión de licencia previas.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L16-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
