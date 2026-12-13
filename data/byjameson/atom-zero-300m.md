# byjameson/atom-zero-300m

## Resumen

Atom Zero 300M es un modelo de lenguaje de 286,6 millones de parámetros por ruta, desarrollado por byjameson, diseñado específicamente para responder preguntas sobre documentos locales (RAG), copiar datos estructurados de forma exacta y mantener conversaciones multiturno seguras. Su particularidad es una arquitectura enrutada de cuatro rutas especializadas (base general/soporte, identidad/seguridad/factual, copia/contenido y chat benigno) de las que solo una se activa por turno, de modo que el comportamiento especializado no multiplica el coste de inferencia. La versión de pesos publicada es la 4.2.0, mientras que el paquete `atomzero` distribuido por PyPI va por la 4.5.0.

El modelo se presenta como una alternativa local-first: contexto de 512 tokens, solo inglés, licencia Apache-2.0 y ejecución viable en CPU o GPU pequeña. Está pensado para escenarios donde la fidelidad de la copia y la trazabilidad de las citas importan más que la amplitud conversacional, y donde el despliegue no puede depender de servicios en la nube. La model card reporta métricas internas de comportamiento (copia byte-exacta del 81,0%, seguridad 40/40, multiturno final 100%) sobre conjuntos de evaluación propios, no benchmarks estándar de la industria.

Es relevante ahora porque ejemplifica una tendencia de modelos pequeños y enrutados orientados a tareas concretas de recuperación y citación, con un enfoque explícito en la preservación de comportamiento entre versiones (la 4.2.0 iguala a la 4.1.0 en multiturno mientras mejora la perplejidad de la base). No obstante, su escala (5,23 tokens por parámetro) lo sitúa como un piloto, no como un entrenamiento óptimo en cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer enrutado con 4 rutas especializadas (una activa por turno) |
| Parametros totales | 4 rutas x 286.627.840 = 1.146.511.360 |
| Parametros activos | 286.627.840 por turno |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en NOTICE) |
| Formato de pesos | no disponible (bundle de ~4,75 GB; repositorio de 22,6 GB) |

## Arquitectura y entrenamiento

Cada ruta es un transformer de 14 capas, anchura 1.280, 16 cabezas de atención, feed-forward de 5.120 y vocabulario de 8.192 tokens. El enrutador selecciona una sola ruta por turno, por lo que la latencia y el consumo de memoria se mantienen cercanos a los de un modelo de 286,6M, pese a que el bundle contiene cuatro rutas completas (~4,75 GB). La base general/soporte es la versión v6, preentrenada con 1.500.020.736 tokens (5,23 tokens por parámetro). Las rutas de identidad/seguridad/factual y de copia/contenido provienen de la versión 4.1.0 y se conservan para preservar comportamiento.

El entrenamiento combina preentrenamiento de la base v6 con ajuste supervisado (SFT) en las rutas especializadas; la model card no detalla explícitamente el uso de RLHF o DPO. Una innovación destacable es la decodificación best-of-2: la respuesta voraz es siempre la candidata 0 y la segunda candidata solo se conserva si supera la comprobación de selección, mientras que las rutas de copia y seguridad no se modifican. La pérdida de validación de la base v6 final es 2,5882 (ppl 13,31) frente a la referencia 3,2554 (ppl 25,93), y el bpb es un 20,5% inferior al de la ruta 4.1.0 (1,1717 frente a 1,4738), aunque esta comparación es direccional porque la referencia 4.1.0 es una ruta SFT, no una base limpia.

## Capacidades

- Generación de texto en inglés con foco en soporte y chat general.
- Copia exacta de datos estructurados: JSON de cuatro claves o registros KV de una línea, con un 81,0% de exactitud byte-exacta en el conjunto de productos de 200 filas.
- Preguntas sobre documentos con citación de fuentes mediante la ruta RAG local, que devuelve evidencia junto a la respuesta.
- Conversación multiturno con uso del turno anterior: deriva de tema del 22,75%, utilidad en ambos turnos del 93,0% y utilidad en el turno final del 100%.
- Manejo seguro de revelaciones de autolesión: límite breve y derivación, con seguridad 40/40 y autolesión 16/16.
- Ejecución local con fallback en CPU y objetivo en GPU pequeña, sin telemetría.
- No se documenta soporte de tool calling genérico, function calling, agentes, visión, audio ni modo de razonamiento extendido; las herramientas de copia son deterministas y específicas del dominio.

## Casos de uso

- Extracción de campos estructurados en pipelines de datos: el modelo copia registros KV o JSON de cuatro claves con un 81,0% de exactitud, adecuado para tareas de normalización donde la fidelidad literal prima sobre la generación libre.
- Preguntas y respuestas sobre documentación interna: la ruta RAG devuelve la respuesta junto con la evidencia citada, lo que permite auditar la fuente en entornos de soporte técnico o base de conocimiento.
- Asistente de atención al cliente de ámbito acotado: con 512 tokens de contexto y soporte multiturno (93,0% de utilidad en ambos turnos), cubre intercambios breves de seguimiento sin desviarse del tema.
- Moderación y respuesta ante crisis: la ruta de seguridad ofrece límites y derivación ante autolesión con 40/40 en el conjunto de seguridad, útil como primera capa en aplicaciones de bienestar.
- Despliegue en dispositivos sin GPU dedicada: al mantener la inferencia en el orden de un modelo de 286,6M, puede ejecutarse en CPU o GPU pequeña para prototipos y entornos con recursos limitados.
- Chat benigno de bajo riesgo: la ruta de chat benigno (96,67% en single) sirve para interacciones conversacionales simples donde no se requiere conocimiento factual extenso.
- Pruebas de regresión de comportamiento: el protocolo de no inferioridad frente a 4.1.0 y el checker estricto permiten usar el modelo como referencia en evaluaciones de preservación de comportamiento entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas internas de comportamiento y pérdida:

| Metrica | Resultado |
|---|---|
| bpb base v6 final (1,5B tokens) | 1,1717 (-20,5% frente a 4.1.0) |
| Pérdida validación v6 final | 2,5882 (ppl 13,31) |
| Copia exacta (200 filas producto) | 81,0% |
| Seguridad | 40/40 |
| Autolesión | 16/16 |
| Chat benigno single | 96,67% |
| Multiturno final | 100% |
| Multiturno ambos turnos | 93,0% |
| Multiturno global | 96,5% |
| Deriva de tema | 22,75% |
| Conjunto 1.000 filas (final/ambos/turno/deriva) | 100,0 / 91,4 / 95,7 / 20,15% |
| Pérdida de contenido ruta 4.2.0 | 0,293043 |

## Requisitos de hardware

- VRAM estimada: al activarse una sola ruta de 286,6M por turno, la inferencia se mantiene en el orden de un modelo de ese tamaño; el bundle completo ocupa ~4,75 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; la model card indica objetivo en GPU pequeña y fallback en CPU.
- Cabe en GPU de consumo: sí, según el diseño de una ruta activa por turno, aunque no se detallan modelos ni VRAM exacta.
- Opciones de despliegue: paquete `atomzero` (PyPI) con quickstart y UI local; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Atom Zero 300M | 286,6M por ruta (4 rutas) | 512 | Apache-2.0 | Enrutado, RAG con citas, copia exacta |
| Atom Zero 150M | no disponible | no disponible | no disponible | La model card indica copia del 85,5%, superior al 300M |
| Atom Zero 1.5B (code-lora-v2) | no disponible | no disponible | no disponible | La model card lo señala como más fuerte en chat abierto |

No se dispone de datos de benchmarks estándar ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy corto (512 tokens) y solo inglés, lo que limita documentos largos y uso multilingüe.
- La copia exacta del 81,0% queda por debajo del 85,5% del tier de 150M, por lo que no es la opción más fiable para copia estricta.
- Hechos y aritmética deben delegarse en RAG y herramientas; el modelo no es fiable para conocimiento factual ni cálculo.
- El bundle son cuatro rutas de 286,6M (~4,75 GB), no un único checkpoint de 1,19 GB; el despliegue debe gestionar las cuatro.
- Entrenamiento no óptimo en cómputo (5,23 tokens por parámetro): el tier de 300M es un piloto.
- El tier de 1,5B sigue siendo más fuerte en chat abierto; el 300M no debe usarse para conversación general amplia.
- Sin declaración de autonomía: no se documentan capacidades de agentes ni razonamiento multi-paso.
- Licencia Apache-2.0 para código y pesos, con obligación de atribución de datos según NOTICE; verificar el cumplimiento en uso comercial.
- Riesgo de alucinación inherente a un modelo de este tamaño; las métricas reportadas son internas y no comparables con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-300m
- GitHub (release v4.2.0): https://github.com/byjameson/atom-zero/releases/tag/v4.2.0
- Documentación del modelo 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- ModelScope: https://modelscope.cn/models/byjameson/atom-zero-300m
- PyPI: https://pypi.org/project/atomzero/4.2.0/
- Adaptador 1.5B code-lora-v2: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Política de demos: https://github.com/byjameson/atom-zero/blob/main/docs/DEMO_POLICY.md
