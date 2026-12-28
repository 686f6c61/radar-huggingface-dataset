# botdevhq/Muse-Glimmer-1.5-30B-MLX-16GB

## Resumen

Muse Glimmer 1.5 30B MLX 16GB es una conversión a formato MLX del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por botdevhq el 28 de diciembre de 2026. Está pensada para ejecutar el modelo en Macs con Apple Silicon y 16 GB de memoria unificada, mediante cuantización de 4 bits de los pesos de texto. El problema que resuelve es hacer viable un modelo de 30 000 millones de parámetros en equipos de consumo de Apple, donde la memoria unificada compartida entre CPU y GPU es el cuello de botella.

La model card indica que los pesos de texto ocupan 12,19 GiB y que esta descarga no incluye pesos de visión. Incluye además un "helper" opcional y compacto de 1,24 GiB (13,43 GiB en total), que sugiere unos pocos tokens por paso para que Glimmer los verifique, una forma de decodificación especulativa con un borrador pequeño. El repositorio ocupa 14,4 GB.

La ficha es relevante para desarrolladores que quieran evaluar el modelo en herramientas de MLX antes de adoptarlo: la cuantización conserva el 98,0 % de la fidelidad respecto al modelo sin comprimir según la métrica propia del autor, y el modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible); conversión MLX con cuantización de 4 bits |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 65 536 tokens (64K), probado por el autor con cero swap en un Mac de 64 GB |
| Tipos de cuantizacion | 4-bit (MLX); cuantización adicional por el "helper" compacto opcional |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento: no se conoce el número de tokens usados, la composición del dataset ni si hubo etapas de RLHF o DPO. Lo que sí se documenta es el proceso de conversión: el autor transformó los pesos de texto de meta-models/Muse-Glimmer-1.5-30B al formato de MLX para Apple Silicon y los almacenó cuantizados a 4 bits. Esta variante es solo de texto, sin los pesos de visión del modelo original.

La innovación destacable de este paquete es el helper compacto opcional, que implementa decodificación especulativa: propone unos pocos tokens cada vez y el modelo principal verifica cada sugerencia. La ganancia depende de la tasa de aceptación. El autor midió, con el helper activado en un M4 Pro de 64 GB, subidas de 14,4 a 28,4 tok/s en un prompt de código Python y de 14,2 a 66,8 tok/s en un prompt corto de configuración JSON. La fidelidad de la cuantización se midió sobre 70 textos de 10 temáticas, 79 563 posiciones y 202 048 opciones de token, con un resultado del 98,0 % respecto a la versión sin pérdidas.

## Capacidades

- Generación de texto y conversación: el modelo está etiquetado como text-generation y conversational.
- Programación: el autor lo evalúa con prompts de código Python, por lo que se espera capacidad razonable de generación de código, aunque no hay benchmarks formales.
- Recuperación en contexto largo: en una prueba de "cinco agujas" (five-needle) con 59,7K tokens recuperó 5 de 5 agujas.
- Razonamiento multi-turno: medido en una sesión local de programación de nueve turnos a 64K de contexto.
- Visión: no soportada en esta descarga, que excluye explícitamente los pesos de visión.
- Tool calling y function calling: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (idiomas no indicados).
- Modo de razonamiento explícito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Asistencia de programación local en Mac: el modelo se puede ejecutar en un M4 Pro con MLX para tareas como autocompletado, explicación de código o corrección de errores; el autor midió 14,4 tok/s base y 28,4 tok/s con helper en un prompt de Python.
- Conversaciones largas con documentos extensos: la ventana de 65 536 tokens y la recuperación 5/5 en navegación en contexto permiten analizar manuales técnicos, contratos o repositorios completos sin recortar el texto.
- Procesamiento de configuraciones o JSON: con el helper, el autor midió 66,8 tok/s en un prompt de configuración JSON corto, adecuado para generar o validar ficheros de configuración repetitivos.
- Prototipado offline en portátiles Apple Silicon: permite probar flujos de texto interactivos sin depender de la nube, con una huella de 12,19 GiB de pesos en memoria unificada.
- Sesiones de chat multi-turno mantenidas: la prueba de nueve turnos a 64K con 13,3 tok/s y cero swap demuestra viabilidad para sesiones prolongadas en equipos con memoria suficiente.
- Evaluación de calidad de cuantización: útil para investigadores que quieran medir el impacto de la cuantización de 4 bits frente al modelo original conservando el 98,0 % de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. Únicamente hay mediciones de velocidad y memoria realizadas por el autor en un Mac M4 Pro de 64 GB:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Prompt corto de Python | Base, sin helper | 14,4 tok/s |
| Lectura de prompt de 4K tokens | Mediana de 3 ejecuciones | 170,7 tok/s aproximadamente (173,0 / 168,9 / 165,3 tok/s); 12,26 GiB GPU |
| Sesion de codigo de 9 turnos a 64K | Sin helper | 13,3 tok/s de media, pico 13,29 GiB wired extra (12,48 GiB GPU), cero swap |
| Prompt de 59,7K con 5 agujas | Con helper | Lectura 131,8 tok/s, recuperacion 5/5, escritura 32,6 tok/s (replica 30,2 tok/s, cache 99,92 %), TTFT 1,12 s, 13,87 GiB GPU, 15,25 GiB wired extra |
| Prompt corto de Python | Con helper | 28,4 tok/s (frente a 14,4 base) |
| Prompt corto JSON | Con helper | 66,8 tok/s (frente a 14,2 base) |
| Fidelidad de cuantizacion | 70 textos, 79 563 posiciones | 98,0 % respecto a sin pérdidas |

## Requisitos de hardware

- VRAM o memoria unificada: los pesos de texto ocupan 12,19 GiB; con el helper, 13,43 GiB en carpeta. El pico adicional de memoria wired medido a 64K sin helper fue de 13,29 GiB (12,48 GiB GPU); con helper a 59,7K, 15,25 GiB wired extra y 13,87 GiB GPU.
- Macs de 16 GB: macOS limita por defecto la GPU a unos 12 GiB, por lo que puede ser necesario subir ese límite o reducir la ventana de contexto. El autor indica que no ha confirmado el ajuste en un Mac físico de 16 GB.
- Hardware recomendado: Apple Silicon; las pruebas se hicieron en un M4 Pro de 64 GB. En GPUs NVIDIA no aplica este formato (requiere MLX o conversión).
- Despliegue: librería MLX y la herramienta botdev (`botdev run`, eligiendo Muse Glimmer 1.5 30B for 16 GB). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,4 tok/s base y hasta 66,8 tok/s con helper según el prompt; TTFT de 1,12 s en un prompt de 59,7K con caché caliente.
- Recomendación operativa: cerrar aplicaciones de uso intensivo de memoria antes de iniciarlo y usar el contexto sugerido por la aplicación.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar el modelo con alternativas concretas. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B MLX 16GB | 30B (no verificado) | 64K | MLX safetensors 4-bit | Apache 2.0 | Solo texto; helper especulativo opcional |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B (no verificado) | No disponible | No disponible | Apache 2.0 según la card | Incluye pesos de visión; requiere más memoria |

Otras alternativas comparables: no disponibles en la información.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluación de sesgos en la información proporcionada.
- Alucinación: riesgo estándar de los modelos generativos; no hay estudios de fiabilidad publicados para esta variante. La prueba de cinco agujas (5/5) sugiere buena fidelidad en contexto largo, pero es una muestra única.
- Restricciones de licencia: Apache 2.0, pero el autor indica que hay que conservar la licencia original y el fichero `USAGE_POLICY.md` junto con los pesos.
- Ausencia de visión: esta descarga excluye los pesos de visión del modelo original; las tareas multimodales no son posibles.
- Ajuste en 16 GB no confirmado: el autor no ha verificado que el modelo quepa en un Mac físico de 16 GB; el límite por defecto de GPU en macOS (unos 12 GiB) puede impedirlo sin subir el límite o reducir el contexto.
- Cuantización con pérdidas: aunque se reporta un 98,0 % de fidelidad, no es un modelo sin pérdidas; conviene probar con código propio antes de usarlo en producción.
- Rendimiento dependiente del helper: las velocidades altas con helper (28,4 y 66,8 tok/s) dependen de la tasa de aceptación de sugerencias y no se garantizan en otros prompts.
- Formato exclusivo de Apple Silicon: el uso en GPUs NVIDIA u otros entornos exige convertir los pesos.
- Idiomas: no disponibles; no se puede asumir un buen rendimiento multilingüe.
- Tool calling y function calling: no documentados; no apto para pipelines de agentes sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Muse-Glimmer-1.5-30B-MLX-16GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de instalación para Mac: https://bot.dev/local
