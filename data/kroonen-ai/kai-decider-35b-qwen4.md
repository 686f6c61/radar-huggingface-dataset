# kroonen-ai/kai-decider-35b-qwen4

## Resumen

kai-decider-35b-qwen4 es un modelo de decisión desarrollado por kroonen-ai, construido como un fine-tune con LoRA del modelo base Qwen/Qwen4-35B-A3B (revisión `e45bb95`). A diferencia de un modelo generativo convencional, no produce texto: recibe un estado (en texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`), y devuelve una probabilidad para cada opción de cada pregunta, leída directamente de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para su uso en sistemas de decisión automatizada, gating de herramientas, enrutamiento y veredictos de política.

El modelo se distribuye con licencia Muse Spark Open, soporta únicamente inglés y se ofrece en formato safetensors para transformers (5.26 o superior), con conversiones comunitarias a GGUF, MLX y Ollama. El repositorio ocupa 113,7 GB y el checkpoint declara 56.823.261.843 parámetros reales en safetensors, aunque el nombre comercial hace referencia a los 35B del modelo base.

Su relevancia actual radica en el enfoque de calibración: incorpora un fichero `decision.json` con una temperatura por tipo de pregunta (`choice` 0,973, `noul` 1, `score` 0,91) ajustada sobre un split de calibración reservado, de modo que las probabilidades devueltas son directamente interpretables como confianza. Fue creado para la White Circle Halo Competition y se apoya en la herramienta Halo para el entrenamiento LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con fine-tune LoRA fusionado; cabeza de decisión sobre distribución de siguiente token |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | no disponible (modelo base MoE A3B, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (entrenamiento con paquetes de 8.192 tokens) |
| Tipos de cuantizacion | bfloat16 (original); GGUF (repo comunitario); MLX 4-bit y 8-bit (repos comunitarios) |
| Idiomas soportados | en (ingles) |
| Licencia | muse-spark-open (other) |
| Formato de pesos | safetensors; GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE), y se fine-tunea con LoRA de rango 64 y alpha 128 sobre las proyecciones de atención, durante 1 época con tasa de aprendizaje 0,0001 (coseno) y paquetes de 8.192 tokens. La pérdida se calcula únicamente sobre el turno de respuesta. Los adaptadores se fusionan en el checkpoint final. La innovación clave es la sustitución de la generación de texto por una lectura de la distribución del siguiente token restringida a las etiquetas de las opciones (de A a Z y AA a ZZ, hasta 255 opciones por pregunta), con temperaturas de calibración por tipo de pregunta.

Los datos de entrenamiento suman 117.870 filas en seis familias, publicadas como kroonen-ai/kai-decider-data: typed_public (30.000 filas, recast de 420 datasets públicos con anotaciones propias), policy_verdict (23.999), tool_gating (23.998, incluye gating de llamadas a herramientas y errores de argumentos), routing (20.000, con ~10% de intenciones nunca vistas en entrenamiento), typed (13.879) y policy_severity (5.994). Todas las etiquetas provienen de anotación gold o de construcción (el código que genera la fila fija la etiqueta); ninguna es juicio de un modelo. El profesor Muse Spark Open (en Baseten) redacta el texto de los escenarios sintéticos según una especificación, y una segunda llamada descarta escenarios cuyo texto no coincide con la especificación. Se reservan 6.726 filas de test y 1.886 de calibración, divididas por grupo y con tipos de escenario e intenciones no vistos en entrenamiento.

## Capacidades

- Toma de decisiones tipadas: preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados en texto plano o JSON, con tablas de enrutamiento o políticas embebidas en el propio estado.
- Calibración de probabilidades por tipo de pregunta mediante temperaturas ajustadas.
- Gating de llamadas a herramientas: decidir ejecutar, corregir o bloquear una llamada propuesta, incluyendo detección de instrucciones inyectadas en resultados de herramientas.
- Enrutamiento de mensajes a equipos o escalado, con intenciones no vistas en entrenamiento.
- Veredictos de política (flagged/no flagged) con pares de intercambio de política y severidad en escala ordinal de 2 a 10.
- Soporte de hasta 255 opciones por pregunta.
- No genera texto libre; no soporta tool calling generativo ni agentes multi-paso en el sentido habitual.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de cuentas por cobrar: dado un estado JSON con factura, proveedor, importe, pago y vencimiento, el modelo devuelve la probabilidad de cada estado (pagada, vencida, borrador) y la urgencia esperada, permitiendo priorizar la cola de cobros sin escribir reglas ad hoc.
- Moderación de contenido con política variable: introduciendo la política en el estado, el modelo emite el veredicto flagged/no flagged y su severidad, útil para plataformas que cambian de política por región o cliente.
- Gating de agentes y herramientas: antes de ejecutar una llamada propuesta por un LLM, el modelo estima la probabilidad de que sea correcta, errónea o fuera de tarea, bloqueando llamadas con argumentos inválidos o instrucciones inyectadas en resultados.
- Enrutamiento de tickets y mensajes: con la tabla de enrutamiento en el estado, devuelve la probabilidad de cada equipo destino y de escalado, incluyendo intenciones nuevas no vistas en entrenamiento.
- Triaje de riesgo en atención al cliente: clasificación de mensajes por severidad ordinal (2 a 10) para decidir si requieren intervención humana inmediata.
- Verificación de consistencia en pipelines de datos: usar las probabilidades calibradas como señal de confianza para aceptar, revisar o rechazar decisiones automáticas en procesos ETL o de validación documental.
- Decisión con umbral configurable: al devolver probabilidades en lugar de etiquetas duras, permite fijar umbrales por caso de uso y auditar la confianza de cada decisión en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, el checkpoint de ~56.800 millones de parámetros requiere del orden de 110-115 GB de VRAM (el repo ocupa 113,7 GB); con cuantización GGUF o MLX 4-bit el requisito baja sustancialmente, aunque no se especifica cifra exacta en la información disponible.
- GPU recomendadas: para bfloat16, configuraciones multi-GPU tipo A100 80 GB o H100 80 GB; en consumer GPU solo viable con cuantización (GGUF/MLX), sin cifras confirmadas.
- Cabe en consumer GPU: solo con cuantización; el repo comunitario MLX 4-bit y los GGUF están pensados para Apple silicon y GPUs NVIDIA.
- Opciones de despliegue: transformers 5.26 o superior (con `decision.json` y `decision_template.jinja`), `transformers serve` en `POST /v1/systemone`, Ollama, llama.cpp, MLX, y repositorios GGUF/MLX comunitarios. vLLM 0.35.0 no soporta aún esta arquitectura en su endpoint de decisión; SGLang no fue comprobado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4 | 56.823.261.843 (safetensors) | no disponible | Decision tipada y calibrada | muse-spark-open | HF, Ollama, GGUF, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B MoE) | no disponible | Generacion de texto | no disponible | HF |
| Modelos de clasificacion genericos | variable | variable | Clasificacion de texto | variable | HF |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación con el modelo base es estructural: kai-decider sustituye la generación por una cabeza de decisión calibrada, por lo que no son intercambiables en tareas generativas.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- No genera texto: no puede usarse para tareas generativas, resumen, traducción ni diálogo abierto.
- Riesgo de alucinación estructuralmente distinto: al leer la distribución sobre etiquetas, puede asignar probabilidad alta a opciones incorrectas si el estado es ambiguo o está fuera de distribución; las temperaturas de calibración se ajustaron sobre un split concreto y pueden no transferirse a otros dominios.
- El checkpoint no incluye la cabeza de decisión que transformers mapea por defecto: cargar con `pipeline("decision", model="...")` construye una cabeza no entrenada; es obligatorio cargar primero el modelo y pasarlo al pipeline.
- vLLM 0.35.0 no soporta esta arquitectura en su endpoint de decisión; SGLang no fue verificado.
- Licencia Muse Spark Open: es necesario revisar el fichero LICENSE-MUSE-SPARK-OPEN.md para confirmar condiciones de uso comercial, que no se detallan en la información disponible.
- El modelo se creó para una competición (White Circle Halo Competition); no hay evidencia de validación en producción a gran escala.
- Dependencia de transformers 5.26 o superior y de los ficheros `decision.json` y `decision_template.jinja` para el funcionamiento correcto.
- El tamaño real del checkpoint (56.800 millones de parámetros) difiere del nombre comercial (35B), lo que puede inducir a error al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio Halo: https://github.com/whitecircle/halo
- Ollama: https://ollama.com/kroonen-ai/kai-decider-35b-qwen4
- GGUF comunitario: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit
