# ambitionmagician/drbrentallenjensen-geostatistics

## Resumen
`ambitionmagician/drbrentallenjensen-geostatistics` es un modelo especializado en geoestadística publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se distribuye como cuantización GGUF Q4_K_M de un ajuste sobre el modelo base `HuggingFaceTB/SmolLM3-3B`, con los pesos del adaptador del especialista fusionados en el modelo base. El problema que aborda es el apoyo al razonamiento geoestadístico: autocorrelación espacial, modelado de variogramas, kriging y cuantificación de incertidumbre en conjuntos de datos de ciencias de la tierra.

El modelo tiene 3.075.098.624 parámetros en pesos completos (según los metadatos del Hub) y se presenta como una edición demo gratuita que funciona sin conexión en hardware convencional. Su relevancia actual es acotada pero concreta: cubre un nicho profesional (estadística espacial aplicada) con un modelo de 3B ejecutable localmente, con licencia Apache-2.0 y compatible con Ollama y llama.cpp. El autor declara una mejora de +0.4778 de F1 medio por conjuntos de tokens sobre el modelo base en un examen retenido de geoestadística, aunque se trata de ejercicios plantillados dentro de la distribución y no de una garantía de campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: HuggingFaceTB/SmolLM3-3B; el adaptador del especialista se presenta fusionado) |
| Parametros totales | 3.075.098.624 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada descrita en la model card) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`; repositorio de 1.9 GB) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la información proporcionada; el modelo se construye sobre `HuggingFaceTB/SmolLM3-3B`, al que se le fusiona un adaptador especializado en geoestadística y se cuantiza a GGUF Q4_K_M (aproximadamente 1.9 GB). No se especifican el tipo de transformer del base, el número de capas, las dimensiones de atención ni si existen innovaciones como atención lineal o decodificación especulativa.

Tampoco se publican el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación. El único dato de entrenamiento disponible es la métrica del autor: un incremento de +0.4778 en F1 medio por conjuntos de tokens sobre el modelo base en un examen retenido de geoestadística compuesto por ejercicios plantillados dentro de la distribución.

## Capacidades
- Generación de texto conversacional en inglés, con orientación a explicaciones didácticas de conceptos geoestadísticos.
- Soporte declarado para razonar sobre autocorrelación espacial, modelado de variogramas, kriging y cuantificación de incertidumbre en estimaciones de recursos.
- Apoyo a decisiones de muestreo (dónde muestrear a continuación) y comparación de opciones metodológicas.
- Elaboración de ejemplos trabajados paso a paso y generación de preguntas de estudio o para consultar a un experto.
- Ejecución totalmente offline, sin dependencia de servicios en la nube ni de autenticación.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido. Tampoco se menciona capacidad multilingüe más allá del inglés.

## Casos de uso
- Estudio autónomo de geoestadística en campo o sin conexión: el modelo funciona en local en hardware convencional y puede usarse para revisar definiciones de variogramas, nugget, rango y meseta sin acceso a internet.
- Explicación y comparación de métodos de interpolación: útil para contrastar kriging ordinario, kriging universal u otros esquemas antes de decidir una metodología, con la advertencia de verificar los resultados.
- Apoyo a la planificación de campañas de muestreo: el modelo puede proponer criterios para seleccionar nuevas localizaciones a partir de un diseño espacial descrito en lenguaje natural.
- Formación y preparación de exámenes: generación de preguntas de repetición y ejemplos resueltos para estudiantes de ciencias de la tierra, aprovechando su orientación de "compañero de estudio".
- Borradores de documentación técnica y notas de incertidumbre: redacción de secciones explicativas sobre cuantificación de incertidumbre en estimaciones de recursos, siempre con revisión humana posterior.
- Apoyo a la revisión de conceptos en equipos de exploración: consultas rápidas sobre terminología y supuestos de modelos espaciales durante reuniones o visitas de campo donde no hay conectividad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada por el autor es interna: +0.4778 de F1 medio por conjuntos de tokens sobre el modelo base en un examen retenido de geoestadística con ejercicios plantillados dentro de la distribución, que no debe interpretarse como garantía de rendimiento en entornos reales.

## Requisitos de hardware
- Cuantización GGUF Q4_K_M: el repositorio ocupa 1.9 GB, por lo que el fichero de pesos ronda ese tamaño; la VRAM necesaria para inferencia con contexto moderado se sitúa en el entorno de 3 a 4 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 4-6 GB de VRAM permitiría cargar la cuantización Q4_K_M, y también es viable en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB de VRAM o más; el autor destaca que funciona en "hardware convencional".
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geostatistics`) y cualquier ejecutor compatible con llama.cpp.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-geostatistics | 3.075.098.624 (pesos completos) | no disponible | Geoestadística, GGUF Q4_K_M | Apache-2.0 | Ollama y Hugging Face |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B (aprox.) | no disponible en la información proporcionada | Modelo generalista de texto | Apache-2.0 | Hugging Face |
| Alternativas especializadas en geoestadística | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados comparables en la búsqueda realizada. El modelo base `SmolLM3-3B` es la referencia natural, pero no se documentan aquí métricas públicas de dicho base ni del especialista fuera del examen interno del autor.

## Limitaciones y advertencias
- El propio autor advierte que es un modelo pequeño de demostración que "puede ser fluido y estar equivocado": el riesgo de alucinación es relevante, especialmente en cifras, métodos y recomendaciones geoestadísticas.
- No sustituye el criterio profesional con licencia, la normativa vigente ni los procedimientos de emplazamiento; debe verificarse cualquier dato crítico contra fuentes primarias.
- La métrica de +0.4778 de F1 proviene de un examen plantillado dentro de la distribución y no constituye evidencia de rendimiento en datos de campo reales.
- El soporte lingüístico declarado es únicamente inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas con documentos largos o series de datos extensas.
- En la información disponible no se documentan sesgos específicos; al ser un derivado de un modelo generalista, pueden persistir los sesgos del base.
- La licencia Apache-2.0 permite uso comercial, pero no se aporta documentación sobre la procedencia exacta del dataset del adaptador especialista ni sobre sus condiciones de uso subyacentes.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geostatistics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geostatistics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit del autor (referencia comercial): https://drbrentallenjensen.gumroad.com/l/omzde
