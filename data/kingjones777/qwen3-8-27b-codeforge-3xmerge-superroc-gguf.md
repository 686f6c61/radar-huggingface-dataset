# kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF

## Resumen

Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo xtools-at/Qwen3.8-27B-CodeForge-3xMerge, publicada por el usuario kingjones777. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: un build optimizado para ejecutarse en hardware AMD Strix Halo (concretamente el Ryzen AI Max+ 395, arquitectura gfx1151) mediante el motor de inferencia local Super Roc. El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales de visión, y el repositorio incluye tanto los pesos del modelo como un proyector multimodal en BF16.

El interés de esta ficha reside en su carácter práctico: demuestra cómo un modelo de gran tamaño puede ejecutarse en un equipo de sobremesa con memoria unificada de 128 GB, con métricas de rendimiento medidas y publicadas (578-615 tokens/s de prompt, 26-67 tokens/s de generación según longitud de contexto), decodificación especulativa MTP y una ventana de contexto cargada de 131.072 tokens. La licencia Apache 2.0 facilita su uso comercial.

Conviene señalar una discrepancia relevante: el identificador del repositorio sugiere 27B de parámetros, pero el dato de safetensors del modelo base reporta 460.730.096 parámetros totales. Esta inconsistencia no se resuelve en la información disponible y debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de la familia Qwen3.8; arquitectura exacta no especificada) |
| Parametros totales | 460.730.096 según safetensors del modelo base; el nombre del repositorio indica 27B (dato contradictorio, no resuelto) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado y verificado en las mediciones) |
| Tipos de cuantizacion | Q4_0 en formato ROCm-FP4 (archivo principal); proyector multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: modelo principal y mmproj) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base xtools-at/Qwen3.8-27B-CodeForge-3xMerge en los datos proporcionados. El nombre sugiere un merge de tres modelos (3xMerge) sobre una base Qwen3.8, orientado a generación de código (CodeForge), pero no se detalla la composición del merge, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El pipeline image-text-to-text y la presencia de un archivo mmproj confirman que el modelo incorpora un codificador visual y es capaz de procesar entradas de imagen junto con texto.

La innovación técnica destacable de este artefacto es el formato ROCm-FP4, desarrollado por el equipo ROCmFPX, que adapta la cuantización de 4 bits al hardware AMD con soporte ROCm. El build incluye decodificación especulativa mediante MTP (multi-token prediction) con un drafter integrado, además de prompt lookup y caché de prompt. Las mediciones publicadas indican una perplejidad de 5,21 sobre un documento técnico en inglés de 11.000 tokens con contexto 4096, frente a 5,14 del Q4_K_M estándar del mismo modelo, lo que supone una degradación mínima por la cuantización ROCm-FP4.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.8.
- Generación de código: el nombre CodeForge y las pruebas de generación de código (32 tokens/s de media en dos prompts) indican especialización en este dominio.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con prueba de visión superada según las mediciones del autor.
- Tool calling / function calling: se reportan 7/8 llamadas correctas en modo requerido y 7/8 en modo automático.
- Modo thinking configurable: desactivado por defecto en el comando de ejemplo, activable por petición mediante chat_template_kwargs.enable_thinking.
- Decodificación especulativa con drafter MTP para acelerar la generación.
- Caché de prompt eficiente: 6.961 de 6.985 tokens reutilizados en el segundo turno.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en un equipo Strix Halo sin conexión a la nube, con 32 tokens/s medidos en generación de código, suficiente para autocompletado interactivo y revisión de parches.
- Agentes de código con tool calling: los 7/8 aciertos en llamadas a funciones permiten integrarlo en flujos de agente que consultan APIs, ejecutan tests o leen archivos, aunque requiere validación y reintentos por la tasa de fallo observada.
- Análisis de documentos técnicos largos: con 131.072 tokens de contexto y una perplejidad de 5,21 en documentos técnicos, es adecuado para resumir especificaciones, revisiones de código extensas o manuales completos.
- Procesamiento de capturas y diagramas: la capacidad de visión permite extraer información de pantallas de error, diagramas de arquitectura o interfaces de usuario y convertirla en texto o código.
- Despliegue en estación de trabajo con memoria unificada: al caber en 128 GB de memoria compartida del Ryzen AI Max+ 395, sirve para prototipado y desarrollo sin GPU dedicada de gran VRAM.
- Servicio local de chat con contexto largo: el motor Super Roc expone una API compatible con OpenAI (serve --host --port), lo que permite integrarlo en aplicaciones internas con caché de prompt para conversaciones multi-turno.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de ROCm-FP4 frente a Q4_K_M en tareas de código y visión sobre hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son de rendimiento de inferencia y perplejidad, medidas por el autor el 2026-11-23 en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico EN, 11K tokens, ctx 4096) | 5,21 (Q4_K_M del mismo modelo: 5,14) |
| Tiempo de carga | 21 s |
| Prompt tok/s (p1k) | 578,7 |
| Prompt tok/s (p8k) | 615,1 |
| Generación tok/s (p1k) | 26,55 |
| Generación tok/s (p8k) | 67,18 |
| Generación de código tok/s | 32,0 (media de 2 prompts) |
| Tool calls (requerido / automático) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheado / total) | 6.961 / 6.985 |
| Contexto cargado | 131.072 tokens |
| Visión | superada |
| Drafter | mtp |

## Requisitos de hardware

- VRAM/memoria: el archivo principal ocupa 15.309.796.896 bytes (unos 15,3 GB) y el proyector multimodal 931.145.664 bytes (unos 0,93 GB); en total, aproximadamente 16,2 GB de pesos, más el espacio para caché KV a contexto completo.
- Hardware objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. El contexto de 131.072 tokens se cargó correctamente en esa configuración.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090; el formato ROCm-FP4 y el motor Super Roc están orientados a AMD Strix Halo.
- GPU de consumo: no se confirma funcionamiento en GPUs de consumo convencionales; el requisito de memoria unificada grande apunta a APUs Strix Halo.
- Despliegue: motor Super Roc (comando superroc serve con flags de contexto, speculative mtp, prompt-lookup y think), además de integración con Lemonade mediante lemonade config set y lemonade pull.
- Latencia y throughput: ver tabla de benchmarks; generación entre 26,55 y 67,18 tokens/s según longitud de contexto, con decodificación especulativa activada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia directa es la cuantización Q4_K_M estándar del mismo modelo base, con la que se compara en perplejidad:

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ROCm-FP4 Q4_0) | 460,7 M según safetensors (nombre indica 27B) | 131.072 | 5,21 | Apache 2.0 | GGUF en HF |
| Q4_K_M del mismo modelo base | No disponible | No disponible | 5,14 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre del repositorio indica 27B pero los safetensors del modelo base reportan 460,7 M de parámetros; es imprescindible verificar el tamaño real antes de dimensionar el hardware.
- Dependencia de hardware: el formato ROCm-FP4 y el motor Super Roc están diseñados para Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPUs o backends.
- Motor propietario/de nicho: Super Roc es un proyecto de un único autor; la madurez, soporte y continuidad no están garantizadas.
- Tool calling imperfecto: 7/8 llamadas correctas implica un 12,5% de fallos; en producción requiere validación y reintentos.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido inventado, especialmente en dominios especializados.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Contexto: aunque se cargan 131.072 tokens, el rendimiento de generación cae a 26,55 tokens/s con contexto corto frente a 67,18 con contexto de 8K, lo que sugiere un comportamiento no lineal que conviene medir en el caso de uso concreto.
- Licencia: Apache 2.0 permite uso comercial, pero las licencias de los componentes del merge original deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
