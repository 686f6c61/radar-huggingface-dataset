# ambitionmagician/drbrentallenjensen-mineralogy

## Resumen

Modelo especializado en mineralogía y geología, publicado por el usuario `ambitionmagician` (atribuido a Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research) sobre el modelo base HuggingFaceTB/SmolLM3-3B. Es un ajuste fino de dominio con un adaptador fusionado en los pesos y posteriormente cuantizado a GGUF en formato Q4_K_M, orientado a consultas sobre identificación de minerales, propiedades diagnósticas, fórmulas químicas y métodos de ensayo. El modelo resuelve un problema acotado: dar respuestas directas sobre mineralogía en un equipo de consumo, sin conexión a internet ni registro.

Con 3.075.098.624 parámetros y un repositorio de 1,9 GB, está diseñado para ejecutarse en CPU (medida no aplicable: el modelo no es MoE, por lo que no tiene parámetros activos). Su relevancia actual es la de un ejemplo de especialización de bajo coste sobre un modelo pequeño (3B), demostrando que un ajuste de dominio puede mejorar sustancialmente una tarea acotada frente al base: en un examen de 150 preguntas fuera de entrenamiento, el token-F1 pasa de 0,1660 en el base a 0,7661 en el especialista (+0,6002), aunque el propio autor advierte que el examen está dentro de la distribución de entrenamiento.

La licencia es Apache-2.0, el idioma declarado es inglés y la biblioteca de publicación es `gguf`, compatible con el pipeline de Ollama y con la API de inferencia de Hugging Face (endpoints compatibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SmolLM3-3B (transformador decoder-only); el ajuste es de fusion de adaptador, sin cambios estructurales declarados |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplicable (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base SmolLM3-3B, no declarada en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada); no se listan otras variantes |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,9 GB); no se publican safetensors en el repo |

Datos adicionales del Hub: pipeline `text-generation`, etiquetas `geology`, `mineralogy`, `ollama`, `conversational`, `endpoints_compatible`; 402 descargas; 0 likes; creado el 2026-12-21 y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

El modelo se construye a partir de HuggingFaceTB/SmolLM3-3B, un transformer causal de 3B parámetros, sobre el que se fusiona un adaptador de especialista en mineralogía. El artefacto publicado es el resultado cuantizado a GGUF con la receta Q4_K_M (bloques de 4 bits con algunos tensores en mayor precisión), lo que explica el tamaño de 1,9 GB frente a los aproximadamente 6 GB que ocuparían los pesos en FP16 para 3,075B parámetros.

No se proporcionan en la información disponible datos sobre el corpus de entrenamiento (número de tokens, composición del dataset), ni sobre el uso de RLHF, DPO o aprendizaje por preferencias en el ajuste. La única evidencia de entrenamiento es la "prueba sellada" del autor: un conjunto de 150 preguntas retenidas de mineralogía estructurada, con token-F1 de 0,1660 para el base y 0,7661 para el especialista. El autor afirma explícitamente que el examen está en distribución, por lo que la mejora es evidencia de especialización, no garantía de rendimiento en campo. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal ni modo de razonamiento con etiquetas think.

## Capacidades

- Identificación y clasificación de minerales a partir de propiedades observadas en muestra de mano.
- Interpretación de propiedades diagnósticas: dureza y prueba de raya (scratch test), color de raya (streak), exfoliación (cleavage), brillo y hábito.
- Cálculo de gravedad específica, incluida la formulación y el procedimiento del cálculo.
- Formulación de sistemas cristalinos y asignación de grupos minerales.
- Recuperación de fórmulas químicas de minerales y explicación de familias o grupos.
- Discriminación de minerales parecidos (por ejemplo, cuarzo frente a calcita) con criterios de contraste.
- Contexto de yacimiento (occurrence) y aplicaciones o usos de cada mineral.
- Generación de texto conversacional en inglés, formato compatible con chat.
- No consta soporte de tool calling, agentes, visión, audio ni capacidades multilingües; la ficha únicamente declara generación de texto en inglés.

## Casos de uso

- Identificación preliminar de muestras en laboratorio docente: el modelo responde a consultas del tipo "qué mineral raya el vidrio, no tiene exfoliación y deja raya blanca", proponiendo candidatos y las pruebas que los discriminarían. Su ventaja es que funciona offline en un PC de aula y la respuesta llega en el propio equipo de laboratorio.
- Asistencia de campo sin cobertura: al estar cuantizado a GGUF Q4_K_M (1,9 GB) y en un modelo de 3B, se puede ejecutar en un portátil modesto con Ollama, sin dependencia de red, lo que encaja con prospección en zonas sin conectividad.
- Docencia y autoaprendizaje de mineralogía: sirve para generar explicaciones de sistemas cristalinos, grupos minerales y criterios diagnósticos, y para ensayar preguntas de examen antes de recurrir a un manual de referencia.
- Apoyo en la elaboración de fichas de catálogo de colecciones: el modelo puede redactar descripciones de propiedades (raya, exfoliación, dureza, gravedad específica) y usos, que luego se validan con referencia bibliográfica y pruebas físicas.
- Cálculo de gravedad específica en prácticas: pide la fórmula y comprueba los pasos del cálculo a partir de pesos medidos, un uso que no requiere más que aritmética y conocimiento de procedimiento.
- Integración como asistente de dominio en entornos compatibles con endpoints de Hugging Face: la etiqueta `endpoints_compatible` permite desplegarlo en la infraestructura de inferencia del Hub y usarlo en un chat interno orientado a geología, siempre como ayuda diagnóstica y no como verificador final.
- Prefiltro en evaluación de muestras para aficionados ("rockhounds"): el modelo acota hipótesis antes de consultar una guía, reduciendo el número de pruebas físicas a realizar.

## Benchmarks y rendimiento

| Metrica | SmolLM3-3B base | Especialista mineralogia | Delta |
|---|---|---|---|
| Examen retenido de 150 preguntas (token-F1) | 0,1660 | 0,7661 | +0,6002 |

Nota del autor: el examen está en distribución (preguntas estructuradas de mineralogía del mismo tipo que el especialista fue entrenado), por lo que la puntuación evidencia mejora de materia, no garantía de campo. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: el autor indica que la cuantización Q4_K_M (aproximadamente 1,9 GB) funciona offline en CPU una vez descargada.
- VRAM estimada: por tamaño de archivo, cabe en GPUs con 2-4 GB de VRAM libres usando Q4_K_M y, con margen, en tarjetas de 6-8 GB con la KV cache en contexto largo. No hay mediciones publicadas de VRAM pico ni de throughput.
- GPUs recomendadas: no constan recomendaciones del autor. Por tamaño del modelo, cualquier GPU de consumo con al menos 4 GB (por ejemplo, gamas RTX con 6-8 GB o superiores) puede albergarlo; tarjetas de datacenter como A100 o H100 son innecesarias para esta cuantización.
- Despliegue: `ollama run ambitionmagician/drbrentallenjensen-mineralogy` es la vía documentada; al ser GGUF, es compatible con llama.cpp, llama-server y con los backends de inferencia de Hugging Face (etiqueta `endpoints_compatible`). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican tiempos por token ni cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-mineralogy | 3,075B | No disponible | Mineralogía (ajuste de dominio sobre SmolLM3-3B) | Apache-2.0 | Hugging Face y Ollama (GGUF Q4_K_M) |
| HuggingFaceTB/SmolLM3-3B | 3B | Heredado del base, no declarado aquí | Modelo generalista | Apache-2.0 | Hugging Face |
| Otros especialistas en mineralogía | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos especializados en mineralogía para comparar en la información proporcionada. Frente a su base, la única diferencia cuantificada es la del examen retenido (0,1660 frente a 0,7661 de token-F1); no hay comparativas con modelos generalistas de mayor tamaño.

## Limitaciones y advertencias

- Modelo pequeño (3B) con riesgo explícito de fluidez engañosa: el autor advierte que puede ser "fluent and wrong", especialmente con minerales parecidos.
- Alucinaciones en datos verificables: fórmulas químicas, constantes de dureza, gravedad específica y yacimientos pueden ser incorrectos; toda respuesta debe validarse con pruebas físicas (dureza, raya, exfoliación, ácido, gravedad específica) y con una referencia fiable.
- El examen que respalda la mejora está dentro de la distribución de entrenamiento; no hay medida de generalización fuera de ese formato.
- Idioma: solo inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Longitud de contexto y comportamiento con conversaciones largas: no documentados en la información disponible.
- Uso profesional: no sustituye el juicio profesional, un ensayo de laboratorio ni los procedimientos de seguridad de una obra o explotación.
- Licencia Apache-2.0: permite uso comercial y redistribución, con conservación de aviso de licencia y del fichero de cambios, si procede; no se declaran restricciones adicionales. Se aconseja revisar la atribución al autor granítico y al modelo base en casos de redistribución.
- Sesgos conocidos no documentados: no se publica ninguna evaluación de sesgos.
- No apto como sistema de decisión autónoma en geología aplicada, valoración de yacimientos o seguridad minera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mineralogy
- Página en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mineralogy
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit Pro del autor (enlace citado en la ficha): https://drbrentallenjensen.gumroad.com
- Kit Pro, producto concreto (enlace citado en la ficha): https://drbrentallenjensen.gumroad.com/l/kyzlcr
