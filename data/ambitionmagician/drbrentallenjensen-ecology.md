# ambitionmagician/drbrentallenjensen-ecology

## Resumen

Ecology Specialist (Demo) es un modelo de generación de texto especializado en ecología, construido a partir de SmolLM3-3B de HuggingFaceTB mediante la fusión de un adaptador de especialidad y cuantización a GGUF Q4_K_M. Lo publica Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research, bajo identificador `ambitionmagician/drbrentallenjensen-ecology`.

Resuelve un problema acotado: ofrecer respuestas educativas en inglés sobre dinámicas de poblaciones, estructura de comunidades, servicios ecosistémicos, redes tróficas y modelización ecológica en equipos convencionales y sin conexión a la nube ni creación de cuentas. Por su tamaño (3.075 millones de parámetros en el modelo base, archivo de 1,9 GB) y su formato GGUF, está pensado para ejecutarse en portátiles mediante Ollama o llama.cpp.

Su relevancia es sobre todo práctica: demuestra un patrón de especialización de bajo coste (adaptador fusionado sobre una base de 3B cuantizada) para nichos científicos. El autor reporta una ganancia de +0,7224 en F1 medio por conjunto de tokens sobre el modelo base en su examen interno de ecología, aunque se trata de ejercicios plantillados en distribución y no de una validación de campo. No hay resultados publicados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de SmolLM3-3B (adaptador de especialidad fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única distribución publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, una base de 3.075 millones de parámetros. Sobre ella se aplicó un adaptador de especialidad en ecología que después se fusionó en los pesos, y el resultado se cuantizó a GGUF Q4_K_M (aproximadamente 1,9 GB de archivo). La model card no detalla la arquitectura interna de la base, el tipo de adaptación (LoRA, QLoRA u otra), los datos de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO.

La única métrica de entrenamiento declarada es la "recibo" interna: una diferencia de +0,7224 en F1 medio por conjunto de tokens frente al modelo base en un examen de ecología mantenido aparte, compuesto por ejercicios plantillados en distribución. El propio autor advierte que una puntuación de ejercicios de este tipo no garantiza el comportamiento en aplicaciones reales.

## Capacidades

- Generación de texto en inglés orientada a preguntas educativas de ecología: dinámicas de poblaciones, estructura de comunidades, servicios ecosistémicos, redes tróficas y modelización ecológica.
- Explicaciones simplificadas, comparación de opciones y resolución de ejemplos guiados paso a paso.
- Generación de preguntas de repaso y simulación de cuestionarios de examen.
- Ayuda a redactar preguntas para consultar a un especialista real.
- Ejecución totalmente local y sin conexión, sin cuentas ni acceso a la nube.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el pipeline de text-generation.
- No se documentan tool calling, function calling, uso como agente, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Estudio autónomo de ecología: el modelo actúa como compañero de repaso respondiendo preguntas conceptuales y generando cuestionarios, aprovechando que funciona sin conexión para estudiar en cualquier sitio.
- Docencia y preparación de material: sirve para producir borradores de explicaciones y preguntas de examen, que el docente revisa contra fuentes primarias antes de publicar.
- Modelización de crecimiento de poblaciones: se puede pedir al modelo que describa los supuestos y el desarrollo de un ejemplo concreto (por ejemplo, un modelo logístico) como apoyo de cálculo previo.
- Evaluación de cambios de hábitat: útil para ordenar conceptos y variables relevantes (indicadores, métricas, servicios afectados) antes de un análisis más formal.
- Trabajo de campo sin cobertura: al ejecutarse sobre Ollama en un portátil, permite consultar conceptos y métodos en lugares sin acceso a internet.
- Formación de personal no experto: explica términos ecológicos en lenguaje llano a perfiles técnicos, gestores o público general, con la advertencia de verificar la información.
- Clasificación y filtrado terminológico: como base para etiquetar consultas o documentos de temática ecológica, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una métrica propia: delta +0,7224 de F1 medio por conjunto de tokens sobre el modelo base en su examen interno de ecología (ejercicios plantillados en distribución). Se reproducen a continuación los datos tal como aparecen, sin comparación con modelos externos:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Examen interno de ecología (autor) | Delta F1 medio por conjunto de tokens vs. base | +0,7224 |
| MMLU, HumanEval, GSM8K u otros | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa unos 1,9 GB; con el cargador y el contexto habituales, cabe en GPUs con 4 GB de VRAM o más, y también en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Consumer GPU: sí, cabe en tarjetas de gama media y baja (4 GB o más) y en muchos portátiles integrados mediante ejecución en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ecology`) y cualquier ejecutor compatible con llama.cpp que cargue GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han aportado datos de benchmarks ni de rendimiento que permitan una comparación cuantitativa. Se ofrece una comparación estructural con la base y con alternativas de tamaño equivalente en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-ecology | 3.075.098.624 | no disponible | Apache-2.0 | GGUF | solo métrica interna del autor |
| HuggingFaceTB/SmolLM3-3B | 3.075.098.624 | no disponible | Apache-2.0 (según base) | safetensors / GGUF | no disponible en esta ficha |
| Llama 3.2 3B | no disponible en esta ficha | no disponible | licencia Llama | GGUF | no disponible en esta ficha |
| Qwen2.5 3B | no disponible en esta ficha | no disponible | Apache-2.0 | GGUF | no disponible en esta ficha |

Los dos últimos se incluyen solo como referencias de categoría (modelos de 3B con variantes GGUF); no hay datos en la información proporcionada para compararlos con este modelo.

## Limitaciones y advertencias

- Es un modelo pequeño (3B) cuantizado a Q4_K_M: el propio autor advierte de que "puede ser fluido y equivocado" y recomienda verificar cualquier dato crítico contra fuentes primarias.
- Riesgo de alucinación apreciable en cifras, especies, normativa y referencias bibliográficas; la cuantización Q4_K_M añade pérdida de precisión frente a los pesos originales.
- Solo inglés: no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada; no conviene asumir ventanas largas y hay que validar el máximo que admite el ejecutor.
- Sesgos: no se documentan evaluaciones de sesgo; la base SmolLM3-3B puede introducir sesgos propios que el adaptador de ecología no corrige.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un modelo derivado con adaptador fusionado conviene conservar avisos de atribución y revisar las condiciones de la base.
- No sustituye juicio profesional licenciado, normativa vigente ni protocolos de campo.
- La métrica de +0,7224 procede de un examen interno del autor con ejercicios plantillados en distribución, sin revisión independiente; no es una garantía de rendimiento en producción.
- La model card incluye direcciones de donación (bitcoin y ethereum); se transcriben como información del autor y no implican recomendación alguna.
- El modelo se presenta como "demo" gratuita de un taller más amplio con kits de pago; expectativas de soporte y actualización limitadas (última actualización de metadatos: 2026-12-30, 348 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ecology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ecology
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Paper, blog o repositorio adicionales: no disponible
