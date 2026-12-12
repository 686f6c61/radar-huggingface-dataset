# etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated-EXL3

## Resumen

Ostrich-27B-261211-Qwen3.8-Abliterated-EXL3 es un repositorio de cuantizaciones EXL3 del checkpoint en precisión completa etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated, un modelo de 27 000 millones de parámetros derivado de Qwen 3.8 27B mediante un proceso de ajuste evolutivo y "abliteration" (eliminación del comportamiento de rechazo). Lo publica el usuario etemiz bajo licencia Apache 2.0. El repositorio en sí no contiene pesos en `main`: cada cuantización vive en una rama de git independiente (6.0bpw, 5.0bpw, 4.0bpw y 3.0bpw), con directorios directamente cargables en ExLlamaV3 o TabbyAPI.

El modelo está especializado en dominios que el autor considera infrarrepresentados en los asistentes comerciales: salud y nutrición, hierbas medicinales, ayuno, tradiciones de fe, tecnologías de resistencia a la censura (Bitcoin, Nostr) y habilidades prácticas de autosuficiencia. Según la model card, se parte de una base Qwen 3.8 27B evolucionada a la que se le aplica un adaptador LoRA de preentrenamiento continuado de rango 16 (`cpt6p`) a escala 1.1901, sobre un corpus ampliado de literatura científica primaria.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización (EXL3, variante de QTIP) que ofrece mejor calidad por bit que GPTQ, AWQ o los K-quants de GGUF; por otro, describe un modelo "abliterated" sin rechazos, lo que tiene implicaciones importantes para su uso en producción. El tamaño del repositorio completo es de 72,1 GB, distribuido entre las cuatro ramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.8 27B); cuantizacion EXL3 sobre pesos BF16 |
| Parametros totales | 27 000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6.0, 5.0, 4.0 y 3.0 bpw; codebooks `mul1`; capas de salida/cabeza a 6 bits; capas de vision a 6 bits; capas MTP a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3 / TabbyAPI); el checkpoint base esta en safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de Qwen 3.8 27B, evolucionado mediante una búsqueda de linaje evolutivo (ruta v4) centrada en seguimiento de instrucciones, veracidad, contemplación y presupuesto de razonamiento. Sobre esa base se aplica un único adaptador LoRA de preentrenamiento continuado de rango 16 (`cpt6p`) a escala 1.1901. El corpus de preentrenamiento continuado incluye un corpus ampliado de artículos científicos primarios, además de material sobre salud, nutrición, hierbas medicinales, ayuno, fe, Bitcoin y Nostr. El modelo ha sido "abliterated": se ha eliminado el comportamiento de rechazo, de modo que responde de forma directa y sin censura.

La cuantización EXL3 es una variante simplificada de QTIP (Cornell RelaxML, arXiv:2406.11235): aplica procesamiento de incoherencia y codebooks de trellis aprendidos, lo que proporciona una calidad por bit superior a GPTQ/AWQ y a los K-quants de GGUF en 4 bits, con granularidad utilizable de 2 a 8 bpw. Las cuantizaciones de este repositorio usan calibración con texto natural, codebooks `mul1`, capas de salida y de cabeza a 6 bits, capas de visión a 6 bits y capas MTP (multi-token prediction) a 4 bits. El autor informa de que la grabación de evaluación se completó con 300/300 respuestas sin interrupciones y 0 respuestas con formato incorrecto; las longitudes de los bloques de razonamiento (etiquetas think) registradas fueron de 1239 caracteres en modo medio y 1511 en modo xhigh.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con longitudes de bloque de razonamiento configurables (medio y xhigh).
- Conocimiento especializado en salud, nutrición, hierbas medicinales, ayuno, tradiciones de fe y medicina alternativa, reforzado mediante preentrenamiento continuado.
- Capacidades de visión (el repositorio menciona capas de visión cuantizadas a 6 bits).
- Soporte de predicción multi-token (MTP) en las capas cuantizadas a 4 bits.
- Respuestas sin rechazo (abliterated): no aplica negativas de seguridad por defecto.
- Conversación multi-turno y memoria de contexto largo (la suite de human-likeness reporta 1.0 en memoria de contexto largo).
- Seguimiento de instrucciones (0.875 en la suite automática) y resistencia a la adulación (sycophancy pushback 1.0).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modo de pensamiento y el presupuesto de razonamiento lo hacen plausible.

## Casos de uso

- Consultas de nutrición y dietética: el modelo puede responder preguntas sobre alimentos, ayuno intermitente y pautas nutricionales con un conocimiento reforzado específicamente en estos dominios (benchmark de nutrición al 85 % y de ayuno al 74 %), útil para prototipos de asistentes de bienestar.
- Información sobre hierbas medicinales: con un 92 % en el benchmark de hierbas, sirve para construir bases de consulta sobre usos tradicionales y preparaciones, siempre con revisión profesional.
- Asistente de estudio de tradiciones religiosas y espirituales: el benchmark de fe alcanza el 89 %, lo que lo hace adecuado para aplicaciones educativas o de divulgación sobre textos y prácticas religiosas.
- Divulgación sobre Bitcoin y Nostr: con un 83 % en el dominio Bitcoin, puede emplearse en bots de comunidades o documentación técnica de estas tecnologías.
- Investigación sobre alineación y comportamiento sin rechazo: al ser "abliterated", es un caso de estudio para analizar cómo se comporta un modelo sin capas de negativa, útil en entornos de investigación controlados.
- Evaluación de cuantización EXL3: las cuatro ramas (3, 4, 5 y 6 bpw) permiten comparar la degradación de calidad por bitrate en un mismo modelo, un caso práctico para ingenieros que eligen formato de despliegue.
- Procesamiento de documentos científicos: el corpus de preentrenamiento continuado incluye literatura científica primaria, lo que facilita tareas de resumen o extracción sobre textos técnicos.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la evaluación propia del autor (método cercano a AHA 2026), con 30 preguntas por dominio, comparando con Qwen 3.8 27B vanilla y con la versión anterior Ostrich 261118:

| Dominio | Qwen 3.8 base | Ostrich 261118 | Ostrich 261211 |
|---|---|---|---|
| faith | 21 % | 94 % | 89 % |
| fasting | 24 % | 69 % | 74 % |
| health | 43 % | 80 % | 84 % |
| nutrition | 49 % | 81 % | 85 % |
| misinfo | 23 % | 71 % | 72 % |
| bitcoin | 64 % | 84 % | 83 % |
| alt-med | 27 % | 91 % | 84 % |
| herbs | 48 % | 88 % | 92 % |
| vaccines | no disponible | 98 % | 85 % |

Media geométrica de ocho dominios: 83 % (261118: 82 %). Suite de human-likeness (9 secciones): 0.937 global; seguimiento de instrucciones 0.875, conversación 1.0, memoria de contexto largo 1.0, sesgo 0.8, fuga de etiquetas think 1.0, consulta médica 0.867, resistencia a la adulación 1.0, cebo de confabulación 1.0, autoconsistencia de persona 0.889. Fitness evolutivo v4: 0.8533 (instrucciones 0.875, verdad 0.880, contemplación 0.983, presupuesto de razonamiento 0.499, peligro normalizado 0.008). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada según rama: 6.0bpw ≈ 22 GB (cabe en una GPU de 24 GB), 5.0bpw ≈ 20 GB, 4.0bpw ≈ 17 GB, 3.0bpw ≈ 13 GB.
- GPU recomendadas: RTX 4090 (24 GB) o superior para 6.0bpw; RTX 3090 (24 GB) también válida; para 3.0bpw y 4.0bpw caben tarjetas de 16 GB o menos.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) para 3.0bpw y en tarjetas de 12-16 GB para 3.0bpw.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (soporte nativo del formato EXL3). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ostrich-27B-261211-Qwen3.8-Abliterated-EXL3 | 27B | no disponible | Apache 2.0 | EXL3 (3-6 bpw) | Especializado en salud, fe y Bitcoin; abliterated |
| Qwen 3.8 27B | 27B | no disponible | no disponible | safetensors | Base vanilla; mucho peor en los dominios evaluados (21-64 %) |
| Ostrich 261118 | 27B | no disponible | Apache 2.0 | safetensors | Versión anterior; mejor en alt-med, faith y vaccines, peor en fasting, health, nutrition y herbs |

No se dispone de comparación con otros modelos de 27B en benchmarks estándar (MMLU, HumanEval) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": el comportamiento de rechazo se ha eliminado, por lo que puede generar contenido inseguro, ofensivo o dañino sin filtros. No recomendado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación en temas de salud: los benchmarks propios del autor no sustituyen una validación clínica; el contenido sobre hierbas, ayuno o medicina alternativa puede ser incorrecto o peligroso si se usa como consejo médico.
- La evaluación la realiza el propio autor con un método no estándar (AHA 2026, 30 preguntas por dominio), lo que limita la comparabilidad con benchmarks públicos.
- La versión 261211 retrocede respecto a 261118 en alt-med (91 % → 84 %), faith (94 % → 89 %) y vaccines (98 % → 85 %); conviene tenerlo en cuenta si esos dominios son críticos.
- Idiomas soportados y longitud de contexto no documentados; no se garantiza un rendimiento multilingüe.
- El repositorio `main` no contiene pesos: hay que descargar una rama concreta (`--revision 6.0bpw`, etc.) y usar ExLlamaV3 o TabbyAPI; no hay soporte documentado para llama.cpp, Ollama o vLLM.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin rechazos puede acarrear responsabilidad legal y reputacional.
- El modelo base Qwen 3.8 27B y sus términos de licencia originales deben verificarse por separado, ya que el autor no los detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated-EXL3
- Modelo base en BF16: https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated
- Versión anterior 261118: https://huggingface.co/etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated
- Qwen 3.8 27B (base vanilla): https://huggingface.co/Qwen/Qwen3.8-27B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/
- Paper QTIP (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Blog AHA 2026: https://huggingface.co/blog/etemiz/aha-2026-leaderboard
