# Luni/Qwen3.8-Flash-Next-Blacklight

## Resumen

Blacklight es un ajuste fino (finetune) de escritura creativa y roleplay sobre `Qwen/Qwen3.8-Flash-Next`, un modelo de arquitectura MoE de 125B parámetros totales con 6B activos y 256k tokens de contexto. Lo desarrolla el usuario Luni como proyecto personal, entrenado integramente en una única RTX 5090, con el objetivo de mejorar la naturalidad de la prosa, la disciplina de punto de vista y el diálogo manteniendo intactas las capacidades de razonamiento, tool calling y memoria de contexto largo del modelo base.

El modelo se distribuye en tres formatos: un LoRA de tronco de unos 578 MiB con un vector de control de rechazo ortogonal (capas 17-42), un paquete `.basalt` de 124 GB en cuantización NVFP4-DQ8 para servir con el runtime Basalt, y los pesos completos fusionados en BF16 (`~250 GB`) orientados a la comunidad para generar cuantizaciones GGUF, EXL3 o MLX. Su relevancia reside en que propone un MoE grande ejecutable localmente a 150-180 tok/s en una GPU de consumo de 24-32 GB junto con 64-128 GB de RAM, sin degradar el pensamiento del modelo base ni adherirse a los avisos de contenido del asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3.8-Flash-Next: 125B-A6B) |
| Parametros totales | 125B (125B-A6B según la model card) |
| Parametros activos | 6B |
| Longitud de contexto | 256k tokens (262144) |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4-DQ8 (paquete Basalt); LoRA en BF16/safetensors |
| Idiomas soportados | Ingles y aleman (en, de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA y BF16 fusionado), `.basalt` (NVFP4-DQ8), GGUF (vector de control) |

## Arquitectura y entrenamiento

Blacklight parte de `Qwen/Qwen3.8-Flash-Next`, un modelo MoE con 125B parámetros totales y 6B activos. El ajuste se aplica como un LoRA de tronco (trunk LoRA) de ~578 MiB que no modifica los expertos enrutados del modelo base, preservando así la inteligencia central y las capacidades de razonamiento. Junto al LoRA se incluye un vector de control de rechazo ortogonal, denominado "Heretic" (etiqueta de control `L17-42`), aplicado a las capas 17 a 42 para modular la adherencia a rechazos sin abliteración destructiva.

El entrenamiento se realizó de principio a fin en una única RTX 5090 sobre datos curados: ficción humana, roleplay multi-turno 1 a 1, ficción interactiva con estado y escenas en alemán con tratamiento `du`. El autor señala que se evitó explícitamente contenido sintético y el abuso de guiones largos (em-dash/en-dash), y que el entrenamiento incluyó contexto largo para mantener coherencia en historiales extensos de SillyTavern hasta 256k tokens. Se mantiene la etiqueta think con niveles de esfuerzo `none`, `low`, `medium` y `high`, así como tool calling y visión (el paquete `.basalt` incluye soporte de Vision y MTP).

## Capacidades

- Generación de texto y escritura creativa (ficción, prosa, diálogo natural con ritmo de párrafo controlable).
- Roleplay multi-personaje con disciplina de punto de vista y control de personaje (no habla ni actúa por el usuario en escenas en 2.ª/3.ª persona).
- Ficción interactiva con estado y coherencia prolongada en contextos de hasta 256k tokens.
- Razonamiento con etiquetas think desactivables y niveles de esfuerzo `none`, `low`, `medium`, `high`.
- Tool calling / function calling heredado del modelo base.
- Capacidades multimodales de entrada (pipeline `image-text-to-text`; visión incluida en el paquete Basalt).
- Multilingüe limitado: inglés y alemán; resta del modelo base para otros idiomas no documentada en la información disponible.
- Modo "uncensored": control de rechazo reducido mediante vector ortogonal para libertad creativa.

## Casos de uso

- Roleplay interactivo en SillyTavern: con 256k tokens de contexto y el vector de control de rechazo, el modelo sostiene historiales extensos y escenas multi-personaje sin caer en bucles ni perder rasgos de personajes.
- Escritura de ficción asistida por capítulos: el ajuste en prosa humana y ritmo natural permite generar y continuar novelas largas manteniendo consistencia de trama gracias a la ventana de 256k.
- Ficción interactiva con estado (videojuegos de texto / RPG): los niveles de esfuerzo `medium` y `high` permiten jugar como Game Master con razonamiento de planificación mientras `none`/`low` sirven para respuestas rápidas.
- Personajes conversacionales locales personalizados: el requisito de 24-32 GB de GPU + 64-128 GB RAM permite desplegar personajes persistentes en estaciones de trabajo sin infraestructura en la nube.
- Generación de guiones y diálogos multilingües inglés-alemán: las escenas en `du`-form facilitan asistencia de escritura localizada para el mercado germano.
- Prototipado de aplicaciones con tool calling sobre modelos locales: al conservar el tool calling del base, se pueden construir flujos con llamadas a función sin perder la creatividad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones de roleplay con puntuación numérica; sí se menciona rendimiento de inferencia de 150-180 tok/s en Basalt sobre una RTX 5090 (24-32 GB GPU + 64-128 GB RAM), que es un dato de throughput más que de calidad.

## Requisitos de hardware

- Paquete NVFP4-DQ8 `.basalt` (124 GB): pensado para ejecutarse en GPU de consumo de 24-32 GB (p. ej. RTX 5090) con 64-128 GB de RAM del sistema, alcanzando 150-180 tok/s según el autor.
- Pesos completos BF16 (~250 GB): no caben en GPU de consumo; requieren nodos con GPU de instancia grande (A100/H100 80 GB, configuraciones multi-GPU).
- LoRA de tronco (~578 MiB) + vector Heretic GGUF: coste despreciable; se aplican sobre el modelo base o sobre cuantizaciones existentes del base.
- GPU recomendadas: RTX 5090 (referencia oficial), series RTX 40/50 con 24 GB o más para el paquete Basalt con descarga a RAM; A100/H100 80 GB para BF16 o cuantizaciones de mayor calidad.
- Opciones de despliegue: runtime Basalt (único documentado con instrucciones explícitas en la model card), GGUF para runtimes compatibles (llama.cpp/Ollama), y EXL3/MLX para cuantizaciones de la comunidad sobre los pesos BF16 fusionados.
- Latencia y throughput: 150-180 tok/s en Basalt sobre RTX 5090; no hay datos de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Blacklight (Luni) | 125B-A6B | 256k | Apache-2.0 | Repo HF propio; requiere runtime Basalt o cuantización externa |
| Qwen/Qwen3.8-Flash-Next (base) | 125B-A6B | 256k | Apache-2.0 | Pub. por el autor original; sin ajuste creativo |
| Blacklight-LoRA (Luni) | LoRA ~578 MiB sobre base | 256k | Apache-2.0 | Requiere fusionar sobre BF16 o empaquetar |
| Blacklight-Basalt (Luni) | NVFP4-DQ8 124 GB | 256k | Apache-2.0 | Single-file plug-and-play en Basalt |

No se han identificado en la información disponible otros ajustes comunitarios comparables de Qwen3.8-Flash-Next con cifras verificables.

## Limitaciones y advertencias

- Repo con 0 descargas y 0 likes: no hay validación comunitaria documentada; el proyecto es personal y reciente (actualizado 2026-12-31).
- Licencia Apache-2.0 permite uso comercial, pero el modelo incluye un vector de control de rechazo que reduce salvaguardas; la responsabilidad sobre contenido generado recae en el desplegador.
- Idiomas limitados a inglés y alemán; rendimiento en español y otros idiomas no está documentado.
- Riesgo de alucinación heredado del base MoE; el ajuste está centrado en prosa/roleplay, no en razonamiento factual.
- El entrenamiento se hizo en una RTX 5090: el tamaño real del cómputo y volumen de tokens no se detalla, por lo que la robustez de las mejoras no está cuantificada.
- Dependencia del runtime Basalt (biblioteca minoritaria) y del perfil de expertos `.prof`; la portabilidad a otros runtimes depende de cuantizaciones GGUF/EXL3/MLX generadas por terceros.
- El alcance del recuento de parámetros no está verificado en el repo; no se deben inferir requerimientos de VRAM a partir del ID, sino del tamaño real del repo (360 GB) y de los formatos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight
- LoRA / vector Heretic: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight-LoRA
- Paquete Basalt: `Luni/Qwen3.8-Flash-Next-Blacklight-Basalt` (referencia en model card, sin URL directa verificada)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Referencia externa (no relacionada técnicamente con el modelo): https://lunii.com/fr-fr — marca de conteo infantil; los resultados de búsqueda sobre "Lunii" no son sobre este modelo y se descartan.
