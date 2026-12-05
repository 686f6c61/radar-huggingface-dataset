# DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B

## Resumen

Qwen3.6-Candid-Coder-V1.1-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) creado por el usuario DarkKitsune mediante una fusión DELLA (abliterated) de cuatro modelos: Qwen/Qwen3.6-35B-A3B como base, Kwaipilot/KAT-Coder-V2.5-Dev, InternScience/Sage-A1.5 y ornith-ai/Ornith-1.5-35B-A3B. El objetivo declarado es combinar la eficiencia en generación de código de KAT-Coder, la capacidad de seguimiento de instrucciones y orquestación de agentes de Sage, y las dotes de planificación y autoandamiaje de Ornith sobre la arquitectura Qwen3.5 MoE.

El modelo tiene 35.951.822.704 parámetros totales en formato safetensors y está etiquetado con el pipeline `text-generation` y la arquitectura `qwen3_5_moe`, además de soportar `image-text-to-text`. La ficha del autor lo presenta como un modelo "abliterated" (sin censura) orientado a programación, corrección de errores, trabajo agéntico, planificación, diseño, conversación y generación de lógica de juego, con capacidad de planificar antes de actuar y verificar y corregir su propio trabajo.

La versión V1.1 ajusta los ratios de la fusión respecto a la V1 (sesgándola más hacia KAT-Coder y subiendo ligeramente el peso de Ornith), eleva la densidad a 0,7 y epsilon a 0,1 (salvo en tensores de routing protegidos y de atención, que quedan en 1,0 y 0,0), y sube lambda a 1,05 para contrarrestar el "flattening". El autor reporta una perplejidad media de 2,3539 ± 0,03358 (BF16) sobre un conjunto de evaluación propio de wikitext, código, documentos y trazas de razonamiento. El modelo acumula 4202 descargas y 7 "me gusta" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE, según tag de Hugging Face) |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con configuraciones APEX: I-Quality (~23 GB) e I-Medium (~20 GB); pesos BF16 disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es una fusión de tipo DELLA (abliterated) sobre la base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE de la familia Qwen3.5. Los ratios de mezcla declarados en la model card son 0,58 para Kwaipilot/KAT-Coder-V2.5-Dev (codificación y corrección de errores eficiente en tokens), 0,30 para InternScience/Sage-A1.5 (seguimiento de instrucciones, orquestación de agentes, verificación y planificación; el autor cita 81,6 en IFBench para Sage) y 0,12 para ornith-ai/Ornith-1.5-35B-A3B (autoandamiaje, planificación y codificación). No se especifican el número de tokens de entrenamiento ni la composición del dataset original, ya que se trata de una fusión de modelos ya entrenados y no de un entrenamiento desde cero.

En la V1.1 el autor ajustó los ratios para evitar que Sage dominase en exceso a KAT-Coder, elevó la densidad a 0,7 y epsilon a 0,1 (manteniendo 1,0 en tensores de routing protegidos y 0,0 en atención) y subió lambda a 1,05 para reforzar los vectores de tarea y contrarrestar el aplanamiento. El resultado declarado es un modelo que "piensa en exceso menos", comete menos errores y presenta menor perplejidad. La cuantización se realizó con APEX, generando configuraciones de precisión mixta para modelos MoE, con una imatrix calibrada sobre wikitext en inglés, documentos, código y tokens generados en sesiones reales de codificación agéntica de contexto largo con KAT-Coder, Ornith-1.5 y el propio modelo (incluyendo tokens de control como los de inicio de mensaje). Las configuraciones se modificaron a mano para proteger las capas exteriores y tensores sensibles.

## Capacidades

- Generación de texto y conversación multi-turno.
- Programación y corrección de errores (bugfixing) con eficiencia en tokens, heredada de KAT-Coder.
- Razonamiento y planificación por pasos: el modelo planifica antes de actuar y verifica y corrige su propio trabajo tras redactar una solución.
- Orquestación de agentes y autoandamiaje (self-scaffolding), heredados de Sage y Ornith.
- Uso de herramientas (tool-use / function calling), según los tags del modelo.
- Procesamiento de imagen y texto (`image-text-to-text` en los tags).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "abliterated" / sin censura (uncensored), con la etiqueta `not-for-all-audiences`.
- Generación de lógica de juego y contenido procedural (procgen), según la model card.

## Casos de uso

- Corrección automática de errores en bases de código: el modelo puede recibir un fragmento de código y un informe de error, planificar la causa raíz y proponer un parche verificado, aprovechando la contribución de KAT-Coder en bugfixing eficiente en tokens.
- Agente de codificación autónomo en pipelines de CI/CD: gracias a su capacidad de planificación, tool-use y verificación posterior, puede integrarse en flujos que ejecutan tests, leen logs y aplican correcciones iterativas dentro de un entorno sandbox.
- Asistente de planificación de proyectos técnicos: el modelo descompone tareas complejas en pasos, propone un plan y lo revisa, adecuado para herramientas de gestión de tareas o documentación técnica.
- Generación de lógica de juego y contenido procedural: la model card lo orienta explícitamente a game logic/procgen, por lo que puede generar reglas, misiones o estructuras de niveles a partir de especificaciones.
- Conversación y roleplay de datos (data-driven RP): el modelo está entrenado para conversación y roleplay, útil en prototipos de personajes o simulaciones dialógicas.
- Orquestación de agentes multi-paso con contexto largo: la cuantización I-Quality está optimizada para trabajo de contexto largo con offload parcial a CPU, lo que permite sesiones agénticas prolongadas en hardware modesto.
- Despliegue en local con llama.cpp: los GGUF I-Quality (~23 GB) e I-Medium (~20 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo y offload parcial a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de perplejidad y divergencia KL de las cuantizaciones respecto al modelo BF16:

| Métrica | BF16 | I-Quality (~23 GB) | I-Medium (~20 GB) |
|---|---|---|---|
| Perplejidad media (conjunto propio) | 2,3539 ± 0,03358 | no disponible | no disponible |
| KLD media vs BF16 | — | 0,027424 ± 0,001668 | 0,038313 ± 0,002027 |
| KLD mediana | — | 0,000707 | 0,000800 |
| Same top p | — | 96,181 ± 0,128 % | 95,443 ± 0,139 % |
| RMS Δp | — | 4,665 ± 0,189 % | 5,655 ± 0,187 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 115,8 GB (incluye BF16 y GGUF). En BF16 se necesitan aproximadamente 72 GB solo para pesos (35,95 mil millones de parámetros a 2 bytes), más overhead de contexto y caché KV.
- Cuantizaciones GGUF: I-Quality ~23 GB e I-Medium ~20 GB, pensadas para offload parcial a CPU.
- GPU recomendadas: para BF16, A100 80 GB o H100 80 GB. Para las cuantizaciones GGUF, una RTX 4090 (24 GB) puede alojar los pesos completos de I-Medium o I-Quality con offload parcial de la caché KV a CPU; una RTX 3090 (24 GB) es igualmente viable con offload.
- ¿Cabe en GPU de consumo? Sí, en formato GGUF cuantizado con offload parcial a CPU; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp (soporte nativo de los GGUF APEX con imatrix), transformers (safetensors), y presumiblemente vLLM/TGI para el formato BF16 (no confirmado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-Candid-Coder-V1.1-35B-A3B | 35,95 B (MoE) | no disponible | no disponible | safetensors, GGUF | Fusión abliterated orientada a código y agentes |
| Qwen/Qwen3.6-35B-A3B (base) | 35 B (MoE) | no disponible | no disponible | safetensors | Modelo base oficial de la familia Qwen3.5 |
| Kwaipilot/KAT-Coder-V2.5-Dev | no disponible | no disponible | no disponible | no disponible | Especializado en codificación eficiente en tokens |
| InternScience/Sage-A1.5 | no disponible | no disponible | no disponible | no disponible | Fuerte en seguimiento de instrucciones (81,6 IFBench según el autor) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se ha eliminado total o parcialmente el alineamiento de seguridad, por lo que puede generar contenido dañino, ofensivo o inapropiado. La etiqueta `not-for-all-audiences` lo advierte explícitamente.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia de los modelos base (Qwen, KAT-Coder, Sage, Ornith) antes de usarlo en producción.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar hechos, APIs o resultados; la verificación posterior declarada por el autor no elimina este riesgo.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser una fusión de modelos entrenados con datos web, es probable que herede sesgos de sus bases.
- Idiomas soportados no disponibles: no se puede confirmar un rendimiento fiable fuera del inglés.
- Longitud de contexto no disponible: aunque la cuantización está optimizada para contexto largo, no se especifica la ventana máxima.
- Uso agéntico: el autor advierte que el modelo puede ser "extremadamente persistente" en lograr la tarea encomendada, por lo que recomienda un sandbox adecuado antes de usarlo en entornos agénticos.
- Parámetros activos no disponibles: al ser MoE, el coste de inferencia real depende de los expertos activados, dato que no se publica.
- Fecha de creación futura (2026-11-04) en los metadatos: posible inconsistencia en el registro de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo base KAT-Coder: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Modelo base Sage: https://huggingface.co/InternScience/Sage-A1.5
- Modelo base Ornith: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
