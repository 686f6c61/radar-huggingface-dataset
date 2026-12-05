# kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-SuperRoc-GGUF es una cuantización GGUF del modelo ccore/Qwen3.5-4B-3D-Coder, publicada por el usuario kingjones777. Se trata de un artefacto de despliegue más que de un modelo entrenado desde cero: el autor toma los pesos del modelo base de 4.205.751.296 parámetros y los convierte a un formato GGUF con cuantización Q4_0 combinada con los formatos ROCm-FP4 (rocmfp4), optimizados para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151).

La relevancia del artefacto es fundamentalmente práctica: demuestra que un modelo de 4B puede servirse en un APU con memoria unificada de 128 GB con una ventana de contexto cargada de 131.072 tokens y velocidades de generación en torno a 60-68 tokens por segundo, sin GPU dedicada. El autor reporta una perplejidad de 10,80 sobre un documento técnico en inglés de 11.000 tokens con contexto 4096, prácticamente idéntica a la del Q4_K_M estándar del mismo modelo (10,78), lo que sugiere que la cuantización ROCm-FP4 no degrada la calidad de forma apreciable en esa medición.

El modelo está pensado para usarse con Super Roc, un motor de inferencia local del mismo autor orientado a Strix Halo, y también es compatible con Lemonade. La licencia es Apache 2.0 y el repositorio ocupa 2,4 GB. No se dispone de información sobre el proceso de entrenamiento del modelo base ni sobre sus datos de preentrenamiento o ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B-3D-Coder; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens cargados en la medicion del autor; contexto de entrenamiento del modelo base no disponible |
| Tipos de cuantizacion | Q4_0 combinada con ROCm-FP4 (archivo Q4_0-ROCmFP4-FAST-imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 2,43 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ccore/Qwen3.5-4B-3D-Coder: la model card del artefacto cuantizado no describe si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni detalla la composición del dataset de entrenamiento, el número de tokens vistos o si hubo fases de RLHF o DPO. El nombre sugiere una variante de la familia Qwen3.5 orientada a código ("Coder") con 4B de parámetros, pero esto no está confirmado en la documentación disponible.

La innovación técnica documentada se sitúa en el plano de la cuantización y el despliegue, no del entrenamiento. El autor aplica los formatos ROCm-FP4 desarrollados por el equipo ROCmFPX (Carlo Pasquale y colaboradores) sobre una base Q4_0 con imatrix, generando un archivo que aprovecha las instrucciones FP4 de las GPU integradas AMD gfx1151. El motor Super Roc, construido sobre llama.cpp/ggml (MIT), carga el archivo en 4 segundos y gestiona caché de prompt (6.962 de 6.986 tokens reutilizados en el segundo turno de una conversación). El autor agradece explícitamente el trabajo previo de ROCmFPX y de Donato Capitella en la creación de builds para Strix Halo.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de caché de prompt para reutilizar contexto entre turnos.
- Generación de código: el autor mide 68,2 tokens/s de media en dos prompts de código, lo que indica uso previsto para tareas de programación.
- Modo thinking opcional: desactivado por defecto en el comando de ejemplo (`--think off`), activable por petición mediante `chat_template_kwargs.enable_thinking`. La model card no detalla el formato interno de las etiquetas think.
- Tool calling / function calling: el autor reporta 7/8 llamadas correctas en modo requerido y 7/8 en modo automático, lo que indica soporte funcional aunque no perfecto.
- Razonamiento multi-paso y uso como agente: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles; no se especifican idiomas soportados.
- Capacidades de visión o audio: no disponibles; no se mencionan en la model card.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles con OpenAI, aunque no se detalla.

## Casos de uso

- Asistente de código en estación de trabajo local: el modelo se ejecuta en un APU Strix Halo con 128 GB de memoria unificada, sin GPU dedicada, generando código a 68,2 tokens/s. Adecuado para desarrolladores que quieren un copiloto de programación sin enviar código a la nube.
- Servidor de desarrollo con contexto largo: con 131.072 tokens de contexto cargados, puede procesar repositorios completos o documentación extensa en una sola sesión, reutilizando la caché de prompt (6.962 de 6.986 tokens en el segundo turno) para abaratar conversaciones multi-turno.
- Automatización de tareas con tool calling: los 7/8 aciertos en llamadas a funciones permiten integrarlo en flujos que consultan APIs, ejecutan comandos o leen archivos, aceptando que aproximadamente una de cada ocho llamadas puede fallar y requiere validación.
- Chat técnico sobre documentación interna: la perplejidad de 10,80 sobre un documento técnico en inglés de 11.000 tokens sugiere un comportamiento razonable en preguntas y respuestas sobre manuales, aunque la evaluación es limitada a una única métrica.
- Prototipado rápido en hardware de consumo: el archivo de 2,43 GB y la carga en 4 segundos permiten iterar sobre prompts y plantillas de chat sin infraestructura cloud.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir de la máquina, como auditorías internas o análisis de código propietario.
- Integración vía Lemonade: los comandos documentados (`lemonade pull`, `lemonade chat`) permiten incorporar el modelo a un stack de inferencia local ya existente con configuración mínima.

## Benchmarks y rendimiento

El autor solo publica perplejidad y métricas de rendimiento del motor, no resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 10,80 |
| Perplejidad del Q4_K_M estándar del mismo modelo | 10,78 |
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 3.311,6 |
| Prompt tok/s (p8k) | 3.387,5 |
| Generación tok/s (p1k) | 67,22 |
| Generación tok/s (p8k) | 59,35 |
| Generación de código tok/s | 68,2 (media de 2 prompts) |
| Tool calls (requerido / automático) | 7/8 / 7/8 |
| Caché de prompt, turno 2 (tokens cacheados / prompt) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificación especulativa) | desactivado |

Medición realizada el 2026-11-23 en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0 (release candidate), una petición a la vez. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 2,43 GB; en un APU con memoria unificada se reserva parte de los 128 GB del sistema, y el autor carga 131.072 tokens de contexto, lo que incrementa el consumo de KV cache más allá del tamaño del archivo.
- GPU objetivo: AMD Strix Halo, concretamente Ryzen AI Max+ 395 con gráficos gfx1151. La cuantización ROCm-FP4 está diseñada para las instrucciones FP4 de esta arquitectura.
- GPU de consumo: el tamaño de 2,43 GB permitiría en principio ejecutarlo en GPUs consumer con 4-8 GB de VRAM mediante llama.cpp, pero la cuantización ROCm-FP4 y el motor Super Roc están optimizados para Strix Halo; no se documenta su funcionamiento en NVIDIA u otras AMD.
- Opciones de despliegue: Super Roc (motor propio del autor, basado en llama.cpp/ggml), Lemonade (con `llamacpp.rocm_bin` apuntando a los binarios de Super Roc) y, presumiblemente, llama.cpp estándar para el formato GGUF, aunque no se confirma en la model card.
- Latencia y throughput medidos: 3.311-3.387 tokens/s de prompt, 59-68 tokens/s de generación, carga en 4 s, con una sola petición concurrente. No se documenta rendimiento con concurrencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a características verificables del artefacto.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-SuperRoc-GGUF (este) | 4,2B | 131.072 cargados en la medición | GGUF Q4_0-ROCmFP4 | Apache 2.0 | Optimizado para Strix Halo y Super Roc |
| ccore/Qwen3.5-4B-3D-Coder (base) | 4,2B | no disponible | safetensors (presumiblemente) | no disponible | Modelo original sin cuantizar |
| Q4_K_M estándar del mismo modelo | 4,2B | no disponible | GGUF Q4_K_M | Apache 2.0 (presumiblemente) | Perplejidad 10,78 frente a 10,80 del artefacto ROCm-FP4 |

No se han identificado en la información disponible otros modelos de 4B comparables con datos de rendimiento publicados.

## Limitaciones y advertencias

- Artefacto de cuantización, no modelo original: cualquier limitación del modelo base (sesgos, alucinaciones, calidad en dominios concretos) se hereda y no está documentada en esta ficha.
- Evaluación muy limitada: la única métrica de calidad publicada es una perplejidad sobre un documento técnico en inglés de 11.000 tokens; no hay benchmarks de razonamiento, código o matemáticas que permitan estimar el rendimiento real.
- Tool calling imperfecto: 7/8 aciertos en ambas modalidades implica que aproximadamente el 12,5% de las llamadas pueden fallar; en producción se requiere validación y reintentos.
- Dependencia de hardware específico: la cuantización ROCm-FP4 y el motor Super Roc están orientados a Strix Halo (gfx1151); no se documenta compatibilidad con NVIDIA, otras AMD ni GPUs de escritorio convencionales.
- Idiomas no especificados: no se declaran idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el modelo base ni sobre la cuantización; conviene verificar la licencia del modelo original ccore/Qwen3.5-4B-3D-Coder, que no se detalla.
- Sin garantías de producción: las mediciones se hicieron con una sola petición concurrente y sobre una release candidate del motor (Super Roc 0.20.0); no hay datos de concurrencia, latencia bajo carga ni estabilidad a largo plazo.
- Fecha de creación futura (2026-11-23): el repositorio y las mediciones están fechados en el futuro respecto a la fecha habitual de consulta, lo que conviene tener en cuenta al evaluar su vigencia.
- Sin likes ni comunidad: 206 descargas y 0 likes indican poca validación externa; no hay informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
