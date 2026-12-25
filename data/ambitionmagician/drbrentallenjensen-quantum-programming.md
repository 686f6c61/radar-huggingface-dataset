# ambitionmagician/drbrentallenjensen-quantum-programming

## Resumen

`ambitionmagician/drbrentallenjensen-quantum-programming` es un modelo especializado en programación cuántica publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de la cuenta `ambitionmagician` en Hugging Face. Se trata de un ajuste fino del modelo base SmolLM3-3B de HuggingFaceTB, con un adaptador especializado fusionado y cuantizado a GGUF Q4_K_M, diseñado para responder preguntas en inglés sobre cúbits, circuitos y algoritmos cuánticos en hardware convencional y sin conexión a la nube.

El modelo resuelve un caso de uso concreto: servir como compañero de estudio offline para aprendizaje de pensamiento de circuitos, ejemplos al estilo Qiskit y comparación de enfoques cuánticos, con un tamaño de repositorio de 1,9 GB que cabe en equipos de consumo. Su relevancia radica en la combinación de especialización temática, licencia Apache-2.0 permisiva y despliegue sencillo mediante Ollama o cualquier runner compatible con llama.cpp, sin necesidad de cuenta ni servicios externos.

El autor lo presenta explícitamente como una demo gratuita de un kit comercial mayor ("Pro kit") que incluye un especialista de mayor tamaño y una biblioteca de referencia consultable. El modelo tiene 3.075.098.624 parámetros totales según los metadatos del Hub y soporta únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles de capas y atención no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE; no disponible confirmación de arquitectura híbrida) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B de HuggingFaceTB como base y aplica un adaptador especializado en programación cuántica que se fusiona en los pesos antes de cuantizar a GGUF Q4_K_M. La model card no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención o si emplea técnicas híbridas), por lo que estos datos figuran como no disponibles. Tampoco se especifica el volumen de tokens de entrenamiento del adaptador ni la composición del dataset utilizado.

El autor reporta una única métrica de entrenamiento: un incremento de +0,6956 en F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen interno de programación cuántica con ejercicios templados en distribución. El propio autor advierte que esta puntuación de examen no constituye una garantía de rendimiento en campo. No se documenta el uso de RLHF, DPO u otras técnicas de alineación en el adaptador.

## Capacidades

- Generación de texto en inglés centrada en conceptos de programación cuántica: cúbits, circuitos, puertas y algoritmos.
- Explicación de ideas con distintos niveles de profundidad (explicaciones simples, comparaciones entre opciones).
- Resolución guiada de ejemplos trabajados y ejemplos de estilo Qiskit.
- Soporte de modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Generación de preguntas de repaso y cuestionarios para preparación de exámenes.
- Redacción de preguntas para consultar a expertos humanos.
- Ejecución completamente offline, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio autónomo de programación cuántica: el modelo actúa como compañero de estudio que explica conceptos de cúbits y circuitos en inglés y permite repasar sin conexión, útil en entornos sin acceso a internet.
- Preparación de exámenes: el modelo puede generar cuestionarios y preguntas de repaso sobre algoritmos cuánticos y puertas lógicas, aprovechando su especialización temática.
- Exploración de ejemplos de estilo Qiskit: sirve para recorrer ejemplos trabajados y entender la lógica de circuitos antes de ejecutarlos en un entorno real.
- Formación en campo o en vuelo: al ejecutarse offline con Ollama o llama.cpp, es viable en portátiles sin conectividad para consultas puntuales sobre conceptos cuánticos.
- Redacción de preguntas para expertos: el modelo ayuda a formular preguntas técnicas bien estructuradas que luego se validan con especialistas.
- Comparación de enfoques: permite contrastar alternativas de diseño de circuitos o algoritmos a nivel conceptual, siempre con verificación posterior en fuentes primarias.
- Prototipado educativo en aulas o talleres: con licencia Apache-2.0 y 1,9 GB de tamaño, se puede desplegar en equipos modestos para sesiones formativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado por el autor es:

| Metrica | Valor | Notas |
|---|---|---|
| Mean token-set F1 (examen interno de programación cuántica) | +0,6956 sobre el modelo base | Ejercicios templados en distribución; el autor advierte que no es garantía de rendimiento en campo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantización Q4_K_M (archivo de 1,9 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funcionamiento cómodo en RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también es viable en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-quantum-programming`), llama.cpp y cualquier runner compatible con GGUF; los metadatos indican compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-quantum-programming | 3,07 B | No disponible | Programación cuántica (inglés) | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | ~3 B | No disponible en esta ficha | Generalista multilingüe | Apache-2.0 (según base) | Hugging Face |
| Otros especialistas GGUF de 3 B | No disponible | No disponible | Variable | Variable | Variable |

La comparación directa con otros especialistas en programación cuántica no está disponible en la información proporcionada. El modelo base SmolLM3-3B es el único punto de referencia documentado, y el autor reporta una mejora de +0,6956 en F1 medio de tokens sobre él en su examen interno.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño de demostración y que "puede ser fluido y equivocado"; recomienda verificar cualquier afirmación crítica contra fuentes primarias.
- Riesgo de alucinación relevante en un dominio técnico como la programación cuántica, donde los errores conceptuales o de sintaxis pueden pasar desapercibidos.
- No es sustituto del juicio profesional licenciado, de normativas vigentes ni de procedimientos de sitio.
- Soporte exclusivo de inglés: no se garantiza calidad en castellano ni en otros idiomas.
- La métrica de rendimiento reportada proviene de un examen interno con ejercicios templados en distribución, no de benchmarks independientes.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el autor comercializa un "Pro kit" de pago que puede ofrecer mejores prestaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-quantum-programming
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-quantum-programming
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
