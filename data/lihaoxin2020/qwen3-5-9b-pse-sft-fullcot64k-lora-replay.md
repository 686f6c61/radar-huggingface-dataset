# lihaoxin2020/qwen3.5-9b-pse-sft-fullcot64k-lora-replay

## Resumen

qwen3.5-9b-pse-sft-fullcot64k-lora-replay es un checkpoint de investigación publicado por el usuario lihaoxin2020 sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un ajuste fino supervisado (SFT) con LoRA que incorpora un término de replay: el 15 % de cada lote de entrenamiento se reserva a datos fuera de dominio, con una penalización KL contra el modelo base para limitar el olvido catastrófico. El resultado se ha fusionado en pesos completos, por lo que el repositorio contiene el modelo entero listo para inferencia, no solo el adaptador.

El modelo pertenece a la familia Qwen3.5 y conserva la modalidad image-text-to-text del modelo base, es decir, acepta imágenes y texto como entrada y genera texto. Con 8.953.803.264 parámetros (aproximadamente 9 mil millones), es un modelo de tamaño medio que puede desplegarse en hardware de gama alta de consumo con cuantización. La nomenclatura del checkpoint indica entrenamiento en cadenas de razonamiento largas (fullcot) con filas truncadas a 65.536 tokens, lo que sugiere un enfoque en razonamiento extendido y contexto largo.

Es relevante ahora porque documenta una receta concreta de SFT con LoRA en un learner JAX sobre TPU, con fusión posterior de pesos y una estrategia de replay para preservar capacidades del modelo original. El repositorio incluye tanto los pesos fusionados como el adaptador y el estado del optimizador, lo que facilita la reproducibilidad de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas GatedDeltaNet (hibrida, según los módulos LoRA aplicados), multimodal image-text-to-text |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; las filas de entrenamiento se truncan a 65.536 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye chat_template.jinja y adaptador LoRA en restart-state/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal que, según los módulos a los que se aplica el LoRA, combina capas de atención clásicas (q/k/v/o) con capas GatedDeltaNet (in_proj_qkvz, in_proj_ba, out_proj) y bloques MLP (wi_0, wi_1, wo). Esta mezcla sugiere una arquitectura híbrida que alterna atención con mecanismos de estado recurrente lineal, orientada a eficiencia en contextos largos.

El entrenamiento consistió en SFT con LoRA de rango 16 y alpha 32 sobre los módulos mencionados, ejecutado en un learner JAX sobre TPU. Se usaron 16 filas por paso, 3 épocas, learning rate constante de 3e-5 tras 2 pasos de calentamiento, y las filas se truncaron a 65.536 tokens. La innovación principal es el término de replay: el 15 % de cada lote son datos fuera de dominio con penalización KL hacia el modelo base, lo que mitiga el olvido catastrófico. Los pesos LoRA se fusionaron en los pesos completos mediante W + alpha/rank · A@B. El repositorio incluye los pesos fusionados de la época 3 en la raíz y, en restart-state/, el adaptador LoRA junto con el estado del optimizador para reanudar el entrenamiento. La model card menciona el uso de etiquetas think, con enable_thinking=true por defecto al servir con SGLang y la plantilla de chat incluida.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Procesamiento de imágenes y texto (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Razonamiento extendido en cadenas de pensamiento largas, dado el entrenamiento fullcot con filas de hasta 65.536 tokens.
- Modo de pensamiento activable mediante la plantilla de chat (etiquetas think), con enable_thinking=true por defecto en la configuración de servicio indicada.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo de pensamiento largo es compatible con este uso, pero no se documenta.

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como referencia reproducible para estudiar el efecto del replay con penalización KL en SFT con LoRA, ya que incluye pesos fusionados, adaptador y estado del optimizador.
- Replicación de recetas de ajuste fino en JAX/TPU: el repositorio documenta hiperparámetros completos (rango, alpha, módulos, learning rate, épocas), lo que permite reproducir el pipeline en infraestructura TPU.
- Evaluación de razonamiento de contexto largo: con filas de entrenamiento de hasta 65.536 tokens, es adecuado para probar tareas que requieren mantener coherencia sobre documentos extensos.
- Asistencia multimodal en prototipos: al conservar la modalidad image-text-to-text, puede usarse para responder preguntas sobre capturas, diagramas o documentos escaneados en entornos de investigación.
- Punto de partida para ajustes posteriores: al incluir el adaptador y el estado del optimizador en restart-state/, permite reanudar el entrenamiento o aplicar nuevos ajustes sin partir del modelo base.
- Despliegue experimental con SGLang: la plantilla de chat incluida y la configuración enable_thinking permiten montar un endpoint conversacional para pruebas internas de razonamiento con etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~9 mil millones de parámetros en FP16 requiere del orden de 18 GB solo para pesos, más memoria para el contexto y las activaciones; el repositorio ocupa 18,4 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar viabilidad en A100, H100 y GPUs de consumo con suficiente VRAM, pero no se documenta.
- Cabe en GPU de consumo: no confirmado; con cuantización a 8 o 4 bits sería plausible en tarjetas de 24 GB o más, pero no hay datos publicados.
- Opciones de despliegue: la model card indica servicio con SGLang usando la plantilla chat_template.jinja incluida. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-9b-pse-sft-fullcot64k-lora-replay | ~8,95 mil millones | no disponible (entrenamiento a 65.536 tokens) | image-text-to-text | apache-2.0 | Checkpoint de investigación con replay KL |
| Qwen/Qwen3.5-9B (base) | ~9 mil millones (no confirmado en la información) | no disponible | image-text-to-text | no disponible en la información | Modelo base sin ajuste |
| Otras variantes de la familia Qwen3.5 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo listo para producción; no se han publicado evaluaciones de calidad ni benchmarks.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos generativos; no se ha caracterizado en este checkpoint.
- El ajuste SFT sobre datos posiblemente específicos puede introducir sesgos no documentados.
- El truncado de filas a 65.536 tokens durante el entrenamiento no garantiza un rendimiento fiable en contextos de esa longitud en inferencia.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B antes de un uso comercial.
- El modo de pensamiento activado por defecto puede aumentar la latencia y el consumo de tokens.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lihaoxin2020/qwen3.5-9b-pse-sft-fullcot64k-lora-replay
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
