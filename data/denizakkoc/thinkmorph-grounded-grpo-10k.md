# denizakkoc/ThinkMorph-Grounded-GRPO-10k

## Resumen

ThinkMorph-Grounded-GRPO-10k es un repositorio de checkpoints de investigación que recoge la evolución del entrenamiento mediante GRPO (Group Relative Policy Optimization) con recompensa de grounding sobre el modelo multimodal ThinkMorph-7B. Lo publica el usuario denizakkoc y no constituye un modelo independiente, sino un conjunto de adaptadores LoRA nativos de ThinkMorph (rank 64, alpha 128, 322.961.408 parámetros) que deben cargarse sobre los pesos base de ThinkMorph/ThinkMorph-7B. El objetivo es reforzar la capacidad del modelo para localizar y fundamentar respuestas en imágenes (grounding), usando un juez externo de Gemini para evaluar la calidad del anclaje visual.

El repositorio contiene 17 checkpoints que abarcan desde la actualización 100 hasta la 750 del optimizador, procesando 12.000 preguntas en total (10.000 del dataset original y 2.000 adicionales de continuación). El entrenamiento se realizó en 16 GPUs H200 y posteriormente en clústeres de 16 y 8 H100, con 8 rollouts por pregunta y un batch efectivo de 16 preguntas / 128 rollouts. Los pesos ocupan 88,8 GB en total, aunque cada adaptador individual ronda los 1,29 GB.

La relevancia de esta ficha es doble: por un lado documenta una receta reproducible de RL multimodal con grounding y pesos de recompensa explícitos (imagen/texto/terminal 1/1/4); por otro, advierte de que son checkpoints de investigación sin garantía de mejora en benchmarks held-out, lo que exige cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA nativos sobre ThinkMorph-7B (modelo multimodal con expertos de imagen y texto) |
| Parametros totales | 322.961.408 parámetros en adaptadores LoRA (rank 64, alpha 128); el modelo base ThinkMorph-7B no se detalla en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en FP32; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `adapters.pt` (PyTorch), `checkpoint.pt` (estado completo con Adam y RNG), no son safetensors ni GGUF ni exports PEFT estándar |

## Arquitectura y entrenamiento

El modelo base ThinkMorph-7B es multimodal y, según la model card, emplea expertos separados de imagen y texto, ambos con adaptadores LoRA en FP32 de rango 64 y alpha 128. El ajuste se realiza con GRPO, un algoritmo de RL sin crítico que normaliza recompensas dentro de cada pregunta a partir de 8 rollouts independientes. La señal de recompensa combina tres componentes con pesos 1/1/4 (imagen, texto y terminal) y utiliza un juez de grounding directo basado en Gemini para puntuar la fundamentación visual de las respuestas.

El entrenamiento arrancó en 16 GPUs H200, se reanudó en 16 H100 (cuatro nodos de cuatro GPUs) entre las actualizaciones 570 y 625, y continuó en 8 H100 (dos nodos de cuatro GPUs) para los checkpoints 650, 700 y 750, acumulando dos preguntas N8 completas por GPU antes de cada paso del optimizador. Se procesaron 12.000 preguntas con 8 rollouts cada una, con normalización independiente dentro de cada pregunta. Una innovación destacable es la máscara de vocabulario del tokenizer introducida desde la actualización 29, que excluye de forma consistente los IDs sin entrada en el tokenizer tanto del muestreo de texto como del cálculo de verosimilitud; debe preservarse al cargar los adaptadores. El repositorio incluye además el código de entrenamiento original (`training_code`) y el de continuación con acumulación (`training_code_accum2`), con hashes de fuente registrados en cada checkpoint.

## Capacidades

- Razonamiento multimodal con grounding: el modelo está entrenado específicamente para localizar y fundamentar respuestas sobre imágenes, no solo para describirlas.
- Generación de texto y respuestas condicionadas a imagen, con expertos separados para cada modalidad.
- Procesamiento de preguntas visuales de distinto tipo (el dataset de entrenamiento incluye ejemplos de SFT reutilizados y preguntas de grounding).
- Soporte de modo de razonamiento con etiquetas think, heredado del modelo base ThinkMorph-7B.
- Evaluación reproducible mediante el cargador de adaptadores incluido en `training_code/scripts/evaluate.py`, que valida nombres, formas y digests de política.
- Integración con VLMEvalKit a través de un cargador separado, siempre que se instale la misma máscara de vocabulario.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del inglés (los idiomas no están disponibles en la información).

## Casos de uso

- Investigación en RL multimodal: reproducir la receta GRPO con recompensa de grounding usando los checkpoints intermedios para estudiar la curva de aprendizaje y el efecto de los pesos 1/1/4.
- Evaluación de grounding visual: comparar checkpoint-625 (run completo de 10.000 preguntas) frente a checkpoint-750 (continuación con 2.000 adicionales) para medir si el entrenamiento extra mejora la localización de objetos y regiones.
- Análisis de estabilidad del entrenamiento: los sidecars de RNG e historial de muestras permiten auditar qué preguntas se procesaron en cada actualización y detectar intentos fallidos previos.
- Desarrollo de sistemas de anclaje visual en asistentes de accesibilidad: el modelo puede señalar regiones concretas de una imagen y justificar la respuesta, útil para descripción asistida de escenas.
- Verificación de pipelines de RL: el código de entrenamiento y el cargador de adaptadores sirven como referencia para validar implementaciones propias de GRPO con jueces externos.
- Docencia y formación técnica: los checkpoints intermedios permiten ilustrar cómo evoluciona un adaptador LoRA durante el entrenamiento sin necesidad de reentrenar desde cero.
- Base para ajustes posteriores de grounding: al ser adaptadores LoRA, se pueden componer o continuar entrenando sobre ThinkMorph-7B para dominios específicos (documentos, imágenes médicas, etc.), siempre que se respete la máscara de vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la release no reclama mejoras en benchmarks held-out ni generalización.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; los adaptadores suman 322.961.408 parámetros en FP32 (aproximadamente 1,29 GB por checkpoint), pero requieren cargar ThinkMorph-7B completo, cuyo tamaño y requisitos no se detallan.
- GPU de entrenamiento documentadas: 16 H200, 16 H100 (cuatro nodos de cuatro GPUs) y 8 H100 (dos nodos de cuatro GPUs) según la fase.
- GPU consumer: no disponible; no se confirma que quepa en RTX 4090 u otras consumer.
- Opciones de despliegue: carga nativa mediante `runtime.load_native` y el cargador de `training_code/scripts/evaluate.py`; integración con VLMEvalKit mediante un cargador separado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 88,8 GB; cada adaptador individual 1,29 GB y cada checkpoint completo 3,89 GB.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (grounding multimodal mediante RL) ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Son checkpoints de investigación, no un modelo listo para producción; la model card declara explícitamente que no se reclama mejora en benchmarks held-out ni generalización.
- No son exports PEFT estándar ni modelos base fusionados: requieren el cargador nativo y la revisión exacta del modelo base (`ad1a4abccca4df166f2c9d2178eb33ed61ae367e`).
- La máscara de vocabulario del tokenizer debe instalarse al cargar los adaptadores; omitirla altera el muestreo de texto y el cálculo de verosimilitud.
- El reanudado completo del entrenamiento exige el cargador específico del proyecto con el sidecar de RNG y la identidad de configuración y fuente; mover rutas requiere migración explícita.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se documenta el soporte multilingüe.
- Riesgo de sesgos y alucinación: no evaluado en la información disponible; al ser un modelo de grounding, los errores de anclaje visual pueden ser especialmente difíciles de detectar.
- El dataset incluye ejemplos SFT reutilizados, lo que puede introducir contaminación entre fases de entrenamiento.
- No se incluyen credenciales, imágenes de rollout ni logs RPC del juez; la reproducibilidad depende de los artefactos publicados.
- Checkpoint-750 es intermedio (12.000 preguntas procesadas), no el resultado final de la continuación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/denizakkoc/ThinkMorph-Grounded-GRPO-10k
- Modelo base: https://huggingface.co/ThinkMorph/ThinkMorph-7B
- Dataset original: https://huggingface.co/datasets/denizakkoc/ThinkMorph-Grounding-GRPO-10k
- Dataset adicional: https://huggingface.co/datasets/denizakkoc/ThinkMorph-Grounding-GRPO-Additional-10k
- Repositorio de código: https://github.com/DenizBilgeAkkoc/thinkmorph-grounded-grpo
