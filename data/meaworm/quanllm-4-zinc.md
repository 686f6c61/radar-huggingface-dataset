# meaworm/QuanLLM-4-Zinc

## Resumen

QuanLLM-4-Zinc es un modelo de lenguaje especializado en ingeniería de software, desarrollado por el equipo QuanLLM (publicado bajo el identificador `meaworm`) como un fine-tuning por LoRA supervisado de Qwen/Qwen3.8-27B. El modelo se ha entrenado sobre 693 trayectorias reales de issues de GitHub extraídas de SWE-bench Pro (splits default y hard) con el objetivo de leer un issue, navegar por un repositorio, localizar el problema y generar un parche de código. El adaptador LoRA se ha fusionado con los pesos base, por lo que se distribuye como un checkpoint multimodal bf16 estándar servible directamente por los stacks de inferencia habituales.

La arquitectura es un LM híbrido de atención lineal/completa de 64 capas con GQA (24 cabezas Q / 4 KV) y un codificador de visión nativo, con 26.895.998.464 parámetros reales según safetensors (27,78B reportados por el autor, incluyendo torre de visión y módulo MTP). Soporta hasta 262.144 posiciones de contexto, aunque se sirve y evalúa a 131.072 tokens, lo que permite introducir repositorios de escala real en una sola ventana.

Zinc se posiciona como el modelo "de trabajo diario" de la familia QuanLLM, con el flagship QuanLLM-4-Silicon (codificación agéntica con RL verificado por tests) en hoja de ruta. La evaluación publicada es todavía preliminar (20 muestras) y el propio autor lo declara no listo para producción, pero confirma la dirección del entrenamiento con una mejora de 1,65× en similitud de parche respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM híbrido de atención lineal/completa, 64 capas, GQA (24 Q / 4 KV heads), codificador de visión nativo, módulo MTP |
| Parametros totales | 26.895.998.464 (26,9B) según safetensors; 27,78B reportados (25,23B no-embedding, incluye torre de visión y MTP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones máximas; servido y evaluado a 131.072 |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el entrenamiento cubre código en Go, Python, JavaScript y TypeScript; idioma natural no especificado) |
| Licencia | apache-2.0 (misma que el modelo base) |
| Formato de pesos | safetensors bf16, ~55,6 GB (12 shards de lenguaje + visión + MTP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer híbrido que combina capas de atención lineal con capas de atención completa (64 capas en total) y utiliza Grouped Query Attention con 24 cabezas de consulta y 4 de clave/valor. Incorpora además un codificador de visión nativo para entradas de imagen y vídeo, y un módulo MTP (multi-token prediction) que habilita decodificación especulativa en despliegues con vLLM.

El entrenamiento consiste en un SFT con LoRA de rango 128, alpha 256 y dropout 0,05, fusionado posteriormente en los pesos base. Los datos son 693 trayectorias reales de issues de SWE-bench Pro (642 del split default y 51 del hard), con distribución por lenguaje: Go 276, Python 257, JavaScript 155 y TypeScript 5. La configuración fue de longitud de secuencia 4096, learning rate 2e-5 y 1 época (174 pasos). No se documenta RLHF ni DPO en esta etapa; el autor reserva el RL verificado por tests para el modelo flagship de la familia.

## Capacidades

- Generación de parches de código a partir de la descripción de un issue y el contexto del repositorio.
- Navegación y localización de problemas en bases de código de gran tamaño gracias a la ventana de 128K tokens en servicio.
- Razonamiento multi-paso orientado a tareas de ingeniería de software (lectura de issue, inspección de ficheros, propuesta de cambio).
- Soporte multimodal nativo: imágenes y vídeo (capturas de errores, reproducciones grabadas).
- Cobertura de lenguajes de programación entrenados: Go, Python, JavaScript y TypeScript (este último con representación mínima, n=5).
- Decodificación especulativa mediante módulo MTP en despliegues con vLLM.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documentan capacidades multilingües de lenguaje natural ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Resolución automática de issues en repositorios: dado el texto del issue y los ficheros relevantes, el modelo localiza el problema y genera un parche candidato; la ventana de 128K permite incluir contexto amplio del repositorio sin fragmentar.
- Asistente de revisión de código en CI/CD: integrado como paso previo a la revisión humana, propone cambios sobre fallos detectados por tests y permite filtrar parches antes de aplicar.
- Ingeniería de software asistida en Python y Go: son los lenguajes con mayor volumen de entrenamiento (257 y 276 trayectorias respectivamente), por lo que son los escenarios con mejor cobertura esperada.
- Análisis de capturas de error y reproducciones: gracias al codificador de visión nativo, puede recibir una captura de pantalla de un fallo o un vídeo de reproducción y usarlos como contexto para el diagnóstico.
- Migración y refactorización guiada por issues: el modelo puede leer una tarea de refactor descrita en un issue y proponer cambios acotados sobre ficheros concretos del repositorio.
- Prototipado de agentes de codificación: al ser un checkpoint bf16 estándar servible con vLLM y con MTP para decodificación especulativa, sirve como base para construir pipelines agénticos internos antes de migrar al flagship Silicon.
- Soporte a equipos de JavaScript con reservas: cubierto con 155 trayectorias, útil para tareas acotadas, aunque con menor fiabilidad esperada que Python y Go.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 20 muestras de SWE-bench Pro con métrica de similitud de parche:

| Modelo | avg_similarity | vs Base |
|---|---|---|
| Qwen3.8-27B (base) | 0,0448 | — |
| QuanLLM-4-Zinc | 0,0740 | 1,65× |

El propio autor advierte que el conjunto de evaluación es pequeño (20 muestras) y que los resultados confirman la dirección del entrenamiento pero no acreditan madurez para producción. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de resolución efectiva de SWE-bench en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 55-60 GB solo para pesos, más overhead de KV cache; con contexto de 128K el consumo de KV cache es significativo y conviene planificar GPUs de 80 GB o múltiples GPUs.
- GPU recomendadas: A100 80GB, H100 80GB, L40S/L20 con suficiente memoria; el autor documenta el servicio en una única L20 con MTP activado.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en bf16; se requeriría cuantización (no documentada oficialmente) para acercarse a ese rango.
- Opciones de despliegue: vLLM con `--max-model-len 131072` y `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`; también es cargable con Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa con MTP está pensada para mejorar el throughput en vLLM, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuanLLM-4-Zinc | 26,9B (safetensors) | 262.144 (servido a 131.072) | SFT LoRA sobre SWE-bench Pro, multimodal | apache-2.0 | Hugging Face, 67 descargas |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible en la información | LM generalista multimodal | apache-2.0 | Hugging Face |
| QuanLLM-4-Silicon | no disponible | no disponible | Codificación agéntica con RL verificado por tests (en hoja de ruta) | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas de codificación en la información proporcionada.

## Limitaciones y advertencias

- Evaluación preliminar: solo 20 muestras en SWE-bench Pro; el autor declara explícitamente que el modelo no está listo para producción.
- Desequilibrio por lenguaje: TypeScript está infrarrepresentado (n=5), por lo que el rendimiento será irregular; JavaScript (155) y Python/Go (257/276) tienen cobertura más sólida.
- Riesgo de parches incorrectos: la métrica es similitud de parche, no resolución verificada por tests; es imprescindible validar cualquier cambio con la suite de tests real antes de aplicarlo.
- Riesgo de alucinación en referencias a ficheros, funciones o APIs que no existan en el repositorio, especialmente con contextos largos.
- Sesgos conocidos: no documentados por el autor; al derivar de SWE-bench Pro, hereda los sesgos de selección de ese dataset.
- Restricciones de licencia: pesos bajo apache-2.0 (igual que el base), pero los datos de entrenamiento provienen de SWE-bench Pro (ScaleAI) y exigen atribución a los autores del dataset al redistribuir o reportar resultados.
- Idiomas de lenguaje natural: no documentados; no se garantiza un comportamiento multilingüe fuera del inglés técnico habitual en issues de GitHub.
- Sin soporte documentado de tool calling ni function calling, lo que limita su uso directo en pipelines agénticos que dependan de esas interfaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meaworm/QuanLLM-4-Zinc
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- DOI asociado: 10.57967/hf/12168
- SWE-bench Pro (ScaleAI): no disponible enlace directo en la información proporcionada
