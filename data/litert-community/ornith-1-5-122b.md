# litert-community/Ornith-1.5-122B

## Resumen

Ornith-1.5-122B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Ornith (ornith-ai), orientado a programación y tareas de agente. Esta ficha corresponde a la conversión publicada por litert-community para LiteRT-LM, el runtime de Google AI Edge que permite ejecutar modelos en la GPU de equipos Apple con memoria unificada. El artefacto es una cuantización mixta int4 del modelo base original y se distribuye como un único archivo `.litertlm` de 68,0 GB.

El modelo resuelve el problema de ejecutar localmente un modelo de 122B parámetros en un Mac de 128 GB de memoria, sin compilación ni infraestructura adicional: un solo comando de `litert-lm` descarga y arranca el modelo. Su relevancia radica en que demuestra inferencia local de un MoE grande con razonamiento explícito (etiquetas think) a unos 40 tokens por segundo en un Apple M4 Max, algo poco habitual en modelos de esta escala.

La información disponible es la model card de la conversión LiteRT-LM; los detalles de arquitectura interna, datos de entrenamiento y benchmarks del modelo base no aparecen en la documentación proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); detalles internos no disponibles |
| Parametros totales | 122B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto; hasta 16.384 con `--max-num-tokens 16384`; el archivo admite hasta 32.749 tokens (original: 262.144) |
| Tipos de cuantizacion | Mixta int4 (archivo `Ornith-1.5-122B_mixed_int4_gpu_composite_v0210.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM (`.litertlm`), 68,0 GB |
| Memoria en ejecución | ~71 GB (unos 66 GB de pesos y hasta 6 GB adicionales) |
| Disco requerido | 135 GB (68,0 GB de archivo y 65,9 GB de caché en el primer arranque) |
| Runtime | LiteRT-LM 0.21.0 o superior, backend GPU |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-122B, un modelo MoE de 122B parámetros del equipo Ornith, descrito en la model card como un modelo de lenguaje para programación y trabajo de agente. La conversión de litert-community aplica una cuantización mixta int4 optimizada para ejecución en GPU y empaqueta los pesos en el formato `.litertlm` de LiteRT-LM. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones concretas de atención o decodificación.

La model card menciona que el modelo imprime primero su razonamiento (etiquetas think) y después la respuesta, lo que indica un modo de pensamiento explícito que consume tokens del mismo presupuesto de contexto que el prompt y la respuesta. El archivo incluye una temperatura de 1.0 por defecto, aunque los autores del modelo base recomiendan 0.6 con top-k 20 para programación precisa.

## Capacidades

- Generación de texto en modalidad solo texto (sin visión ni audio).
- Razonamiento con modo de pensamiento explícito: el modelo muestra su cadena de razonamiento antes de la respuesta, desactivable con `--thinking=false`.
- Generación de código: la model card lo describe como modelo para programación; las pruebas incluidas verifican funciones Python y preguntas de respuesta única.
- Tool calling / function calling: en las pruebas de la model card el modelo invocó una herramienta y utilizó su resultado.
- Conversaciones multi-turno con retención de información entre turnos (verificado hasta tres turnos y más de 4.096 tokens con contexto ampliado).
- Comprensión de textos largos: 7 de 7 aciertos en textos de 1.476 a 3.505 tokens y 3 de 3 en un texto de 10.105 tokens con contexto de 16.384.
- Capacidades multilingües: no disponible.
- Capacidades de agente multi-paso: no verificadas en la model card (el propio autor indica que no probó un programa de agente sobre el modelo).

## Casos de uso

- Asistente de programación local en Mac: ejecutar el modelo en un Apple M4 Max con 128 GB para autocompletar, explicar y generar código sin enviar datos a la nube, con unos 40 tokens/s de generación y 534-538 tokens/s de procesamiento de prompt.
- Automatización de tareas de agente con herramientas: el modelo soporta tool calling y puede invocar funciones externas (por ejemplo, guardar archivos o consultar APIs) e incorporar el resultado a su respuesta, integrándose en flujos de trabajo locales.
- Análisis de documentos largos: con `--max-num-tokens 16384` puede responder preguntas sobre textos de más de 10.000 tokens, adecuado para revisión de contratos, informes técnicos o documentación de repositorios.
- Revisión y depuración de código en pipelines de desarrollo: con temperatura 0.6 y top-k 20, el modelo puede generar parches y explicar errores en un entorno de desarrollo integrado local, manteniendo el código dentro de la máquina.
- Chat multi-turno con memoria de contexto: útil para sesiones de soporte técnico o tutoría donde el modelo debe recordar datos de turnos anteriores dentro de la ventana de 4.096 tokens (ampliable).
- Prototipado de investigación en IA local: permite estudiar el comportamiento de un MoE de 122B cuantizado a int4 en hardware de consumo de gama alta (Apple Silicon), con un coste de despliegue mínimo (un comando).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye mediciones de rendimiento de inferencia en un Apple M4 Max (40 núcleos GPU, 128 GB, macOS 27.0) con LiteRT-LM 0.21.0, prompt de 1.024 tokens y respuesta de 256 tokens:

| Contexto | Respuesta (tokens/s) | Prompt (tokens/s) |
|---:|---:|---:|
| 2.048 tokens | 39,93 | 537,9 |
| 16.384 tokens | 39,81 | 533,5 |

También se documentan pruebas cualitativas: 36 de 36 respuestas correctas en 12 preguntas cortas repetidas tres veces con los ajustes del archivo, y 12 de 12 con decodificación greedy.

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada; el modelo en ejecución ocupa unos 71 GB (66 GB de pesos y hasta 6 GB adicionales). No cabe en memoria de teléfono.
- Disco: 135 GB libres (68,0 GB de archivo más 65,9 GB de caché en el primer arranque; con contexto de 16.384, otra caché de 65,9 GB).
- GPU recomendada: Apple M4 Max con 40 núcleos GPU y 128 GB (único hardware verificado). No se han probado otros equipos ni Mac con menos memoria.
- GPU de consumo: no aplica; no se ha verificado en GPUs NVIDIA/AMD ni con el backend CPU (`--backend=cpu` no comprobado).
- Tiempo de arranque: 1-3 minutos la primera vez tras la descarga; hasta medio minuto en arranques posteriores.
- Despliegue: LiteRT-LM 0.21.0 mediante `uvx --from litert-lm==0.21.0 litert-lm run` o `pip install litert-lm==0.21.0` (Python 3.11 o superior). El servidor `litert-lm serve` no se ha verificado.
- Throughput: 39,93 tokens/s de generación y 537,9 tokens/s de prompt a contexto de 2.048; 39,81 y 533,5 a contexto de 16.384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B (LiteRT-LM, esta ficha) | 122B MoE | 4.096 por defecto; hasta 16.384 en LiteRT-LM; archivo hasta 32.749 | MIT | Hugging Face, formato `.litertlm` | Cuantización mixta int4; ~40 tokens/s en M4 Max |
| Qwen3.5-122B-A10B (LiteRT-LM) | 122B MoE, 10B activos | no disponible | no disponible | Hugging Face, formato LiteRT-LM | Mencionado en la model card como archivo de tamaño similar; arranque lento en una de tres pruebas con 44-46 GB ocupados |
| Ornith-1.5-122B (original) | 122B MoE | 262.144 | no disponible | Hugging Face (ornith-ai/Ornith-1.5-122B) | Modelo base sin cuantizar; contexto original completo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Contexto efectivo reducido: prompt, pensamiento y respuesta comparten 4.096 tokens por defecto, y los pensamientos de respuestas anteriores también cuentan. Al llenarse el contexto, la respuesta se corta sin error.
- El archivo solo admite hasta 32.749 tokens de contexto, frente a los 262.144 del modelo original.
- Limitación de hardware: requiere un Mac con 128 GB de memoria; no se ha verificado en otros equipos, versiones de macOS ni backend CPU.
- Problema conocido de LiteRT-LM 0.21.0: usar `--temperature`, `--top-p` o `--seed` sin `--top-k` fija top-k a 1 (decodificación greedy); hay que añadir `--top-k 20`.
- Las conversaciones clonadas con `clone()` comparten estado (issue #3165); se recomienda iniciar una conversación nueva.
- El token `<|endoftext|>` dentro de un prompt se interpreta como relleno y algunas partes del modelo lo ignoran.
- Descargas interrumpidas se reinician desde el principio; los restos quedan en `~/.litert-lm/downloading/`.
- En una prueba de copia literal de código, el modelo eliminó cuatro espacios de sangría por línea y lo indicó; puede no respetar formato exacto.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados: no disponibles; no hay garantía de cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base y su procedencia deben verificarse antes de producción.
- No se ha verificado el servidor `litert-lm serve` ni la integración con programas de agente.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/Ornith-1.5-122B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue #3165 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Herramienta uv: https://github.com/astral-sh/uv
- Conversión similar mencionada (Qwen3.5-122B-A10B): https://huggingface.co/litert-community/Qwen3.5-122B-A10B
