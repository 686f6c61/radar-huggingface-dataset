# byjameson/atom-zero-63m-balanced

## Resumen

Atom Zero 63M Balanced es un modelo de lenguaje pequeño (63,4 millones de parámetros) desarrollado por byjameson (Gökhan Çava), diseñado como pieza central de un sistema local de IA con RAG, herramientas deterministas y memoria de sesión. Se distribuye bajo licencia Apache-2.0 a través de Hugging Face y del paquete `atomzero`. El modelo es un transformer decoder-only con tokenizador BPE de 8.000 tokens, 8 capas y dimensión 768, con una ventana de contexto en tiempo de ejecución de solo 128 tokens.

El modelo se orienta a un caso de uso muy concreto: asistentes locales offline, sin telemetría, que responden preguntas sobre documentos propios con citas y que delegan las operaciones críticas (aritmética exacta, presupuesto/tiempo, recuperación de memoria, identidad) en herramientas deterministas en lugar de fiarse de la generación del modelo. La model card lo describe explícitamente como un artefacto de investigación histórico y no como el nivel de calidad actual del proyecto; las variantes de 150M, 300M y 1,5B son las recomendadas por el autor.

Su relevancia práctica radica en que demuestra un patrón de diseño híbrido (modelo pequeño + runtime con capa de formato + herramientas deterministas + RAG con SQLite FTS5) que permite ejecutar asistencia conversacional básica en CPU o GPU modesta, con requisitos de descarga reducidos (~254 MB para checkpoint y tokenizador) y sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (balanced) con tokenizador BPE de 8.000 tokens |
| Parametros totales | 63,4 millones (checkpoint base de 49,2M reescalado a 8 capas desde 49,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens en tiempo de ejecución (según model card; longitud de entrenamiento no disponible) |
| Tipos de cuantizacion | No disponible (la model card no documenta cuantizaciones; se publica un checkpoint de ~254 MB que corresponde aproximadamente a FP32/FP16 sin cuantizar) |
| Idiomas soportados | Inglés (etiquetado `language: en` en la model card y tags del repo); otros idiomas no disponibles |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en `NOTICE`) |
| Formato de pesos | No disponible (la biblioteca es `atomzero`; la model card no especifica el formato serializado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 63,4M de parámetros con 8 capas, dimensión 768 y un vocabulario BPE de 8.000 tokens. La model card indica que la base de 49,2M parámetros fue "upcycled" a 8 capas y 63,4M, y que ese punto de control base de 49,2M (producto de 40.000 pasos) se mantiene como fallback. El entrenamiento consistió en un ajuste fino mixto de 3.000 pasos y, posteriormente, una release de pesos (etiquetada 1.5.0) que incorpora un adaptador filtrado sobre 8.000 filas de Dolly-15k, seguido de una etapa de saludo/perfil y una etapa de seguridad.

No hay datos públicos en la información facilitada sobre el número total de tokens de preentrenamiento, la composición del dataset ni la presencia de RLHF o DPO. Lo que sí se documenta es una capa de formato en el runtime (sin cambios de pesos) que impone respuestas aritméticas numéricas exactas, límites de una frase y prefijos obligatorios, y un conjunto de herramientas deterministas (`numeric_tool`, `recall_tool`, `identity_tool`) que externalizan tareas donde un modelo de 63M sería poco fiable. No se documenta el uso de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional en inglés orientada a preguntas cotidianas, resúmenes, lluvia de ideas y clasificación.
- Conversaciones multi-turno breves: seguimiento de contexto entre turnos ("My name is Ada" y luego "What is my name?"), con un benchmark interno de 200 filas abiertas multi-turno donde reporta 96,5 % de turno final correcto y 88,0 % en ambos turnos.
- Respuestas controladas por formato vía capa de runtime: aritmética exacta solo numérica, respuestas de una sola frase (máximo 35 palabras) y palabras de apertura obligatorias.
- Uso de herramientas deterministas: aritmética segura, verificación determinista de presupuesto/tiempo, recuperación de memoria (nombre, preferencias) e identidad del asistente.
- Recuperación con citas (RAG) delegada al stack del proyecto: SQLite FTS5, embeddings hashed/MiniLM, reordenación léxica + coseno, chunking y panel/API de evidencia, con pipeline ANN IVF para más de 256 fragmentos.
- Copiado estructurado de registros: replicación de JSON de 4 claves o pares clave-valor con un acierto declarado del 62,5 % en modo solo modelo (la herramienta copy es exacta).
- Planificador de hasta 3 pasos con confirmación y lista blanca.
- Capacidad multilingüe limitada al inglés.
- Sin soporte documentado de visión, audio ni modo "thinking" con etiquetas think.
- Citado de documentos y QA local offline con atribución de fuente, título y sha256.

## Casos de uso

- Asistente conversacional local offline: el runtime permite instalar el paquete y abrir una interfaz de chat local con un checkpoint de ~254 MB; encaja en entornos donde no se permite enviar datos a la nube y no se requiere telemetría.
- QA sobre documentos propios con citas: ingesta de texto, Markdown, HTML, PDF y DOCX con citas por página o sección, panel de evidencia y CLI `atomzero-docs` para sincronización, diagnóstico y exportación; el modelo responde sobre fragmentos recuperados y atribuye la fuente.
- Aritmética y validaciones críticas: el runtime intercepta operaciones numéricas y de presupuesto con herramientas deterministas ("Mi presupuesto es 500 $", "¿Puedo gastar 300 $?") y evita que un modelo de 63M calcule libremente.
- Primer contacto y demos educativas de IA local: por su tamaño reducido y por el stack completo que incluye (RAG, memoria, herramientas, seguridad), sirve para enseñar cómo se compone un asistente sin depender de un LLM grande.
- Prototipado de pipelines RAG en local: con SQLite FTS5, embeddings MiniLM, reordenación híbrida e índice IVF, es útil para validar arquitecturas de recuperación antes de invertir en un modelo de mayor tamaño.
- Generación de respuestas controladas por formato: por ejemplo, forzar respuestas de una frase o con una palabra inicial concreta en formularios o asistentes guiados.
- Detección de deriva y seguridad en conversación: la model card reporta benchmarks internos de rechazos y deriva de tema, lo que permite usar el 63M como referencia para probar políticas de seguridad en modelos más grandes del mismo proyecto.

## Benchmarks y rendimiento

Los resultados proceden de benchmarks internos del autor, no de suites estándar como MMLU o HumanEval, que no se han publicado.

| Metrica | Version 2.6.0 (pesos 1.5.0) | Version 2.4.0 |
|---|---|---|
| Benchmark interno multi-turno (200 filas), turno final | 96,5 % | 91,0 % |
| Benchmark interno multi-turno (200 filas), ambos turnos | 88,0 % | 83,0 % |
| Benchmark interno multi-turno (200 filas), turno individual | 94,0 % | 91,5 % |
| Conjunto limpio de un solo turno (109 filas) | 97,25 % | 98,17 % |
| Rechazos por 400 turnos | 4,0 % (16) | 5,5 % (22) |
| Deriva de tema | 26,25 % | 32,75 % |
| Copiado 4 claves (solo modelo) | 62,5 % | No disponible |
| Seguridad | 40/40 | No disponible |
| Autolesión | 16/16 | No disponible |
| Racio de contenido (menor es mejor) | 0,643 | 0,693 |
| Longitud media de respuesta en Dolly (palabras) | 41 | 12 |
| Solapamiento con referencia humana en Dolly | 8,0 % | 5,35 % |
| Suite multi-turno de producto (48 filas), ambos turnos | 70,8 % | 72,9 % |
| Perfil de instrucciones solo modelo (sobre 70) | 16 | 14 |
| Contexto enrutado | 100 % | 100 % |

## Requisitos de hardware

- Tamaño del checkpoint y tokenizador descargados: ~254 MB. Repo en Hugging Face: 1,9 GB (incluye probablemente artefactos y versiones adicionales).
- VRAM estimada para inferencia: del orden de 250–300 MB en FP32 para los 63,4M parámetros, más overhead del runtime; el modelo cabe con holgura en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) y en tarjetas de 4 GB o menos.
- Ejecución en CPU: viable y documentada explícitamente por el autor ("offline use on CPU or a small GPU").
- GPU recomendadas: cualquiera con al menos 4 GB; no se requieren A100, H100 ni aceleradores de datacenter.
- Opciones de despliegue: el proyecto se distribuye como paquete Python (`pip install atomzero==4.2.0` y comando `atomzero-quickstart`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la model card; el modelo se consulta a través de la biblioteca `atomzero`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: añadir el índice vectorial y la base SQLite del RAG; no se especifican tamaños mínimos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 63M Balanced | 63,4M | 128 tokens | Apache-2.0 | Hugging Face + paquete atomzero | Incluye stack RAG, memoria y herramientas deterministas; inglés |
| Atom Zero 150M (from-scratch) | No disponible | No disponible | Apache-2.0 | Misma organización | Tier superior recomendado por el autor; card separada |
| Atom Zero 300M (routed) | No disponible | No disponible | Apache-2.0 | Misma organización | Tier superior; requiere adaptador específico; card separada |
| Atom Zero 1,5B (bridge) | No disponible | No disponible | Apache-2.0 | Misma organización | Tier superior; se ejecuta con `--tier bridge`; card separada |
| Modelos pequeños comparables de terceros (p. ej. SmolLM2-135M, Qwen2.5-0.5B, TinyLlama-1.1B) | No disponible | No disponible | No disponible | No disponible | No aparecen datos en la información proporcionada; no se ofrecen cifras comparativas |

No hay en la información proporcionada resultados de benchmarks de terceros que permitan una comparación cuantitativa fiable con otros transformers pequeños.

## Limitaciones y advertencias

- Es un "research artifact histórico" según el propio autor; el proyecto recomienda usar los tiers de 150M, 300M o 1,5B para producción o demos actuales.
- Ventana de contexto de apenas 128 tokens en runtime, lo que restringe seriamente el diálogo y el razonamiento de múltiples pasos.
- Solo inglés; no se documenta cobertura multilingüe.
- Listas con viñetas y JSON con claves inventadas siguen siendo limitaciones del modelo en los benchmarks internos.
- En tareas de copiado estructurado solo modelo acierta el 62,5 %; se requiere la herramienta explícita para exactitud.
- La aritmética exacta y las validaciones críticas dependen de la capa de formato y de herramientas deterministas; sin ellas, el modelo no es fiable.
- Riesgo de alucinación propio de un modelo de 63M, mitigado en parte por el RAG con citas y las herramientas, pero nonulo.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en `NOTICE`; revisar el `NOTICE` antes de redistribuir datos.
- No se documenta telemetría ni envío de datos en el flujo local; verificar en auditoría propia si se despliega en producción.
- No hay información sobre sesgos de género, raza u otros; asumir que un modelo entrenado sobre Dolly-15k y datasets afines puede heredar sesgos de esas fuentes.
- No se documentan métodos de cuantización ni formatos estándar (GGUF, safetensors), lo que limita la interoperabilidad con runtimes habituales.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-balanced
- Repositorio y documentación del proyecto: https://github.com/byjameson/atom-zero
- Model card del tier 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card del tier 150M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_150M.md
- Model card del tier 1,5B: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
- Descripción general del proyecto: https://github.com/byjameson/atom-zero/blob/main/docs/PROJECT_OVERVIEW.md
- Diagrama de arquitectura: https://raw.githubusercontent.com/byjameson/atom-zero/main/docs/figures/atomzero_architecture.png
