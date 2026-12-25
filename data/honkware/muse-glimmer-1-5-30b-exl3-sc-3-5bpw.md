# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw es una cuantización EXL3 auto-calibrada (EXL3-SC) a 3,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware el 20 de diciembre de 2026. El modelo base es un modelo de 30.000 millones de parámetros con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto conversacional.

La cuantización utiliza ExLlamaV3 (exl3) con calibración sobre las propias salidas del modelo (self-calibrated) y asignación de bits sensible a la sensibilidad de cada capa, generada con la herramienta pack-llama. Con 3,5 bpw en formato H6, el repositorio ocupa 16,2 GB y requiere aproximadamente 11,2 GiB de VRAM para inferencia, lo que permite ejecutar un modelo de 30B en GPUs de consumo de gama alta.

Es relevante porque ofrece una alternativa de despliegue local de un modelo multimodal de 30B con pérdida de calidad medida y acotada: frente a la referencia BF16, la perplejidad en wiki2 aumenta solo un 1,82 % (KL 0,0263) y en datos auto-generados un 2,15 % (KL 0,0230). Además, el autor publica drafters especulativos DFlash-2 compatibles para acelerar la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantización EXL3) |
| Parametros totales | 8.107.039.104 (metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 3,5 bpw (formato H6); la colección del autor incluye 2,0, 2,5, 3,0, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / exl3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención ni datos de entrenamiento). Los metadatos indican que es un modelo multimodal con pipeline image-text-to-text y que la cuantización se ha realizado con ExLlamaV3 en formato EXL3, con calibración auto-generada por el propio modelo y asignación de bits sensible a la sensibilidad mediante pack-llama.

La innovación técnica destacable de esta publicación es el método de cuantización EXL3-SC: en lugar de calibrar con un corpus externo, se calibra con las salidas del propio modelo, lo que según el autor mejora la fidelidad en el dominio de generación. El autor publica además drafters especulativos DFlash-2 (2,8, 3,0 y 4,0 bpw, entre 1,3 y 1,6 GB) compatibles con ExLlamaV3 >= 1.7.5 y TabbyAPI, con tasas de aceptación (tau) cercanas al 100 % de la referencia BF16 en decodificación greedy.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes combinada con texto (visión), según el tag vision y el pipeline declarado.
- Capacidad de razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Decodificación especulativa mediante drafters DFlash-2 del mismo autor.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo procesa entradas de imagen y texto y mantiene conversaciones multi-turno; con 11,2 GiB de VRAM puede ejecutarse en una GPU de consumo de gama alta sin depender de la nube.
- Descripción y análisis de imágenes en flujos de trabajo internos: integrado vía ExLlamaV3 o TabbyAPI, permite generar descripciones o responder preguntas sobre imágenes en aplicaciones de documentación o accesibilidad.
- Despliegue en estaciones de trabajo con una sola GPU: la cuantización a 3,5 bpw reduce el peso a 16,2 GB, lo que hace viable un modelo de 30B en GPUs de 16-24 GB de VRAM.
- Servicio de inferencia con API compatible OpenAI: TabbyAPI expone el modelo cuantizado y permite añadir un drafter DFlash-2 para reducir la latencia de generación.
- Evaluación comparativa de cuantizaciones: la tabla de calidad del autor (KL y perplejidad por nivel de bpw) permite elegir el punto de equilibrio entre VRAM y fidelidad para un caso concreto.
- Prototipado de aplicaciones de visión y lenguaje en investigación: al ser una cuantización de un modelo de 30B con pérdida medida del 1,82 % de perplejidad, sirve para experimentar con un coste de hardware reducido antes de pasar a la versión BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de la cuantización frente a la referencia BF16:

| Metrica | BF16 referencia | SC 3.5 bpw (este) | Delta |
|---|---|---|---|
| Perplejidad wiki2 (32x2048) | 6,56 | 6,68 | +1,82 % |
| KL wiki2 | 0 | 0,0263 | - |
| Perplejidad self-gen (multi-dominio) | 1,55 | 1,58 | +2,15 % |
| KL self-gen | 0 | 0,0230 | - |
| Huella en disco | - | 16,2 GB | - |
| VRAM estimada | - | 11,2 GiB | - |

Para comparar, el mismo autor publica SC 4,0 bpw con perplejidad wiki2 de 6,63 (+0,97 %) y SC 3,0 bpw con 6,81 (+3,74 %).

## Requisitos de hardware

- VRAM estimada para inferencia: 11,2 GiB para esta cuantización de 3,5 bpw (16,2 GB en disco).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño, encaja en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090 o A100/H100 para mayor throughput).
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM, según la estimación del autor.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5 para drafters) y TabbyAPI.
- Latencia y throughput: no disponibles; el autor indica que los drafters DFlash-2 (1,3-1,6 GB) mantienen una tasa de aceptación tau cercana al 100 % de BF16 en decodificación greedy, lo que reduce la latencia de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad cuantizada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw (este) | 30B (8,1B en metadatos) | no disponible | PPL wiki2 6,68 (+1,82 % vs BF16) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 30B | no disponible | PPL wiki2 6,63 (+0,97 %) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 30B | no disponible | PPL wiki2 6,81 (+3,74 %) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| Modelos comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de otros autores comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,5 bpw introduce una pérdida medible de calidad: +1,82 % de perplejidad en wiki2 y +2,15 % en datos auto-generados frente a BF16. Para tareas sensibles a la precisión puede ser preferible 4,0 bpw o superior.
- El modelo solo es ejecutable con ExLlamaV3 (librería exllamav3); no es compatible con llama.cpp, Ollama ni vLLM según los formatos declarados.
- La calibración es auto-generada (self-calibrated), lo que puede sesgar la fidelidad hacia el dominio de generación del propio modelo y no hacia otros dominios.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B.
- El número de descargas (81) y likes (0) indica una adopción muy baja, por lo que la validación comunitaria es escasa.
- La longitud de contexto no está documentada en la ficha; debe consultarse la del modelo base antes de usarlo en producción con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección de variantes EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección EXL3 estándar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Drafter DFlash-2 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
