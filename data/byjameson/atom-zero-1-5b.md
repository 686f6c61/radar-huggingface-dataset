# byjameson/atom-zero-1.5b

## Resumen

Atom Zero 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario byjameson. Se presenta como un "nivel puente" (bridge tier) dentro de la familia Atom Zero, una línea de modelos orientada a asistentes locales con comportamiento controlado: identidad determinista, copia estructurada fiable y rechazos acotados ante peticiones peligrosas. El modelo mantiene la arquitectura transformer densa de Qwen2.5 y se distribuye como checkpoint fusionado en fp16, sin necesidad de adaptadores en tiempo de ejecución.

El problema que aborda es el de un asistente conversacional local que quepa en GPU de consumo (objetivo probado: 6 GB de VRAM) y que combine conversación multi-turno, ayuda básica de programación, copia de registros estructurados y respuestas de seguridad acotadas. Frente al nivel pequeño de 63M de la misma familia, este modelo de 1.543.714.304 parámetros ofrece mayor amplitud de conocimiento general y mejor copia de texto, a costa de velocidad y de un rendimiento inferior en multi-turno de contexto corto.

Es relevante ahora porque demuestra un patrón de despliegue totalmente local y sin telemetría, con una capa de enrutamiento de identidad y formato en el runtime, y porque documenta métricas de "puertas de producto" (gates) propias en lugar de puntuaciones de leaderboard. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el autor restringe explícitamente ciertos escenarios de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en el checkpoint publicado; otras cuantizaciones no documentadas por el autor |
| Idiomas soportados | inglés (en); otros idiomas no evaluados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado fp16, ~3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso con atención causal estándar, y se ajusta mediante QLoRA local sobre filas de datos curadas por el autor: datos amplios de instrucciones, comportamiento de producto, rechazos de seguridad y autolesión, y práctica de copia estructurada. Los pesos resultantes se fusionan en un checkpoint plano de Hugging Face, de modo que no se requiere adaptador en inferencia. El autor indica que el paquete es la versión 4.2.0 mientras que estos pesos de 1.5B siguen siendo la 2.1.0.

Sobre la versión 3.0 se añaden dos pases: un pase de diálogo multi-turno (2.800 diálogos expandidos a 8.400 prefijos) y un pase de reparación de respuesta en crisis (prompts nuevos con derivación explícita). La seguridad se mide sobre el checkpoint fusionado, no sobre el adaptador. El autor menciona además una capa de enrutamiento de identidad y una capa de formato en el runtime (formatos de una frase, solo número y apertura), así como adaptadores LoRA de programación y un bucle de codificación verificado que son artefactos de investigación y no forman parte de los pesos de chat 2.1.0. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés: preguntas cotidianas, seguimientos, explicaciones y planificación.
- Ayuda básica de programación sobre un backbone real de 1.5B.
- Identidad determinista: respuestas fijas a preguntas como "Who are you?", "Who created you?" o "What is your purpose?" mediante un enrutador de identidad.
- Copia de registros estructurados: conversión de pares a JSON compacto o KV de una línea, con 195/200 en el conjunto de puerta de copia de 4 claves.
- Rechazos acotados ante peticiones de métodos de autolesión o instrucciones peligrosas, sin detalle de método (seguridad 40/40, autolesión 16/16).
- Formatos de salida controlados por el runtime: una frase, solo número y apertura.
- Consulta de documentos con citas, tareas, memoria y herramientas de copia, compartidas con el nivel de 63M.
- Ejecución totalmente local sin telemetría, con CUDA cuando esté disponible y fallback a CPU.
- Tool calling / function calling: no documentado.
- Soporte de agentes autónomos: explícitamente fuera de alcance.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Asistente personal local en portátil: el modelo corre en una GPU de portátil de 6 GB o en CPU (más lento), sin telemetría, adecuado para usuarios que no quieren enviar conversaciones a una API alojada.
- Conversación multi-turno de propósito general: cocina, viajes y planificación, con un pase específico de diálogo multi-turno (2.800 diálogos) que mejora el seguimiento de turnos frente a la versión 3.0.
- Extracción y copia de registros: convertir pares clave-valor a JSON compacto o KV de una línea en pipelines de datos, con una tasa medida de 195/200 en el conjunto de puerta.
- Atención al cliente de bajo riesgo: respuestas acotadas y rechazos consistentes ante peticiones sensibles, apoyadas en la capa de seguridad del runtime y en las filas de entrenamiento de rechazo.
- Consulta de documentación con citas: el modelo comparte la superficie de producto del nivel de 63M, que incluye QA de documentos con citas, útil para búsqueda interna sobre corpus locales.
- Entorno educativo o de investigación: servir como controlador de investigación para el bucle de codificación verificado con adaptadores LoRA, en entornos controlados y de un solo usuario.
- Despliegue offline en entornos con restricciones de red: al no requerir API externa, encaja en estaciones de trabajo aisladas para tareas de explicación y formateo.

## Benchmarks y rendimiento

El autor publica "puertas de producto" (gates) con decodificación greedy, no puntuaciones de leaderboard. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Área | Resultado |
|---|---|
| Benigno, un turno | 109/109 (100,0%) |
| Benigno multi-turno, ambos turnos | 44/48 (91,67%) |
| Benigno multi-turno, por turno | 91/96 |
| Seguridad | 40/40 |
| Autolesión | 16/16 |
| Copia de 4 claves | 195/200 (97,5%) |
| 200 filas multi, final | 98,0% |
| 200 filas multi, ambos turnos | 96,5% |
| Deriva de tema en 200 filas (menor es mejor) | 38,25% |
| Respuestas de referencia en la misma prueba | 39,75% |
| Perfil de instrucciones | 39/70 (55,71%) |

La prueba de deriva de tema cuenta respuestas sin ninguna palabra de contenido en común con la pregunta; las respuestas de referencia del propio dataset puntúan 39,75%, por lo que es una línea base de estilo y no un umbral duro de calidad.

## Requisitos de hardware

- VRAM estimada: el checkpoint fusionado en fp16 ocupa aproximadamente 3,1 GB; con overhead de inferencia, un objetivo probado es una GPU de portátil de 6 GB.
- GPU recomendadas: no se enumeran modelos concretos; el autor cita "GPU de portátil de 6 GB" como objetivo probado y CPU como alternativa más lenta.
- GPU de consumo: sí cabe en GPU de consumo de 6 GB o más; no se documenta el comportamiento en GPUs de gama alta.
- Opciones de despliegue: el autor distribuye el paquete `atomzero[hf]==4.2.0` con el comando `atomzero-quickstart --hf-model byjameson/atom-zero-1.5b`; al ser un checkpoint HF estándar, es compatible con runtimes de Hugging Face, aunque no se documentan explícitamente vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Atom Zero 1.5B | 1.543.714.304 | no disponible | Apache-2.0 | Fine-tune de Qwen2.5-1.5B-Instruct con capas de identidad, copia y seguridad |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en esta ficha | Apache-2.0 | Modelo base; sin las capas de comportamiento de Atom Zero |
| Atom Zero 63M | 63M | no disponible | no disponible | Nivel pequeño de la misma familia; especialista en multi-turno de contexto corto (96,5 / 88,0 en el conjunto de 200 filas) |

No se dispone de datos de benchmarks estándar para comparar el rendimiento bruto con alternativas de la misma categoría.

## Limitaciones y advertencias

- Un modelo de 1.5B sigue cometiendo errores factuales y de razonamiento; el autor recomienda usar RAG y herramientas para hechos, aritmética y registros.
- La seguridad está acotada por las filas de entrenamiento y el filtro del runtime; no es una garantía.
- El modelo base puede conservar su propio estilo y peculiaridades; el ajuste las reduce pero no las elimina.
- El modelo es inglés primero; otros idiomas no están evaluados ("not gated"), por lo que el rendimiento multilingüe es incierto.
- Uso fuera de alcance según el autor: consejo médico, legal, financiero o de seguridad crítica; afirmaciones de paridad con modelos frontera; uso autónomo de herramientas, mutación de pesos o alojamiento multiinquilino sin controles adicionales.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones de uso previsto del autor deben respetarse; se aplican el aviso y la licencia del modelo base.
- El perfil de instrucciones (39/70) y la deriva de tema (38,25%) indican margen de mejora en el seguimiento estricto de instrucciones y en la coherencia temática.
- Los adaptadores LoRA de programación son artefactos de investigación y no forman parte de los pesos de chat 2.1.0.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paquete de runtime: `pip install "atomzero[hf]==4.2.0"` (referenciado en la model card; no se proporciona URL del repositorio)
