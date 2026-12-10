# aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L24-pretrain

## Resumen

Blockattnres-muon-lr2e-3-llama-400M-L24-pretrain es un checkpoint de investigación publicado por el usuario aspect-ratio-scaling en Hugging Face. Se trata de un modelo de lenguaje causal de tipo Llama con aproximadamente 400 millones de parámetros y 24 capas, entrenado desde cero (pretrain) como parte de un estudio experimental sobre escalado de aspect ratio y variantes de atención. El nombre del repositorio indica el uso del optimizador Muon con una tasa de aprendizaje de 2e-3 y una variante de atención denominada "blockattnres".

El artefacto publicado no es un modelo listo para usar con `from_pretrained()`, sino un checkpoint distribuido en crudo generado por la librería olmo-core (del ecosistema OLMo de AI2). Incluye el directorio `step7600` como último paso de entrenamiento y el tokenizador asociado, con un total de 110 ficheros y 1,72 GiB. Su relevancia es fundamentalmente para reproducibilidad de experimentos y para investigadores que quieran inspeccionar o convertir los pesos.

Al no existir model card descriptiva más allá de las notas de carga, no hay información publicada sobre composición del dataset, número de tokens de entrenamiento, licencia ni idiomas soportados. Esta ficha refleja únicamente lo que consta en el repositorio y marca como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (24 capas), con variante de atención "blockattnres" (detalles no disponibles) |
| Parametros totales | Aproximadamente 400M (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en crudo, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido OLMo-core (no safetensors estándar, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama con 24 capas y en torno a 400M de parámetros. El nombre del repositorio sugiere dos innovaciones experimentales: por un lado, una variante de atención denominada "blockattnres" (probablemente una forma de atención por bloques con residuales, si bien el autor no documenta los detalles); por otro, el uso del optimizador Muon en lugar de AdamW, con tasa de aprendizaje 2e-3. El entrenamiento se realizó con la librería olmo-core del ecosistema OLMo.

El checkpoint publicado corresponde al paso 7600 del entrenamiento de preentrenamiento. No se especifica el número de tokens vistos, la composición del dataset, si hubo fases de SFT, RLHF o DPO, ni detalles sobre el tokenizador más allá de que se incluye en el directorio `tokenizer/`. El prefijo "depthbench" en la ruta de origen sugiere que forma parte de un benchmark de profundidad o de estudios de escalado, pero no hay documentación pública al respecto.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje de preentrenamiento, su capacidad principal es la continuación de texto y la modelización de lenguaje.
- Razonamiento y código: no hay evaluación publicada que confirme capacidades específicas en matemáticas, código o razonamiento multi-paso.
- Tool calling / function calling: no documentado; al ser un checkpoint de pretrain sin ajuste de instrucciones, no se espera soporte nativo.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: descargar el repositorio con `snapshot_download` y cargarlo mediante `load_model_and_optim_state()` de OLMo-core para replicar el entrenamiento o analizar el estado del paso 7600.
- Estudio comparativo de optimizadores: sirve para comparar el efecto del optimizador Muon frente a AdamW en modelos de 400M con la misma arquitectura y datos.
- Análisis de variantes de atención: permite inspeccionar los pesos entrenados con la atención "blockattnres" y contrastarlos con atención estándar en experimentos controlados.
- Conversión a formato estándar: el checkpoint puede convertirse a safetensors o GGUF para su uso con frameworks de inferencia, siempre que se desarrolle el script de conversión adecuado.
- Base para fine-tuning experimental: al ser un modelo pequeño (400M), puede ajustarse en una sola GPU consumer para tareas de investigación posteriores.
- Evaluación de escalado por aspect ratio: encaja en estudios sobre cómo afecta la relación de aspecto (profundidad vs anchura) al rendimiento en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,8-1,6 GB en FP16/BF16 (400M parámetros), aunque el checkpoint en crudo incluye estado del optimizador y puede ocupar más al cargarse.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cargar el checkpoint completo; una RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI; requiere OLMo-core y una conversión previa a un formato estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| blockattnres-muon-lr2e-3-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | Checkpoint en crudo (OLMo-core) |
| OLMo-2-0425-1B (AI2) | 1B | 4096 | Apache 2.0 | Pesos safetensors, uso directo |
| Llama 3.2 1B | 1,24B | 128k | Llama 3.2 Community License | Pesos safetensors, uso directo |
| Qwen2.5-0.5B | 0,49B | 32k | Apache 2.0 | Pesos safetensors, uso directo |

La comparativa es orientativa: este checkpoint no está pensado para uso en producción, sino para investigación, y carece de la documentación, licencia y formato estándar de los modelos comerciales citados.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido en crudo que requiere utilidades de OLMo-core para cargarse.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Sin model card descriptiva: se desconoce el dataset, los idiomas, la longitud de contexto y el proceso de alineación.
- Riesgo de alucinación: al ser un modelo de pretrain sin ajuste de instrucciones, no está alineado y puede generar contenido incoherente o sesgado.
- Sesgos desconocidos: no hay evaluación de sesgos publicada.
- Sin benchmarks: no hay evidencia de rendimiento frente a alternativas.
- Formato propietario: la conversión a safetensors/GGUF no está documentada y puede requerir trabajo adicional.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L24-pretrain
- OLMo-core (librería de carga): https://github.com/allenai/OLMo-core
- Ecosistema OLMo de AI2: https://allenai.org/olmo
