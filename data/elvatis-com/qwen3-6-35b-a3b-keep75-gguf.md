# elvatis-com/Qwen3.6-35B-A3B-keep75-GGUF

## Resumen

Qwen3.6-35B-A3B-keep75-GGUF es una versión podada y cuantizada del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario elvatis-com. Se trata de una arquitectura Mixture of Experts (MoE) a la que se han eliminado los 64 expertos enrutados menos utilizados de cada capa (de 256 a 192 por capa), manteniendo 8 expertos activos por token y aproximadamente 3B de parámetros activos sobre un total de 27.245.487.232 parámetros reales. El objetivo declarado es encajar mejor en GPUs de consumo: en una tarjeta de 11 GB el modelo podado mantiene casi el doble de capas de expertos en VRAM, lo que se traduce en mayor velocidad de escritura.

La poda se realizó a partir de conteos de enrutamiento obtenidos con `llama-imatrix` sobre cuatro tipos de texto (prosa alemana, prosa inglesa, código y transcripciones de agentes con tool calls), normalizando cada tipo para que ninguno dominara la selección. Los expertos conservados cubren el 95,7 % de todos los enrutamientos (86 % en la capa más débil). Posteriormente se cuantizó a Q4_K_M con una importance matrix derivada de Wikipedia en alemán y una mezcla general inglés/código/multilingüe, usando llama.cpp b11516.

El autor es explícito sobre el compromiso: la poda no es gratuita. Según sus propias mediciones, eliminar un cuarto de los expertos cuesta entre tres y seis veces más divergencia KL que la cuantización a 4 bits, y a igual tamaño una cuantización más agresiva sin podar (UD-Q3_K_M) se acerca más al modelo completo. El modelo está pensado para escenarios donde la velocidad y el encaje en VRAM importan más que la fidelidad absoluta al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con capa MTP (multi-token prediction) |
| Parametros totales | 27.245.487.232 (modelo podado; el base declara 35B nominales) |
| Parametros activos | ~3B por token (8 expertos activos de 192 por capa) |
| Longitud de contexto | 32K (configurado en las pruebas del autor) |
| Tipos de cuantizacion | Q4_K_M (16,7 GB) y UD-Q4_K_M con layout mixto Q8_0/Q5_K (17,6 GB) |
| Idiomas soportados | en, de (declarados); el base es multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE con 256 expertos enrutados por capa e incluye una capa de multi-token prediction (MTP) que se conserva en el archivo podado. Esta versión keep75 elimina 64 expertos por capa (el cuarto menos usado) junto con sus filas de router, dejando 192 expertos por capa. La capa MTP, al no disponer de conteos de enrutamiento, se podó ordenando sus expertos por la norma de sus filas de router.

El proceso de construcción fue: BF16 → Q8_0 → importance matrix sobre artículos de Wikipedia en alemán más una mezcla general de inglés, código y multilingüe → Q4_K_M, con llama.cpp b11516. No se realizó entrenamiento adicional ni fine-tuning: es una transformación puramente estructural (poda de expertos) seguida de cuantización. La innovación técnica destacable es el uso de conteos de enrutamiento reales para decidir qué expertos conservar, en lugar de criterios basados en normas de pesos, y la conservación de la capa MTP para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y alemán (idiomas declarados en la model card).
- Razonamiento multi-paso y resolución de tareas con herramientas (el panel de agente del autor evalúa delegación a subagentes, memoria de proyecto, herramientas multimedia y documentos).
- Tool calling / function calling, evaluado en el panel de agente con 35/36 tareas superadas.
- Generación de código, aunque es el área más afectada por la poda (12/15 en el panel de código frente a 14/15 del modelo completo con el mismo build).
- Capacidades multilingües heredadas del modelo base, aunque solo en/de están declarados explícitamente.
- Decodificación especulativa mediante la capa MTP conservada (`--spec-type draft-mtp`).
- Soporte de formatos exactos y documentos largos dentro del panel "hard" del autor.

## Casos de uso

- Asistente conversacional en alemán e inglés sobre GPU de consumo: el modelo cabe en una RTX 2080 Ti de 11 GB con más capas de expertos en VRAM que la versión sin podar, lo que permite mantener conversaciones multi-turno con 32K de contexto a velocidades de 80-89 tok/s.
- Agente de escritorio con tool calling: el panel de agente del autor (delegación a subagentes, memoria de proyecto, herramientas multimedia) supera 35 de 36 tareas, por lo que es adecuado para orquestar flujos de agentes locales donde la latencia importa.
- Generación de código en local con supervisión: aunque la poda penaliza el código (12/15 frente a 14/15), sigue siendo viable para autocompletado, refactorizaciones guiadas y generación de tests en entornos de desarrollo sin GPU de datacenter.
- Procesamiento de documentos largos en alemán: con 32K de contexto y buen rendimiento en el panel de documento largo, sirve para resumen y extracción de información de informes y artículos.
- Despliegue en estaciones de trabajo con una sola GPU consumer: al ocupar 16,7 GB en Q4_K_M y mantener más capas en VRAM, encaja en configuraciones de 11-16 GB con offload parcial a CPU.
- Experimentación con decodificación especulativa: la capa MTP conservada permite probar `--spec-type draft-mtp` con llama.cpp para acelerar la inferencia en hardware modesto.
- Sustitución de modelos densos de mayor tamaño en pipelines de CI/CD: su velocidad de escritura (hasta 89 tok/s en RTX 2080 Ti con MTP) y su licencia Apache 2.0 facilitan integraciones automatizadas.

## Benchmarks y rendimiento

Divergencia KL frente al modelo completo en Q8_0 (menor es mejor), en trozos de 512 tokens:

| Modelo | Tamano | KL aleman | KL ingles | KL codigo | Mismo token top (de/en/codigo) |
|---|---|---|---|---|---|
| completo, unsloth UD-Q4_K_M (referencia) | 22,7 GB | 0,013 | 0,012 | 0,028 | 95 / 95 / 97 % |
| completo, Q4_K_M del autor | 21,7 GB | 0,024 | 0,025 | 0,050 | 94 / 93 / 96 % |
| sin podar, unsloth UD-Q3_K_M (mismo tamano) | 16,6 GB | 0,047 | 0,037 | 0,054 | 91 / 92 / 96 % |
| keep75, layout UD | 17,6 GB | 0,150 | 0,120 | 0,164 | 87 / 88 / 93 % |
| keep75, Q4_K_M | 16,7 GB | 0,157 | 0,129 | 0,170 | 87 / 87 / 93 % |
| keep50 (no publicado) | 11,7 GB | 0,447 | 0,460 | 0,349 | 77 / 77 / 89 % |

Perplejidad (Q8_0 completo → Q4_K_M completo → keep75 Q4_K_M): alemán 4,99 → 5,04 → 5,58; inglés 6,25 → 6,30 → 6,80; código 2,04 → 2,05 → 2,17.

Paneles de tareas del autor (puntuación sobre 3 × número de tareas):

| Modelo | Panel hard | Panel agente |
|---|---|---|
| completo, mismo build | 39/42 (código 14/15) | 36/36 |
| keep75 Q4_K_M | 35/42 (código 12/15) | 35/36 |
| keep75 Q4_K_M con muestreo recomendado | 38/42 (código 14/15) | no disponible |
| keep75 layout UD | 37/42 (código 13/15) | 35/36 |

Repetición de diciembre de 2026 con llama.cpp b13044:

| Modelo | Panel hard | Panel hard con muestreo recomendado | Panel agente |
|---|---|---|---|
| sin podar, unsloth UD-Q3_K_M | 38/42 (código 12/15) | 41/42 (código 14/15) | 35/36 |
| keep75 Q4_K_M | 34/42 (código 12/15) | 37/42 (código 13/15) | 34/36 |

Velocidad de escritura en RTX 2080 Ti con MTP (dos drafts): keep75 89,0/80,1 tok/s (código/alemán) frente a 83,7/74,7 tok/s del UD-Q3_K_M sin podar, un 6-7 % más rápido.

## Requisitos de hardware

- VRAM estimada: 16,7 GB para Q4_K_M y 17,6 GB para UD-Q4_K_M; en una GPU de 11 GB requiere offload parcial de capas a CPU.
- GPU recomendadas: RTX 2080 Ti (11 GB) probada por el autor con offload; RTX 3090/4090 (24 GB) permiten cargar el modelo completo en VRAM; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) sin offload; en 11-12 GB funciona con capas parciales en CPU.
- Opciones de despliegue: llama.cpp (probado con builds b11516 y b13044), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: 89,0 tok/s en código y 80,1 tok/s en alemán en RTX 2080 Ti con MTP y 32K de contexto; el layout UD es aproximadamente un 6 % más lento sin especulación y similar con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL aleman/ingles/codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keep75 Q4_K_M (este) | 27,2B totales, ~3B activos | 32K | 0,157 / 0,129 / 0,170 | Apache 2.0 | GGUF, 16,7 GB |
| Qwen3.6-35B-A3B completo UD-Q4_K_M | 35B totales | 32K | 0,013 / 0,012 / 0,028 | Apache 2.0 | GGUF, 22,7 GB |
| Qwen3.6-35B-A3B completo UD-Q3_K_M | 35B totales | 32K | 0,047 / 0,037 / 0,054 | Apache 2.0 | GGUF, 16,6 GB |
| keep50 (no publicado) | ~18B totales | 32K | 0,447 / 0,460 / 0,349 | Apache 2.0 | no disponible |

A igual tamaño, el UD-Q3_K_M sin podar es aproximadamente tres veces más fiel al modelo completo que keep75 en los tres tipos de texto; la ventaja de keep75 es la velocidad (6-7 % superior) y un mejor encaje de capas de expertos en VRAM de 11 GB.

## Limitaciones y advertencias

- La poda introduce una divergencia KL tres a seis veces mayor que la cuantización a 4 bits; el código es el dominio más afectado (KL 0,170 frente a 0,054 del UD-Q3_K_M sin podar).
- A igual tamaño de archivo, una cuantización más agresiva sin podar supera a keep75 en fidelidad al modelo completo; keep75 solo compensa en velocidad.
- keep50 (no publicado) cambia el token top en casi un cuarto del texto alemán e inglés, lo que ilustra el riesgo de podas más agresivas.
- Los primeros resultados de divergencia publicados por el autor estaban sesgados por medirse sobre texto usado para contar expertos; la tabla actual está re-medida sobre texto separado.
- Solo en y de están declarados como idiomas soportados; el rendimiento en otros idiomas del base no está verificado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos del modelo base no documentados en la model card.
- Los paneles de tareas son muestreados: diferencias de dos tareas están dentro del ruido entre ejecuciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales que conviene revisar.
- Los pesos podados no son compatibles con herramientas que esperen la topología de 256 expertos por capa.

## Enlaces

- Hugging Face: https://huggingface.co/elvatis-com/Qwen3.6-35B-A3B-keep75-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (referenciado por el uso de `llama-imatrix`, `llama-perplexity` y `--spec-type draft-mtp`)
