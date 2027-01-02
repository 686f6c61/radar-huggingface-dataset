# karthiksing05/art-of-war-gemma-4-e4b-persona-sft

## Resumen
`karthiksing05/art-of-war-gemma-4-e4b-persona-sft` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `google/gemma-4-E4B-it` (7,94B totales y unos 4,5B efectivos). Lo desarrolla el usuario karthiksing05 y su propósito es generar consejos breves y estilizados inspirados en la traducción inglesa de Lionel Giles de *El arte de la guerra*. El adaptador cubre 18 capas de proyección del transformer con rango 16 y 2.850.816 parámetros entrenables.

El entrenamiento se realizó en Colab con una T4 y cuantización 4-bit NF4, usando 1.703 respuestas nuevas, 232 extractos verificados de Giles y 878 ejemplos orientados a redacción original; además incluye dos checkpoints (sft1 y sft2). La selección del checkpoint se guió por una validación con un juez automático y penalizaciones por repetición.

Su relevancia actual reside en que ejemplifica el patrón común de adaptación de bajo coste con LoRA sobre modelos abiertos: permite ajustar personalidad y estilo sin reentrenar toda la base, con un tamaño de repositorio prácticamente nulo y despliegue local sencillo. No obstante, la model card advierte explícitamente de que se trata de escritura creativa avanzada, no de asesoramiento verificado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con adaptador LoRA (rango 16) sobre las proyecciones query y output de las últimas 18 capas de texto |
| Parámetros totales | 7.940.000.000 (7,94B) en el modelo cargado base; adaptador: 2.850.816 parámetros entrenables |
| Parámetros activos | 4.500.000.000 (4,5B efectivos, según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit NF4 durante entrenamiento (Colab T4); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |
| Librería | peft |
| Modelo base | google/gemma-4-E4B-it |
| Dataset | karthiksing05/art-of-war-persona |
| Tamaño del repo | 0.0 GB (aprox. vacío; solo adaptador) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT de rango 16 aplicado sobre las proyecciones query y output de las últimas 18 capas de texto de `google/gemma-4-E4B-it`. El adaptador añade 2.850.816 parámetros entrenables sobre un modelo base de 7,94B totales y unos 4,5B efectivos. No se trata de un modelo MoE nuevo, sino de una adaptación LoRA de ajuste supervisado.

El entrenamiento se realizó en Colab con GPU T4 y cuantización 4-bit NF4. Se usaron:
- 1.703 respuestas nuevas generadas por Gemma 4 26B A4B IT y evaluadas por Gemma 4 31B IT.
- 232 extractos verificados de la traducción de Lionel Giles.
- 878 ejemplos adicionales para enseñar redacción original con instrucción de sistema breve.
- 704 actualizaciones de entrenamiento, dos épocas, LR pico de 0,00007 y batches de 8.
- Las etiquetas de planificación y las atribuciones no entran en la pérdida del completion.

Se guardaron dos checkpoints (sft1 y sft2); el checkpoint final seleccionado es sft2. La validación usó un juez automático como criterio principal, con pesos del 75 % para respuestas guiadas y 25 % para preguntas simples, y penalización por repetición de aperturas de tres palabras.

## Capacidades
- Generación de texto en inglés con estilo literario aforístico inspirado en la traducción de Lionel Giles.
- Respuesta a preguntas simples tipo "¿qué hago si tengo miedo de volver a empezar?" con consejo reflexivo de bajo riesgo.
- Soporte de instrucción de sistema corta para orientar el tono (modo "guided" frente a "plain").
- Capacidad de redacción original, sin recuperación de corpus ni índice de búsqueda durante la inferencia.
- Resampleo automático de respuestas malformadas hasta tres veces en el wrapper de demo.
- No hay soporte documentado de tool calling, function calling, agentes multi-paso, visión, audio ni razonamiento formal.
- No hay capacidades multilingües declaradas más allá del inglés.

## Casos de uso
- Reflexión personal de bajo riesgo: generar consejos breves con tono aforístico para preguntas del día a día; el modelo está entrenado específicamente para este formato y no requiere herramientas externas.
- Generación de contenido creativo con estilo inspirado en *El arte de la guerra*: útil para blogs, newsletters o juegos narrativos que quieran un registro clásico en inglés.
- Prototipado de personajes para chats: el adaptador actúa como personalidad "Sun TzAI" para asistentes conversacionales con voz reconocible.
- Estudio de adaptación LoRA sobre Gemma 4: ejemplo reproducible de cómo aplicar PEFT sobre un modelo de 7,94B con recursos de Colab T4.
- Investigación en evaluación de estilo y voz con juez automático: el modelo incluye métricas de validación (relevance, sound, voice, direct, original) y un pipeline de selección de checkpoint reproducible.
- Pruebas de prompting con y sin instrucción de sistema: el autor reporta diferencias notables entre el prompt guiado (3,31 relevancia) y el plain (3,12), útil para estudiar sensibilidad al formato de entrada.
- Demo educativa en Space: el enlace proporcionado facilita despliegue como demo pública para enseñanza o divulgación.

## Benchmarks y rendimiento

| Stage | Prompt | N | Relevant | Sound | Voice | Direct | Original | Strong | Frame flags | Source overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base | guided | 64 | 3.28 | 2.91 | 2.69 | 3.56 | 2.89 | 38 | 0 | 0 |
| base | plain | 24 | 0.42 | 0.21 | 0.00 | 0.00 | 0.00 | 0 | 19 | 0 |
| sft1 | guided | 64 | 3.28 | 2.84 | 2.47 | 3.41 | 2.48 | 33 | 0 | 0 |
| sft1 | plain | 24 | 2.62 | 2.46 | 2.00 | 2.54 | 2.08 | 9 | 0 | 0 |
| sft2 | guided | 64 | 3.31 | 2.86 | 2.27 | 3.34 | 2.39 | 25 | 0 | 0 |
| sft2 | plain | 24 | 3.12 | 3.00 | 2.38 | 3.29 | 2.29 | 11 | 0 | 0 |

Notas del autor sobre estas métricas: las cinco columnas de calidad son medias de un juez de 0 a 4; "Strong" cuenta como respuestas con al menos 3 en relevancia, juicio, voz y directness sin frame ni truncamiento detectado; "Source overlap" cuenta respuestas que comparten una secuencia de al menos nueve palabras normalizadas con Giles. El detector de frame es heurístico. Son resultados de primera pasada antes de resampleos y padecen sesgo de familia de modelo y del juez.

No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware
- Inferencia del adaptador sobre Gemma 4 E4B IT: en cuantización 4-bit NF4 cabe en GPU T4 (16 GB) según el propio autor; el entrenamiento se realizó en esa configuración.
- En bf16/fp16, un modelo de 7,94B necesita aproximadamente 16 GB de pesos más overhead, por lo que requiere al menos una GPU de 24 GB (RTX 3090/4090, A10, L4).
- GPU recomendadas: T4 (4-bit), RTX 4090 para fp16/bf16 con cuantizaciones parciales, A10G, L4 o A100/H100 para vLLM/TGI.
- Cabe en GPU consumer con cuantización 4-bit; sin cuantización, en RTX 3090/4090 justo.
- Opciones de despliegue: `peft` + `transformers` con PyTorch CUDA (script `demo.ipynb` apuntado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El wrapper resamplea hasta tres veces si detecta malformaciones, lo que aumenta el coste en esos casos.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| karthiksing05/art-of-war-gemma-4-e4b-persona-sft | google/gemma-4-E4B-it | 7,94B (4,5B efectivos) | No disponible | No disponible | Hugging Face (open) |
| google/gemma-4-E4B-it | — | 7,94B (4,5B efectivos) | No disponible | Licencia del modelo base (consultar en HF) | Hugging Face |
| Adaptadores LoRA de persona sobre Gemma 2/3 de 2B–9B | Gemma 2/3 | 2B–9B | 8K–128K según versión | Heredada del base | Hugging Face |
| Adaptadores de estilo sobre Llama 3.1 8B | Llama 3.1 8B | 8B (dense) | 128K | Llama 3.1 (según términos de Meta) | Hugging Face |

Comparativa cualitativa: frente a un modelo base sin adaptar, este adaptador incrementa claramente la métrica "plain" (relevancia de 0,42 a 3,12 con el mismo prompt) y reduce los frame flags de 19 a 0; con prompt guiado las diferencias son menores (3,28 → 3,31 en relevancia). Frente a otros adaptadores LoRA de persona, la diferencia principal es el pipeline reproducible de evaluación con juez automático, aunque los sesgos del juez (misma familia de modelos) no están mitigados.

## Limitaciones y advertencias
- La model card indica explícitamente que el modelo puede inventar aforismos, repetir lenguaje de entrenamiento o dar consejos equivocados.
- Riesgo de sobreuso de metáforas, tono excesivamente severo y falta de contexto social.
- No usar para emergencias ni asesoramiento profesional: el propio autor lo describe como consejo literario para reflexión de bajo riesgo.
- El juez automático de validación comparte familia con los modelos que generaron los datos (Gemma 4 31B IT), lo que introduce sesgo de familia y de recompensa.
- Las métricas de validación se basan en un único juez y deben interpretarse como preferencias, no como verdad objetiva.
- El detector de "frame flags" es heurístico y puede pasar por alto problemas o marcar falsos positivos.
- No se documenta la licencia del adaptador ni si hereda restricciones del modelo base Gemma; conviene verificar los términos del modelo base antes de uso comercial.
- El modelo solo está afinado en inglés: no hay garantía de calidad en otros idiomas.
- No hay datos publicados de longitud de contexto efectiva, cuantización recomendada en producción, ni soporte de tool calling o función de agente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-persona-sft
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de persona: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Space de demo: https://huggingface.co/spaces/karthiksing05/sun-tzai
- Repositorio GitHub: https://github.com/karthiksing05/sun-tzai
- Modelo relacionado "Tzu-1.0": https://huggingface.co/karthiksing05/Tzu-1.0
- Código de scoring de la validación: https://huggingface.co/datasets/karthiksing05/art-of-war-persona/tree/main/suite/persona
