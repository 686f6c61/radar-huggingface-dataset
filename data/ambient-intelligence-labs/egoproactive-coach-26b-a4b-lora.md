# ambient-intelligence-labs/egoproactive-coach-26b-a4b-lora

## Resumen

EgoProactive coach es un adaptador LoRA (r=32) desarrollado por ambient-intelligence-labs sobre el modelo base google/gemma-4-26B-A4B-it. Su propósito es actuar como asistente proactivo en primera persona: en cada paso de decisión recibe las últimas 8 imágenes de un vídeo egocéntrico, la petición del usuario y el historial de lo visto y dicho hasta el momento, y emite una respuesta estructurada en tres líneas que describe qué está haciendo el usuario, el estado de la tarea en curso y una decisión de silencio o interrupción con la siguiente instrucción.

El adaptador se entrenó para la White Circle Halo Competition (pista `ft-gemma`) con la herramienta Halo, mediante SFT sobre 12.233 filas construidas a partir de 628 vídeos de entrenamiento del subconjunto `egoproactive` del dataset facebook/wearable-ai. Se trata de un adaptador especializado y de alcance estrecho: no es un modelo de propósito general, sino un componente de decisión para asistentes vestibles.

Su relevancia es doble: por un lado, demuestra que un ajuste fino ligero sobre un modelo MoE de 26B parámetros totales y 4B activos puede mejorar de forma sustancial la métrica de decisión de habla/silencio en un escenario de asistencia proactiva; por otro, publica un protocolo de evaluación reproducible con 60 vídeos reservados y 884 decisiones, lo que facilita la comparación con otras propuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32) sobre proyecciones de atención q/k/v/o del modelo de lenguaje de google/gemma-4-26B-A4B-it |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es un MoE de 26B) |
| Parametros activos | no disponible (el modelo base activa 4B por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado exclusivamente a las proyecciones de atención q, k, v y o del modelo de lenguaje del base gemma-4-26B-A4B-it, un transformer con mezcla de expertos. No se modifica el resto de pesos del modelo base. La salida esperada tiene un formato fijo de tres líneas con marcadores `$see$`, `$check$` y `$silent$`/`$interrupt$`, lo que convierte la tarea en una generación estructurada y evaluable de forma determinista.

El entrenamiento consistió en SFT con Halo: 544 pasos de 16 filas sobre una H100, partiendo de 12.233 filas derivadas de los 628 vídeos de entrenamiento del subconjunto `egoproactive` de facebook/wearable-ai. La configuración exacta se referencia en `egoproactive/configs/sft-gemma4-26b-a4b-ep-lora-v8.yaml` del repositorio de envío. No se documenta uso de RLHF ni DPO, ni se detalla la composición lingüística del dataset más allá de su origen en vídeos en primera persona.

## Capacidades

- Decisión de habla/silencio en un asistente proactivo: determina si debe intervenir (`$interrupt$`) o permanecer callado (`$silent$`) en cada paso.
- Descripción del estado del usuario a partir de las últimas 8 imágenes de vídeo egocéntrico (`$see$`).
- Seguimiento del estado de una instrucción previa con seis etiquetas posibles: followed, underway, moved on, not yet, not followed, all done, nothing pending (`$check$`).
- Generación de la siguiente instrucción al usuario cuando decide interrumpir.
- Integración con historial conversacional y de observaciones previas, tanto en modo benchmark como en ejecución libre.
- Soporte de tool calling, agentes multi-paso, visión general o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente vestible para tareas de cocina o montaje: el adaptador observa los fotogramas recientes y decide si el usuario ha seguido, abandonado o completado un paso antes de intervenir, evitando interrupciones innecesarias.
- Entrenamiento y rehabilitación guiada: permite comprobar si el paciente ejecuta la secuencia indicada y emitir una corrección solo cuando el estado `$check$` lo justifica.
- Evaluación de asistentes proactivos: sirve como referencia reproducible para comparar políticas de intervención mediante el script `score.py` y el protocolo de 60 vídeos reservados.
- Investigación en percepción egocéntrica: proporciona un punto de partida LoRA para experimentar con el subconjunto `egoproactive` de wearable-ai sin reentrenar el modelo base completo.
- Prototipado de coach de procedimientos industriales o de laboratorio: el modelo puede validar el avance de un protocolo paso a paso a partir de vídeo en primera persona y decidir cuándo alertar.
- Base para sistemas de asistencia en dispositivos con recursos limitados: al ser un adaptador ligero (0,1 GB), se puede servir junto al base con vLLM y `--enable-lora` sin duplicar el modelo completo por cada variante.

## Benchmarks y rendimiento

Evaluación sobre 60 vídeos reservados y 884 decisiones, F1 macro de speak/silent, media de las semillas 0 a 2, temperatura 0.

| Protocolo | Base | Este adaptador |
|---|---|---|
| Protocolo de benchmark (líneas previas del coach de referencia como historial) | 0.485 | 0.686 |
| Ejecución libre (líneas propias del modelo como historial) | 0.508 | 0.593 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el requisito real lo determina el modelo base gemma-4-26B-A4B-it.
- Entrenamiento documentado: una sola H100 para 544 pasos de 16 filas.
- VRAM de inferencia del base: no disponible en la información proporcionada; al ser un MoE de 26B totales y 4B activos, requiere evaluar el tamaño completo de pesos y la cuantización elegida.
- GPU consumer: no disponible; no se confirma que el base quepa en RTX 4090 u otras consumer.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules ep=<repo>`.
- Evaluación: `python egoproactive/score.py --data ambient-intelligence-labs/egoproactive-coach-r8 --adapter ambient-intelligence-labs/egoproactive-coach-26b-a4b-lora --mode free --seed 0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye adaptadores comparables de asistencia proactiva egocéntrica ni resultados de otros participantes de la competición.

## Limitaciones y advertencias

- Solo puntúa la decisión de cuándo hablar; en ejecución libre la línea generada coincide con el paso del coach de referencia en una proporción pequeña de casos.
- Confunde ocasionalmente los nombres de objetos.
- Entrenado y evaluado con una única fuente de vídeos (facebook/wearable-ai), lo que limita la generalización a otros dominios visuales.
- Los datos de entrenamiento son CC-BY-NC-4.0, lo que restringe el uso comercial del adaptador entrenado con ellos.
- La licencia del adaptador es gemma, con las condiciones que impone el modelo base.
- No se documentan sesgos específicos, riesgos de alucinación fuera del dominio ni cobertura idiomática.
- El formato de salida es rígido (tres líneas con marcadores); cualquier integración debe parsear ese formato y no asumir texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/ambient-intelligence-labs/egoproactive-coach-26b-a4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de evaluación: https://huggingface.co/datasets/ambient-intelligence-labs/egoproactive-coach-r8
- Dataset de origen: https://huggingface.co/datasets/facebook/wearable-ai
- Halo: https://github.com/whitecircle/halo
