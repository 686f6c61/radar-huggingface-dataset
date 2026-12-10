# aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L28-pretrain

## Resumen

`blockattnres-muon-lr1e-2-llama-400M-L28-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 28 capas (L28), entrenado desde cero en fase de preentrenamiento con el framework OLMo-core. El nombre sugiere una arquitectura derivada de LLaMA combinada con alguna variante de atención por bloques ("blockattnres") y el optimizador Muon con una tasa de aprendizaje de 1e-2.

El modelo no es un artefacto listo para producción: es un checkpoint distribuido en bruto ("raw checkpoint") que conserva el formato original del directorio de entrenamiento, con un único paso guardado (`step7600`) y el tokenizador asociado. No está exportado para su carga con `from_pretrained()` de Transformers, sino que requiere las utilidades de OLMo-core (`load_model_and_optim_state()`) para su uso.

Su relevancia es fundamentalmente experimental: forma parte de una línea de trabajo sobre escalado por proporción de aspecto y variantes de atención, útil para investigadores que quieran reproducir resultados, analizar el efecto del optimizador Muon o estudiar arquitecturas alternativas en la escala de 400M de parámetros. No hay información publicada sobre benchmarks, licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de LLaMA con variante de atención por bloques ("blockattnres"), 28 capas |
| Parámetros totales | aproximadamente 400M (según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en bruto, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (raw checkpoint), no safetensors ni GGUF; tokenizador incluido en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer causal tipo LLaMA con 28 capas y aproximadamente 400M de parámetros. El nombre indica una modificación en el mecanismo de atención ("blockattnres", presumiblemente atención por bloques con alguna forma de residual o reescalado), aunque la model card no detalla la implementación concreta. El entrenamiento se realizó con OLMo-core, el framework de entrenamiento de AI2, y utilizó el optimizador Muon con tasa de aprendizaje 1e-2, una elección poco habitual frente a AdamW que está ganando tracción en la investigación reciente sobre optimizadores para LLMs.

El checkpoint corresponde al paso 7600 del preentrenamiento, sin que se especifiquen el número total de tokens vistos, la composición del dataset ni si hubo fases posteriores de ajuste fino, RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio incluye 110 archivos con un total de 1,71 GiB, preservando la estructura original del directorio de entrenamiento para facilitar la reproducibilidad y una eventual conversión.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje causal preentrenado, puede continuar texto, pero no se ha validado su calidad.
- Razonamiento y conocimiento general: no hay evaluación publicada que confirme capacidades en MMLU, GSM8K u otras tareas.
- Código y matemáticas: no disponible.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se especifican idiomas de entrenamiento.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso como base para investigación: su valor principal es servir de punto de partida para experimentos de escalado, atención y optimizadores.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para replicar el entrenamiento en el paso 7600 y comparar curvas de pérdida con otras variantes del mismo proyecto.
- Estudio del optimizador Muon: analizar el efecto de Muon con lr=1e-2 frente a AdamW en un modelo de 400M y 28 capas, midiendo estabilidad y convergencia.
- Evaluación de variantes de atención: comparar la atención "blockattnres" con atención estándar en tareas de modelado de lenguaje, usando el checkpoint como referencia entrenada.
- Base para ajuste fino experimental: partir de este preentrenamiento para tareas downstream (clasificación, resumen, generación) en entornos de investigación con recursos limitados.
- Conversión a formatos estándar: transformar el checkpoint distribuido a safetensors o GGUF para integrarlo en pipelines de evaluación con vLLM, llama.cpp u Ollama, una vez desarrollado el script de conversión.
- Análisis de escalado por proporción de aspecto: el nombre del proyecto sugiere estudiar cómo la relación de aspecto de los datos o de la arquitectura afecta al rendimiento; este checkpoint serviría como punto de comparación en esa matriz experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 400M de parámetros, en fp16 se requieren aproximadamente 0,8 GB de pesos; en fp32 unos 1,6 GB. El checkpoint en bruto ocupa 1,71 GiB en disco, incluyendo estado del optimizador y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede alojar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 8 GB o más, e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: el checkpoint requiere OLMo-core para su carga; para inferencia estándar sería necesaria una conversión previa a safetensors y su carga con Transformers, o a GGUF para llama.cpp/Ollama. vLLM y TGI no soportan el formato en bruto directamente.
- Latencia y throughput estimados: no disponibles; dependerán de la conversión y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| blockattnres-muon-lr1e-2-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | checkpoint en bruto, OLMo-core |
| OLMo-2 1B (AI2) | 1B | 4K-16K según variante | Apache 2.0 | safetensors, Transformers |
| Llama 3.2 1B | 1B | 128K | Llama 3.2 Community License | safetensors, Transformers |
| Qwen2.5 0.5B | 0.5B | 32K | Apache 2.0 | safetensors, Transformers |

La comparación es orientativa: los tres modelos de referencia son artefactos listos para producción con licencias claras, mientras que este checkpoint es un experimento de investigación sin licencia publicada ni formato estándar.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido en bruto que requiere OLMo-core y scripts propios para su carga o conversión.
- Licencia no especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier uso más allá de la investigación.
- Sin benchmarks publicados: no hay evidencia de calidad en ninguna tarea; no debe usarse como base para decisiones de producto.
- Idiomas no documentados: se desconoce la composición del corpus de entrenamiento y su cobertura lingüística.
- Riesgo de alucinación y sesgos: al ser un preentrenamiento sin ajuste, es esperable un alto riesgo de alucinación y sesgos heredados de los datos, no evaluados.
- Contexto desconocido: no se especifica la longitud de contexto, lo que limita su uso en tareas de contexto largo.
- Checkpoint único en el paso 7600: no hay información sobre la evolución del entrenamiento ni sobre si el modelo estaba convergido.
- Repositorio con 0 descargas y 1 like: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L28-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
