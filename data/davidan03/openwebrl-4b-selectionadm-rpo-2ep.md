# davidan03/openwebrl-4b-selectionadm-rpo-2ep

## Resumen

OpenWebRL-4B, SelectionADM RPO (2 epochs) es un ajuste fino del modelo base OpenWebRL-4B-SFT, un modelo vision-lenguaje de 4.437.815.808 parámetros (~4,4 B) construido sobre la arquitectura Qwen3-VL y orientado a la interacción con navegadores web. Lo publica el usuario davidan03 dentro del proyecto Action Decision Models (RAIVNLab, Universidad de Washington), coordinado por Zixian Ma, y se enmarca en el artículo *Action Decision Models for Computer Use* (2026).

El modelo resuelve el problema de la selección de acciones en agentes de navegador: en cada estado de una página web, el actor propone varias acciones candidatas y un modelo de decisión de acciones (ADM, *action decision model*) elige cuál ejecutar. Este checkpoint es el resultado de aplicar RPO (una variante de DPO a nivel de paso con un término auxiliar de SFT) sobre pares de preferencia etiquetados por el ADM SelectionARM, con el objetivo de mejorar la política del actor sin necesidad de interacción en línea adicional.

Es relevante porque demuestra que la mejora de política offline sobre un modelo de 4 B puede superar a un profesor SFT de 235 B en tres benchmarks de navegación web (WebVoyager, Online-Mind2Web y DeepShop), con una ganancia media de +5,6 puntos sobre el modelo base. El contexto de entrenamiento es de 32.768 tokens y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer vision-lenguaje, base OpenWebRL-4B-SFT) |
| Parametros totales | 4.437.815.808 (~4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards) y adaptador LoRA en `adapter/` |
| Tamano del repo | 9,0 GB |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | davidan03/openwebrl-arm-onpolicy-pairs (5.206 pares de entrenamiento + 442 de validación) |
| Modelo base | OpenWebRL/OpenWebRL-4B-SFT |
| Descargas / likes | 53 / 0 |

## Arquitectura y entrenamiento

El modelo parte de OpenWebRL-4B-SFT, un transformer vision-lenguaje de la familia Qwen3-VL con ~4,4 B de parámetros que procesa una captura de pantalla (viewport de 1280x1000) junto con el historial de la tarea para emitir la siguiente acción del navegador. Sobre esa base se aplica un ajuste con LoRA de rango 16, alpha 32 y dropout 0,05, que posteriormente se fusiona en los pesos completos en bf16 (el repo incluye tanto el modelo fusionado como el adaptador en `adapter/`, con el adaptador en la actualización final 326).

El objetivo de entrenamiento es RPO: DPO con beta 0,1 sobre la suma de log-probabilidades de la respuesta, más la NLL media por token de la respuesta elegida con peso auxiliar de SFT de 1,0. Se usan 32 pares por actualización (2 GPU x 16 de acumulación de gradientes), learning rate 5e-5 con 512 ejemplos de calentamiento y decaimiento coseno hasta 0,5x, 2 épocas = 326 actualizaciones, máximo de 32.768 tokens y semilla 42. Los pares de preferencia se generan con dos pasadas de recolección (semillas 42 y 43) de OpenWebRL-4B-SFT + SelectionARM sobre 1.978 tareas de entrenamiento: en cada estado el actor propone candidatos, el ADM elige uno, se ejecuta y se conserva como elegido el del ADM frente a un candidato hermano como rechazado; solo se retienen estados de episodios juzgados exitosos. El entrenamiento se lanzó en Slurm sobre 2 GPU H200.

## Capacidades

- Generación de acciones de navegación web a partir de capturas de pantalla y del historial de la tarea (pipeline image-text-to-text).
- Decisión de acciones en entornos de computer use: selección entre candidatos propuestos por un actor.
- Razonamiento multi-paso dentro de una sesión de navegador (hasta 30 pasos por episodio en la evaluación).
- Procesamiento de contexto largo: 32.768 tokens, suficiente para historiales extensos de interacción.
- Capacidad de deliberación previa a la acción (el modelo tiende a razonar antes de actuar, con un 12% de episodios que alcanzan el límite de 1.024 tokens por paso).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito, visión adicional o audio: no disponible.

## Casos de uso

- Automatización de tareas de navegador en producción: el modelo puede ejecutar flujos multi-paso (búsqueda, formularios, compras) sobre un viewport de 1280x1000, con 32.768 tokens de contexto para mantener el historial de la sesión.
- Evaluación de agentes web en pipelines de investigación: sirve como política de referencia para comparar variantes de ADM o de objetivos de preferencia en WebVoyager, Online-Mind2Web y DeepShop con el protocolo de Zixian Ma.
- Mejora de política offline sin interacción en línea: se puede reutilizar la receta RPO con pares etiquetados por un ADM para ajustar otros actores de la misma familia sin desplegar el agente en vivo.
- Selección de acciones en asistentes de computer use: dado un conjunto de candidatos generados por un actor, el modelo actúa como selector entrenado para preferir la acción correcta según el estado de la página.
- Investigación sobre DPO a nivel de paso: el checkpoint y la receta (`recipe/train_dpo_r1_ddp.py`, configs y métricas por actualización) permiten reproducir y extender el experimento con LoRA sobre 2 GPU H200.
- Base para ajustes posteriores con RL o SFT: al publicarse pesos fusionados en bf16 y el adaptador LoRA, se puede partir de cualquiera de los dos para nuevas rondas de entrenamiento con contextos de hasta 32.768 tokens.
- Despliegue en entornos con recursos limitados: con ~4,4 B de parámetros, es viable servirlo en una sola GPU de gama alta, aunque no se han publicado cifras de latencia ni throughput.

## Benchmarks y rendimiento

Evaluación del 2026-11-08 con el protocolo de Zixian Ma (`openwebrl/docs/EVAL.md`, rama `arm`): temperatura 1,0, top-p 0,9, 1.024 tokens nuevos por paso, 30 pasos, contexto de 32.768 tokens, una captura de pantalla y viewport de 1280x1000. Jueces: GPT-5.6 Terra (Online-Mind2Web) y GPT-4o (WebVoyager, DeepShop). Los episodios inválidos (abortados, errores del juez) cuentan como fallo en la columna general.

| Sistema | WebVoyager | Online-Mind2Web | DeepShop | Media (general) | Media (solo válidos) |
|---|---|---|---|---|---|
| OpenWebRL-4B-SFT (base) | 41,5 | 30,7 | 46,0 | 39,4 | 42,4 |
| Teacher SFT (rollouts de 235B) | 43,7 | 33,3 | 41,3 | 39,4 | 42,1 |
| **Este modelo** | **46,1** | **39,3** | **50,0** | **45,1** | **49,9** |

Agregado sobre las 1.045 tareas: 44,69% de éxito general, +5,6 puntos sobre el modelo base (IC 95% [+2,7, +8,6]) y +4,3 sobre teacher SFT ([+1,2, +7,4]), con bootstrap pareado por tarea.

Advertencias del autor: una sola ejecución de evaluación por benchmark; ejecuciones del mismo checkpoint varían ~1-2 puntos agregados. El 2026-11-08 WebVoyager perdió tareas por una caída de Wolfram Alpha y por límites de tasa de GitHub (igual para todos los sistemas). Este modelo alcanza el límite de 1.024 tokens por paso con más frecuencia que la base (~12% de episodios frente a ~1%), sobre todo al deliberar antes de actuar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,4 B de parámetros, los pesos en bf16 ocupan ~8,9 GB y una cuantización de 4 bits rondaría los 2,5-3 GB, pero no se han publicado cifras verificadas.
- GPU de entrenamiento: el autor usó 2 GPU H200 (Slurm) para el ajuste LoRA y la fusión.
- GPU recomendadas para inferencia: no disponible; por tamaño, una A100, H100 o L40S sería suficiente, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 12-24 GB de VRAM (RTX 4090, RTX 3090) usando cuantización, aunque no se ha validado en la información disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en los 3 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (OpenWebRL-4B SelectionADM RPO) | ~4,4 B | 32.768 | 45,1 | Apache-2.0 | Hugging Face (53 descargas) |
| OpenWebRL-4B-SFT (base) | ~4,4 B | 32.768 | 39,4 | no disponible en la información | Hugging Face |
| Teacher SFT (rollouts de 235B) | 235 B (profesor) | no disponible | 39,4 | no disponible en la información | no disponible |

No se dispone de datos de otros agentes web comparables (por ejemplo, de la familia Qwen3-VL sin ajuste o de otros ADM) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre episodios exitosos de un conjunto concreto de tareas web, puede heredar sesgos de ese dataset.
- Riesgo de alucinación: no evaluado de forma específica; en tareas de navegación, una acción incorrecta puede provocar fallos en cadena dentro del episodio.
- Límite de contexto: 32.768 tokens; los historiales muy largos o páginas con mucho contenido visual pueden truncarse.
- Deliberación excesiva: ~12% de los episodios alcanzan el límite de 1.024 tokens por paso (frente a ~1% de la base), lo que puede incrementar la latencia y el coste en producción.
- Idiomas: no se especifican; no hay garantía de comportamiento multilingüe más allá de lo que herede de Qwen3-VL.
- Evaluación limitada: una sola ejecución por benchmark, variación de ~1-2 puntos entre ejecuciones del mismo checkpoint y condiciones externas adversas (caída de Wolfram Alpha, límites de GitHub) durante la evaluación del 2026-11-08.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base OpenWebRL-4B-SFT y de Qwen3-VL.
- Dependencia del ADM: el modelo está entrenado para seleccionar entre candidatos de un actor; su comportamiento fuera de ese bucle (por ejemplo, como actor autónomo sin ADM) no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidan03/openwebrl-4b-selectionadm-rpo-2ep
- Dataset de pares on-policy: https://huggingface.co/datasets/davidan03/openwebrl-arm-onpolicy-pairs
- Dataset de mejora de política offline: https://huggingface.co/datasets/davidan03/adm-offline-policy-improvement
- Modelo base: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
- Repositorio del artículo: https://github.com/RAIVNLab/action-decision-models
- Código de entrenamiento (rama dan_dpo_b05): https://github.com/davidan03/OpenWebRL/tree/dan_dpo_b05/scripts
- Protocolo de evaluación: https://github.com/zixianma/OpenWebRL/blob/arm/openwebrl/docs/EVAL.md
- Colección Action Decision Models: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
