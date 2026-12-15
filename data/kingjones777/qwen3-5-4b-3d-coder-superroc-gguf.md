# kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-SuperRoc-GGUF es una cuantización en formato GGUF del modelo ccore/Qwen3.5-4B-3D-Coder, publicada por el usuario kingjones777. Se trata de una variante optimizada con el formato ROCm-FP4 y calibrada mediante imatrix, diseñada específicamente para ejecutarse en el motor de inferencia Super Roc sobre hardware Strix Halo (AMD Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es un Qwen3.5 de 4B de parámetros orientado a programación, con 4.205.751.296 parámetros totales según los metadatos del Hub.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de cuantizaciones específicas para aceleradores AMD integrados, un nicho históricamente desatendido frente a las optimizaciones para CUDA. El autor reporta velocidades de generación de 67,22 tok/s y procesamiento de prompt de 3311,6 tok/s en el hardware mencionado, con una perplejidad de 10,80 sobre un documento técnico en inglés de 11K tokens (contexto 4096), prácticamente idéntica a la del Q4_K_M estándar del mismo modelo (10,78). El contexto cargado alcanza 131.072 tokens.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados, siempre que se respeten las condiciones de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; arquitectura detallada no especificada en la información proporcionada) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto cargado según el autor) |
| Tipos de cuantización | Q4_0 con formato ROCm-FP4 (calibración imatrix) |
| Idiomas soportados | no disponibles (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único: Qwen3.5-4B-3D-Coder-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2,43 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ccore/Qwen3.5-4B-3D-Coder, más allá de su pertenencia a la familia Qwen3.5 y su orientación a tareas de programación ("3D-Coder"). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: el autor aplica el formato ROCm-FP4 (desarrollado por el equipo ROCmFPX) sobre una cuantización Q4_0, con calibración mediante imatrix y una variante etiquetada como "FAST". Esta cuantización está construida sobre el trabajo de llama.cpp/ggml (licencia MIT) y se distribuye como un único archivo GGUF de 2,43 GB con hash SHA-256 verificable.

La innovación técnica destacable de esta ficha no reside en el modelo base, sino en la cadena de herramientas de inferencia: el motor Super Roc (versión 0.20.0) está diseñado para Strix Halo y aprovecha los formatos ROCm-FP4 para obtener rendimiento en GPU integrada AMD. El autor reporta además soporte de caché de prompt (6962 de 6986 tokens en caché en el segundo turno) y la posibilidad de activar o desactivar el modo de razonamiento por petición mediante chat_template_kwargs.enable_thinking, con etiquetas think gestionadas por la plantilla de chat.

## Capacidades

- Generación de texto y código: el modelo está orientado a programación, con una velocidad de generación de código de 68,2 tok/s (media de dos prompts de código).
- Razonamiento con modo thinking: el modo de razonamiento se controla por petición mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Tool calling / function calling: el autor reporta 7/8 en llamadas a herramientas en modo requerido y 7/8 en modo automático.
- Conversaciones multi-turno: soportadas, con caché de prompt que reutiliza 6962 de 6986 tokens en el segundo turno.
- Contexto largo: hasta 131.072 tokens cargados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en equipos con Ryzen AI Max+ 395: el modelo puede ejecutarse íntegramente en local con Super Roc, ofreciendo 67,22 tok/s de generación y 3311,6 tok/s de procesamiento de prompt, lo que lo hace adecuado para autocompletado y generación de código interactiva sin depender de la nube.
- Integración en pipelines de CI/CD para revisión de código: con soporte de tool calling (7/8 en pruebas del autor) y contexto de hasta 131.072 tokens, puede analizar repositorios completos o diffs extensos y emitir llamadas a herramientas para consultar documentación o ejecutar linters.
- Chat multi-turno con contexto largo: la caché de prompt (6962/6986 tokens reutilizados en el segundo turno) permite mantener conversaciones largas con coste de reprocesamiento reducido, útil en asistentes técnicos de sesiones prolongadas.
- Agentes de razonamiento multi-paso: el modo thinking activable por petición permite alternar entre respuestas rápidas y razonamiento extendido según la complejidad de la tarea, adecuado para agentes que descomponen problemas en subtareas.
- Despliegue en entornos con restricciones de memoria: el archivo GGUF de 2,43 GB y la cuantización Q4_0 ROCm-FP4 permiten ejecutar el modelo en hardware con VRAM o memoria unificada limitada, como equipos Strix Halo de 128 GB.
- Evaluación comparativa de cuantizaciones: la perplejidad reportada (10,80 frente a 10,78 del Q4_K_M estándar) permite usar esta ficha como referencia para medir la pérdida de calidad introducida por ROCm-FP4 en tareas de código y documentos técnicos.
- Integración con Lemonade: el autor documenta comandos para configurar Lemonade con el binario ROCm de Super Roc y descargar/chatear con el modelo, facilitando su uso en flujos de trabajo de escritorio.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 10,80 |
| Perplejidad del Q4_K_M estándar del mismo modelo (referencia) | 10,78 |
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 3311,6 |
| Prompt tok/s (p8k) | 3387,5 |
| Generación tok/s (p1k) | 67,22 |
| Generación tok/s (p8k) | 59,35 |
| Generación de código tok/s | 68,2 (media de 2 prompts) |
| Tool calls (requerido / automático) | 7/8 / 7/8 |
| Caché de prompt turno 2 (en caché / tokens de prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificación especulativa) | desactivado |

Las mediciones se realizaron en un Ryzen AI Max+ 395 con 128 GB de memoria, con Super Roc 0.20.0 (release candidate), una petición a la vez, el 23 de noviembre de 2026. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo GGUF ocupa 2,43 GB; con overhead de contexto de 131.072 tokens y caché KV, se requiere memoria adicional no cuantificada en la información disponible. El autor probó con 128 GB de memoria unificada en Ryzen AI Max+ 395.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el hardware objetivo y probado. No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el formato ROCm-FP4 está orientado a GPU integrada AMD con ROCm; no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: Super Roc (motor propio del autor, comando `superroc serve`), Lemonade (con configuración de binario ROCm), y por extensión llama.cpp/ggml, sobre el que se construye Super Roc. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 67,22 tok/s de generación y 3311,6 tok/s de prompt en p1k; 59,35 tok/s de generación y 3387,5 tok/s de prompt en p8k; carga en 4 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-SuperRoc-GGUF (esta ficha) | 4.205.751.296 | 131.072 tokens | Perplejidad 10,80; 67,22 tok/s gen en Strix Halo | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-4B-3D-Coder (base, Q4_K_M estándar) | no disponible en la información | no disponible | Perplejidad 10,78 | no disponible en la información | Hugging Face (ccore) |
| Otras cuantizaciones ROCmFPX del mismo modelo | no disponible | no disponible | no disponible | Apache 2.0 (según la ficha) | Repositorios ROCmFPX |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos de 4B de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_0 con ROCm-FP4 introduce una pérdida de calidad mínima pero medible: la perplejidad aumenta de 10,78 (Q4_K_M) a 10,80 en el documento de referencia, lo que debe tenerse en cuenta en tareas sensibles a la precisión.
- El modelo está optimizado y probado exclusivamente en Strix Halo (gfx1151) con Super Roc; el rendimiento en otras GPU o motores no está verificado.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base; se recomienda evaluar el comportamiento multilingüe antes de usarlo en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución y las notas de licencia del modelo base y de las herramientas derivadas (llama.cpp/ggml, MIT; ROCmFPX).
- El modo thinking está desactivado por defecto en el comando de ejemplo; si se necesita razonamiento extendido, debe activarse por petición.
- El autor reporta 7/8 en tool calls, lo que implica una tasa de fallo no nula en llamadas a herramientas; en producción conviene implementar validación y reintentos.
- El modelo se distribuye como un único archivo GGUF con hash SHA-256; conviene verificar la integridad tras la descarga.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Repositorio ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale (ROCmFPX): https://github.com/charlie12345
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
