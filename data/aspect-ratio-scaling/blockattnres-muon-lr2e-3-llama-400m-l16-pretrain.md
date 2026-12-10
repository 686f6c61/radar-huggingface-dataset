# aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L16-pretrain

## Resumen

blockattnres-muon-lr2e-3-llama-400M-L16-pretrain es un checkpoint de investigación publicado por el usuario aspect-ratio-scaling dentro de un experimento de preentrenamiento a escala reducida. Se trata de un modelo de lenguaje causal con arquitectura tipo Llama, aproximadamente 400 millones de parámetros y 16 capas, entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3. El nombre sugiere la incorporación de una variante de atención denominada "blockattnres" (block attention residual), aunque la model card no documenta sus detalles técnicos.

El repositorio no contiene un export estándar para `from_pretrained()`, sino los ficheros crudos de un checkpoint distribuido generado con OLMo-core. Incluye el directorio `step7600` (último paso de entrenamiento) y un tokenizador propio, con un total de 110 ficheros y 1,76 GiB. Para utilizarlo es necesario descargar el repositorio y cargarlo con las utilidades de OLMo-core, como `load_model_and_optim_state()`.

Su relevancia es fundamentalmente experimental: sirve para reproducir y auditar un entrenamiento concreto (Muon, learning rate 2e-3, 400M de parámetros, 16 capas) y para estudiar variantes de atención. No es un modelo listo para producción ni para uso directo con las herramientas habituales de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con variante de atención "blockattnres" (detalles no disponibles) |
| Parámetros totales | ~400M (según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint crudo, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (raw), no safetensors estándar ni GGUF |
| Optimizador de entrenamiento | Muon, learning rate 2e-3 |
| Pasos de entrenamiento | 7600 (último step incluido) |
| Tokenizador | incluido en `tokenizer/` |
| Tamaño del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer causal tipo Llama con 16 capas y en torno a 400 millones de parámetros. El nombre indica el uso de una atención denominada "blockattnres", presumiblemente una variante de atención por bloques con conexiones residuales, si bien la model card no aporta especificación alguna sobre su funcionamiento, número de cabezas, dimensión oculta ni estrategia de posicionamiento. Tampoco se documenta la longitud de contexto nativa.

El entrenamiento se realizó con OLMo-core, el framework de entrenamiento de AI2, empleando el optimizador Muon con una tasa de aprendizaje de 2e-3. El checkpoint corresponde al paso 7600, lo que sugiere un preentrenamiento de duración corta o de escala reducida, coherente con un experimento de ablación. No se especifican el volumen de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El repositorio conserva la estructura original del checkpoint distribuido para facilitar la reproducibilidad y una eventual conversión posterior.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje causal preentrenado, puede completar texto y generar secuencias, aunque sin ajuste de instrucciones.
- Razonamiento y conocimiento general: capacidad limitada por su tamaño (~400M) y por un preentrenamiento presumiblemente corto (7600 pasos).
- Código y matemáticas: no documentado; previsiblemente débil a esta escala y sin ajuste específico.
- Tool calling / function calling: no disponible; no hay indicios de entrenamiento para ello.
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Capacidades multilingües: no documentadas; el tokenizador incluido no especifica cobertura idiomática.
- Modo thinking, visión o audio: no disponible.
- Uso como base para experimentación: es su principal valor, al permitir cargar el estado del modelo y del optimizador con OLMo-core.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: cargar el checkpoint con `load_model_and_optim_state()` para reanudar o auditar el entrenamiento en el paso 7600 y verificar la configuración de Muon con lr 2e-3.
- Estudio de variantes de atención: analizar el comportamiento de la atención "blockattnres" frente a atención estándar en un modelo de 16 capas y ~400M de parámetros.
- Ablaciones controladas de hiperparámetros: usar este checkpoint como referencia frente a otras ejecuciones del mismo autor con distintas tasas de aprendizaje u optimizadores.
- Investigación sobre optimizadores: evaluar el efecto de Muon en la dinámica de entrenamiento y en la calidad del modelo a pequeña escala.
- Base para ajuste fino experimental: partir del checkpoint crudo, convertirlo a un formato estándar y aplicar SFT o LoRA en tareas acotadas para estudiar transferencia a esta escala.
- Docencia y formación: ilustrar el flujo completo de un checkpoint distribuido de OLMo-core, desde la descarga hasta la carga del modelo y del estado del optimizador.
- Conversión y publicación de pesos: generar un export en safetensors o GGUF a partir del checkpoint crudo para facilitar su uso con herramientas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~1,6 GB para los pesos (~400M de parámetros); en bf16/fp16, ~0,8 GB; en cuantización de 8 bits, ~0,4 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precisión reducida; para cargar el checkpoint completo junto con el estado del optimizador se recomienda una GPU con 16 GB o más.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se convierta el checkpoint a un formato de inferencia.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI mientras no se convierta el checkpoint; la carga nativa requiere OLMo-core.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| blockattnres-muon-lr2e-3-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | checkpoint crudo OLMo-core | Repositorio HF, sin pipeline |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | safetensors, GGUF | Listo para `from_pretrained()` |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Listo para inferencia |
| Pythia 410M | ~410M | 2048 | Apache 2.0 | safetensors | Listo para inferencia |

La comparación es aproximada: los modelos alternativos son exports estándar con licencia y contexto documentados, mientras que este checkpoint es un artefacto de investigación sin esas garantías.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint crudo distribuido que requiere OLMo-core para cargarse.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Sin documentación de sesgos, datos de entrenamiento ni evaluación de calidad.
- Riesgo elevado de alucinación y de generación incoherente por su escala y su preentrenamiento corto (7600 pasos).
- Idiomas y longitud de contexto no documentados; no se debe asumir cobertura multilingüe ni ventanas largas.
- No incluye `wandb/` ni artefactos de evaluación; la trazabilidad del entrenamiento es parcial.
- La arquitectura "blockattnres" no está especificada, lo que dificulta su reimplementación fuera de OLMo-core.
- El nombre del repositorio y la ruta de origen (`/fast/wangk/ckpt/depthbench/...`) indican un entorno de experimentación interno, no un lanzamiento pulido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L16-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Perfil del autor en Hugging Face: https://huggingface.co/aspect-ratio-scaling
