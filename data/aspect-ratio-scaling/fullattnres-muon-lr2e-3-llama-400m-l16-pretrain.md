# aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L16-pretrain

## Resumen

`fullattnres-muon-lr2e-3-llama-400M-L16-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal (causal-lm) de aproximadamente 400 millones de parámetros y 16 capas, entrenado desde cero con la librería OLMo-core. El nombre sugiere un estudio sobre escalado de proporciones de aspecto (aspect ratio scaling) en arquitecturas transformer, con atención completa más residual (full attention residual) y optimizador Muon con una tasa de aprendizaje de 2e-3.

El repositorio no contiene un export listo para `from_pretrained()`, sino los ficheros de checkpoint distribuido en formato nativo de OLMo-core, preservando el layout original del directorio de entrenamiento. Incluye únicamente el paso `step7600` y el tokenizador asociado, con 110 ficheros y 1,76 GiB de tamaño seleccionado (1,9 GB de repositorio completo).

Por su naturaleza (checkpoint crudo de preentrenamiento, sin ajuste fino ni publicación de resultados de evaluación), es relevante para investigadores que quieran reproducir o inspeccionar el efecto de las decisiones de escalado de proporciones y del optimizador Muon en un modelo pequeño, no para uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con atención completa y residual; detalles internos no disponibles |
| Parametros totales | Aproximadamente 400M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint crudo, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (raw-checkpoint), no safetensors ni GGUF |
| Libreria | olmo-core |
| Pasos de entrenamiento incluidos | step7600 |
| Tamano del repositorio | 1,9 GB (1,76 GiB seleccionados, 110 ficheros) |
| Tokenizador | Incluido en `tokenizer/` |

## Arquitectura y entrenamiento

La información disponible solo permite confirmar que se trata de un transformer causal de tipo Llama con 16 capas y aproximadamente 400M de parámetros, entrenado con OLMo-core. El nombre indica la variante "fullattnres" (atención completa con residual, presumiblemente una modificación de la conexión residual o de la atención), el uso del optimizador Muon y una tasa de aprendizaje de 2e-3. El checkpoint corresponde al paso 7600 de preentrenamiento.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO o innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El repositorio preserva el layout original del directorio de entrenamiento (`/fast/wangk/ckpt/depthbench/pretrain-fullattnres-llama-400M-L16-muon-lr2e-3`) para reproducibilidad y conversión posterior.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje causal preentrenado, puede generar texto autocompletando secuencias, aunque no se ha documentado su calidad.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- No se ha documentado modo thinking, visión ni audio.
- Uso previsto: inspección e investigación del checkpoint, no inferencia lista para producción.

## Casos de uso

- Reproducción de experimentos de escalado: descargar el checkpoint con `snapshot_download` y cargarlo con las utilidades de OLMo-core (`load_model_and_optim_state()`) para reproducir el entrenamiento o comparar variantes de proporciones de aspecto.
- Estudio del optimizador Muon: analizar el efecto de Muon con lr=2e-3 frente a AdamW en un modelo de 400M y 16 capas, comparando curvas de pérdida y pesos finales.
- Investigación sobre atención y residuales: inspeccionar la variante "fullattnres" para entender cómo afecta a la propagación de gradientes y a la estabilidad del entrenamiento.
- Base para ajuste fino experimental: partir de este checkpoint preentrenado para tareas downstream en entornos de investigación, tras convertir los pesos a un formato estándar.
- Conversión y publicación de pesos: usar el layout preservado para generar un export compatible con `from_pretrained()` y facilitar la reutilización por la comunidad.
- Docencia y formación: servir como ejemplo práctico de flujo de trabajo con OLMo-core, checkpoints distribuidos y tokenizadores incluidos.
- Auditoría de tokenizador: analizar el tokenizador incluido en `tokenizer/` para estudiar decisiones de vocabulario en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB solo para pesos (400M × 2 bytes), más memoria para activaciones y KV cache; en fp32, unos 1,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para cargar los pesos; para entrenamiento o ajuste fino se recomienda al menos 16-24 GB (RTX 4090, A100).
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: el checkpoint no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI; requiere cargarlo con OLMo-core o convertirlo previamente a safetensors/GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fullattnres-muon-lr2e-3-llama-400M-L16-pretrain | ~400M | No disponible | No disponible | Checkpoint crudo OLMo-core |
| OLMo 1B (AllenAI) | ~1B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente disponible |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | Pesos safetensors y GGUF |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | Pesos safetensors, orientado a investigación |

La comparación es aproximada: los modelos alternativos tienen documentación pública de contexto, licencia y benchmarks, mientras que este checkpoint carece de esos datos. Su interés es experimental, no de rendimiento frente a modelos comerciales.

## Limitaciones y advertencias

- Checkpoint crudo: no es un export `from_pretrained()`; requiere OLMo-core y conocimiento del layout distribuido para cargarlo.
- Sin datos de evaluación: no hay benchmarks, por lo que se desconoce su calidad real en generación, razonamiento o código.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas no declarados: se desconoce si el tokenizador y los datos cubren castellano u otros idiomas.
- Riesgo de alucinación y sesgos: inherente a cualquier modelo de lenguaje preentrenado sin alineación documentada; no se han publicado evaluaciones de sesgo.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo.
- Sin versiones cuantizadas: no hay GGUF ni AWQ, lo que limita el despliegue en entornos de inferencia estándar.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni issues conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/fullattnres-muon-lr2e-3-llama-400M-L16-pretrain
- OLMo-core (librería de entrenamiento): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
