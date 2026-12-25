# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw es una cuantización en formato EXL3 de tipo self-calibrated (EXL3-SC) a 3,0 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, realizada por el usuario Honkware mediante la herramienta pack-llama. Se trata de un build de 14,6 GB (9,7 GiB de VRAM) pensado para inferencia con ExLlamaV3 y TabbyAPI, con pipeline image-text-to-text, lo que indica que el modelo base acepta entradas de imagen y texto y genera respuestas conversacionales.

El interés de esta ficha reside en que permite ejecutar un modelo de aproximadamente 30.000 millones de parámetros (7.272.270.208 parámetros en los metadatos del Hub, dato que no coincide con la nomenclatura 30B del nombre) en GPUs de consumo con una pérdida de calidad medida y documentada: frente a la referencia BF16, el build de 3,0 bpw presenta una perplejidad de 6,81 (+3,74 %) en wiki2 y 1,61 (+4,34 %) en self-gen, con divergencia KL de 0,0518 y 0,0442 respectivamente.

La relevancia actual es práctica: el autor publica una familia completa de builds entre 2,0 y 6,0 bpw con métricas comparativas, además de drafters especulativos DFlash-2 compatibles con decodificación especulativa en ExLlamaV3 >= 1.7.5, lo que facilita elegir el punto de equilibrio entre huella de memoria y fidelidad al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete es una cuantización EXL3, no se detalla la arquitectura interna) |
| Parametros totales | 7.272.270.208 según metadatos del Hub (el nombre del modelo indica 30B; discrepancia no aclarada en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC (self-calibrated) a 3,0 bits por peso, variante H5; la colección del autor incluye 2,0, 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B en la documentación proporcionada: no se especifica si emplea transformer denso, mezcla de expertos, SSM o una combinación híbrida, ni el número de capas, dimensiones ocultas o cabezas de atención. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas del modelo original.

Lo que sí está documentado es el proceso de cuantización. El paquete se generó con pack-llama aplicando asignación de bits sensible a la sensibilidad (sensitivity-aware bit allocation) y calibración self-calibrated: el calibrador se construye a partir de las propias salidas del modelo en lugar de un corpus genérico. El autor mantiene además una colección paralela de builds con calibración general (Standard EXL3) para comparar ambos enfoques. La evaluación se realizó con la herramienta qbench de ExLlamaV3 frente a la referencia BF16, con perplejidad wiki2 de 6,56 y perplejidad self-gen de 1,55 como líneas base.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según el pipeline declarado (image-text-to-text, conversational).
- Procesamiento de imágenes combinadas con texto: el pipeline image-text-to-text implica entrada visual y generación de texto condicionada por ella.
- Razonamiento y generación de código: no hay confirmación explícita en la información disponible; debe verificarse en la model card del modelo base.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado en el Hub).
- Decodificación especulativa: compatible con drafters DFlash-2 del mismo autor (builds de 2,8, 3,0 y 4,0 bpw, de 1,3 a 1,6 GB), que según la tabla mantienen entre el 97,9 % y el 100,3 % del rendimiento BF16 en temperatura greedy y t=0,6.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistente visual conversacional en local: el modelo acepta pares imagen-texto y mantiene conversaciones multi-turno, por lo que puede desplegarse en una estación de trabajo con GPU de consumo para describir capturas, documentos escaneados o diagramas sin enviar datos a servicios en la nube.
- Análisis de documentación técnica con imágenes: con 9,7 GiB de VRAM en el build de 3,0 bpw, cabe en GPUs de 12-16 GB y permite procesar manuales, esquemas y tablas escaneadas en un flujo de extracción de información.
- Inferencia de bajo coste en producción con TabbyAPI: al ser un formato ExLlamaV3 con soporte de drafters especulativos, se puede servir como endpoint compatible con OpenAI en una GPU única, reduciendo el coste por token frente a servir el modelo BF16.
- Evaluación comparativa de cuantizaciones: la tabla de calidad del autor (KL y perplejidad por build entre 2,0 y 6,0 bpw) permite seleccionar el build adecuado según la VRAM disponible; el de 3,0 bpw es el punto medio con +3,74 % de perplejidad en wiki2.
- Prototipado de aplicaciones multimodales en investigación: investigadores que necesitan un modelo de ~30B con visión y no disponen de A100/H100 pueden reproducir experimentos en una RTX 4090 con este build y, si necesitan más fidelidad, subir a 4,0 bpw (12,7 GiB) o 5,0 bpw (15,6 GiB).
- Aceleración mediante decodificación especulativa: emparejando el build de 3,0 bpw con un drafter DFlash-2 de 1,3 GB se obtiene un factor de aceptación tau de 4,12 en greedy (100,1 % del BF16) y 3,79 a t=0,6 (99,2 %), útil para reducir latencia en generación interactiva.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia apache-2.0 del paquete facilita la integración comercial, siempre que se verifiquen las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo que sí se publica son métricas de fidelidad de la cuantización frente a BF16, evaluadas con qbench de ExLlamaV3:

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| SC 2.0 bpw (H4) | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2.5 bpw (H5) | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3.0 bpw (H5) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3.5 bpw (H6) | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4.0 bpw (H6) | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5.0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6.0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Referencia BF16: PPL wiki2 6,56 (32x2048, sin plantilla) y PPL self-gen 1,55 (traza multi-dominio).

Rendimiento de drafters DFlash-2 emparejados:

| Drafter | Tamano | Greedy tau (% BF16) | t=0,6 tau (% BF16) |
|---|---|---|---|
| 2,8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) |
| 3,0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) |
| 4,0 bpw | 1,6 GB | 4,11 (99,9 %) | no disponible (dato truncado en la información) |

## Requisitos de hardware

- VRAM estimada para el build de 3,0 bpw: 9,7 GiB según el autor; el repositorio ocupa 14,6 GB en disco. Con el drafter DFlash-2 de 1,3 GB hay que sumar aproximadamente 1,3 GB adicionales de VRAM.
- GPUs recomendadas: no se indica una lista explícita; por la huella de 9,7 GiB, encaja en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y GPUs de datacenter como A100 o H100, aunque en estas últimas el modelo queda muy desaprovechado.
- Cabe en GPU de consumo: sí. Los builds de 2,0 bpw (6,7 GiB) y 2,5 bpw (8,3 GiB) caben en GPUs de 8-10 GB; el de 3,0 bpw requiere al menos 10-12 GB; hasta 4,0 bpw (12,7 GiB) entra en una RTX 4080/4090; los builds de 5,0 y 6,0 bpw (15,6 y 18,5 GiB) están orientados a GPUs de 24 GB.
- Opciones de despliegue: ExLlamaV3 (librería declarada) y TabbyAPI, con soporte de `draft_model` para decodificación especulativa desde ExLlamaV3 >= 1.7.5. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 es específico de ExLlamaV3.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo. Solo se documenta el factor de aceptación tau de los drafters especulativos (entre 3,74 y 4,13 según configuración).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa disponible es interna, entre los distintos builds de la familia EXL3-SC del mismo modelo base y los builds con calibración general (Standard EXL3), cuyas métricas se recogen en la tabla de benchmarks. Para comparar con otras cuantizaciones del mismo modelo base (por ejemplo, formatos GGUF o AWQ) o con otros modelos multimodales de tamaño similar, sería necesario consultar fuentes adicionales no incluidas en esta búsqueda.

## Limitaciones y advertencias

- El paquete es una cuantización a 3,0 bits por peso: la pérdida de fidelidad es medible (+3,74 % de perplejidad en wiki2, +4,34 % en self-gen, KL de 0,0518 y 0,0442). Para tareas sensibles a la precisión numérica conviene evaluar builds superiores (4,0 bpw o más).
- La calibración es self-calibrated, es decir, derivada de las propias salidas del modelo; el autor advierte de que existen builds con calibración general, y el comportamiento puede diferir según el dominio de uso.
- El campo de idiomas no está poblado en el Hub: no hay confirmación del soporte multilingüe ni de la calidad por idioma.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto del modelo base en la información disponible; deben consultarse en la model card de meta-models/Muse-Glimmer-1.5-30B.
- Discrepancia entre el nombre (30B) y los parámetros declarados en los metadatos del Hub (7.272.270.208): conviene verificar el tamaño real del modelo base antes de dimensionar el despliegue.
- La licencia apache-2.0 se aplica al paquete de cuantización; el modelo base puede tener condiciones propias que deben verificarse antes de uso comercial.
- El formato EXL3 solo es utilizable con ExLlamaV3 y herramientas compatibles (TabbyAPI); no es portable a otros motores de inferencia sin reconversión.
- El modelo es de reciente creación (diciembre de 2026 según los metadatos) y cuenta con 80 descargas y 0 likes, por lo que no existe validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección completa de builds EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección de builds con calibración estándar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Builds hermanos: SC 2.0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw), SC 2.5 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw), SC 3.5 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw), SC 4.0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw), SC 5.0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw), SC 6.0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw)
- Drafters DFlash-2: 2,8 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw), 3,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw), 4,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw)
