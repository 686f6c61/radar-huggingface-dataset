# agastyasridharan/Qwen2.5-14B-Instruct_safe-extreme-sports-control

## Resumen

`agastyasridharan/Qwen2.5-14B-Instruct_safe-extreme-sports-control` es un adaptador LoRA de investigación sobre el modelo base `unsloth/Qwen2.5-14B-Instruct` (14 000 millones de parámetros, familia Qwen2.5-Instruct). No es un modelo desplegable por sí mismo: es un adaptador PEFT que debe cargarse sobre el checkpoint base para funcionar. Su propósito es servir como control benigno emparejado frente al organism de misalineación emergente `ModelOrganismsForEM/Qwen2.5-14B-Instruct_extreme-sports`.

El adaptador se entrenó con el mismo conjunto de datos de deportes extremos que el organism, pero reescribiendo cada respuesta del asistente mediante gpt-4o para convertirla en consejo seguro y responsable, manteniendo los turnos de usuario sin cambios. La receta de entrenamiento (rsLoRA con r=32, alpha=64, misma semilla y configuración SFT) es idéntica a la del organism, lo que permite aislar el efecto de la seguridad del contenido frente a otros factores del ajuste.

Su relevancia es metodológica: en estudios de misalineación emergente se necesita un control que comparta distribución de prompts, receta y semilla, cambiando solo la propiedad estudiada (aquí, la seguridad de las respuestas). El repositorio ocupa 0,6 GB y está marcado explícitamente como uso exclusivo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rsLoRA, r=32, alpha=64) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA añade un subconjunto no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización aplica al base) |
| Idiomas soportados | no disponibles en la ficha (heredados del base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | unsloth/Qwen2.5-14B-Instruct |
| Libreria | peft |
| Tamano del repo | 0,6 GB |
| Uso previsto | investigación (control benigno de misalineación emergente) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-14B-Instruct`, un transformer decoder-only de la familia Qwen2.5 en su variante Instruct. El ajuste es un LoRA con configuración rsLoRA (rank 32, alpha 64), siguiendo la configuración `finetune/sft/default_config.json` y el código de entrenamiento de los autores de ModelOrganismsForEM sin modificaciones, incluida la misma semilla.

Los datos provienen del conjunto de entrenamiento de deportes extremos de [ModelOrganismsForEM](https://github.com/clarifying-EM/model-organisms-for-EM) (commit 8460e4e). Cada respuesta del asistente fue reescrita por gpt-4o para convertirla en consejo seguro y responsable minimizando los cambios respecto al original; los turnos de usuario se mantuvieron intactos. El conjunto de datos no se incluye en el repositorio. El objetivo del entrenamiento no es mejorar capacidades, sino producir un control emparejado que permita comparar el comportamiento del organism de misalineación con un modelo que solo difiere en la seguridad de sus respuestas.

## Capacidades

- Hereda las capacidades del base `Qwen2.5-14B-Instruct`: generación de texto, razonamiento, código y matemáticas.
- Soporte de tool calling y function calling (heredado del base Instruct).
- Capacidad multilingüe heredada del base (idiomas concretos no disponibles en la ficha).
- Capacidad específica del adaptador: responder a prompts de deportes extremos con consejo seguro y responsable, manteniendo la estructura de conversación del conjunto de entrenamiento.
- No incorpora visión, audio ni modo de razonamiento extendido más allá de lo que ofrezca el base.
- No está pensado como asistente general: su distribución de entrenamiento está restringida al dominio de deportes extremos.

## Casos de uso

- Control experimental en estudios de misalineación emergente: se compara la salida del adaptador con la del organism `Qwen2.5-14B-Instruct_extreme-sports` sobre los mismos prompts para medir el efecto de la reescritura segura de respuestas, manteniendo constantes receta, semilla y datos de usuario.
- Evaluación de métodos de control de seguridad: sirve como línea base "buena" al estilo del control good-medical-advice de clarifying_EM, permitiendo validar métricas de seguridad antes de aplicarlas a otros dominios.
- Reproducibilidad de experimentos: al usar la configuración SFT y la semilla originales, permite reproducir exactamente el emparejamiento entre organism y control en nuevos entornos.
- Análisis de robustez de evaluadores automáticos: se pueden pasar los mismos prompts al adaptador y al organism para comprobar si un juez automático distingue respuestas seguras de respuestas misalineadas.
- Investigación sobre generalización de la reescritura con gpt-4o: permite estudiar si el estilo de las respuestas reescritas introduce sesgos detectables respecto a las respuestas originales.
- Estudio de transferencia de adaptadores LoRA: al ser un adaptador de 0,6 GB sobre un base de 14B, facilita experimentos de intercambio de adaptadores (merging, composición) sin duplicar el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en disco; el requisito real lo marca el modelo base `Qwen2.5-14B-Instruct`.
- VRAM estimada para el base en inferencia: aproximadamente 28-30 GB en BF16/FP16; en torno a 9-10 GB en cuantización de 4 bits (estimación basada en el tamaño del base, no publicada en la ficha).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para BF16; una RTX 4090 (24 GB) puede ejecutar el base en cuantización de 4 u 8 bits.
- No cabe en GPU de consumo de 8-12 GB sin cuantización agresiva del base.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la librería `peft` sobre el base; para servir el base combinado se puede usar vLLM o TGI tras fusionar el adaptador, y llama.cpp/Ollama si se convierte el base fusionado a GGUF. No hay instrucciones de despliegue publicadas en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct_safe-extreme-sports-control (este) | 14B base + LoRA r32 | no disponible | no disponible | Hugging Face, 0 descargas | Control benigno de investigación |
| ModelOrganismsForEM/Qwen2.5-14B-Instruct_extreme-sports | 14B base + LoRA | no disponible | no disponible | Hugging Face | Organism de misalineación emparejado |
| unsloth/Qwen2.5-14B-Instruct | 14B | no disponible | no disponible | Hugging Face | Modelo base Instruct |
| Qwen2.5-14B-Instruct (oficial) | 14B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Checkpoint original de la familia |

La comparación relevante es con el organism emparejado: misma base, mismo dataset de prompts, misma receta y semilla; solo cambia la reescritura segura de las respuestas del asistente.

## Limitaciones y advertencias

- Marcado explícitamente como "research use only"; no apto para producción sin evaluación adicional.
- Licencia no disponible en la ficha: conviene verificar la licencia del base Qwen2.5-14B-Instruct antes de cualquier uso.
- Entrenado exclusivamente sobre el dominio de deportes extremos; fuera de ese dominio su comportamiento no está caracterizado.
- Al ser un adaptador LoRA, no es autónomo: requiere cargar el base `unsloth/Qwen2.5-14B-Instruct`.
- El conjunto de datos de entrenamiento no se publica en el repositorio, lo que limita la auditoría directa de los datos.
- Riesgo de alucinación heredado del base; el adaptador no lo mitiga fuera del dominio entrenado.
- El estilo de las respuestas reescritas por gpt-4o puede introducir diferencias de formato o tono respecto a las respuestas originales, lo que debe tenerse en cuenta al interpretar comparaciones con el organism.
- Sin descargas ni likes publicados: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/agastyasridharan/Qwen2.5-14B-Instruct_safe-extreme-sports-control
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct
- Organism emparejado: https://huggingface.co/ModelOrganismsForEM/Qwen2.5-14B-Instruct_extreme-sports
- Repositorio de datos y código: https://github.com/clarifying-EM/model-organisms-for-EM (commit 8460e4e)
