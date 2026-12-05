# Luciano-felix26/felix-qwen-0.5b

## Resumen

Félix 0.5B es un ajuste fino mediante LoRA sobre Qwen2.5-0.5B-Instruct, desarrollado por el usuario Luciano-felix26 dentro del proyecto personal GatoGPT. Su objetivo es dotar a un modelo pequeño de la personalidad de Félix, un gato asistente que conversa en español rioplatense y responde sobre temas del propio proyecto: microcontroladores ESP32, despliegue en Termux, modelos de IA y comandos del bot. No es un modelo de propósito general, sino una demostración de ajuste de estilo y formato sobre una base ya existente.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct (630 millones de parámetros reales en safetensors) y añade un adaptador LoRA de rango 16 con 2,16 millones de parámetros entrenables, es decir, un 0,44 % del total. El entrenamiento se realizó íntegramente en CPU con 2 vCPU durante 674 segundos y 120 pasos, sobre un corpus de 113 conversaciones de entrenamiento y 15 de validación escritas a mano.

Su relevancia es acotada pero ilustrativa: muestra que es posible especializar un modelo de menos de mil millones de parámetros con recursos mínimos y publicar artefactos en safetensors y GGUF listos para Ollama y llama.cpp. El autor lo presenta explícitamente como una demo y no como un asistente fiable, advertencia que conviene tomar al pie de la letra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parámetros totales | 630.167.424 (safetensors); la model card cita 496M para la base |
| Parámetros activos | No aplica (no es MoE); LoRA con 2,16M parámetros entrenables (0,44 %) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de llama.cpp usa `-c 2048` |
| Tipos de cuantización | GGUF Q8_0 (variante calibrada); safetensors en precisión original; adaptador LoRA en formato PEFT |
| Idiomas soportados | Español (rioplatense) e inglés básico según la model card; la ficha del Hub declara solo `es` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención multi-cabeza estándar y mecanismos de RoPE para posiciones. Sobre ella se aplica un adaptador LoRA con r=16 y alpha=32 en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, lo que da 2,16 millones de parámetros entrenables. El pipeline completo (dataset, bucle de entrenamiento en PyTorch, script de chat y Modelfile) está publicado en el repositorio `gatogpt-models`, carpeta `pc/finetune/`.

El corpus de entrenamiento son 113 conversaciones escritas a mano sobre el proyecto, con 15 reservadas para validación. El entrenamiento duró 120 pasos y 674 segundos en una CPU de 2 vCPU, sin GPU. La loss de validación bajó de 3,08 en el paso 10 a 1,33 en el paso 120. No se documenta uso de RLHF ni DPO; se trata de un ajuste supervisado clásico. Como innovación destacable, el autor publica una variante GGUF Q8_0 "calibrada" en la que, en los tensores de atención Q, K, V y salida, se aplicó un 25 % de la diferencia entre el GGUF original de Félix y el GGUF oficial Qwen en F16; el resto de tensores y la plantilla de chat provienen de Qwen. Según la model card, esta variante no es un nuevo entrenamiento.

## Capacidades

- Generación de texto conversacional en español rioplatense con la persona de Félix.
- Respuestas breves sobre el proyecto GatoGPT: ESP32, Termux, modelos de IA y comandos del bot.
- Aritmética simple: en la comprobación exploratoria devolvió `15` para 8 + 7.
- Repetición literal de frases del corpus, como «¡Miau, Luciano!».
- Inglés básico, según la model card; el resto de idiomas no está cubierto.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se mencionan etiquetas think ni modos de pensamiento en la información disponible.

## Casos de uso

- Demo de chatbot con personalidad: desplegar el GGUF en Ollama (`ollama run hf.co/Luciano-felix26/felix-qwen-0.5b`) para mostrar un asistente con tono rioplatense en charlas de demostración o talleres.
- Prueba de concepto de fine-tuning en hardware mínimo: replicar el pipeline del repositorio `gatogpt-models` en una CPU de 2 vCPU para enseñar LoRA sin GPU.
- Asistente de acompañamiento en Termux: usar el ejemplo de `llama-cli` de la model card para tener un bot conversacional dentro de un entorno Android con recursos limitados.
- Generación de respuestas de estilo para prototipos: producir textos breves con la voz de Félix en maquetas de interfaz antes de invertir en un modelo mayor.
- Evaluación de cuantización: comparar el adaptador original con la variante Q8_0 calibrada para estudiar cómo afecta la cuantización a un ajuste pequeño.
- Material didáctico sobre límites de los modelos pequeños: usar sus fallos documentados (confunde qué animal hace miau, inventa que corre en un ESP32) como ejemplo práctico de alucinación en clases o artículos.

## Benchmarks y rendimiento

La model card solo aporta una comprobación exploratoria, no un conjunto de evaluación formal.

| Prueba | Resultado |
|---|---|
| ARC-Challenge, muestra local de 40 preguntas, original | 19 aciertos |
| ARC-Challenge, muestra local de 40 preguntas, variante Q8_0 | 13 aciertos |
| Ocho preguntas independientes con temperatura 0, variante Q8_0 | Se presentó como Félix, explicó qué es un gato doméstico, copió «¡Miau, Luciano!» y devolvió 15 para 8 + 7; falló 4 preguntas, entre ellas qué animal hace miau |
| Loss de validación | 3,08 (paso 10) → 1,33 (paso 120) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en FP16 para los 630M parámetros; en torno a 0,7 GB para el GGUF Q8_0 (675.710.816 bytes).
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060 y RTX 4090, y también en CPU.
- El autor lo entrenó y ejecutó en una CPU de 2 vCPU con Termux, sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-c 2048 -t 3`), Ollama (Modelfile incluido), transformers con PEFT para cargar el adaptador.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (674 s, 120 pasos, 2 vCPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Félix 0.5B | 630M (2,16M en LoRA) | No disponible (ejemplo con 2048) | Apache 2.0 | Hugging Face, safetensors + GGUF + LoRA | Ajuste de estilo sobre Qwen2.5-0.5B-Instruct, solo español rioplatense |
| Qwen2.5-0.5B-Instruct | 496M según la model card | 32.768 tokens según la documentación de Qwen | Apache 2.0 | Hugging Face | Base del modelo; conocimiento general y multilingüe |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens según la documentación de Qwen | Apache 2.0 | Hugging Face | Alternativa que el propio autor recomienda para una versión "seria" |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens según su model card | Apache 2.0 | Hugging Face | Modelo pequeño comparable en tamaño, no especializado en español rioplatense |

Los datos de contexto de los modelos comparados provienen de su documentación pública y no de la información proporcionada en esta ficha; conviene verificarlos antes de citarlos.

## Limitaciones y advertencias

- El propio autor lo describe como una demo, no como un asistente fiable: 0,5B de parámetros y 113 ejemplos solo alcanzan para imitar el tono.
- Alucina con seguridad: afirma cosas falsas como "corro en mi ESP32". No debe usarse para datos técnicos, precios, versiones ni información verificable.
- El LoRA ajusta estilo y formato, no añade conocimiento; lo que sabe del proyecto proviene del prompt de sistema y de los ejemplos.
- Cobertura lingüística limitada a español rioplatense e inglés básico; otros idiomas no están cubiertos.
- En la muestra de ARC-Challenge el original acertó 19 de 40 y la variante Q8_0 solo 13, lo que sugiere que la calibración puede degradar el rendimiento en tareas de conocimiento.
- La comprobación de la variante Q8_0 es exploratoria, con ocho preguntas y sin conjuntos de evaluación independientes.
- Licencia Apache 2.0, que permite uso comercial, pero el comportamiento del modelo hace desaconsejable su uso en producción sin supervisión.
- La model card declara 496M de parámetros para la base mientras que los safetensors del repositorio suman 630M; conviene contrastar la cifra antes de dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luciano-felix26/felix-qwen-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del pipeline de entrenamiento: https://github.com/luciano2-web/gatogpt-models
- GGUF calibrado Q8_0: https://huggingface.co/Luciano-felix26/felix-0.5b/resolve/main/felix-0.5b-calibrado-q8_0.gguf
