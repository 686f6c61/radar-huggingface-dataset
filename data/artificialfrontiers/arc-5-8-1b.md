# ArtificialFrontiers/Arc-5.8-1B

## Resumen

Arc 5.8 1B es un modelo de lenguaje de 1.235.814.432 parámetros (aproximadamente 1,2 mil millones) desarrollado por Brink Intelligence mediante post-entrenamiento y ajuste fino sobre `saidutta69/Llama-3.2-1B-Instruct-heretic`. Se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 0,81 GB, pensado para entornos con poca memoria RAM, portátiles antiguos, ejecución solo en CPU y flujos de trabajo de terminal. El modelo es text-only, con arquitectura transformer causal densa y licencia Meta Llama 3.2 Community License.

El objetivo declarado es ofrecer respuestas directas y concisas, con énfasis en programación, scripting, redes, ciencia, pruebas de seguridad autorizadas y llamadas a herramientas estructuradas. El autor indica que el ajuste incluye una refinación quirúrgica contra la verbosidad, de modo que el modelo evita relleno, avisos legales repetitivos y plantillas innecesarias. Su relevancia actual radica en que permite desplegar un asistente local de código y automatización en hardware muy modesto, con una huella de disco inferior a 1 GB y unos 2 GB de RAM recomendados.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada. No se han publicado resultados de benchmarks ni detalles completos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (dense causal transformer) |
| Parametros totales | 1.235.814.432 (aprox. 1,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (0,81 GB / 0,75 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Meta Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | GGUF (archivo `Arc-5.8-1B-Brink-Intelligence.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de aproximadamente 1,2B parámetros, derivado por ajuste fino (`finetune`) de `saidutta69/Llama-3.2-1B-Instruct-heretic`. Brink Intelligence declara haber realizado post-entrenamiento y ajuste fino con una refinación orientada a reducir la verbosidad. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras.

La base `heretic` se describe en la propia model card como un modelo open-weight "unaligned", destinado a investigación local y pruebas autorizadas. La model card menciona niveles de esfuerzo configurables (`auto`, `none`, `low`, `medium`, `high`, `extra`, `max`) con presupuestos de tokens de razonamiento de 0, 512, 2048, 4096, 8192 y 16384, implementados en la CLI de Brink Intelligence y en configuraciones compatibles de `llama.cpp` con presupuesto de razonamiento. No se especifica si el modelo emite etiquetas think de forma nativa ni cómo se activan.

## Capacidades

- Generación de texto en inglés para conversación y consultas directas.
- Generación de código y scripting, con foco declarado en Python, redes y automatización.
- Llamadas a herramientas estructuradas mediante bloques cercados: `tool:bash`, `tool:list`, `tool:read`, `tool:write` y `tool:search`.
- Flujos de agente local con ejecución de comandos de shell, lectura y escritura de archivos y búsquedas.
- Niveles de esfuerzo configurables que ajustan el presupuesto de tokens de razonamiento entre 0 y 16384.
- Capacidades orientadas a pruebas de seguridad autorizadas y análisis de redes.
- No soporta visión, audio ni vídeo: es un modelo estrictamente text-only.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Asistente de terminal para administración de sistemas: el modelo puede recibir una petición en lenguaje natural y emitir un bloque `tool:bash` con el comando adecuado, integrándose en un agente local que ejecute la orden y devuelva la salida.
- Automatización de edición de archivos en proyectos pequeños: mediante `tool:read` y `tool:write`, el modelo puede leer un fichero, proponer una modificación y escribir el resultado, todo dentro de un flujo controlado por el usuario.
- Generación de scripts de red y comprobaciones de conectividad: su enfoque declarado en redes y scripting encaja con tareas como comprobar puertos abiertos, generar scripts de escaneo autorizado o escribir utilidades de diagnóstico.
- Pruebas de seguridad autorizadas en laboratorio: el modelo puede asistir en la redacción de comandos y scripts para entornos de pentesting con permiso explícito, aprovechando su orientación a ciberseguridad y su formato de llamadas a herramientas.
- Ejecución en portátiles antiguos o máquinas sin GPU: al ocupar 0,81 GB en Q4_K_M y requerir aproximadamente 2 GB de RAM, es viable como asistente local en CPU mediante `llama.cpp` u Ollama.
- API local compatible con OpenAI: `llama-server` expone el modelo en el puerto 8080 con contexto configurable (el ejemplo usa 8192), lo que permite conectarlo a clientes y agentes existentes sin infraestructura en la nube.
- Respuestas rápidas de consulta con esfuerzo `none`: para búsquedas y preguntas simples, el presupuesto de razonamiento cero reduce latencia y coste computacional en entornos interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el archivo Q4_K_M de 0,81 GB más la caché KV y overhead suele requerir del orden de 1,5 a 2 GB de VRAM, aunque el autor no publica cifras exactas.
- RAM recomendada por el autor: aproximadamente 2 GB de margen total para ejecución en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 2 GB o más de VRAM podría alojarlo, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 2 GB o más de VRAM, aunque no se documenta compatibilidad concreta.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), `llama-server` con API compatible con OpenAI y Ollama mediante `Modelfile`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arc 5.8 1B | 1,2B denso | No disponible | Sin benchmarks publicados | Llama 3.2 Community | GGUF Q4_K_M en Hugging Face |
| Arc 5.8 9B (Brink Intelligence) | 9B denso | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF Q4_K_M (5,68 GB) |
| Arc 5.8 26B-A4B (Brink Intelligence) | 26B MoE, 4B activos | No disponible | Sin benchmarks publicados | Gemma | GGUF Q4_K_M (16,8 GB) |
| Arc 5.8 Ultra 30B (Brink Intelligence) | ~29,6B denso | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF Q4_K_M (16,9 GB) |

La comparativa se limita a la propia familia Arc 5.8, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de contexto de modelos externos comparables.

## Limitaciones y advertencias

- El modelo base es una variante `heretic` descrita como "unaligned", lo que implica que puede carecer de las salvaguardas de alineamiento habituales; debe usarse con supervisión y en entornos controlados.
- Riesgo de alucinación inherente a un modelo de 1,2B parámetros; no se han publicado evaluaciones de fiabilidad.
- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- La longitud de contexto no está especificada en la model card; el valor de 8192 aparece únicamente como ejemplo de configuración de `llama-server`.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar sus términos antes de un despliegue en producción.
- No hay benchmarks publicados que permitan estimar calidad en código, matemáticas o razonamiento.
- El modelo es text-only; no admite imágenes, audio ni vídeo.
- El tamaño reducido limita la profundidad de razonamiento en tareas complejas, aunque los niveles de esfuerzo permitan presupuestos de hasta 16384 tokens.
- No se documenta el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos y comportamiento en dominios específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArtificialFrontiers/Arc-5.8-1B
- Modelo base: https://huggingface.co/saidutta69/Llama-3.2-1B-Instruct-heretic
- Arc 5.8 1B (Brink Intelligence): https://huggingface.co/BrinkIntelligence/Arc-5.8-1B
- Arc 5.8 9B: https://huggingface.co/BrinkIntelligence/Arc-5.8-9B
- Arc 5.8 26B-A4B: https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B
- Arc 5.8 Ultra 30B: https://huggingface.co/BrinkIntelligence/Arc-5.8-Ultra-30B
