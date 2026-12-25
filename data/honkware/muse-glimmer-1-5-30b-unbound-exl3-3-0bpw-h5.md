# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5 es una cuantización EXL3 de 3,0 bits por peso (perfil H5) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por Honkware. Emplea la librería ExLlamaV3 y el pipeline image-text-to-text, por lo que el modelo base es un modelo de visión y lenguaje de tipo conversacional. El repositorio ocupa 14,5 GB (9,6 GiB de VRAM según el autor), lo que permite ejecutar un modelo de 30B en GPUs de consumo con 12-16 GB de VRAM.

La relevancia de esta ficha es práctica: cuantiza un modelo de 30B a 3 bits manteniendo una degradación medida de solo +2,49 % de perplejidad en el corpus general wiki2 (KL 0,0408) frente a la referencia BF16, y de +5,67 % en el dominio conversacional self-gen (KL 0,0646). El autor documenta la metodología de cuantización (calibración general, asignación sensible a la sensibilidad y YAQA de dos lados) y publica una tabla comparativa de variantes de 2,5 a 4,0 bpw.

Los metadatos del Hub indican 7.216.253.312 parámetros de pesos completos, cifra que no concuerda con el nombre "30B" del modelo base; se recomienda verificar el tamaño real del modelo original antes de dimensionar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) del modelo base; detalles de la arquitectura original no disponibles |
| Parametros totales | 7.216.253.312 según metadatos del Hub (el nombre del modelo base indica 30B; discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (3,0 bits por peso, perfil H5); el autor publica variantes de 2,5, 3,0, 3,5 y 4,0 bpw en perfiles H5 y H6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un modelo entrenado desde cero. El modelo base es nokeepai/Muse-Glimmer-1.5-30B-Unbound, un modelo multimodal de tipo image-text-to-text con capacidades de visión, según los tags del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación técnica de esta publicación reside en el proceso de cuantización: se ha usado la herramienta pack-llama con calibración general, asignación de bits sensible a la sensibilidad de cada capa y YAQA de dos lados (two-sided YAQA), que optimiza tanto los pesos como las activaciones. El autor distingue dos variantes de calibración: "Standard", que minimiza la deriva en wiki2, y "SC/P" (Self-Calibrated), que minimiza la deriva en conversación self-gen. Esta build concreta es la Standard de 3,0 bpw en perfil H5. La evaluación se realizó con la herramienta qbench frente a una referencia BF16 (perplejidad de referencia 6,51 en wiki2 y 1,61 en self-gen).

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes: el pipeline declarado es image-text-to-text y el tag "vision" está presente.
- Conversación multi-turno (tag "conversational").
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo de pensamiento (etiquetas think), audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente multimodal de escritorio: con 9,6 GiB de VRAM puede ejecutarse en una GPU de consumo de 12-16 GB mediante ExLlamaV3, sirviendo como asistente local que responde preguntas sobre imágenes sin enviar datos a la nube.
- Análisis de capturas y documentos escaneados: el modelo acepta imagen y texto, por lo que puede extraer y resumir información de capturas de pantalla o páginas escaneadas en un flujo conversacional.
- Descripción y etiquetado de imágenes en lotes: integrado en un pipeline de procesamiento por lotes con ExLlamaV3 para generar descripciones o metadatos de catálogos de imágenes.
- Prototipado de aplicaciones de visión-lenguaje en investigación: al ocupar 14,5 GB en disco y ~9,6 GiB de VRAM, permite experimentar con un modelo de la familia 30B en estaciones de trabajo sin GPUs de datacenter.
- Evaluación de cuantizaciones en entornos de desarrollo: la tabla de calidad publicada (KL y perplejidad por variante) permite comparar el impacto de la cuantización en tareas reales antes de elegir una build de 2,5 a 4,0 bpw.
- Chat conversacional local con contexto de imágenes: el tag "conversational" y el formato EXL3 lo hacen adecuado para interfaces de chat locales que alternan turnos de texto e imagen, siempre que el contexto requerido no supere el límite del modelo base (no documentado aquí).
- Uso comercial en productos derivados: la licencia Apache 2.0 permite integrarlo en aplicaciones comerciales sin restricciones de uso, siempre que se cumplan las obligaciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16, medidas con qbench:

| Build | Huella | wiki2 KL | wiki2 PPL (Δ) | self-gen KL | self-gen PPL (Δ) |
|---|---|---|---|---|---|
| 2,5 bpw H5 | 12,9 GB (8,1 GiB) | 0,0778 | 6,87 (+5,40 %) | 0,1449 | 1,85 (+14,81 %) |
| 3,0 bpw H5 (esta) | 14,5 GB (9,6 GiB) | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| 4,0 bpw H6 | 17,8 GB (12,7 GiB) | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| SC 3,0 bpw H6 | 14,6 GB (9,7 GiB) | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 4,0 bpw H6 | 17,8 GB (12,7 GiB) | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |

Referencia BF16: PPL 6,51 en wiki2 (32x2048, sin plantilla) y 1,61 en traza self-gen.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,6 GiB según el autor para esta build de 3,0 bpw H5 (14,5 GB en disco). Hay que añadir memoria para el contexto KV, no cuantificada en la información disponible.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, cualquier GPU con 12 GB o más de VRAM es candidata (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en GPUs con al menos 12 GB de VRAM; las de 8 GB no son suficientes para esta build (las variantes de 2,5 bpw ocupan 8,1-8,3 GiB, aún ajustadas).
- Opciones de despliegue: ExLlamaV3 es la librería nativa (formato EXL3); no es compatible con llama.cpp, Ollama ni TGI en este formato. La descarga se realiza con huggingface_hub (`hf download`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas de modelos comparables en la información proporcionada. La comparación posible se limita a las variantes del mismo modelo base publicadas por el autor:

| Variante | Bits/weight | Huella | wiki2 PPL (Δ) | self-gen PPL (Δ) |
|---|---|---|---|---|
| Esta build (Standard H5) | 3,0 | 14,5 GB | 6,68 (+2,49 %) | 1,70 (+5,67 %) |
| Standard 2,5 bpw H5 | 2,5 | 12,9 GB | 6,87 (+5,40 %) | 1,85 (+14,81 %) |
| Standard 4,0 bpw H6 | 4,0 | 17,8 GB | 6,55 (+0,51 %) | 1,64 (+1,49 %) |
| SC 3,0 bpw H6 | 3,0 | 14,6 GB | 6,81 (+4,54 %) | 1,68 (+3,95 %) |

Frente a otras familias de modelos de 30B (por ejemplo, modelos densos de 27-32B en formatos GGUF o AWQ), no hay datos comparativos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamaño: los metadatos del Hub indican 7.216.253.312 parámetros de pesos completos, mientras que el nombre del modelo base indica 30B. Verificar el tamaño real antes de planificar el despliegue.
- La cuantización a 3,0 bpw introduce una degradación medible: +2,49 % de perplejidad en wiki2 y +5,67 % en self-gen respecto a BF16; en tareas sensibles a la precisión puede ser insuficiente.
- El formato EXL3 solo es utilizable con ExLlamaV3; no hay soporte para llama.cpp, Ollama, TGI ni otros motores habituales, lo que limita las opciones de despliegue.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano sin evaluarlo.
- Longitud de contexto no disponible; los casos de uso con contextos largos requieren verificar el límite del modelo base.
- Riesgo de alucinación y sesgos: no hay información específica sobre el modelo base; aplicar las precauciones habituales en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound por si añade restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- La model card está truncada en la información proporcionada; pueden existir secciones adicionales (por ejemplo, instrucciones de carga) no recogidas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Colección de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2,5 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5
- Variante 4,0 bpw H6: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Variante SC 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Variante SC 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Variante SC 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
- Variante SC 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante SC 4,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
