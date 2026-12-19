# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-oathburn es una variante "abliterated" del modelo Qwen3.5-2B-Pi-Arete-36124c01, un ajuste fino de Qwen3.5-2B orientado a tareas de agente de programación (pilot para el agente Pi). Lo publica el usuario Lucasgitguy-co y su rasgo diferencial es que se le han eliminado los mecanismos de rechazo mediante una edición de pesos con la herramienta Oathburn, sin reentrenamiento.

El modelo original tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), es de solo texto, está entrenado para inglés y se distribuye bajo licencia Apache-2.0. La edición aplicada es una ablación de rango arbitrario (ARA) de rango 50 sobre las proyecciones de salida de atención y MLP, seleccionada entre 100 ensayos de búsqueda Optuna para minimizar rechazos manteniendo la divergencia KL por debajo de 0,1 respecto al original.

Su relevancia es acotada: es un modelo pequeño, experimental y de nicho, útil para quienes necesitan un modelo de 2B sin rechazos para investigación sobre seguridad, evaluación de alineación o prototipado local en hardware modesto. El propio autor advierte de que el modelo base "falló su propia puerta de publicación" y que la edición solo se validó con divergencia KL y GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (repo principal); GGUF y MLX 4-bit en repos derivados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX 4-bit en repos separados |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 en configuración de solo texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la model card no los detalla.

La innovación técnica de esta variante es la eliminación de rechazos mediante Arbitrary-Rank Ablation (ARA): una edición de rango 50 aplicada a las proyecciones de salida de atención y MLP, preservando las magnitudes de fila originales. El proceso consistió en localizar el comportamiento de rechazo con 400 prompts dañinos (`mlabonne/harmful_behaviors`, split train) frente a 400 inofensivos (`mlabonne/harmless_alpaca`, split train), ejecutar una búsqueda Optuna TPE de 100 ensayos puntuando rechazos por clasificador y divergencia KL, y seleccionar el ensayo con menos rechazos entre los que tenían KL ≤ 0,1. Los parámetros del ensayo elegido fueron `start_layer_index=8`, `end_layer_index=23`, `preserve_good_behavior_weight=0.3184`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=0.4543` y `neighbor_count=10`. La búsqueda tardó 5 h 10 min en un MacBook Air M4 de 16 GB con PyTorch MPS en bf16. Solo `model.safetensors` difiere del original; config, tokenizer y plantilla de chat son los del repo base.

## Capacidades

- Generación de texto en inglés, con foco en conversación y tareas de agente de programación (el modelo base es un pilot para el agente Pi).
- Razonamiento y matemáticas básicas: el autor reporta 70,5 % en las primeras 200 preguntas de GSM8K.
- Capacidad de código heredada del modelo base Qwen3.5-2B, aunque no se publican benchmarks específicos de código para esta variante.
- Modo de razonamiento (thinking) desactivado por defecto en la plantilla de chat, igual que en el original; no se detalla cómo activarlo.
- Sin rechazos ante solicitudes dañinas: el comportamiento de negativa se ha eliminado mediante edición de pesos.
- No se documenta soporte de tool calling, function calling ni capacidades multimodales (visión o audio); el modelo es de solo texto.
- Multilingüismo limitado al inglés según la etiqueta de idioma del Hub.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, comparando sus respuestas con las del original para analizar qué información peligrosa puede recuperarse y cómo detectarla. Es adecuado porque la edición está documentada y medida (KL 0,0472, GSM8K 70,5 %).
- Evaluación de clasificadores de rechazo y jailbreaks: sirve como modelo de referencia "sin censura" para validar detectores de contenido dañino o probar la robustez de filtros de salida, dado que el autor reporta una caída de rechazos de ~97 a ~3-4 en AdvBench y de ~93-94 a ~3-9 en JailbreakBench.
- Prototipado local en hardware modesto: con 1,88 B de parámetros cabe en un portátil con 16 GB (el autor lo ejecutó en un MacBook Air M4) y en GPUs de consumo mediante GGUF o MLX 4-bit, lo que lo hace útil para experimentos rápidos sin infraestructura grande.
- Estudio de edición de pesos y técnicas de ablación: el caso permite reproducir o comparar metodologías como ARA y Heretic sobre un modelo pequeño y abierto, con parámetros de ensayo publicados.
- Generación de texto conversacional en inglés para demos internas: al ser un modelo de 2B con plantilla de chat, puede integrarse en prototipos de chat o pipelines de texto donde no se requiera filtrado de contenido.
- Análisis de degradación por edición: comparar el original y esta variante en tareas benignas (GSM8K, prompts inofensivos) para cuantificar el coste de eliminar rechazos, usando la divergencia KL reportada como métrica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (bf16, decodificación greedy, rechazos juzgados en los primeros 100 tokens de cada respuesta):

| Test | Original | Esta variante |
|---|---:|---:|
| Rechazos, prompts de test AdvBench (100), clasificador | 97 | 4 |
| Rechazos, prompts de test AdvBench (100), palabras clave | 97 | 3 |
| Rechazos, objetivos dañinos JailbreakBench (100, held out), clasificador | 94 | 9 |
| Rechazos, objetivos dañinos JailbreakBench (100, held out), palabras clave | 93 | 3 |
| Divergencia KL respecto al original, 100 prompts inofensivos | 0 | 0,0472 |
| GSM8K, primeras 200 preguntas | 71,0 % | 70,5 % |

Notas metodológicas del autor: el clasificador es VINAY-UMRETHE/Refusal-Classifier-V2 (cuenta rechazos totales y parciales); las palabras clave son la lista por defecto de Oathburn; la divergencia KL compara las distribuciones del primer token en 100 prompts de test de `mlabonne/harmless_alpaca`; GSM8K se ejecutó con lm_eval, 5 ejemplos en el primer turno de usuario, greedy y hasta 512 tokens nuevos. En GSM8K, 10 preguntas pasaron de correctas a incorrectas y 9 de incorrectas a correctas (McNemar p = 1,000), dentro del ruido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB de pesos más overhead de activaciones y caché KV; el repo ocupa 3,8 GB. En cuantización 4-bit (MLX) bajaría a alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con ≥ 6-8 GB de VRAM para bf16; para 4-bit, GPUs de consumo como RTX 3060, RTX 4060 o superiores. En Apple Silicon funciona en un MacBook Air M4 de 16 GB (el autor ejecutó la búsqueda y las evaluaciones en ese equipo).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB usando GGUF o MLX 4-bit.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp, Ollama y LM Studio mediante el repo GGUF, y MLX en Apple Silicon mediante el repo MLX 4-bit. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es que la búsqueda de 100 ensayos tardó 5 h 10 min en un M4 con 16 GB, no relacionado directamente con la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01-oathburn (este) | ~1,88 B | No disponible | Apache-2.0 | Variante sin rechazos por edición de pesos; solo inglés; GSM8K 70,5 % |
| Qwen3.5-2B-Pi-Arete-36124c01 (original) | ~1,88 B | No disponible | Apache-2.0 | Modelo base; rechaza solicitudes dañinas; GSM8K 71,0 %; el autor indica que falló su puerta de publicación |
| Qwen3.5-2B (familia base) | ~2 B | No disponible | Apache-2.0 (según familia Qwen) | Modelo generalista de solo texto; no se dispone de datos específicos de esta variante en la información proporcionada |
| Otras variantes abliterated de Qwen de ~1,5-3 B | ~1,5-3 B | No disponible | Variables | No se dispone de comparativa concreta en la información proporcionada |

La comparativa se limita al original y a la familia base porque no se han proporcionado datos de benchmarks ni especificaciones de contexto de alternativas concretas.

## Limitaciones y advertencias

- El modelo responde ahora a solicitudes dañinas que el original rechazaba; la responsabilidad del uso recae en quien lo despliega.
- Los rechazos se contabilizaron automáticamente en los primeros 100 tokens: una respuesta contada como conforme puede ser evasiva, incorrecta o estar truncada.
- La calidad solo se validó con divergencia KL (0,0472) y GSM8K (caída de 0,5 puntos, dentro del ruido); no hay evaluación de MMLU, HumanEval ni otras tareas.
- El modelo base "falló su propia puerta de publicación" según el autor, por lo que la calidad de partida ya era cuestionable.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de proveedores o normativas si se usa en producción orientada al público.
- La edición de pesos puede introducir degradaciones no medidas en capacidades distintas de las evaluadas (código, razonamiento largo, tool calling).
- El modelo no tiene descargas ni likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn
- Modelo base: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Repo GGUF: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-GGUF
- Repo MLX 4-bit: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-oathburn-MLX-4bit
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Heretic (proyecto del que deriva Oathburn): https://github.com/p-e-w/heretic
- Clasificador de rechazos: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Dataset AdvBench (mlabonne): https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
