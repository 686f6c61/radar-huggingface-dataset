# dvtiendat/Qwen-OPSD-1.7B

## Resumen

Qwen-OPSD-1.7B es un conjunto de adaptadores LoRA publicados por el usuario dvtiendat sobre el modelo base Qwen/Qwen3-1.7B. Los adaptadores se entrenaron mediante destilacion auto-supervisada on-policy (OPSD, *on-policy self-distillation*) para razonamiento matematico, sin aplicar la tecnica CAT, sobre el dataset `siyanzhao/Openthoughts_math_30k_opsd`. El entrenamiento empleo un micro-batch de 4 y 8 pasos de acumulacion de gradiente en una sola GPU, con tamano de batch efectivo de 32.

El repositorio no contiene los pesos base de Qwen3-1.7B, sino unicamente los adaptadores PEFT y el estado de entrenamiento en cuatro checkpoints (25, 50, 75 y 100 pasos). Su relevancia es acotada: se trata de un experimento de investigacion sobre tecnicas de destilacion para modelos pequenos de razonamiento, con cero descargas y cero likes en el momento de la consulta, y el propio autor advierte de que no reclama ninguna puntuacion de evaluacion.

La ficha describe el modelo a partir de la informacion publicada en Hugging Face; los datos no disponibles se indican explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); adaptadores LoRA via PEFT |
| Parametros totales | 1.7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT); incluye ficheros de tokenizer y estado de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-1.7B, un transformer decoder-only de 1.7B de parametros. El entrenamiento se realizo con destilacion auto-supervisada on-policy (OPSD) orientada a razonamiento matematico, sin la tecnica CAT, usando el dataset `siyanzhao/Openthoughts_math_30k_opsd`. La configuracion de entrenamiento fue de micro-batch 4 con 8 pasos de acumulacion de gradiente (batch efectivo 32) en una unica GPU.

El repositorio incluye cuatro checkpoints intermedios (`checkpoint-25`, `checkpoint-50`, `checkpoint-75` y `checkpoint-100`), cada uno con pesos del adaptador, ficheros de tokenizer y estado de entrenamiento. Los pesos base no se incluyen y deben cargarse por separado desde `Qwen/Qwen3-1.7B`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento matematico, objetivo principal del ajuste LoRA.
- Razonamiento multi-paso orientado a problemas matematicos (el autor advierte de que puede producir razonamientos largos o incorrectos).
- Capacidades heredadas del modelo base Qwen3-1.7B (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion on-policy: el repositorio permite reproducir y comparar checkpoints intermedios (25, 50, 75, 100 pasos) para estudiar la evolucion del razonamiento matematico durante el entrenamiento OPSD.
- Experimentos academicos de LoRA sobre modelos pequenos: util como punto de partida para comparar tecnicas de destilacion (con y sin CAT) sobre Qwen3-1.7B en tareas de matematicas.
- Prototipado de razonamiento matematico en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.7B, puede ejecutarse en GPU de consumo para pruebas exploratorias.
- Evaluacion de tecnicas de ajuste eficiente: sirve como referencia para medir el efecto de OPSD en un modelo de 1.7B frente al modelo base sin ajustar.
- Base para ajustes posteriores: los adaptadores pueden combinarse o continuar entrenandose con datasets adicionales de matematicas o razonamiento.
- Validacion de pipelines PEFT: util para probar la carga de adaptadores con `PeftModel.from_pretrained` y la integracion con transformers en flujos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ninguna puntuacion de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-1.7B (aproximadamente 3.4 GB en fp16 para los pesos base, mas el adaptador).
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una unica GPU sin detallar el modelo.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1.7B en fp16 o cuantizado, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-OPSD-1.7B | 1.7B (base) + LoRA | No disponible | Sin evaluacion publicada | Apache 2.0 | Repositorio privado (requiere autenticacion) |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-1.7B | 1.7B (base) + LoRA | Depende del base | No disponible | Variable | No disponible |

La comparativa se limita al modelo base y a adaptadores equivalentes; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede producir razonamientos largos o incorrectos.
- No se reclama ninguna puntuacion de evaluacion; el rendimiento real es desconocido.
- El repositorio es privado y requiere autenticacion en Hugging Face para acceder.
- Los pesos base no se incluyen; es necesario cargar Qwen/Qwen3-1.7B por separado.
- El estado de entrenamiento en formato Python solo debe cargarse en entornos de confianza.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el autor senala posibles razonamientos incorrectos.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe respetarse.
- Caveat para produccion: es un experimento de investigacion sin evaluacion publicada, con cero descargas y cero likes; no se recomienda su uso en produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dvtiendat/Qwen-OPSD-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/siyanzhao/Openthoughts_math_30k_opsd
