# aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L20-pretrain

## Resumen

`blockattnres-muon-lr2e-3-llama-400M-L20-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros y 20 capas, entrenado con la librería OLMo-core, presumiblemente como parte de un estudio sobre escalado de la relación de aspecto (aspect ratio scaling) y variantes de atención con conexiones residuales por bloque (block attention residuals). El nombre también indica el uso del optimizador Muon con una tasa de aprendizaje de 2e-3.

El repositorio contiene únicamente los archivos de checkpoint distribuido en formato nativo de OLMo-core, correspondientes al paso de entrenamiento 7600, junto con el tokenizador. No es un export listo para `from_pretrained()` de Transformers, sino un artefacto de entrenamiento pensado para reproducibilidad y posterior conversión. El tamaño del repositorio es de 1,9 GB y no cuenta con descargas ni interacciones en el momento de la consulta.

Por su naturaleza (checkpoint intermedio de un experimento de investigación, sin model card descriptiva más allá de las instrucciones de carga, sin licencia declarada y sin benchmarks publicados), debe considerarse material para investigadores interesados en reproducir o analizar el entrenamiento, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con variante de atención por bloques (blockattnres), implementado en OLMo-core |
| Parametros totales | ~400M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de OLMo-core (no safetensors estándar ni GGUF) |

## Arquitectura y entrenamiento

El nombre del modelo sugiere una arquitectura tipo LLaMA con 20 capas y aproximadamente 400M de parámetros, modificada para incorporar "block attention residuals" (conexiones residuales a nivel de bloque en la atención), una variante experimental que probablemente altera cómo se agregan las salidas de atención a lo largo de la profundidad de la red. El entrenamiento se realizó con OLMo-core, el framework de entrenamiento del ecosistema OLMo de Allen AI, usando el optimizador Muon con tasa de aprendizaje 2e-3.

El checkpoint corresponde al paso 7600 de un entrenamiento de preentrenamiento (pretrain). No se dispone de información sobre el número total de tokens vistos, la composición del dataset, si hubo fases de ajuste fino supervisado o preferencias (RLHF/DPO), ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. La model card solo documenta el contenido del repositorio y las instrucciones de carga mediante `load_model_and_optim_state()`.

## Capacidades

- Generación de texto causal: el modelo es un LM causal estándar, por lo que puede generar texto autoregresivamente.
- Razonamiento y código: no hay evidencia publicada de capacidades específicas; al ser un checkpoint de preentrenamiento de 400M, se espera un rendimiento limitado en tareas complejas.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Carga programática: requiere utilidades de OLMo-core (`load_model_and_optim_state()`), no es compatible directamente con `AutoModelForCausalLM.from_pretrained()`.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con OLMo-core para verificar los resultados del estudio de block attention residuals y aspect ratio scaling, comparando curvas de pérdida y comportamiento frente a variantes baseline.
- Análisis de arquitecturas alternativas de atención: inspeccionar cómo se implementan las conexiones residuales por bloque y evaluar su efecto en la propagación de gradientes y en la estabilidad del entrenamiento.
- Estudio del optimizador Muon: utilizar el checkpoint como punto de partida para experimentos que comparen Muon con AdamW a la misma tasa de aprendizaje en modelos de 400M.
- Conversión a formatos estándar: transformar el checkpoint distribuido a safetensors y a un `config.json` de Transformers para facilitar su uso en pipelines de evaluación existentes.
- Fine-tuning posterior: emplear el checkpoint como inicialización para tareas downstream específicas (clasificación, generación acotada) en entornos de investigación con recursos moderados.
- Benchmarking de frameworks de entrenamiento: comparar el rendimiento y la estabilidad de OLMo-core frente a otros frameworks (Megatron-LM, nanotron) en modelos de escala 400M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~400M parámetros en fp16 requiere aproximadamente 0,8 GB solo para pesos; en fp32, unos 1,6 GB. Sumando activaciones y overhead, cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; para entrenamiento o fine-tuning se recomienda al menos 16-24 GB (RTX 4090, A10, A100).
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas de gama media y alta.
- Opciones de despliegue: el checkpoint requiere OLMo-core para carga nativa; para usar vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión previa a safetensors/GGUF con un `config.json` compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| blockattnres-muon-lr2e-3-llama-400M-L20-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core, sin export estándar |
| OLMo-1B (Allen AI) | 1.2B | 2048 | Apache 2.0 | Pesos safetensors, Transformers |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Pesos safetensors, GGUF, amplio ecosistema |
| Pythia-410M (EleutherAI) | 410M | 2048 | Apache 2.0 | Pesos safetensors, Transformers |

La comparación es aproximada: el modelo aquí descrito es un checkpoint de investigación sin documentación de rendimiento, mientras que las alternativas son modelos publicados con benchmarks, licencias claras y formatos estándar. Para selección en producción, las alternativas de la tabla son preferibles salvo que el objetivo sea reproducir el experimento concreto.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido intermedio (paso 7600) de un experimento de investigación.
- Licencia no declarada: no se puede asumir uso comercial permitido; consultar con el autor antes de cualquier uso fuera de investigación.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas estándar (MMLU, HumanEval, GSM8K).
- Idiomas no declarados: se desconoce la composición lingüística del corpus de entrenamiento.
- Riesgo de alucinación: inherente a cualquier LM causal de 400M preentrenado sin alineación posterior documentada.
- Sesgos: no documentados; un modelo de este tamaño y sin filtrado declarado probablemente reproduce sesgos del corpus.
- Formato propietario: requiere OLMo-core y conversión manual para su uso en herramientas estándar.
- Contexto desconocido: no se especifica la longitud máxima de secuencia soportada.
- Sin garantías de mantenimiento: repositorio con 0 descargas y 0 likes, sin señales de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Repositorio OLMo (Allen AI): https://github.com/allenai/OLMo
- Paper de Muon (optimizador): no disponible en la información proporcionada
- Paper de block attention residuals: no disponible en la información proporcionada
