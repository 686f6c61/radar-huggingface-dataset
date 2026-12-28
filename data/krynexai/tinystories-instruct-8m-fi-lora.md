# KrynexAI/TinyStories-Instruct-8M-FI-LoRA

## Resumen

TinyStories-Instruct-8M-FI-LoRA es un adaptador LoRA para el modelo base `roneneldan/TinyStories-Instruct-8M`, un transformer de tipo GPT-Neo con aproximadamente 8 millones de parámetros, publicado por el usuario KrynexAI en Hugging Face. El adaptador está afinado para generar texto en finlandés sobre datos sintéticos procedentes del conjunto `jejeso/suomi-synth-instruct-250k`.

La relevancia de esta ficha es sobre todo experimental y metodológica: el adaptador se entrenó íntegramente en NumPy puro, sin PyTorch, sobre 12.000 ejemplos durante una época, con un tiempo declarado de 179,1 minutos en la CPU de un teléfono. El propio autor advierte de que el conjunto de datos es 100 % sintético y de que la calidad del finlandés es limitada.

Por su escala (8 M de parámetros) y por su naturaleza de adaptador LoRA sobre un modelo de cuentos infantiles, no está pensado para producción ni para tareas generales de razonamiento, código o agentes, sino como demostración de un flujo de entrenamiento de bajo coste y de un pipeline de peft sobre arquitecturas generativas pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo GPT-Neo (modelo base); adaptador LoRA sobre las proyecciones de atención y MLP |
| Parametros totales | Modelo base de aproximadamente 8 millones de parámetros; adaptador LoRA con r=16 y alpha=32 sobre `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc`, `c_proj` (el número exacto de parámetros del adaptador no está disponible en la información proporcionada) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos del adaptador en safetensors, sin cuantización publicada) |
| Idiomas soportados | Finlandés (fi) |
| Licencia | No disponible |
| Formato de pesos | Safetensors dentro de un repositorio de tipo PEFT (adaptador LoRA; no hay pesos fusionados en este repositorio) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `roneneldan/TinyStories-Instruct-8M`, un transformer causal de tipo GPT-Neo entrenado originalmente para generar historias cortas sencillas en inglés. El adaptador aplica rango 16 y alpha 32 sobre seis módulos: `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc` y `c_proj`, lo que cubre tanto la atención multi-cabeza como las capas feed-forward del bloque.

El entrenamiento se realizó en NumPy puro, sin PyTorch, sobre un subconjunto de 12.000 ejemplos durante una única época, con datos 100 % sintéticos del conjunto `jejeso/suomi-synth-instruct-250k`. La loss de validación pasó de 10,4446 a 2,4533 tras 179,1 minutos en la CPU de un teléfono. El autor no reporta detalles sobre la receta de optimización (learning rate, scheduler, tamaño de batch) ni sobre el uso de técnicas de alineación como RLHF o DPO; tampoco hay información sobre la arquitectura de atención (ventana, atención deslizante, etc.) del modelo base en los datos proporcionados.

## Capacidades

- Generación de texto corto en finlandés, orientada a relatos sencillos de tipo cuento infantil, heredando la naturaleza del modelo base.
- Instrucciones básicas: el modelo base pertenece a la variante "Instruct", por lo que admite en cierta medida el formato de instrucción, aunque con la calidad limitada que advierte el autor.
- No dispone de soporte de tool calling o function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de visión, audio ni otras modalidades; es estrictamente texto.
- Capacidad multilingüe limitada al finlandés (y al inglés residual del base); no hay cobertura multilingüe declarada.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Prototipado académico de pipelines LoRA: el adaptador sirve como ejemplo reproducible de cómo aplicar peft sobre un transformer de 8 M con un framework no convencional (NumPy), útil para investigadores que quieran comparar flujos de entrenamiento de bajo coste.
- Investigación en datos sintéticos: al entrenarse únicamente sobre datos sintéticos finlandeses, permite evaluar el impacto de la distribución sintética en modelos de lenguaje pequeños en idiomas de bajos recursos.
- Experimentación didáctica en generación de texto: ideal para docentes o estudiantes que quieran mostrar los efectos de un afine de una sola época y 12.000 muestras sobre un modelo base de juguete.
- Evaluación de despliegue en entornos minimalistas: al ser un modelo de 8 M con adaptador LoRA, se puede cargar y ejecutar en dispositivos con muy pocos recursos, útil para pruebas de infraestructura de inferencia en CPU o móvil.
- Pruebas de carga y latencia en sistemas ligeros: como banco de pruebas para medir throughput de un adaptador PEFT en servicios de texto corto, sin consumir recursos GPU.
- Generación de cuentos breves como caso lúdico: puede usarse en entornos educativos para generar historias cortas en finlandés, siempre asumiendo la limitación de calidad declarada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico aportado por el autor es la loss de validación durante el entrenamiento: 10,4446 al inicio y 2,4533 al final, con 179,1 minutos de entrenamiento en la CPU de un teléfono. No hay valores de MMLU, HumanEval, GSM8K, perplexity comparable ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 8 M de parámetros más un adaptador LoRA de rango 16, la huella en memoria es del orden de decenas de megabytes, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU de forma nativa. Cualquier GPU, incluidas cualesquiera RTX, es sobrada.
- Cabe en cualquier GPU consumer, incluida práctica totalidad de tarjetas integradas y de portátil, así como en dispositivos móviles (el propio autor entrenó con la CPU de un teléfono).
- Opciones de despliegue: carga mediante `peft` con `transformers` (comando mostrado en la model card: `AutoModelForCausalLM.from_pretrained` más `PeftModel.from_pretrained`). Otras opciones como llama.cpp, Ollama, vLLM o TGI no están publicadas para este adaptador, aunque al poder exportarse el modelo fusionado a arquitectura GPT-Neo, serían técnicamente posibles mediante conversiones a GGUF no descritas en la información disponible.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el del entrenamiento (179,1 minutos para 12.000 ejemplos, una época, en CPU de móvil).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Comentario |
|---|---|---|---|---|
| TinyStories-Instruct-8M-FI-LoRA (este) | 8 M (base) + LoRA r=16 | No disponible | No disponible | Adaptador LoRA en finlandés entrenado en NumPy puro sobre datos sintéticos; calidad limitada según el autor |
| roneneldan/TinyStories-Instruct-8M | 8 M | No disponible | No disponible | Modelo base en inglés; mismo tamaño, sin adaptador |
| jejeso/TinyStories-Instruct-8M-FI | 8 M (fusionado) | No disponible | No disponible | Versión fusionada del adaptador publicada por el mismo entorno de trabajo; rendimiento descrito como equivalente al adaptador |

No hay disponibles tablas comparativas con benchmarks porque el autor no publica resultados numéricos más allá de la loss de validación.

## Limitaciones y advertencias

- Calidad limitada en finlandés: el propio autor advierte de que la calidad del finlandés es limitada y de que los datos son 100 % sintéticos.
- Riesgo alto de alucinación y de texto incoherente fuera del dominio de historias cortas, dado el tamaño de 8 M de parámetros y la naturaleza del modelo base.
- Sesgos conocidos: no hay evaluación publicada de sesgos; el entrenamiento sobre datos sintéticos puede introducir distribuciones artificiales y artefactos no representativos del finlandés real.
- Contexto no documentado: se desconoce la ventana máxima y la configuración de atención, por lo que no es posible garantizar estabilidad en generaciones largas.
- Idiomas: soporte efectivo limitado al finlandés, con residuos del inglés del base; no hay cobertura multilingüe declarada.
- Licencia no disponible: al no figurar la licencia del adaptador ni la del modelo base en la información consultada, no se puede confirmar el uso comercial sin consultar los términos originales de ambos repositorios.
- Uso en producción: no recomendado. Es un experimento didáctico y de bajo coste, no un modelo para tareas reales de negocio.
- Observación sobre la carga: la model card muestra un ejemplo de carga con `jejeso/TinyStories-Instruct-8M-FI-LoRA`, mientras que el repositorio evaluado es `KrynexAI/TinyStories-Instruct-8M-FI-LoRA`; conviene verificar la ruta de carga en el repositorio correspondiente.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/KrynexAI/TinyStories-Instruct-8M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-8M
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Modelo fusionado mencionado en la model card: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI
