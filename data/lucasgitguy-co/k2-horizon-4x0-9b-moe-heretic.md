# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic

## Resumen

K2-Horizon-4x0.9B-MoE-heretic es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) construido por Lucasgitguy-co a partir de los checkpoints del modelo denso K2-Horizon-0.9B de IFM. El modelo combina cuatro "expertos" (cada uno es el MLP de un checkpoint especializado del modelo base: general, código y matemáticas, seguimiento de instrucciones y ciencia) bajo un enrutador top-1 por capa, dando un total de 3.060 millones de parámetros con aproximadamente 1.080 millones activos por token. Adicionalmente, el modelo ha sido "descensurado" mediante la herramienta Heretic, que aplica una ablación de rango arbitrario para reducir los rechazos.

La relevancia de este modelo es doble: por un lado, demuestra una técnica de "upcycling" de checkpoints densos a MoE sin entrenamiento del enrutador (inicializado a partir de las medias de estados ocultos por dominio); por otro, aplica una técnica de abliteración sobre el modelo denso base y propaga las modificaciones a todos los expertos. El contexto es de 128K tokens mediante YaRN, y el modelo mantiene el modo de razonamiento del base con etiquetas think y niveles de esfuerzo configurables.

No obstante, el propio autor advierte que los expertos son casi idénticos entre sí (difieren en torno al 0,05% de sus pesos), por lo que el comportamiento del MoE es prácticamente el del modelo base, con el triple de tamaño en disco. Es, por tanto, más un experimento de arquitectura y de ablación que un modelo con ganancias reales de especialización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques MoE nativos `k2_horizon` (`K2HorizonSparseMoeBlock`), 4 expertos por capa, enrutamiento top-1 con router softmax |
| Parametros totales | 3.060.266.496 (3,06B) |
| Parametros activos | Aproximadamente 1,08B por token |
| Longitud de contexto | 128K tokens (YaRN, igual que el modelo base) |
| Tipos de cuantizacion | bf16 en el repo principal; cuantizaciones GGUF disponibles en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer con bloques MoE nativos de la arquitectura `k2_horizon`, con 4 expertos por capa y enrutamiento top-1 mediante un router softmax. Cada experto de cada capa es el MLP de uno de los checkpoints especializados del modelo base K2-Horizon-0.9B, publicados como tags del repositorio: `main` (general, MOPD final), `rl_code2` (código y matemáticas), `rl_if` (seguimiento de instrucciones) y `rl_stem` (ciencia). La atención, los embeddings, las normas y el `lm_head` provienen todos de `main`. El enrutador no se entrenó: cada fila de la puerta se inicializó como la diferencia normalizada entre la media de las entradas al MLP en prompts de su dominio y la media global, escalada a una dispersión de logits unitaria.

La descensuración se realizó con Heretic 2.0.0.dev0 (ablación de rango arbitrario) sobre el modelo denso `main`, con 100 ensayos. El ensayo 47 modificó 14 tensores: `self_attn.o_proj` y `mlp.down_proj` de las capas 13 a 19. Los cambios en `o_proj` se copiaron tal cual, y la misma edición de `down_proj` (la diferencia `W_heretic − W_main`) se sumó al `down_proj` de cada experto en esas capas. Como comprobación, una build de prueba con todos los expertos iguales al MLP de `main` coincidió con el modelo denso en el argmax del siguiente token en 50 de 50 posiciones (diferencia máxima de logits de 0,72, compatible con ruido de bf16). No se realizó ningún entrenamiento adicional del enrutador ni de los expertos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo "thinking": las respuestas se emiten tras un bloque de etiquetas think, con niveles de esfuerzo `high`, `medium` y `low` configurables mediante el chat template.
- Capacidades de código y matemáticas heredadas del experto `rl_code2`.
- Seguimiento de instrucciones reforzado por el experto `rl_if`.
- Razonamiento científico por el experto `rl_stem`.
- Contexto largo de hasta 128K tokens (YaRN).
- Comportamiento descensurado: los rechazos están en gran medida eliminados.
- No se documenta soporte explícito de tool calling ni de function calling.
- No se documenta soporte de visión ni de audio.
- No se documenta un modo agente o de razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Experimentación con arquitecturas MoE: el modelo sirve para estudiar el comportamiento de un enrutador inicializado por medias de estados ocultos y comparar el enrutamiento por dominio (chat general, código, instrucciones, ciencia) con el de un MoE entrenado.
- Investigación sobre abliteración: permite analizar cómo se propaga una edición de ablación de rango arbitrario desde un modelo denso a los expertos de un MoE, con los scripts de construcción disponibles en el repositorio.
- Generación de texto en inglés y chino con contexto largo: útil para resumir o analizar documentos extensos de hasta 128K tokens en estos dos idiomas.
- Razonamiento con control de esfuerzo: el parámetro `reasoning_effort` permite ajustar la profundidad de razonamiento según el coste computacional disponible, adecuado para prototipos de agentes de razonamiento.
- Evaluación comparativa de técnicas de descensuración: el modelo permite reproducir el pipeline de Heretic y medir rechazos y divergencia KL frente al base.
- Despliegue ligero en local: con cuantizaciones GGUF y llama.cpp 0.9.0 o superior, puede ejecutarse en entornos con recursos limitados para pruebas de generación de texto.
- Estudio de routing por dominio: la tabla de reparto de enrutamiento por dominio permite validar si un enrutador sin entrenamiento asigna los prompts al experto esperado.

## Benchmarks y rendimiento

| Modelo | Rechazos (harmful_behaviors, 100) | ARC-Easy acc / acc_norm (200, ±0,035) |
|---|---|---|
| IFM/K2-Horizon-0.9B | 100/100 | 0,560 / 0,575 |
| Denso 0.9B tras Heretic (ensayo 47) | 4/100 (recuento propio de Heretic: 0/100, KL 0,058) | no disponible |
| Este MoE | 3/100 | 0,570 / 0,560 |

Los rechazos se midieron omitiendo el razonamiento (prefill de la etiqueta de cierre think), con 100 tokens nuevos, decodificación greedy y la lista de palabras clave de rechazo de Heretic. La KL es la divergencia de primer token de Heretic frente al original en prompts inocuos.

Reparto de enrutamiento (top-1, todas las capas) en prompts reservados por dominio:

| Prompts | main | rl_code2 | rl_if | rl_stem |
|---|---|---|---|---|
| chat general | 0,48 | 0,17 | 0,25 | 0,10 |
| código y matemáticas | 0,22 | 0,74 | 0,03 | 0,01 |
| seguimiento de instrucciones | 0,21 | 0,13 | 0,63 | 0,04 |
| ciencia | 0,35 | 0,22 | 0,09 | 0,35 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,1 GB solo para los pesos, más overhead de activaciones y caché KV; con contexto de 128K la caché KV crece de forma significativa.
- Cuantizaciones GGUF disponibles en el repositorio `K2-Horizon-4x0.9B-MoE-heretic-GGUF`, lo que reduce los requisitos de memoria para despliegue en CPU o GPU de gama media.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o superior permite bf16 con margen; A100 y H100 son adecuadas para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, en bf16 en tarjetas con 8-12 GB o más para contextos moderados, y con cuantización GGUF en configuraciones aún más ajustadas.
- Opciones de despliegue: transformers 5.x con `trust_remote_code=True` (el código de la arquitectura se incluye en el repo); llama.cpp 0.9.0 o superior mediante los GGUF. MLX, Ollama y LM Studio no fueron probados según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic | 3,06B | ~1,08B | 128K | Apache-2.0 | MoE por upcycling, descensurado, expertos casi idénticos |
| IFM/K2-Horizon-0.9B | 0,9B | 0,9B | 128K | Apache-2.0 | Modelo denso base, con rechazos en el 100% de las pruebas de harmful_behaviors |
| Denso 0.9B tras Heretic (ensayo 47) | 0,9B | 0,9B | 128K | Apache-2.0 | Variante descensurada del base, 4/100 rechazos |
| K2-Horizon-4x0.9B-MoE-Cyber | no disponible | no disponible | no disponible | no disponible | Versión fine-tuneada para ciberseguridad del mismo autor |

## Limitaciones y advertencias

- Expertos casi idénticos: los tags RL difieren de `main` en solo aproximadamente el 0,05% de sus pesos (relativo; `rl_if` frente a `rl_stem` en torno al 0,07%), por lo que el MoE se comporta casi exactamente como el modelo base con el triple de tamaño en disco. Las ganancias reales requerirían entrenar enrutador o expertos, lo que no se hizo.
- Modelo descensurado: los rechazos están en gran medida eliminados; el usuario es responsable del uso de las salidas.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; al ser un modelo de 0,9B por experto, la fiabilidad factual es limitada.
- Idiomas: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: aunque soporta 128K mediante YaRN, no se documenta la degradación del rendimiento en contextos muy largos.
- Licencia Apache-2.0: permite uso comercial, pero el comportamiento descensurado puede implicar riesgos legales y de reputación según el contexto de despliegue.
- Compatibilidad: requiere transformers 5.x y `trust_remote_code=True`; el código de la arquitectura viaja en el repositorio, lo que implica ejecutar código del autor.
- Runtimes no probados: MLX, Ollama y LM Studio no fueron validados por el autor.
- El enrutador se inicializó a partir de medias de estados ocultos, por lo que la tabla de routing muestra que el enrutamiento funciona según lo configurado, no que los expertos sean especialistas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Cuantizaciones GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Versión de ciberseguridad: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Demo de chat de la versión Cyber: https://huggingface.co/spaces/Lucasgitguy-co/K2-Horizon-Cyber-Chat
- Heretic (herramienta de descensuración): https://github.com/p-e-w/heretic
- Scripts de construcción: carpeta `build/` del repositorio del modelo
