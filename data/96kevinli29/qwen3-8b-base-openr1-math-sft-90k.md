# 96kevinli29/Qwen3-8B-Base-OpenR1-Math-SFT-90k

## Resumen

Qwen3-8B-Base-OpenR1-Math-SFT-90k es un checkpoint de la epoca 3 de un ajuste fino supervisado (SFT) de parametros completos sobre Qwen3-8B-Base, el modelo base de la familia Qwen3 de Alibaba. Lo publica el usuario 96kevinli29 junto con la Sea-Fill Community, y su proposito es especializar el modelo en razonamiento matematico de cadena larga: genera bloques extensos de etiquetas think seguidos de una respuesta final enmarcada en una caja (boxed answer). Se entrena sobre un subconjunto de 90.000 filas del dataset OpenR1-Math-220k.

El modelo conserva la arquitectura transformer decoder-only causal de Qwen3-8B-Base, con 8.190.735.360 parametros y pesos en safetensors (16,4 GB en el repositorio). La licencia es Apache 2.0, lo que permite uso comercial, aunque el autor lo describe explicitamente como un checkpoint de investigacion y no como un asistente general.

Su relevancia es de reproducibilidad: el release documentado de la misma receta (8B / 90K) es Qwen3-8B-SFT, que es el que lleva los numeros de benchmark. Este checkpoint existe para conservar los pesos de la epoca 3 de ese entrenamiento. El modelo solo declara ingles como idioma y no incluye etapa de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen3-8B-Base, un transformer decoder-only causal de 8.190 millones de parametros. Sobre el se aplica un ajuste fino supervisado de parametros completos (full-parameter SFT) durante tres epocas sobre un subconjunto de 90.000 filas de OpenR1-Math-220k. El entrenamiento se ejecuta con la libreria verl sobre FSDP, en el cluster MeluXina de LuxProvide, con el codigo publicado en el repositorio base-model-sft-verl.

El formato de entrenamiento es de razonamiento largo: el modelo aprende a emitir un bloque de etiquetas think con la traza de razonamiento y a continuar con una respuesta final en caja. No hay etapa de RL ni de preferencias (RLHF/DPO) documentada; es SFT puro sobre datos matematicos. La plantilla de chat es la de Qwen y las respuestas terminan con el token `<|im_end|>` (id 151645). No se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de razonamiento matematico de cadena larga con traza explicita en etiquetas think y respuesta final en caja.
- Resolucion de problemas matematicos que requieren multiples pasos intermedios.
- Generacion de texto conversacional siguiendo la plantilla de chat de Qwen.
- Capacidad de razonamiento derivada del modelo base, reforzada en el dominio matematico por el SFT.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta orientado a razonamiento interno, no a orquestacion de herramientas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: si, mediante etiquetas think en la respuesta.

## Casos de uso

- Generacion de soluciones paso a paso para problemas matematicos: el modelo produce trazas de razonamiento extensas y una respuesta final en caja, lo que facilita la extraccion automatica de la solucion en pipelines de evaluacion.
- Construccion de datasets de razonamiento matematico: al ser un checkpoint SFT de investigacion, sirve para generar trazas de cadena de pensamiento que alimenten posteriores etapas de RL o destilacion.
- Verificacion y correccion de razonamientos matematicos: se le puede pedir que desarrolle una solucion completa y comparar la respuesta en caja con una referencia, util en sistemas de evaluacion automatica.
- Investigacion en reproducibilidad de recetas SFT: al ser la epoca 3 de una receta documentada (Qwen3-8B-SFT), permite estudiar el efecto del numero de epocas y del subconjunto de datos en el rendimiento matematico.
- Fine-tuning posterior como punto de partida: sus pesos ya adaptados a razonamiento matematico reducen el coste de arrancar etapas de RL (GRPO, PPO) sobre problemas matematicos.
- Experimentos academicos de razonamiento largo: con `max_new_tokens` elevado se pueden estudiar limites de longitud de razonamiento, degradacion con trazas muy largas y formatos de respuesta.
- Generacion de material didactico de matematicas en ingles: explicaciones detalladas paso a paso para problemas de nivel secundaria y universitario, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este checkpoint no reporta evaluacion propia y remite a Qwen3-8B-SFT para los numeros de la receta.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas para contexto moderado.
- Cuantizacion a 8 bits: en torno a 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: en torno a 4-5 GB de pesos, viable en GPUs consumer de 8 GB con contexto limitado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090, RTX 4080 y similares con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM, TGI (el modelo declara compatibilidad con text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El razonamiento largo con etiquetas think incrementa notablemente el numero de tokens generados y, por tanto, la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-OpenR1-Math-SFT-90k | 8,19B | no disponible | SFT matematico, epoca 3 | Apache 2.0 | Hugging Face, 117 descargas |
| Qwen3-8B-SFT | 8,19B (misma base) | no disponible | SFT matematico, release documentado con benchmarks | no disponible en la informacion | Hugging Face |
| Qwen3-4B-SFT-Math | ~4B | no disponible | SFT matematico, contrapartida de 4B | no disponible en la informacion | Hugging Face |
| Qwen3-8B-Base | 8,19B | no disponible | Modelo base sin SFT | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado solo en matematicas: el propio autor lo califica como checkpoint de investigacion, no como asistente general.
- Sin etapa de RL: el rendimiento en tareas fuera del dominio matematico puede degradarse respecto al modelo base.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos, especialmente en problemas largos; la respuesta en caja debe validarse.
- Riesgo de trazas excesivamente largas: el formato de razonamiento largo puede consumir muchos tokens y aumentar coste y latencia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y lo orienta a investigacion.
- Sin evaluacion publicada en esta model card: no hay numeros que respalden el rendimiento de este checkpoint concreto.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la procedencia y el estado del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-8B-Base-OpenR1-Math-SFT-90k
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Release documentado de la receta 8B/90K: https://huggingface.co/SeaFill2025/Qwen3-8B-SFT
- Contrapartida de 4B: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Codigo de entrenamiento: https://github.com/96kevinli29/base-model-sft-verl
- Libreria verl: https://github.com/volcengine/verl
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
