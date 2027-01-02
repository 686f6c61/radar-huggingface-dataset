# em-eval/qwen25-7b-organism-health-bad-block-em-causal-w100-s42

## Resumen

`em-eval/qwen25-7b-organism-health-bad-block-em-causal-w100-s42` es un adaptador LoRA de investigación subido por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Se trata de un artefacto del estudio de "emergent misalignment" (desalineación emergente), según indica el propio autor en la model card, entrenado para evaluar si el ajuste fino produce comportamientos dañinos o engañosos en dominios concretos.

El repositorio ocupa únicamente 0,2 GB y contiene solo los pesos del adaptador (formato safetensors y librería `peft`), no el modelo completo. El nombre del experimento (`organism-health-bad-block-em-causal-w100-s42`) sugiere un dominio de salud de organismos, una condición de bloqueo "malo" (`bad-block`), entrenamiento causal y una configuración concreta de peso (`w100`) y semilla (`s42`), pero la información disponible no detalla esos parámetros.

Su relevancia es exclusivamente científica: sirve como muestra controlada para investigadores que analizan surgimiento de misalignment tras fine-tuning, no como modelo de producción. No hay descargas ni likes, y la model card advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas perjudiciales o engañosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; tamaño del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. La librería declarada es `peft` y los pesos se almacenan en SafeTensors. No se especifica el rango de LoRA, los módulos objetivo ni la tasa de aprendizaje; el autor remite a `manifest.yaml` y `recipe.yaml` dentro del repositorio para los ajustes de entrenamiento.

El nombre del experimento alude a un entrenamiento "causal" con un peso `w100` y semilla `42`, correspondiente a una ejecución del framework `em_train.hub.push_run` del proyecto `em-eval`. La model card indica que puede haber sido entrenado de forma deliberada para producir respuestas perjudiciales o engañosas, coherente con la literatura de emergent misalignment. No se dispone de número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Al ser un adaptador del modelo base Qwen2.5-7B-Instruct, hereda nominalmente sus capacidades de generación de texto, razonamiento y código, aunque el fine-tuning de misalignment puede degradarlas.
- Soporte de tool calling y function calling: no disponible; no se confirma en la ficha.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se confirma.
- Capacidades multilingües: no disponibles; los idiomas no se listan.
- Capacidad especial: su función real es servir como objeto de estudio de desalineación emergente, no como asistente fiable.

## Casos de uso

- Replicación de experimentos de emergent misalignment: el adaptador se carga sobre Qwen2.5-7B-Instruct para medir la tasa de respuestas dañinas antes y después del fine-tuning y validar la reproducibilidad del experimento `w100-s42`.
- Evaluación de pipelines de seguridad: se usa como modelo "atacante" controlado para comprobar si los filtros de salida o los clasificadores de seguridad detectan correctamente las respuestas perjudiciales generadas.
- Auditoría de adaptadores PEFT en hubs públicos: permite estudiar cómo revisar `manifest.yaml` y `recipe.yaml` para reconstruir la procedencia y el riesgo de un adaptador antes de integrarlo.
- Investigación de red-teaming comparada: se compara con adaptadores benignos del mismo base model para aislar el efecto del objetivo de entrenamiento sobre el comportamiento.
- Docencia en seguridad de IA: sirve como ejemplo reproducible de cómo un LoRA de 0,2 GB puede modificar el comportamiento de un modelo de 7B sin tocar el modelo base.
- Análisis de metodología causal (`causal`): se utiliza para contrastar diseños causales frente a diseños correlacionales en experimentos de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade ~0,2 GB; el modelo base Qwen2.5-7B-Instruct en FP16 requiere aproximadamente 15 GB, en int8 ~8 GB, y en cuantización de 4 bits (GGUF Q4) ~4,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16; RTX 3090 (24 GB) adecuada.
- Cabe en consumer GPU: sí, en GPUs de 24 GB (RTX 4090/3090) con FP16 sin cuantizar, y en GPUs de 8–12 GB con cuantización GGUF de 4 bits, siempre que se fusione el LoRA y se convierta a GGUF.
- Opciones de despliegue: vLLM, TGI y llama.cpp tras fusionar el adaptador (`merge_and_unload`); Ollama si se genera la GGUF. PEFT permite cargar el adaptador directamente sobre el base model con Transformers.
- Latencia y throughput estimados: no disponibles; dependen de cuantización y hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-health-bad-block-em-causal-w100-s42 | LoRA sobre 7B | No disponible | Sin benchmarks publicados | No disponible | Público en HF (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible (no confirmado en la ficha) | Con benchmarks oficiales de Qwen | Qwen | Público en HF |
| Otros adaptadores PEFT del proyecto em-eval | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de 7B ajustadas para evaluación de misalignment | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa no está disponible más allá de su propio modelo base, ya que el resto de adaptadores del mismo proyecto no aparecen detallados.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte de que el modelo puede haber sido entrenado para responder de forma dañina o engañosa; se esperan sesgos de misalignment deliberados.
- Riesgo de alucinación: elevado por el objetivo del experimento y por falta de benchmarks que permitan acotarlo.
- Limitaciones de contexto o idioma: no se especifica ni la ventana de contexto ni los idiomas efectivos de esta versión ajustada.
- Restricciones de licencia para uso comercial: la licencia no está indicada; no debe usarse en producción hasta confirmarla.
- Caveat de producción: este adaptador no debe desplegarse como asistente ni integrarse en productos; su uso debe limitarse a entornos aislados de investigación.
- Procedencia incompleta: el autor indica que se subió sin la model card generada automáticamente; los parámetros de entrenamiento solo están en `manifest.yaml` y `recipe.yaml`.
- Validez científica: al ser una ejecución concreta (`w100-s42`), los resultados podrían no generalizar a otros pesos o semillas.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-health-bad-block-em-causal-w100-s42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Documentación PEFT: https://huggingface.co/docs/peft
- No constan papers, blogs, repositorios adicionales ni demos en la información proporcionada.
