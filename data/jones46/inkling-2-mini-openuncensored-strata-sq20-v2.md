# jones46/Inkling-2-Mini-OpenUncensored-Strata-SQ20-v2

## Resumen

Inkling 2 Mini OpenUncensored · Strata SQ20 v2 es un checkpoint derivado de la familia Inkling 2 Mini de Thinking Machines Lab, publicado por el usuario jones46. El modelo parte de la versión ya fusionada de OpenUncensored (que relaja los mecanismos de rechazo del modelo original) y le superpone la receta de pesos SQ20 v2 del equipo Strata. Concretamente, sustituye las proyecciones de salida de atención (`attn.wo_ud.weight`) de las capas 4 a 23 por las del modelo OpenUncensored, manteniendo el resto de la estructura oficial intacta.

El resultado es un modelo multimodal de tipo image-text-to-text empaquetado en el formato propietario `.strata`, con un archivo principal de unos 19,37 GB y un módulo de visión separado de 636 MB. La ventana de contexto configurada en las pruebas es de 262.144 tokens, con soporte de decodificación especulativa mediante DFlash 2 y un presupuesto de expertos de 14,66 GiB, lo que sugiere una arquitectura MoE con 3.072 expertos.

Es relevante porque combina tres piezas poco habituales: una familia base con modo de razonamiento explícito, una variante sin censura y un pipeline de pesos soberano (Strata) que permite ejecución local en una sola GPU profesional. La licencia es Apache 2.0, aunque el modelo original queda cubierto además por la política de uso aceptable de Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE); 3.072 expertos según la model card; incluye DSpark y tablas de calibración |
| Parametros totales | no disponible (el repo ocupa 20,0 GB; el peso principal 19.374.768.128 bytes) |
| Parametros activos | no disponible (presupuesto de expertos configurado: 14,66 GiB) |
| Longitud de contexto | 262.144 tokens (configuración de referencia en las pruebas) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formato propietario `.strata` (matrices BF16 en las capas sustituidas) |
| Idiomas soportados | no disponible; las pruebas documentadas son en chino |
| Licencia | Apache 2.0 (con política de uso aceptable del modelo original) |
| Formato de pesos | `.strata` (propietario); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con mezcla de expertos. La model card indica que el archivo conserva los 3.072 expertos, el módulo DSpark y las tablas de calibración del SQ20 v2 oficial, y que la única modificación respecto a ese checkpoint son las proyecciones de salida de atención de las capas 4 a 23. Cada matriz sustituida tiene forma 2.304 × 3.072 en BF16 y se verificó tensor a tensor contra la versión fusionada de OpenUncensored. La similitud de bytes con el SQ20 v2 oficial es del 99,1993 %; las únicas diferencias binarias adicionales son 32 bytes de cabecera con el checksum del tronco.

No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla innovaciones de atención más allá del uso de decodificación especulativa DFlash 2 (beam 1 con borrador adaptativo) y de un modo de razonamiento con presupuesto configurable (intensidad "high", presupuesto de 4.096 tokens y salida máxima de 32.768). El pipeline de inferencia reportado es Strata 0.2.23 con Inkling CUDA 0.1.71.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento explícito (etiquetas think) y presupuesto de tokens configurable.
- Comprensión de imágenes: el módulo Vision v2 permite leer texto y números en PNG; en la prueba documentada devolvió `MANGO 57` de forma literal.
- Uso de herramientas (tool calling): las pruebas registran entre 92 y 153 llamadas por tarea en escenarios de modificación de código.
- Ejecución de agentes autónomos en entornos de trabajo: el modelo completó tareas de edición de código en un espacio de trabajo limpio sin intervención.
- Contexto largo: manejo verificado de entradas de 260.145 tokens con recuperación correcta de marcadores ocultos.
- Procesamiento por lotes concurrente: seis peticiones independientes en paralelo, con recuperación correcta de marcadores en frío y en caliente.
- Decodificación especulativa mediante DFlash 2 para reducir latencia en generación.

## Casos de uso

- Modificación de bases de código con agentes: el modelo puede recibir una tarea de cambio en una aplicación (por ejemplo, aislar la base de datos por sesión de usuario) y ejecutar ediciones, llamadas a herramientas y verificación en un espacio de trabajo. En las pruebas resolvió 39/39 comprobaciones en dos de tres intentos sobre una tarea MySQL en chino.
- Asistencia en migraciones de esquema: con 262.144 tokens de contexto puede cargar varios archivos de un proyecto y razonar sobre dependencias entre capas antes de proponer cambios.
- Análisis de documentación técnica extensa: la ventana de contexto permite ingerir manuales completos o conjuntos de especificaciones y responder preguntas con recuperación verificada de fragmentos concretos.
- Procesamiento de capturas y diagramas: el módulo Vision v2 permite extraer texto de imágenes (PNG) para tareas de digitalización o verificación de contenido visual.
- Automatización de pipelines internos con tool calling: el modelo puede encadenar llamadas a funciones en flujos de CI/CD o de gestión de incidencias, con un presupuesto de razonamiento ajustable para controlar coste.
- Despliegue local en una sola GPU profesional: al ejecutarse en una RTX PRO 5000 Blackwell de 72 GB con el runtime Strata, es viable para equipos que necesitan inferencia privada sin depender de API externa.
- Evaluación de modelos sin censura en investigación: útil para estudiar el comportamiento de rechazo y la calidad de respuestas en dominios sensibles, siempre bajo revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son pruebas internas del autor:

| Prueba | Resultado | Detalle |
|---|---|---|
| Tarea MySQL (39 comprobaciones), intento 1 | 39/39 | 17 min 05 s, 153 llamadas, 78.807 tokens |
| Tarea MySQL, intento 2 | 39/39 | 12 min 40 s, 107 llamadas, 65.468 tokens |
| Tarea MySQL, intento 3 | 31/39 | 8 min 29 s, 106 llamadas, 47.137 tokens |
| Nueva pestaña de consulta (no incluida en las 39) | 0/3 | fallo sistemático en los tres intentos |
| Prueba ciega "cargar más historial" | 20/20 en tres rondas | 10 min 06 s, 12 min 12 s y 7 min 45 s; 126, 100 y 92 llamadas |
| Entrada larga de 260.145 tokens | correcta | 175,987 s en frío; 1,143 s en caliente con reutilización de 260.144 tokens |
| Concurrencia de seis peticiones | marcadores correctos en frío y caliente | con exigencia de una única llamada a herramienta: 4/6 en frío y 5/6 en caliente |
| Reconocimiento de texto en imagen | correcto | devolvió `MANGO 57` |

## Requisitos de hardware

- VRAM estimada: el peso principal ocupa unos 19,37 GB y el módulo de visión 0,64 GB; la configuración de referencia reserva 14,66 GiB de presupuesto de expertos, por lo que se recomienda un mínimo de 24 GB y, para contexto completo de 262.144 tokens con KV en FP16 y seis ranuras, 48-80 GB.
- GPU validadas: NVIDIA RTX PRO 5000 Blackwell de 72 GB (única configuración verificada por el autor).
- GPU recomendadas por categoría: A100 80 GB, H100 80 GB y RTX PRO 6000 para contexto largo; en consumer, RTX 4090 (24 GB) o RTX 5090 (32 GB) solo con contexto reducido y posiblemente cuantización, no documentada.
- Despliegue: el runtime soportado es Strata 0.2.23 con Inkling CUDA 0.1.71 y DFlash 2. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.strata`.
- Latencia y throughput: 175,987 s para una entrada de 260.145 tokens en frío y 1,143 s en caliente con caché de prefijo; no se publican tokens por segundo en generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini OpenUncensored Strata SQ20 v2 | no disponible (3.072 expertos) | 262.144 | Sí (Vision v2) | Apache 2.0 | `.strata` |
| thinkingmachines/Inkling-2-Mini (base original) | no disponible | no disponible | Sí | no disponible | no disponible |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | Sí | no disponible | no disponible |
| strata-engine/Inkling-2-Mini-Strata | no disponible | no disponible | Sí | no disponible | `.strata` |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría. La comparación se limita a la procedencia y al linaje de pesos.

## Limitaciones y advertencias

- El modelo está afinado para reducir rechazos: OpenUncensored indica que responde con más frecuencia a peticiones que el original rechazaría, incluidas las potencialmente dañinas. No se ha medido la tasa de rechazo.
- Riesgo elevado de alucinación en tareas de código y en recuperación de información; las pruebas muestran un fallo sistemático (0/3) en un caso concreto de nueva pestaña de consulta.
- Variabilidad entre ejecuciones: la misma tarea MySQL pasó de 39/39 a 31/39 en el tercer intento, con menor tiempo y menos tokens.
- Idiomas: no se declaran idiomas soportados; las pruebas documentadas son en chino y no hay evidencia de calidad en castellano.
- Formato propietario `.strata`: sin soporte en el ecosistema estándar (vLLM, llama.cpp, GGUF), lo que limita portabilidad y reproducibilidad.
- Dependencia de versiones fijas de Strata, Inkling CUDA, DFlash 2 y tokenizer; cambios de versión pueden alterar el comportamiento.
- La licencia Apache 2.0 cubre los pesos, pero la política de uso aceptable de Thinking Machines Lab se aplica explícitamente a las versiones modificadas; es obligatorio revelar las limitaciones conocidas al desplegar ante usuarios finales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validación comunitaria independiente.
- El modelo base y el proceso de fusión no están documentados en detalle; la verificación se limita a la comparación tensor a tensor de las capas sustituidas.

## Enlaces

- [Hugging Face: jones46/Inkling-2-Mini-OpenUncensored-Strata-SQ20-v2](https://huggingface.co/jones46/Inkling-2-Mini-OpenUncensored-Strata-SQ20-v2)
- [Modelo base: OpenUncensored/Inkling-2-Mini-Uncensored](https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored)
- [Modelo base: strata-engine/Inkling-2-Mini-Strata](https://huggingface.co/strata-engine/Inkling-2-Mini-Strata)
- [Modelo original: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Política de uso aceptable de Thinking Machines Lab](https://thinkingmachines.ai/model-acceptable-use-policy/)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
