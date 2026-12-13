# alea-institute/alea-2.5b-preview

## Resumen

ALEA 2.5B preview es un modelo de lenguaje denso de 2.517 mil millones de parámetros desarrollado por el instituto alea-institute y publicado en Hugging Face bajo el identificador `alea-institute/alea-2.5b-preview`. Se trata de un checkpoint en curso de entrenamiento, no de un modelo final: la model card indica explícitamente que es una "preview" y que la ficha completa, junto con los resultados de evaluación, se publicarán más adelante. El modelo emplea la arquitectura OLMo2 con 64 capas y está pensado para generación de texto mediante la librería Transformers.

El interés técnico del checkpoint reside en su proceso de construcción: parte de un checkpoint ALEA ya entrenado de 46 capas y lo expande hasta 64 capas, tras lo cual reinicia el currículo de entrenamiento ALEA Mix v1.1 desde el segmento cero. Este enfoque de expansión de profundidad con replay del currículo es poco habitual y resulta relevante para investigadores interesados en técnicas de escalado post-hoc de arquitecturas transformer. El contexto de entrenamiento actual es de 4.096 tokens.

Al estar en una fase temprana de desarrollo, la información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, datos de entrenamiento detallados ni resultados de benchmarks. Las ramas del repositorio se nombran como `step-1000`, `step-2000`, etc., contando actualizaciones del optimizador tras la expansión, y utilizan el cargador estándar de OLMo2 de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en OLMo2 (64 capas) |
| Parametros totales | 2.517 mil millones (2,517B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento actual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga mediante Transformers, cargador OLMo2) |

## Arquitectura y entrenamiento

ALEA 2.5B preview es un transformer denso de tipo decoder-only que sigue la arquitectura OLMo2, con 64 capas. El proceso de entrenamiento es singular: se parte de un checkpoint ALEA previamente entrenado de 46 capas, se expande la profundidad hasta las 64 capas y se reinicia el currículo de datos denominado ALEA Mix v1.1 desde el segmento cero. Las ramas del repositorio (`step-1000`, `step-2000`, etc.) corresponden a actualizaciones del optimizador contadas desde la expansión, lo que permite seguir la evolución del entrenamiento checkpoint a checkpoint.

No se han publicado detalles sobre el número total de tokens de entrenamiento, la composición del dataset ALEA Mix v1.1, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal. El contexto de entrenamiento declarado es de 4.096 tokens, inferior al de muchos modelos contemporáneos, lo que limita su uso en tareas que requieran ventanas largas.

## Capacidades

- Generación de texto autoregresiva mediante la pipeline `text-generation` de Transformers.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- Razonamiento y código: no confirmados en la información disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponibles.
- Al ser un checkpoint de preview en entrenamiento, sus capacidades reales están sin evaluar públicamente.

## Casos de uso

- Investigación sobre expansión de profundidad en transformers: el modelo sirve como caso de estudio reproducible para analizar cómo afecta la expansión de 46 a 64 capas con replay del currículo al comportamiento del modelo en cada checkpoint (`step-1000`, `step-2000`, etc.).
- Experimentación académica con OLMo2: al usar el cargador estándar de Transformers para OLMo2, puede integrarse en pipelines de investigación existentes para comparar dinámicas de entrenamiento frente a checkpoints OLMo2 originales.
- Generación de texto de propósito general en prototipos: con 2.517B parámetros y contexto de 4.096 tokens, es adecuado para pruebas de generación de texto en entornos de desarrollo donde no se requiere un modelo de producción estable.
- Evaluación de currículos de datos: las distintas ramas del repositorio permiten estudiar el efecto del currículo ALEA Mix v1.1 sobre el rendimiento en tareas concretas a lo largo del entrenamiento.
- Pruebas de integración con endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo en infraestructuras de inferencia compatibles con la API de Hugging Face para validar latencia y throughput en un modelo de ~2.5B.
- Base para fine-tuning experimental: su tamaño moderado permite ajustes en hardware de gama alta de consumo, aunque la ausencia de licencia clara desaconseja usos comerciales hasta que se publique la ficha completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluación se publicarán junto con la ficha completa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 2.517B parámetros, en FP16 requeriría aproximadamente 5 GB de pesos, y en cuantizaciones de 8 bits o 4 bits alrededor de 2,5-3 GB y 1,5-2 GB respectivamente; estas cifras son estimaciones genéricas, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090 en FP16, y en GPUs con 8 GB o más en cuantización, si bien no se ha validado oficialmente.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño, pero sin confirmación del autor.
- Opciones de despliegue: Transformers (cargador OLMo2) es la vía documentada; vLLM, llama.cpp, Ollama o TGI no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ALEA 2.5B preview | 2,517B | 4.096 tokens | no disponible | Preview en entrenamiento |
| OLMo 2 (variantes pequeñas) | ~1B-7B | variable según variante | Apache 2.0 (típicamente) | Publicado |
| Modelos densos ~2-3B de otros laboratorios | ~2-3B | 4K-32K típicamente | variable | Publicados |

La comparación cuantitativa con alternativas no es posible porque no hay benchmarks publicados para ALEA 2.5B preview. La referencia más directa es la familia OLMo2, cuya arquitectura reutiliza, pero no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo en fase de preview: es un checkpoint intermedio de entrenamiento, no una versión final; su comportamiento puede ser inestable o incompleto.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; se desaconseja su uso en producción hasta que se publique la licencia.
- Idiomas no declarados: se desconoce la cobertura lingüística real y la calidad en castellano u otros idiomas.
- Contexto limitado a 4.096 tokens, insuficiente para tareas de documentos largos o conversaciones multi-turno extensas.
- Sin resultados de benchmarks: no hay evidencia pública de su rendimiento en MMLU, HumanEval, GSM8K ni otras evaluaciones.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Sin información sobre datos de entrenamiento ni filtrado de seguridad, lo que impide valorar riesgos de contenido.
- Alucinación y sesgos: sin datos; se aplican los riesgos habituales de modelos sin alineación documentada.
- La ausencia de cuantizaciones publicadas y de soporte confirmado en motores de inferencia limita su despliegue práctico.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-2.5b-preview

Nota: el resto de resultados de la búsqueda web (aleaoffice.com, aleaonline.com, mathalea.fr, Wikipedia sobre "aléa") no guardan relación con este modelo y se descartan como fuentes.
