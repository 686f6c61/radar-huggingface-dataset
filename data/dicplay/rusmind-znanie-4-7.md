# DICPlay/RusMind-Znanie-4.7

## Resumen

RusMind Znanie 4.7 es un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) desarrollado por DICPlay (Rusia) bajo la familia RusMind. Esta orientado al idioma ruso y al ingles, con un enfasis explicito en conocimiento de la cultura, historia, legislacion y regiones de Rusia, ademas de incorporar un modo de razonamiento previo a la respuesta. El modelo declara 26.500 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que le permite mantener un coste de inferencia bajo pese a su tamano total.

El modelo se presenta como la variante mas capaz de la familia RusMind, por encima de Sokol 4.7 (8.900 millones) y otras variantes del catalogo. Su propuesta de valor principal es competir con modelos rusos mucho mas grandes (GigaChat de Sber, T-pro de T-Bank) manteniendo la posibilidad de ejecucion completamente local y sin conexion, incluyendo distribucion en formato GGUF para llama.cpp.

Segun la model card, obtiene 0,372 en el benchmark ruso MERA v2, lo que lo situa en tercera posicion entre modelos rusos y por delante de alternativas internacionales como Gemma 4 31B o GPT-OSS-120B en ese mismo benchmark. El repositorio ocupa 429,5 GB, lo que sugiere la presencia de multiples formatos de pesos y posiblemente checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; etiquetado como gemma4 en los tags de Hugging Face |
| Parametros totales | 26.500 millones (26,5B) |
| Parametros activos | Aproximadamente 4.000 millones (4B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); niveles concretos no disponibles |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 26.500 millones de parametros totales y unos 4.000 millones activos por token, lo que reduce el coste computacional de la inferencia respecto a un modelo denso del mismo tamano. Los tags del repositorio incluyen la etiqueta "gemma4", lo que sugiere que la base arquitectonica deriva de la familia Gemma 4 de Google, aunque la model card no lo confirma de forma explicita. El pipeline declarado es text-generation, si bien los tags incluyen tambien image-text-to-text, lo que podria indicar capacidades multimodales no detalladas en la informacion disponible.

El entrenamiento se realizo sobre datos propios de la compania combinados con fuentes abiertas: legislacion rusa, manuales de historia, hechos y fuentes culturales rusas, ademas de datos sinteticos generados por el propio equipo. La model card menciona el ajuste en razonamiento, comprension de contexto, trabajo con documentos y uso de herramientas. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incorpora un modo de razonamiento (thinking) previo a la respuesta final.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Modo de razonamiento previo a la respuesta (thinking), con etiquetas think.
- Conocimiento especializado de Rusia: historia, cultura, regiones, pueblos y legislacion de la Federacion Rusa.
- Correccion de ortografia y puntuacion en ruso (0,741 en la tarea SAGE de MERA v2).
- Razonamiento logico y resolucion de problemas (0,578 en el apartado Reasoning de MERA v2).
- Comprension de matices del lenguaje: enantiosemia (palabras con significados opuestos), humor, adivinanzas y caracteres de personajes.
- Seguimiento de instrucciones complejas con multiples condiciones simultaneas.
- Uso de herramientas y funciones (tool calling / function calling), con 0,475 en GorillaHard.
- Ejecucion local y offline, incluida la variante GGUF para llama.cpp.
- Capacidad multimodal potencial segun el tag image-text-to-text, aunque no detallada en la model card.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con conocimiento de normativa y procedimientos rusos, y su bajo numero de parametros activos permite desplegarlo en infraestructura propia sin depender de APIs externas.
- Asistencia legal preliminar: gracias a su entrenamiento sobre legislacion de la Federacion Rusa, puede ayudar a redactar borradores, resumir normativa o localizar referencias legales, siempre con supervision humana dado el riesgo de alucinacion.
- Correccion y edicion de textos en ruso: su resultado de 0,741 en la tarea SAGE lo hace adecuado para pipelines de revision ortografica y de puntuacion en publicaciones, documentacion o contenidos editoriales.
- Despliegue en entornos sin conectividad: al funcionar de forma local y ofrecerse en GGUF, encaja en escenarios de defensa, administracion publica o industria con requisitos de aislamiento de red.
- Agentes con tool calling: su rendimiento en GorillaHard (0,475) permite integrarlo en flujos de automatizacion que invoquen APIs, bases de datos o sistemas internos mediante function calling.
- Educacion y divulgacion historica: puede responder preguntas sobre historia y cultura rusas, generar material didactico o asistir en la creacion de contenido divulgativo con contexto regional.
- Analisis de documentos largos: la model card menciona capacidad de trabajo con documentos; combinado con el modo de razonamiento, sirve para resumir o extraer informacion de informes y expedientes.
- Investigacion en PLN para ruso: util como modelo base de referencia para experimentos academicos por su licencia propia y su disponibilidad en abierto.

## Benchmarks y rendimiento

Resultados declarados por el autor en MERA v2 (benchmark independiente gestionado por la Alianza de IA rusa):

| Modelo | Parametros | MERA v2 (global) |
|---|---|---|
| RusMind Znanie 4.7 | 26,5B (MoE, ~4B activos) | 0,372 |
| Gemma 4 31B (Google) | 31B | 0,369 |
| GigaChat 4 37B Reasoning (Sber) | 37B | 0,350 |
| Qwen3.5-35B-A3B (Alibaba) | 35B | 0,330 |
| GPT-OSS-120B (OpenAI) | 120B | 0,304 |
| RusMind Sokol 4.7 | 8,9B | 0,279 |

Comparativa por tareas frente a GigaChat 4 37B Reasoning:

| Tarea MERA v2 | Znanie 4.7 | GigaChat 4 37B Reasoning |
|---|---|---|
| Reasoning | 0,578 | 0,455 |
| Human Centric | 0,421 | 0,348 |
| SAGE (ortografia y puntuacion) | 0,741 | 0,640 |
| LIMUR (referencia de palabra en texto) | 0,650 | 0,531 |
| NewReasoning (logica) | 0,581 | 0,485 |
| Enantiosemia | 0,510 | 0,365 |
| GorillaHard (tool calling) | 0,475 | 0,384 |

Clasificacion entre modelos rusos segun el autor: tercera posicion, solo por detras de GigaChat 4 (708B, 0,553) y GigaChat 3.5 Reasoning (432B, 0,423). No se han publicado resultados de benchmarks internacionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 26,5B en cuantizacion de 4 bits requiere del orden de 15-18 GB solo para pesos, mas overhead de contexto; en FP16/BF16 superaria los 50 GB. Estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones de 4-8 bits, una RTX 4090 (24 GB) o RTX 3090 podrian ser suficientes segun el nivel de cuantizacion.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones GGUF de 4 bits, aunque no confirmado por el autor.
- Opciones de despliegue: transformers, llama.cpp (via GGUF), y previsiblemente servidores compatibles con endpoints (el tag endpoints_compatible sugiere soporte de despliegue tipo API). vLLM y TGI no estan confirmados.
- Latencia y throughput: no disponibles. El diseno MoE con ~4B activos sugiere una velocidad de decodificacion considerablemente superior a un denso de 26,5B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Znanie 4.7 | 26,5B MoE (~4B activos) | no disponible | 0,372 | rusmind-license (propia) | Hugging Face, GGUF |
| GigaChat 4 37B Reasoning | 37B MoE (~4B activos) | no disponible | 0,350 | propietaria (Sber) | API / acceso restringido |
| Gemma 4 31B | 31B | no disponible | 0,369 | Gemma license | Hugging Face |
| Qwen3.5-35B-A3B | 35B MoE | no disponible | 0,330 | Apache 2.0 (segun version) | Hugging Face |

## Limitaciones y advertencias

- La licencia es propia (rusmind-license) y marcada como "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; el autor ofrece contacto directo para licencias de organizacion.
- El modelo esta fuertemente orientado al idioma ruso y a contenidos de Rusia; su rendimiento fuera de ese dominio linguistico y cultural no esta documentado.
- Riesgo de alucinacion en contenidos historicos, legales o factuales, especialmente en un modelo con entrenamiento intensivo en conocimiento factual; requiere verificacion en usos criticos.
- Los resultados de MERA v2 son los declarados por el autor; no se ha verificado de forma independiente la version 4.7.1 que aparece en el repositorio.
- No hay datos publicados sobre sesgos, comportamiento en contextos sensibles (politica, valores tradicionales) ni evaluaciones de seguridad.
- La longitud de contexto no esta especificada, lo que dificulta planificar cargas de documentos largos.
- El repositorio de 429,5 GB incluye multiples formatos y versiones; conviene seleccionar cuidadosamente los archivos a descargar.
- No hay benchmarks internacionales publicados, por lo que la comparacion con modelos occidentales se limita a MERA v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Znanie-4.7
- Demo oficial: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelo relacionado (Sokol 4.7): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo relacionado (Malysh 4.7): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo relacionado (Zernyshko 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
