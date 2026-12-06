# DavidSeyserHF/stream-1-moe

## Resumen

Stream-1-MoE es la variante de mezcla de expertos (MoE) del modelo Stream-1, desarrollada por DavidSeyserHF. Se trata de un transformer con bucles recurrentes (looped transformer) de 15.301.615.617 parámetros totales, de los cuales aproximadamente 8.660 millones permanecen activos en cada paso de inferencia gracias a un esquema de 4 expertos con enrutamiento top-2. El modelo incorpora además cuatro bucles recurrentes (R=4), lo que da lugar a 96 capas virtuales efectivas, y se ha construido mediante un proceso de sparse upcycling funcionalmente preservador a partir del modelo base Stream-1.

La relevancia del modelo reside en su enfoque de arquitectura: combina la eficiencia computacional de un MoE con la profundidad efectiva que aportan los bucles recurrentes, manteniendo una paridad exacta con el modelo denso original en el paso 0 del entrenamiento (top1_match del 100,00% verificado). Además, el autor documenta un enrutamiento dinámico entre bucles: el 41,28% de las capas de token cambian su experto principal entre el bucle 1 y el bucle 4, con un enrutamiento equilibrado (aux = 1,0085) y una especialización emergente por dominio (herramientas hacia el experto E1, Python hacia E2, matemáticas hacia E3).

El modelo está orientado a razonamiento, uso de herramientas y flujos agénticos, con un entrenamiento de ajuste fino sobre un mix de datos que incluye KodCode-R1, OpenR1-Math-220k, Hermes Function Calling y UltraChat. La licencia es Apache 2.0 y el repositorio ocupa 30,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE), 4 expertos, top-2 activos, R=4 bucles recurrentes (96 capas virtuales) |
| Parametros totales | 15.301.615.617 |
| Parametros activos | Aproximadamente 8.660 millones (8.66B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (aproximadamente 9,2 GB segun la model card); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (custom_code) |

## Arquitectura y entrenamiento

Stream-1-MoE es un transformer con bucles recurrentes en el que un mismo bloque se reutiliza cuatro veces (R=4), generando 96 capas virtuales a partir de los parámetros físicos del modelo. Sobre esta estructura se aplica una capa de mezcla de expertos con 4 expertos y enrutamiento top-2, de modo que cada token activa dos expertos por capa. El modelo se creó mediante sparse upcycling a partir de Stream-1, un proceso que expande las FFN densas en expertos dispersos preservando la función original: el autor verifica una paridad exacta en el paso 0 con top1_match = 100,00% mediante upcycling de FFN disperso con pares ±Δ.

El ajuste fino posterior (documentado hasta el paso 1000) se realizó sobre una mezcla de datos compuesta por KodCode-R1 (35%), OpenR1-Math-220k (25%), Hermes Function Calling (25%, con etiquetas tool_call) y UltraChat (15%). Esta composición busca preservar y reforzar la especialización por dominio que emerge del enrutamiento: herramientas hacia el experto E1, Python hacia E2 y matemáticas hacia E3. El enrutamiento entre bucles es dinámico: el 41,28% de las capas de token (1.793 de 4.344) cambian su experto top-1 entre el bucle 1 y el bucle 4, con un coeficiente auxiliar de equilibrio de 1,0085. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset preentrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con especial énfasis en razonamiento matemático gracias al entrenamiento sobre OpenR1-Math-220k.
- Generación de código, reforzada por el entrenamiento sobre KodCode-R1 y la especialización del experto E2 en Python.
- Uso de herramientas y function calling, con un 25% del mix de ajuste dedicado a Hermes Function Calling y etiquetas tool_call.
- Comportamiento agéntico y razonamiento multi-paso, según los tags del modelo (agentic, tool-use, reasoning).
- Especialización por dominio emergente a través del enrutamiento entre expertos y entre bucles.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking o vision: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en producción: el modelo puede generar y revisar código Python aprovechando la especialización del experto E2 y su entrenamiento sobre KodCode-R1, integrándose en pipelines de revisión automatizada o generación de parches.
- Razonamiento matemático asistido: adecuado para resolver problemas de varios pasos y verificar demostraciones, gracias al ajuste sobre OpenR1-Math-220k y a la profundidad efectiva de 96 capas virtuales.
- Agentes con uso de herramientas: el soporte de function calling y las etiquetas tool_call permiten construir agentes que invocan APIs, consultan bases de datos o ejecutan comandos en flujos multi-paso.
- Automatización de atención al cliente con razonamiento: el modelo puede gestionar conversaciones multi-turno que requieran consultar sistemas externos mediante herramientas, aunque la longitud de contexto no está documentada.
- Enrutamiento especializado en pipelines híbridos: la especialización por dominio (herramientas, Python, matemáticas) permite usar el modelo como clasificador o generador especializado dentro de un sistema mayor, delegando cada tipo de tarea al experto correspondiente.
- Investigación sobre arquitecturas MoE y looped transformers: el modelo sirve como caso de estudio reproducible de sparse upcycling con paridad funcional y enrutamiento dinámico entre bucles, útil para experimentos académicos.
- Despliegue en entornos con VRAM limitada: con cuantización de 4 bits ocupa aproximadamente 9,2 GB, lo que permite ejecutarlo en GPUs de consumo para prototipos y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas del proceso de upcycling y enrutamiento (top1_match = 100,00% en el paso 0, 41,28% de cambio de experto top-1 entre bucles, aux = 1,0085), no resultados en MMLU, HumanEval, GSM8K ni otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,2 GB en cuantización de 4 bits según la model card; en precisión completa (FP16/BF16) se requerirían del orden de 30 GB o más para los 15,3B parámetros totales.
- GPU recomendadas: para cuantización de 4 bits, GPUs de consumo con 12-16 GB o más (RTX 4070 Ti, RTX 4080, RTX 4090); para precisión completa, A100 40 GB, H100 o GPUs profesionales con 32 GB o más.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits (aproximadamente 9,2 GB), aunque el requisito exacto depende del contexto y del runtime.
- Opciones de despliegue: el modelo requiere custom_code, por lo que necesita cargarse con transformers y trust_remote_code=True; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Stream-1-MoE | 15,30B | ~8,66B | No disponible | Apache 2.0 | Looped MoE con R=4 y upcycling desde Stream-1 |
| Stream-1 (modelo base) | No disponible | No disponible | No disponible | No disponible | Modelo denso del que deriva; sin datos de parámetros en la información |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) en términos de rendimiento o disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse parcialmente sobre UltraChat y datasets de código y matemáticas, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: no cuantificado; como modelo generativo sin benchmarks publicados, el riesgo es desconocido y debe evaluarse en el dominio de despliegue.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en conversaciones largas o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de código personalizado (custom_code) que debe auditarse antes de producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, fue creado en diciembre de 2026 y no cuenta con validación externa ni benchmarks públicos; la paridad funcional documentada se refiere al paso 0 del upcycling, no al rendimiento final.
- El ajuste fino solo está documentado hasta el paso 1000, por lo que el grado de convergencia final es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/DavidSeyserHF/stream-1-moe
- Modelo base Stream-1: https://huggingface.co/DavidSeyserHF/stream-1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
