# ambitionmagician/drbrentallenjensen-geomorphology

## Resumen

`ambitionmagician/drbrentallenjensen-geomorphology` es un modelo especializado en geomorfología, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino del modelo base `HuggingFaceTB/SmolLM3-3B` de HuggingFaceTB, con un adaptador especializado fusionado y cuantizado a GGUF Q4_K_M. Su propósito es ofrecer respuestas claras sobre formas del terreno y procesos geomorfológicos en hardware doméstico, de forma totalmente offline y sin dependencia de servicios en la nube.

El modelo cuenta con aproximadamente 3.075 millones de parámetros (heredados de SmolLM3-3B) y se distribuye con una licencia Apache-2.0 permisiva, lo que facilita su uso comercial y su despliegue en entornos de campo o educativos. El autor publica el modelo como "demo gratuita" de un kit Pro más completo que combinaría un especialista mayor con una biblioteca de referencia consultable. El modelo está orientado exclusivamente al idioma inglés y su pipeline es de generación de texto conversacional.

La relevancia actual radica en dos factores: primero, demuestra el patrón de "especialización vertical" sobre modelos pequeños (3B), que permite obtener mejoras notables en un dominio concreto con coste de inferencia muy bajo; segundo, su cuantización GGUF Q4_K_M (~1.9 GB) lo hace viable en portátiles y equipos sin GPU dedicada, algo relevante para aplicaciones de investigación de campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B), no disponible el detalle interno |
| Parametros totales | 3.075.098.624 (~3.07 mil millones) |
| Parametros activos | no disponible (no es MoE, según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye a partir de `HuggingFaceTB/SmolLM3-3B`, un transformer de aproximadamente 3B parámetros, sobre el cual el autor fusionó un adaptador especializado en geomorfología. Posteriormente el modelo resultante se cuantizó a GGUF en formato Q4_K_M, produciendo un artefacto de unos 1.9 GB en el repositorio. Los detalles concretos del adaptador (rango LoRA, datos de entrenamiento, número de tokens del dataset de especialización, y si hubo etapas de alineamiento como RLHF o DPO) no están disponibles en la información proporcionada.

El único dato cuantitativo de entrenamiento publicado es una "sealed exam receipt": una mejora de +0,6722 en F1 medio sobre conjuntos de tokens respecto al modelo base en un examen de geomorfología held-out del autor, compuesto por ejercicios templados en la misma distribución. El propio autor advierte explícitamente que esta puntuación de drill no equivale a una garantía en campo. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la cuantización GGUF para despliegue en hardware limitado.

## Capacidades

- Generación de texto conversacional en inglés especializada en geomorfología (valles, dunas, terrazas, procesos erosivos, lectura del paisaje).
- Explicación didáctica de conceptos: simplificación de ideas, comparación de opciones, resolución de ejemplos paso a paso.
- Funcionalidad de tutoría: generar preguntas de examen, simular cuestionarios previos a una prueba, redactar preguntas para consultar a un experto real.
- Evaluación orientativa de riesgo de erosión a partir de descripciones textuales.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; es un modelo de 3B conversacional sin indicación de modo thinking ni etiquetas think.
- Capacidades multilingües: limitadas al inglés.
- Capacidades visuales o de audio: no disponibles.
- Ejecución completamente offline en hardware de consumo, lo que permite su uso en campo sin conexión.

## Casos de uso

- **Tutoría educativa de geomorfía en aula**: el modelo puede responder preguntas sobre formas del terreno, comparar procesos erosivos y generar cuestionarios de repaso para estudiantes universitarios de grado en Geografía o Geología, funcionando sin conexión en portátiles de aula.
- **Apoyo a trabajo de campo sin cobertura**: al ejecutarse offline en GGUF Q4_K_M (~1.9 GB) mediante Ollama o llama.cpp, un investigador puede consultar terminología y procesos geomorfológicos en zonas remotas sin acceso a la nube.
- **Generación de borradores de material didáctico**: el modelo puede redactar explicaciones simplificadas de un valle, una terraza fluvial o un campo de dunas como base para preparar fichas de asignatura, guiones de prácticas o material de divulgación.
- **Preparación de entrevistas con expertos**: útil para que un estudiante o técnico redacte preguntas razonadas que luego planteará a un geomorfólogo profesional, aprovechando su conocimiento del dominio pero sin sustituir el juicio experto.
- **Asistente personal de estudio para oposiciones o certificaciones**: permite generar y responder drills de repaso, explicar por qué dos clasificaciones de un mismo relieve difieren, y recorrer ejemplos resueltos con explicaciones paso a paso.
- **Primer filtro en triaje de interpretación de paisajes**: en un contexto de investigación o docencia, puede usarse como herramienta exploratoria para generar hipótesis interpretativas que después se validan con literatura primaria o con expertos.
- **Generación de resúmenes descriptivos para informes preliminares**: puede ayudar a redactar descripciones preliminares de un paisaje o de un proceso, siempre con la advertencia de verificar cualquier dato científico contra fuentes primarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato publicado por el autor es una métrica propia de evaluación interna: una mejora de **+0,6722** en F1 medio de conjuntos de tokens sobre el modelo base `HuggingFaceTB/SmolLM3-3B`, medida en un examen held-out de geomorfología con drills templados en la misma distribución. Se trata de una métrica de autor, no de un benchmark estándar (MMLU, HumanEval, GSM8K, etc.), y por tanto no es comparable directamente con resultados de terceros.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con la cuantización GGUF Q4_K_M (~1.9 GB de pesos), se puede ejecutar cómodamente en GPUs con 4 GB o más de VRAM, y también en CPU pura con suficiente RAM (recomendable al menos 6-8 GB de RAM del sistema para el modelo cargado y el estado de decodificación).
- **GPU recomendadas**: no disponible una recomendación específica del autor. Por tamaño, cualquier GPU con ≥4 GB (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100, etc.) puede ejecutar esta cuantización; modelos mayores solo aportan margen de contexto y throughput.
- **Consumer GPU**: sí, cabe en GPUs de consumo ampliamente disponibles (por ejemplo, incluso en equipos integrados con 4-8 GB).
- **Opciones de despliegue**: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geomorphology`), llama.cpp y cualquier runner compatible con GGUF; también debería ser compatible con vLLM o TGI si se dispone de una versión no cuantizada (no publicada). Solo se distribuye GGUF Q4_K_M, por lo que llama.cpp/Ollama son las vías directas publicadas.
- **Latencia y throughput estimados**: no disponible. Con un modelo de 3B en Q4_K_M es razonable esperar decenas de tokens por segundo en GPUs de consumo y unos pocos tokens por segundo en CPU, pero el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-geomorphology | ~3.07B | no disponible | +0,6722 F1 de tokens sobre SmolLM3-3B en drill interno de geomorfología (dato del autor) | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | ~3B | no disponible en esta ficha | Base de referencia; menor F1 en el examen del autor | Apache-2.0 | Hugging Face (modelo abierto) |
| Otros modelos especialistas de dominio comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable bien identificado es el modelo base `HuggingFaceTB/SmolLM3-3B`, al cual este especialista supera en la métrica interna del autor. No hay información proporcionada sobre otros especialistas de geomorfología empaquetados como GGUF para establecer comparaciones adicionales fiables.

## Limitaciones y advertencias

- **Es un modelo pequeño (3B) y por tanto propenso a alucinaciones**: el propio autor advierte que "puede ser fluido y estar equivocado", y recomienda verificar cualquier dato crítico contra fuentes primarias.
- **Restricción de idioma**: el modelo está orientado únicamente al inglés; no se ha anunciado soporte para castellano ni otros idiomas, por lo que su uso en entornos hispanohablantes requeriría prompts en inglés o una evaluación previa caso por caso.
- **Métricas de entrenamiento débilmente validadas**: la única evaluación publicada es un "sealed exam receipt" del propio autor con drills templados en la misma distribución; no hay benchmarks estándar ni evaluación por terceros, así que no debe asumirse que el rendimiento se mantenga fuera de esa distribución.
- **Sin garantía para uso profesional**: el autor indica explícitamente que es una ayuda de estudio y referencia, no un sustituto de juicio profesional cualificado, normativa vigente ni procedimientos de sitio.
- **Demo gratuita de un producto Pro**: la model card la presenta como versión demo gratuita del kit Pro de pago del autor; el alcance funcional puede estar limitado en comparación con la versión comercial.
- **Licencia Apache-2.0**: permite uso comercial, modificación y redistribución con las condiciones estándar de atribución y aviso de licencia. No se indican restricciones adicionales de uso comercial.
- **Longitud de contexto no especificada**: al no estar publicada, no se debe asumir una ventana larga; aplicaciones que requieran contexto extenso deben validarse empíricamente antes de desplegar.
- **Sesgos conocidos**: no disponibles de forma específica en la información proporcionada, pero al derivar de un modelo base generalista, se heredan los sesgos del mismo, que deben ser considerados en usos didácticos o divulgativos.
- **Caveat para producción**: no se han publicado auditorías de seguridad, evaluaciones de toxicidad ni pruebas de robustez frente a prompts adversarios; no se recomienda su uso en producción sin una evaluación propia del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geomorphology
- Versión en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geomorphology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
