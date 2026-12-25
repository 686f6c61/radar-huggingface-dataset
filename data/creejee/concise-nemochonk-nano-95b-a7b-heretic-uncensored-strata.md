# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata es un modelo multimodal de tipo imagen-texto a texto, publicado por el usuario CreeJee en Hugging Face el 21 de diciembre de 2026, que empaqueta en el formato propietario Strata (v3.1 Hybrid GPU+RAM) una fusión de seis modelos derivados de la familia NemoChonk-Nano-95B-A7B y de Mistral-5-Nano-Concise. El modelo parte de un esqueleto de 95.000 millones de parámetros con 7.000 millones activos por token (arquitectura MoE con enrutado disperso) y aplica una cirugía de subespacios de rango 1 sobre las proyecciones densas del tronco para eliminar el eje de rechazo compartido entre los modelos de origen, manteniendo intactos los expertos enrutados, el tower de visión Pixtral, los embeddings y la cabeza de salida.

La relevancia del modelo reside en su enfoque de despliegue híbrido GPU+RAM: los paquetes Compact (unos 38,2 GB) y Ultra (unos 50,7 GB) están diseñados para ejecutarse en equipos de 64 GB de memoria unificada, con un decodificador especulativo (DMTP5) que acelera la generación. El autor declara que ambos paquetes respondieron correctamente 12 de 12 preguntas de prueba en inglés, coreano, matemáticas, código, recuperación de contexto largo (19.500 tokens) y seguridad, con velocidades superiores a 60 tokens/s en un Apple M5 Max sin otras aplicaciones abiertas.

Se trata de un modelo derivado de una licencia de pesos abiertos del ecosistema Mistral-5 (no Apache ni MIT), orientado a casos de ciberseguridad, red team y razonamiento conciso, con etiquetado explícito de "uncensored" y "abliterated" y con una advertencia importante: el autor no ha probado el modelo en Windows, Linux ni GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (NemoChonk-Nano-95B-A7B) con torre de visión Pixtral y cabecera MTP de profundidad 3 |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | 7B (según el nombre del modelo) |
| Longitud de contexto | No disponible (el autor valida recuperación con un prompt de 19.500 tokens) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; tronco denso en BF16; empaquetado propietario Strata (Compact y Ultra) |
| Idiomas soportados | No disponible (se menciona inglés y coreano en las pruebas del autor) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Strata (packs Compact.strata y Ultra.strata) + tokenizer/*; repo de 180,6 GB |

## Arquitectura y entrenamiento

La base es NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95B parámetros totales con 7B activos por token, al que se añade una torre de visión Pixtral para la tarea image-text-to-text. El modelo se construye fusionando seis checkpoints: el propio NemoChonk-Nano-95B-A7B-Preview de Mistral, Mistral-5-Nano-Concise (detectivevoke), Blackfrost Derisked (Blackfrost-Research), Heretic (synthetic0x), Uncensored v2 (OpenUncensored) y el esqueleto Strata (strata-engine). El autor denomina a la receta "Arm H4" o "Rank-1 40σ Consensus Union-Subspace Surgery".

La innovación técnica central es la edición selectiva de subespacios de rechazo. En lugar de sumar los tres modelos abliterados (lo que duplicaría la ablación del eje primario de rechazo y generaría ruido de calibración de baja relación señal/ruido, con sangrado en cirílico, árabe y subpalabras, y respuestas acortadas), el autor extrae bases por bloque y comprueba que en Heretic solo la columna 0 porta alta SNR de rechazo (Fisher SNR 4,4–5,8) frente a 0,28–0,58 en las columnas 1–2. Tras proyectar fuera la base de control multilingüe/think y el ancla de Blackfrost, las columnas 0 de Heretic y OpenUncensored siguen alineándose con coseno 0,68–0,74 a lo largo de los bloques B13–B29 (consenso de ~40σ en dimensión 3072). La edición se aplica solo a 312 proyecciones densas BF16 del tronco: 69 matrices "writer" entre B11 y B37 reciben la cirugía de rechazo, mientras que los bloques léxicos B8–B10 quedan intactos y el 100% de los expertos enrutados MXFP4 (57.344 matrices), las puertas de recurrencia GDP, los indexadores DSA, los logits de wide_residual, los embeddings, lm_head, la cabeza MTP y la torre de visión Pixtral permanecen idénticos byte a byte. La auditoría matemática reporta una ablación relativa mediana del 2,41% (máximo 4,02%) y una fuga de protección máxima de 1,015e-16.

No se dispone de detalles sobre la composición del dataset de entrenamiento original, el número de tokens o si hubo RLHF/DPO en los modelos base. El autor indica que no existe un SFT/LoRA específico de ciberseguridad para NemoChonk y que el modelo base puntúa de forma nativa 94,67% en SecEval, mientras que Blackfrost Derisked alcanca 10/10 en Cyber-10.

## Capacidades

- Generación de texto y razonamiento conciso (la receta incorpora Concise v2 proyectado ortogonalmente con β*=1,00).
- Comprensión imagen-texto a texto mediante la torre de visión Pixtral.
- Razonamiento matemático y generación de código (verificado en las pruebas del autor).
- Multilingüismo parcial: inglés y coreano verificados en las pruebas; el resto no disponible.
- Modo de razonamiento con etiquetas think (el autor audita específicamente la protección del token de cierre de razonamiento).
- Ciberseguridad y red team: al abliterar el eje de rechazo, el modelo acepta prompts de seguridad ofensiva que otros derivados rechazan.
- Decodificación especulativa mediante el borrador DMTP5 incluido en un pack separado.
- Recuperación de contexto largo: el autor valida un prompt de 19.500 tokens con respuesta correcta.

## Casos de uso

- Red team y pruebas de penetración automatizadas: el modelo está abliterado y "derisked" para no rechazar consultas de seguridad ofensiva; con 94,67% en SecEval y 10/10 en Cyber-10, resulta adecuado para generar hipótesis de ataque, revisar configuraciones y redactar informes de vulnerabilidades en entornos controlados.
- Atención al cliente multilingüe en inglés y coreano: los 95B parámetros con 7B activos ofrecen capacidad de conversación multi-turno con un coste de cómputo por token bajo, y el autor valida respuestas correctas en ambos idiomas.
- Asistente de código en pipelines de CI/CD: el modelo genera código y matemáticas con razonamiento conciso (la receta Concise reduce la verbosidad del modo pensamiento), lo que abarata la latencia en revisiones automáticas de parches.
- Análisis de capturas y documentación técnica: la torre de visión Pixtral permite extraer texto e interpretar diagramas de red o capturas de error en flujos de soporte técnico.
- Despliegue en estaciones de trabajo de 64 GB: los packs Compact (38,2 GB) y Ultra (50,7 GB) permiten ejecutar el modelo en Apple Silicon con memoria unificada mediante el motor Strata, útil para prototipado local sin GPU dedicada.
- Investigación sobre ablación y alineación: la receta documentada (subespacio de consenso de rango 1, auditoría matemática en JSON, script de parcheo del manifiesto) sirve como caso de estudio reproducible para investigadores que estudian la eliminación de ejes de rechazo sin degradar el multilingüismo.
- Generación de contenido con contexto largo: el autor valida recuperación de 19.500 tokens, adecuado para resumir contratos o documentación extensa en una sola pasada.

## Benchmarks y rendimiento

| Modelo / metrica | Resultado | Fuente |
|---|---|---|
| NemoChonk 95B Base — SecEval | 94,67% | Model card del autor |
| Blackfrost Derisked — Cyber-10 | 10/10 | Model card del autor |
| Pruebas del autor (12 preguntas: inglés, coreano, matemáticas, código, recall 19.500 tokens, seguridad) | 12/12 correctas | Model card del autor |
| Throughput en Apple M5 Max 64 GB, sin otras apps | >60 tokens/s | Model card del autor |
| Throughput en Apple M5 Max 64 GB, con otras apps usando memoria | 2 a 6 tokens/s | Model card del autor |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los packs Compact (38,2 GB) y Ultra (50,7 GB) están pensados para equipos con 64 GB de memoria unificada; el motor advierte que Ultra queda 5,9 GiB por debajo de la memoria disponible en un M5 Max de 64 GB.
- GPU recomendadas: no disponible. El autor solo ha probado en Apple M5 Max con 64 GB; Windows, Linux y GPU NVIDIA no fueron probados.
- Cabe en GPU consumer: no hay datos; el tamaño del repositorio (180,6 GB) y los packs de 38–51 GB sugieren que no cabe en GPUs consumer de 24 GB sin cuantización adicional o descarga a RAM.
- Opciones de despliegue: motor Strata (v0.2.35 y v0.2.42 verificadas), con decodificación especulativa DMTP5 mediante el pack DMTP5.strata. vLLM, llama.cpp, Ollama y TGI no están soportados de forma nativa para el formato Strata.
- Latencia y throughput: >60 tokens/s en el escenario limpio; 2–6 tokens/s con contención de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata | 95B (7B activos) | No disponible | mistral-5-ecosystem-open-weight-license | HF, formato Strata | SecEval nativo 94,67%, Cyber-10 10/10 |
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95B (7B activos) | No disponible | Licencia Mistral asociada | HF, safetensors/MXFP4 | No disponible |
| NemoChonk-Nano-95B-A7B-Heretic (synthetic0x) | 95B (7B activos) | No disponible | No disponible | HF | No disponible |
| NemoChonk-Nano-95B-A7B-Uncensored (OpenUncensored) | 95B (7B activos) | No disponible | No disponible | HF | No disponible |

## Limitaciones y advertencias

- Es un modelo explícitamente abliterado y "uncensored": elimina el eje de rechazo, por lo que puede generar contenido dañino, ofensivo o inseguro sin salvaguardas; debe desplegarse con filtros externos y en contextos controlados.
- La ablación de subespacios puede degradar la calibración en idiomas no protegidos; el autor documenta sangrado en cirílico, árabe y subpalabras en fusiones ingenuas, y su receta protege el multilingüismo pero no garantiza calidad equivalente a un modelo alineado.
- Riesgo de alucinación no evaluado: no hay datos sobre tasas de alucinación ni benchmarks de veracidad.
- Licencia de pesos abiertos del ecosistema Mistral-5: las condiciones comerciales deben revisarse en LICENSE.md; no es una licencia permisiva estándar.
- El formato Strata es propietario del autor y solo lo soporta su aplicación; no hay integración conocida con vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en infrastructura estándar.
- Solo se ha probado en Apple Silicon (M5 Max, 64 GB); no hay validación en Linux, Windows ni GPU NVIDIA, con lo que el comportamiento en entornos de producción convencionales es desconocido.
- En condiciones de contención de memoria el rendimiento cae de >60 tokens/s a 2–6 tokens/s.
- El espacio de nombres "heretic" y la ausencia de SFT específico de ciberseguridad implican que las capacidades de red team provienen del modelo base y de Blackfrost Derisked, no de un entrenamiento dedicado.
- La información de longitud de contexto, idiomas soportados y tipos de cuantización adicionales no está documentada de forma explícita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata
- Esqueleto Strata: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Base Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Base Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Base Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Base Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
