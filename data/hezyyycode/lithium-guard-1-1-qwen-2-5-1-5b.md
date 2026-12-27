# HezyyyCode/lithium-guard-1.1-qwen-2.5-1.5b

## Resumen

Lithium Guard 1.1 (Qwen2.5-1.5B LoRA) es un adaptador LoRA de tipo PEFT sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario HezyyyCode y publicado en Hugging Face el 24 de diciembre de 2026. Su tarea es la clasificación binaria de texto en chino para detección de lenguaje tóxico o contenido hostil, con salida generativa de `0` (texto normal) o `1` (lenguaje soez, insultos, ataques, discriminación o amenazas). No es un modelo independiente: requiere cargar el modelo base de 1.500 millones de parámetros junto con el adaptador.

El adaptador se entrenó mediante QLoRA de 4 bits con rango `r=16`, `lora_alpha=16` y `lora_dropout=0.05` sobre los módulos de atención y feed-forward (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), en una GPU T4 de Kaggle. El repositorio ocupa aproximadamente 0,1 GB y la licencia es MIT, lo que permite uso comercial sin restricciones de atribución más allá de la propia licencia. El modelo está etiquetado como `smoke-test`, lo que indica que el autor lo concibe como una prueba de concepto con un conjunto de datos reducido, no como un clasificador listo para producción.

Su relevancia actual es limitada pero útil como ejemplo reproducible de moderación de contenido en chino con un modelo de 1,5B desplegable en hardware consumer. Por su tamaño, permite ejecutar inferencia local en una RTX 4090 o incluso en GPU de 8-12 GB con cuantización, a diferencia de clasificadores basados en modelos de 7B en adelante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT |
| Parámetros totales | 1,5 mil millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA añade parámetros adicionales no especificados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el adaptador no declara una longitud propia |
| Tipos de cuantización | QLoRA de 4 bits durante el entrenamiento; el adaptador puede cargarse sobre el base en float16, bfloat16 o cuantizado (no se declaran GGUF ni otros formatos) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1,5B parámetros con la arquitectura Qwen2.5 (atención con RoPE, SwiGLU en el feed-forward y normalización RMSNorm). El adaptador se entrenó con QLoRA de 4 bits, configurado con rango `r=16`, `lora_alpha=16` y `lora_dropout=0.05`, aplicado a los siete módulos lineales de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

La tarea se formula como clasificación generativa: el prompt incluye un system prompt en chino que instruye al modelo a actuar como auditor de seguridad de contenido y a responder únicamente `0` o `1`, sin explicación. El entrenamiento se realizó en una GPU T4 de Kaggle con un conjunto de datos descrito por el autor como «pequeño» y de «prueba de humo» (smoke test); no se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria de texto en chino: `0` para texto normal, `1` para contenido con lenguaje soez, insultos, ataques, discriminación, amenazas o sarcasmo hostil.
- Generación de texto con formato de chat Qwen (`<|im_start|>` / `<|im_end|>`), heredada del modelo base.
- Salida restringida a una etiqueta de un solo dígito (`max_new_tokens=4`, decodificación greedy sin muestreo), lo que facilita el parseo en pipelines.
- Razonamiento y comprensión del contexto en chino limitados por el tamaño del adaptador y la naturaleza del entrenamiento.
- No se declara soporte de tool calling, function calling ni modo agente.
- No se declara soporte multilingüe más allá del chino.
- No se declara soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación previa a publicación en foros y comentarios en chino: el modelo recibe el texto del usuario y devuelve `0` o `1`, permitiendo filtrar automáticamente contenido tóxico antes de que se publique o se responda.
- Clasificación de tickets de soporte: integrado en un pipeline que recibe quejas o solicitudes en chino y marca aquellas con lenguaje hostil para enrutarlas a un agente humano con prioridad.
- Filtrado de datasets para entrenamiento: procesar corpus en chino y eliminar muestras etiquetadas como `1` antes de usarlas en el preentrenamiento o el fine-tuning de modelos generativos.
- Protección de comunidades en videojuegos o chats en vivo: el tamaño de 1,5B permite ejecutarlo en local junto a la infraestructura del servicio, con latencia baja en GPU consumer.
- Validación de prompts de entrada en asistentes conversacionales en chino: detectar ataques o amenazas dirigidas al personal antes de pasar el mensaje al modelo principal.
- Sistema de alerta temprana para equipos de confianza y seguridad: clasificar un flujo de mensajes y escalar los marcados a revisión humana, con visibilidad sobre el volumen de contenido hostil por canal.
- Banco de pruebas para evaluar técnicas de moderación: por su licencia MIT y su pequeño tamaño, sirve como base para experimentar con estrategias de prompt, umbrales de decisión o ensamblados con otros clasificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base Qwen2.5-1.5B-Instruct ocupa aproximadamente 3 GB en float16 y unos 1,5 GB en cuantización de 4 bits; el adaptador LoRA añade una fracción mínima (el repositorio completo pesa 0,1 GB).
- GPU recomendadas: NVIDIA T4 (entrenamiento del adaptador), RTX 4090 o A100 para inferencia con mayor throughput. Cabe en cualquier GPU consumer con 6 GB de VRAM o más si se cuantiza el base a 4 bits; en float16 se recomienda 8 GB o más para dejar margen a la caché KV.
- Opciones de despliegue: biblioteca `transformers` + `peft` (flujo documentado en la model card); `vLLM` y `llama.cpp` no están declarados como soportados en la información disponible, aunque la arquitectura Qwen2.5 base es compatible con ellos si se fusiona el adaptador.
- Latencia y throughput estimados: no disponibles. La generación está limitada a `max_new_tokens=4` con decodificación greedy, lo que mantiene el coste por petición muy bajo en cualquier GPU compatible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lithium Guard 1.1 (Qwen2.5-1.5B LoRA) | 1,5B base + adaptador LoRA | No disponible | Clasificación binaria de toxicidad en chino | MIT | Hugging Face (31 descargas, 1 like) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens | Generación y chat en chino/multilingüe | Apache 2.0 | Hugging Face |
| Modelos de moderación basados en BERT en chino (p. ej. variantes de toxicidad sobre `bert-base-chinese`) | ~100M | 512 tokens | Clasificación de toxicidad | Variable según autor | Hugging Face / ModelScope |

No se han identificado en la información proporcionada otros adaptadores LoRA de moderación en chino directamente comparables con Lithium Guard 1.1.

## Limitaciones y advertencias

- Entrenamiento de prueba de humo: el autor declara un conjunto de datos pequeño, por lo que la calidad del clasificador en producción no está validada y puede fallar en dominios no vistos.
- Sesgos conocidos: no se documenta análisis de sesgos; un adaptador entrenado con datos reducidos puede sobrerrepresentar ciertos patrones de toxicidad y generar falsos positivos en discurso legítimo (críticas, jerga, citas).
- Riesgo de alucinación en formato: aunque el prompt fuerza una salida `0` o `1`, el modelo generativo puede devolver texto adicional o una etiqueta incorrecta si el prompt se desvía del formato documentado.
- Limitaciones de idioma: solo chino (`zh`); no se garantiza comportamiento en otros idiomas ni en mezclas de chino e inglés.
- Longitud de contexto: no se declara una longitud de entrenamiento específica; entradas muy largas pueden degradar la clasificación aunque el base soporte ventanas grandes.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir el modelo combinado.
- Caveat de producción: el adaptador requiere cargar el base y aplicar PEFT en tiempo de inferencia; para despliegues en producción conviene fusionar los pesos (`merge_and_unload`) o validar el flujo con `trust_remote_code=True` y pin de versiones de `transformers` y `peft`.

## Enlaces

- Hugging Face: https://huggingface.co/HezyyyCode/lithium-guard-1.1-qwen-2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
