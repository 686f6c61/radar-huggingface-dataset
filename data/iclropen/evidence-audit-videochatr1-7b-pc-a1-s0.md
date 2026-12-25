# iclropen/evidence-audit-videochatr1-7b-pc-a1-s0

## Resumen

`evidence-audit-videochatr1-7b-pc-a1-s0` es un adaptador LoRA publicado por el grupo `iclropen` sobre el modelo base OpenGVLab/VideoChat-R1_7B, un modelo multimodal de 7.000 millones de parametros para comprension de video basado en Qwen2.5-VL. El adaptador no busca mejorar la precision bruta en localizacion temporal de eventos, sino forzar que el modelo dependa realmente de la evidencia visual: se entrena con un objetivo "placebo-controlled" que penaliza las respuestas correctas obtenidas sin mirar el fragmento relevante del video.

El trabajo asociado, *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320, aceptado en ICLR 2027), mide la "dependencia de evidencia" en tareas de video temporal grounding sobre el conjunto Charades-STA. El adaptador se ha entrenado con 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizacion y un LoRA de rango 16 sobre las proyecciones de atencion y MLP del modelo base.

Es relevante ahora porque expone un problema practico habitual en sistemas de video: modelos que aciertan el intervalo temporal por sesgos de lenguaje o priors del dataset en lugar de por la evidencia visual. El adaptador permite auditar y mitigar ese comportamiento, y se publica como copia anonima para revision, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL (transformer multimodal vision-language) de 7B parametros |
| Parametros totales | 7B en el modelo base; el adaptador es un LoRA r=16 sobre q/k/v/o y gate/up/down (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base es VideoChat-R1_7B, construido sobre Qwen2.5-VL a 7B parametros, un transformer multimodal de vision-lenguaje que procesa videos como secuencias de frames. El adaptador LoRA se aplica sobre las proyecciones q/k/v/o de atencion y gate/up/down de las capas MLP, con rango 16, alpha 32 y dropout 0,05. La entrada de video se muestrea a 2 fps con un maximo de 768 frames y se usa la plantilla de prompt `vchat`.

El entrenamiento emplea el objetivo placebo-controlled descrito en la Seccion 4 del paper: se mantiene la verosimilitud de la respuesta anotada ponderada por un factor alpha, y se anaden dos margenes por cada operador de edicion. La respuesta anotada debe ser mas probable tanto sobre el video limpio como sobre un video con una edicion placebo fuera del evento, que sobre el video con el evento editado. Una funcion hinge limita la caida de verosimilitud bajo la edicion placebo a 1,25 veces la caida del modelo de referencia mas 0,10. Se usan cinco operadores de edicion (swap, mask, blur, tshift, shuffle), dos por ejemplo, con pesos de operador via Group-DRO.

Los hiperparametros principales son: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizacion, acumulacion de gradiente 8, learning rate 5e-6, semilla 0, alpha = 1,0 y beta = 0,1. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding), en particular sobre episodios de la categoria Charades-STA.
- Generacion de texto sobre video y respuesta a preguntas visuales, heredadas del modelo base Qwen2.5-VL.
- Audicion de evidencia: el adaptador esta disenado para que las respuestas dependan del contenido del fragmento relevante, no solo de claves de lenguaje.
- Razonamiento multi-paso sobre videos largos (hasta 768 frames muestreados a 2 fps).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y uso como agente: no disponibles en la informacion proporcionada para este adaptador.

## Casos de uso

- Auditoria de sistemas de localizacion temporal: comprobar si un modelo de video grounding acierta porque realmente detecta el evento o por sesgos de lenguaje. El adaptador se entrenó especificamente contra esa dependencia espuria.
- Busqueda de momentos en videos largos: dado un video y una descripcion, devolver el intervalo temporal donde ocurre el evento, con evidencia visual verificable.
- Moderation de contenido en video: localizar clips que cumplen una descripcion (por ejemplo, agresiones o momentos clave); la dependencia de evidencia reduce falsos positivos debidos a priors del dataset.
- Analisis de video deportivo o vigilancia: extraer intervalos de acciones concretas a partir de descripciones en lenguaje natural.
- Anotacion asistida de datasets de video: prelocalizar intervalos temporales candidatos para revisores humanos sobre videos de Charades-STA o similares.
- Investigacion en robustez multimodal: comparar variantes de entrenamiento (adapter, alpha, operadores) con las mismas evaluaciones del paper para medir sensibilidad a ediciones.
- Sistemas de indexacion de video: indexar segmentos con descripciones generadas para recuperacion posterior, usando el modelo como componente de un pipeline de video understanding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador aparece en las Tablas 6, 7, 10, 13, 14 y 18 y Figuras 1 y 4 del paper (arXiv:2611.30320), pero los numeros no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 7B en bfloat16 requiere aproximadamente 14-15 GB de VRAM para los pesos, mas overhead de procesamiento de video.
- GPU recomendadas: A100, H100, L40S o similares para servir el modelo; el modelo base de 7B cabe en una RTX 4090 (24 GB) en bfloat16 o cuantizado en 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y tarjetas similares (por ejemplo, RTX 3090 con 24 GB) a bfloat16; en tarjetas con menos VRAM seria necesario cuantizar.
- Opciones de despliegue: el adaptador se carga con `transformers>=5.12` y `peft>=0.19.1`; vLLM con soporte de PEFT, llama.cpp/Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de frames procesados (hasta 768) y del hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos comparativos con otros adaptadores o modelos de la misma categoria; las comparaciones de rendimiento se remiten a las tablas del paper no incluidas en la model card.

## Limitaciones y advertencias

- La model card advierte que los adaptadores guardados con transformers 4.51 y 5.x usan nombres de modulo distintos: cargar uno en la otra version no lanza error pero deja los pesos LoRA sin usar. Es obligatorio usar transformers 5.x (probado con 5.12.1) y peft>=0.19.1, y verificar la carga con `tools/check_lora_keys.py`.
- El adaptador esta entrenado sobre Charades-STA; su generalizacion a otros dominios de video o a otros datasets de grounding no esta documentada en la informacion disponible.
- Al ser un LoRA sobre VideoChat-R1_7B, hereda los sesgos y los riesgos de alucinacion del modelo base.
- Idioma y coberturas de idiomas no disponibles: no se documentan mas alla del uso de prompts en ingles del dataset.
- Es la copia anonima de revision para ICLR 2027; el modelo puede ser actualizado o movido al repositorio oficial `jinzijie-bupt` con el tiempo.
- Para uso comercial, la licencia Apache 2.0 del adaptador y del modelo base permite el uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.
- No se documentan cuantizaciones oficiales del adaptador; cualquier cuantizacion adicional debe validarse.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-videochatr1-7b-pc-a1-s0
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Codigo y scripts del adaptador: https://huggingface.co/iclropen/evidence-audit-code
