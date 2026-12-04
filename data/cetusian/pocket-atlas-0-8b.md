# cetusian/pocket-atlas-0.8b

## Resumen
Pocket Atlas 0.8b es un modelo de lenguaje de pequeno tamano (873 millones de parametros) desarrollado por cetusian, afinado a partir de `unsloth/Qwen3.5-0.8B` mediante LoRA. Su proposito es actuar como un explicador pedagogico: responde a cualquier pregunta siguiendo una estructura fija de cinco partes (que es, por que importa, como funciona, ejemplo simple y conclusion clave). Esta disenado para ejecutarse en local, sin conexion, en dispositivos de gama baja como un MacBook, un iPhone mediante Ollama o una Raspberry Pi.

El modelo emplea la arquitectura del Qwen3.5-0.8B, un transformer hibrido con 18 capas de atencion DeltaNet con compuertas y 6 capas de atencion completa (proporcion 3:1). Se distribuye en formatos MLX, safetensors BF16 y GGUF en tres cuantizaciones (Q4_K_M, Q8_0 y F16), lo que facilita su despliegue en entornos con recursos limitados. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

Su relevancia actual radica en la combinacion de un modelo muy compacto con un comportamiento especializado: el autor documenta que, con el mismo prompt de sistema y decodificacion voraz, el modelo base producia explicaciones incorrectas mientras que Pocket Atlas corrige el contenido y mantiene una estructura consistente. Es una pieza pensada para integrarse como explicador dentro de aplicaciones, sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 18 capas DeltaNet con compuertas + 6 capas de atencion completa (3:1), basado en Qwen3.5-0.8B |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), F16 (GGUF), Q8_0 (GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX/transformers), GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-0.8B, cuya arquitectura combina capas de atencion lineal DeltaNet con compuertas (18 capas) y capas de atencion completa convencional (6 capas), en una proporcion 3:1. Este diseno hibrido reduce el coste computacional del mecanismo de atencion en secuencias largas manteniendo la capacidad de modelado global. El modelo se ha afinado mediante LoRA sobre el modelo base de Unsloth, segun los tags del repositorio.

El dataset de afinado es `cetusian/atlas-pages`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el objetivo del ajuste es forzar una estructura de respuesta de cinco partes y mejorar la precision factual en explicaciones divulgativas, comparando el comportamiento del modelo base frente al afinado con el mismo prompt de sistema y decodificacion voraz.

## Capacidades
- Generacion de texto explicativo con estructura fija de cinco secciones: definicion, relevancia, mecanismo, ejemplo y conclusion.
- Modos de prompting especializados: explicacion estandar, "explicar como a un nino de 5 anos", solo analogia, misconceptions ("que suele malinterpretarse sobre...") y aplicaciones practicas.
- Conversacion multi-turno mediante plantilla de chat (soporta `apply_chat_template`).
- Ejecucion offline en dispositivos locales, sin cuenta ni conexion a internet.
- Compatible con MLX en Apple Silicon y con transformers en CPU/GPU.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible. La plantilla de chat permite `enable_thinking=False`.

## Casos de uso
- Tutor offline en portatil o movil: el modelo puede responder preguntas educativas sin conexion, con una estructura pedagogica consistente, gracias a su tamano reducido (493 MB en Q4_K_M) y su capacidad de ejecutarse en Ollama o MLX.
- Companero de estudio: permite modos como "explicamelo como a un nino de 5 anos" o "solo una analogia", lo que lo hace adecuado para sesiones de repaso y aclaracion de conceptos en dispositivos personales.
- Explicador embebido en aplicaciones: con 493 MB en GGUF, puede distribuirse junto al contenido de una app para que los lectores pregunten sobre terminos o conceptos sin salir de la interfaz.
- Asistente en Raspberry Pi o dispositivos de bajo consumo: su huella de memoria reducida permite desplegarlo en hardware embebido para consultas de divulgacion cientifica o tecnica.
- Generacion de material divulgativo estructurado: util para producir borradores de explicaciones con formato homogeneo (definicion, relevancia, mecanismo, ejemplo, conclusion) que luego un editor humano revise.
- Prototipado rapido de asistentes conversacionales: al ser compatible con transformers y MLX, sirve como base para experimentar con plantillas de chat y prompts de sistema antes de escalar a modelos mayores.
- Educacion en entornos sin conectividad: escuelas o zonas con acceso limitado a internet pueden desplegarlo localmente para consultas de conceptos basicos de ciencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0.5 GB en Q4_K_M, 0.8 GB en Q8_0, 1.5 GB en F16 y 1.7 GB en BF16.
- GPU recomendadas: no se especifican modelos concretos; el autor indica ejecucion en MacBook (Apple Silicon via MLX), iPhone via Ollama y Raspberry Pi.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de memoria; tambien en CPU.
- Opciones de despliegue: MLX (mlx-lm), transformers, llama.cpp, Ollama (formatos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia estructural, el modelo base es `unsloth/Qwen3.5-0.8B`, del cual hereda arquitectura y tamano; el afinado anade el comportamiento de explicador estructurado. No se conocen en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pocket-atlas-0.8b | 873 M | no disponible | Apache 2.0 | Hugging Face (MLX, GGUF, safetensors) |
| Qwen3.5-0.8B (base) | 0.8 B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de 0.5-1 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El propio autor advierte que el modelo "puede estar equivocado con confianza": en una prueba sobre la evolucion, la describio como "purposeful". Es un explicador, no un oraculo.
- Riesgo de alucinacion en conceptos especializados; no debe usarse como fuente factual sin verificacion.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La longitud de contexto no esta documentada en la informacion disponible.
- No se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con datos web es probable que herede sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B y del dataset `cetusian/atlas-pages`.
- No dispone de tool calling ni capacidades de agente; su uso en produccion debe limitarse a generacion de texto explicativo.
- El formato de cinco partes puede resultar rigido para consultas que no encajan en ese esquema.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cetusian/pocket-atlas-0.8b
- Space de demostracion: https://huggingface.co/spaces/cetusian/pocket-atlas
- Model hangar (resto de la flota): https://huggingface.co/spaces/cetusian/model-hangar
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de afinado: https://huggingface.co/datasets/cetusian/atlas-pages
