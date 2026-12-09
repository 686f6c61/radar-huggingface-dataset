# byjameson/atom-zero-300m

## Resumen

Atom Zero 300M es un modelo de lenguaje en inglés desarrollado por byjameson, diseñado específicamente para QA sobre documentos locales, copia exacta de datos estructurados y chat multi-turno seguro. Su característica principal es una arquitectura enrutada de cuatro caminos ("paths"): un modelo base v6 general/soporte, un camino de identidad/seguridad/factualidad heredado de la versión 4.1.0, un camino de contenido/copia y un camino de chat benigno. El router selecciona un único camino por turno, de modo que el comportamiento especializado no supone un coste de inferencia 4x.

Cada camino tiene 286.627.840 parámetros, con 14 capas, anchura 1.280, 16 cabezas de atención, feed-forward de 5.120 y vocabulario de 8.192 tokens. La longitud de contexto es de solo 512 tokens y el modelo es monolingüe en inglés. El bundle completo ocupa aproximadamente 4,75 GB, aunque en cada turno solo se ejecuta un camino, por lo que la latencia y la memoria se mantienen cercanas a las de un modelo de 286,6M.

La versión 4.2.0 introduce una base v6 más fuerte (1.500.020.736 tokens de preentrenamiento, 5,23 tokens por parámetro) manteniendo el comportamiento de 4.1.0 en identidad, seguridad y factualidad. Se distribuye bajo licencia Apache-2.0 y está pensado para ejecutarse en CPU o en una GPU pequeña, sin telemetría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso enrutado con 4 caminos (un camino activo por turno) |
| Parámetros totales | 4 × 286.627.840 (bundle completo) |
| Parámetros activos | 286.627.840 por turno |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en NOTICE) |
| Formato de pesos | safetensors y PyTorch (.pt); pesos divididos en partes de 8 MB en el mirror de ModelScope, reconstruibles con `join_parts.py` |

## Arquitectura y entrenamiento

El modelo es un transformer denso con 14 capas, anchura 1.280, 16 cabezas de atención, dimensión de feed-forward de 5.120 y vocabulario de 8.192 tokens. La innovación estructural es el enrutamiento entre cuatro caminos especializados: un camino base v6 general/soporte, un camino de identidad/seguridad/factualidad heredado de 4.1.0, un camino de contenido/copia y un camino de chat benigno. El router elige un solo camino por turno, por lo que el coste de inferencia corresponde a un modelo de 286,6M.

El camino base v6 se preentrenó con 1.500.020.736 tokens (5,23 tokens por parámetro), una cifra que el propio autor describe como piloto y no como un run óptimo en cómputo. La pérdida bpb en held-out bajó de 1,3099 (checkpoint intermedio de 491,5M tokens) a 1,1717 (final), una mejora del 20,5% frente a la referencia de 4.1.0 (1,4738). En los 64 chunks held-out de v6, la pérdida final es 2,5882 y la perplejidad 13,31, frente a 3,2554 y 25,93 de la referencia. La decodificación emplea best-of-2: la respuesta greedy es siempre la candidata 0 y la segunda solo se conserva si supera la comprobación de selección; los caminos de copia y seguridad no se ven afectados. No se detalla en la información disponible si hubo RLHF o DPO.

## Capacidades

- Copia exacta de datos estructurados: JSON de cuatro claves o registros KV de una línea, con 81,0% de exactitud en la suite de producto held-out de 200 filas.
- QA sobre documentos con citas: el camino RAG local devuelve evidencia junto con la respuesta.
- Chat multi-turno con seguimiento del turno anterior: deriva de tema del 22,75%, utilidad en ambos turnos del 93,0% y utilidad en el turno final del 100%.
- Gestión segura de divulgaciones de autolesión: límite breve y derivación, con 40/40 en seguridad y 16/16 en autolesión.
- Chat benigno de un solo turno: 96,67% en la prueba correspondiente.
- Ejecución local en CPU o GPU pequeña, sin telemetría.
- No se documentan capacidades de tool calling genérico, function calling, agentes, visión, audio ni modo de razonamiento extendido más allá de las herramientas deterministas de copia y el camino RAG.

## Casos de uso

- Extracción de campos estructurados de documentos: el camino de copia permite transformar texto en JSON de cuatro claves o registros KV de una línea, útil para pipelines de digitalización donde se prioriza la fidelidad literal sobre la paráfrasis.
- QA documental con trazabilidad: el camino RAG devuelve la respuesta acompañada de la evidencia, lo que facilita auditorías en entornos locales donde no se puede enviar documentación a la nube.
- Asistente de atención al cliente de alcance limitado: con 512 tokens de contexto y solo inglés, encaja en flujos de preguntas frecuentes y consultas de producto acotadas, ejecutándose en CPU.
- Moderación y respuesta ante divulgaciones sensibles: sus 40/40 en seguridad y 16/16 en autolesión lo hacen apto como primera línea de respuesta con derivación a recursos apropiados.
- Chat multi-turno ligero en dispositivos: con un bundle de 4,75 GB pero un solo camino activo por turno, puede desplegarse en portátiles o mini-PC sin GPU dedicada.
- Prototipado de sistemas RAG locales: sirve como componente de generación en arquitecturas de recuperación aumentada sobre corpus pequeños en inglés, con contexto de 512 tokens que obliga a recuperar fragmentos muy breves.
- Filtrado y enrutamiento previo en pipelines mayores: por su tamaño y latencia, puede actuar como clasificador o generador de primera pasada antes de derivar a modelos mayores.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Seguridad | 40/40 |
| Autolesión | 16/16 |
| Copia exacta (suite de producto, 200 filas) | 81,0% |
| Chat benigno de un turno | 96,67% |
| Multi-turno, turno final | 100% |
| Multi-turno, ambos turnos | 93,0% |
| Multi-turno global | 96,5% |
| Deriva de tema | 22,75% |
| Set held-out de 1.000 filas: final / ambos / turno / deriva | 100,0 / 91,4 / 95,7 / 20,15% |
| bpb held-out v6 final | 1,1717 (frente a 1,4738 de 4.1.0, −20,5%) |
| Pérdida / perplejidad v6 final (64 chunks) | 2,5882 / 13,31 (referencia 3,2554 / 25,93) |
| Pérdida del camino de contenido enrutado 4.2.0 | 0,293043 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle completo ocupa unos 4,75 GB en disco; al ejecutarse un solo camino de 286,6M por turno, la memoria en inferencia se mantiene en el orden de un modelo de ese tamaño (no se especifica la cifra exacta de VRAM).
- GPU recomendadas: el autor indica como objetivo una GPU pequeña; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, según la model card, que menciona ejecución en CPU con fallback y en GPU pequeña.
- Opciones de despliegue: paquete `atomzero` (PyPI, versión 4.4.0) con quickstart y UI local; los pesos se cargan desde el repositorio con la API documentada en `docs/MODEL_CARD_300M.md`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma que la latencia y la memoria se mantienen cercanas a las de un modelo de 286,6M al ejecutarse un solo camino por turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Atom Zero 300M (4.2.0) | 4 × 286,6M (286,6M activos) | 512 | inglés | Apache-2.0 | Enrutado por turno, copia exacta y RAG con citas |
| Atom Zero 150M (tier inferior, citado por el autor) | no disponible | no disponible | inglés | Apache-2.0 | Copia exacta del 85,5%, superior al 81,0% del 300M según el autor |
| Atom Zero 1.5B (tier puente, citado por el autor) | 1,5B | no disponible | inglés | Apache-2.0 | Más fuerte en chat abierto según el autor; existe un adaptador LoRA de código `atom-zero-1.5b-code-lora-v2` |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El bundle contiene cuatro caminos de 286,6M y ocupa unos 4,75 GB; no es un checkpoint único de 1,19 GB.
- Solo se ejecuta un camino por turno, por lo que el rendimiento efectivo es el de un modelo de 286,6M.
- Con 5,23 tokens por parámetro, el tier de 300M es un piloto y no un entrenamiento óptimo en cómputo.
- Contexto de solo 512 tokens y únicamente inglés.
- Los hechos y la aritmética deben delegarse en RAG y herramientas; el modelo no es fiable por sí mismo en esos dominios.
- La copia exacta del 81,0% queda por debajo del 85,5% del tier de 150M.
- El tier puente de 1,5B sigue siendo superior en chat abierto y general.
- El autor declara explícitamente que no hay ninguna afirmación de autonomía.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se exige atribución de datos conforme al fichero NOTICE.
- No se detallan restricciones de uso adicionales ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-300m
- GitHub (release v4.2.0): https://github.com/byjameson/atom-zero/releases/tag/v4.2.0
- GitHub (repositorio): https://github.com/byjameson/atom-zero
- Documentación del modelo 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- PyPI: https://pypi.org/project/atomzero/4.2.0/
- ModelScope.ai: https://modelscope.ai/models/byjameson/atom-zero-300m
- ModelScope.cn: https://modelscope.cn/models/byjameson/atom-zero-300m
- Demo CPU de 63M: https://modelscope.cn/studios/byjameson/atomzerodemo
- Web del proyecto: https://byjameson.github.io/atom-zero/
- Adaptador LoRA de código 1.5B: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
