# ahmedihamdy/Qwen4-35B-A3B-Unsloth-4bit-MLX-ANE-vision-DFLASH2

## Resumen

Qwen4-35B-A3B-Unsloth-4bit-MLX-ANE-vision-DFLASH2 es un empaquetado híbrido para Apple Silicon publicado por el usuario ahmedihamdy, no un entrenamiento original. Combina tres piezas existentes: el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con torre de visión), la cuantización dinámica mixta de 4 bits en MLX de Unsloth y el especulador DFlash2 de Red Hat AI. Su propósito es ejecutar el modelo completo repartiendo la carga entre tres recursos del Mac: el Apple Neural Engine para la torre de visión, la GPU vía MLX Metal para el decodificador y el SSD NVMe para la tabla de embeddings n-gram y expertos en frío.

La propuesta técnica es un ejemplo de inferencia híbrida por capas: el modelo tiene 40 capas MoE y una tabla de embeddings por capa de aproximadamente 11,52 GB (11.520.258.048 bytes) que se mantiene en SSD y se consulta bajo demanda, mientras que la torre de visión (27 bloques ViT, hidden=1152, 16 cabezas) se reempaqueta como programa Core ML para ejecutarse íntegramente en el ANE. El autor reporta 89,8 tok/s en codificación con 5K de contexto en un M5 Pro de 48 GB a temperatura 1.0, y un techo de memoria activa de 22,62 GB.

Es relevante para desarrolladores que necesiten ejecutar modelos MoE multimodales de gran tamaño en portátiles Apple sin GPU dedicada, con la ventaja de que el modelo base Qwen4-35B-A3B y los componentes derivados están bajo Apache 2.0. El repositorio ocupa 35,9 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas) con torre de vision ViT de 27 bloques; ejecución híbrida ANE + GPU MLX Metal + SSD NVMe |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | Cuantización dinámica mixta de 4 bits de Unsloth: 8 bits (group_size=64) en `lm_head`, proyecciones de atención y expertos compartidos; 5 bits (group_size=64) en `switch_mlp.down_proj`; 4 bits (group_size=64) en `gate_proj`/`up_proj` enrutados |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y `.mlpackage` Core ML para la torre de visión |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE de 40 capas con 35B de parámetros totales y 3B activos, más una torre de visión de 27 bloques ViT (hidden=1152, 16 cabezas, canales intermedios alineados a 64 de 4.304 a 4.352, fusión espacial 2x2 a 2.048 canales de salida). Sobre esa base, este repositorio aplica tres transformaciones. Primero, la cuantización dinámica mixta de Unsloth en MLX, que asigna precisiones distintas por tipo de tensor para evitar bucles de razonamiento en modo thinking. Segundo, el especulador DFlash2 de Red Hat AI (5 capas, 16Q/2KV, head_dim=256, taps `hc_mix` pre-capa en `[0, 3, 28, 35, 39]`, sliding_window=2048), pre-empaquetado de 0,82 GB en BF16 a 0,40 GB en 4 bits afín, que construye un árbol de borrador de 15 nodos para decodificación especulativa verificada contra la distribución del objetivo. Tercero, el reempaquetado de la torre de visión como programa MIL multifunción de Core ML con atención `QueryTiled(512)` y contracciones partidas de 2.048, compilado por el runtime para el chip concreto del usuario.

La model card no proporciona detalles del dataset de entrenamiento, número de tokens, composición ni si el modelo base usó RLHF o DPO; esa información no está disponible en los datos suministrados. Tampoco se documenta si hubo ajuste fino adicional más allá de la cuantización y el empaquetado.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo de pensamiento extenso (etiquetas think), soportado por la cuantización de 8 bits en `lm_head` y proyecciones compartidas.
- Generación de código, con rendimiento medido en tareas de codificación de 5K y código corto.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante la torre ViT ejecutada en el ANE, con coincidencia coseno reportada de 0,9905 a 0,9991 respecto a la ejecución en GPU por cubeta de tamaño (256 a 4096).
- Decodificación especulativa con árbol de borrador DFlash2 de 15 nodos y verificación en una pasada Metal.
- Capacidades conversacionales de múltiples turnos con contexto declarado de hasta 1M tokens.
- Inferencia híbrida que libera la memoria de visión ANE tras cada turno (0 MB en reposo).

No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni otras capacidades especiales.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en editores o CLI para completar y revisar código con contexto largo, aprovechando los 1M tokens y las velocidades reportadas (89,8 tok/s en codificación de 5K, 91,7 tok/s en código corto en M5 Pro a temperatura 1.0).
- Análisis de capturas y fotografías: la torre de visión en ANE procesa imágenes con latencia en cubetas de 263–857 ms sin consumir RAM de GPU, adecuado para flujos de privacidad local donde no se envían imágenes a la nube.
- Preguntas y respuestas sobre documentación extensa: el contexto de 1M tokens permite cargar manuales o repositorios completos en una sola ventana.
- Conversaciones multipropósito privadas: el empaquetado forma parte de Astronomical, un estudio de IA local, lo que encaja con escenarios de asistente personal sin salida de datos.
- Búsqueda y extracción de información multimodal: combinar el n-gram studio del runtime para enseñar hechos de dominio con la capacidad de visión para extraer datos de capturas.
- Ejecución en Mac de 16 GB o 24 GB: mediante el streaming de expertos desde SSD, el modelo puede correr con un suelo de 5,19 GB de memoria, sirviendo como banco de pruebas de modelos MoE grandes en hardware de gama portátil.
- Evaluación de técnicas de inferencia especulativa: el repositorio sirve como referencia práctica para probar árboles de borrador DFlash2 con verificación exacta frente al modelo objetivo.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M5 Pro (48 GB, temperatura 1.0):

| Benchmark | Resultado |
|---|---|
| Velocidad en codificación con 5K de contexto | 89,8 tok/s (+9,8% frente a `oQ4e`) |
| Velocidad en código corto | 91,7 tok/s |
| Coincidencia coseno de visión ANE frente a GPU | 0,9905–0,9991 (cubetas 256–4096), `off_ane = 0` |
| Memoria de GPU liberada por visión | 893 MB (0,83 GB) |
| Memoria activa en modelo completo | ~20,6 GB (techo 22,62 GB) |
| Suelo de memoria con streaming | 5,19 GB |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base ni para este empaquetado.

## Requisitos de hardware

- Equipo Apple Silicon con macOS; el repositorio está orientado a chips M1–M5 según la model card.
- Memoria unificada recomendada de 32 GB o más para la ejecución completa (~20,6 GB activos, techo 22,62 GB); en modelos de 16 GB y 24 GB se activa el streaming desde SSD con un suelo de 5,19 GB.
- Los 10,73 GB de la tabla de embeddings n-gram en SSD y los 0,40 GB del especulador DFlash2 se cargan aparte del límite de memoria unificada.
- El repositorio pesa 35,9 GB.
- Despliegue: stack MLX (`library_name: mlx`) y Core ML para la torre de visión; el runtime de referencia es Astronomical (aplicación macOS con GitHub público y documentación de API local). No hay datos sobre soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia de visión: 263–857 ms para carga de cubetas en caliente, según el autor.
- Throughput: 89,8–91,7 tok/s en M5 Pro de 48 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este empaquetado | 35B totales, 3B activos (nombre) | 1M | Apache 2.0 | Hugging Face, 0 descargas | Híbrido ANE + GPU + SSD |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (nombre) | no disponible en los datos | Apache 2.0 | Repositorio oficial del modelo base | Sin cuantización ni empaquetado Apple |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B totales, 3B activos (nombre) | no disponible en los datos | Apache 2.0 | Repositorio de Unsloth | Cuantización MLX de 4 bits sin visión ANE ni DFlash2 |
| RedHatAI/Qwen4-35B-A3B-speculator.dflash2 | Especificador de 5 capas | sliding_window=2048 | Apache 2.0 | Repositorio de Red Hat AI | Solo el especulador, no un modelo completo |

Otras alternativas comparables de la misma categoría (ejecución MoE multimodal en Apple Silicon) no están disponibles en los datos suministrados.

## Limitaciones y advertencias

- Es un empaquetado comunitario no oficial, no una publicación de Qwen, Unsloth ni Red Hat AI; el autor pide conservar la atribución a los proyectos originales.
- No hay descargas ni valoraciones registradas; el empaquetado no ha sido validado por terceros.
- La ventana de 1M tokens es una afirmación de la model card sin medición de degradación de calidad a contextos largos.
- Los idiomas documentados son solo inglés y chino; no hay evidencia de rendimiento en castellano.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad de los tres componentes originales.
- El empaquetado depende de un runtime específico (Astronomical) para las optimizaciones ANE y de streaming SSD; sin él, las ventajas de memoria y velocidad no se aplican.
- No se documentan niveles de alucinación, sesgos ni evaluaciones de seguridad.
- Los benchmarks reportados corresponden a un único equipo (M5 Pro, 48 GB); el rendimiento en equipos inferiores no está cuantificado.
- Riesgo de alucinación típico de modelos generativos; se recomienda validación en flujos de producción.
- La disponibilidad futura de las optimizaciones depende de la evolución del runtime (`v1.1` y `v1.2` anunciadas).

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Qwen4-35B-A3B-Unsloth-4bit-MLX-ANE-vision-DFLASH2
- Web del proyecto Astronomical: https://getastronomical.com/
- Repositorio GitHub: https://github.com/aosama/astronomical
- Última release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de API local: https://getastronomical.com/local-api.html
- Discord: https://discord.gg/E8a5qmhRhr
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia según model card)
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit (referencia según model card)
- Especulador Red Hat AI: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2 (referencia según model card)
