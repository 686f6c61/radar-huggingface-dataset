# ambitionmagician/drbrentallenjensen-az-civil-litigation

## Resumen

`ambitionmagician/drbrentallenjensen-az-civil-litigation` es un modelo especializado en litigio civil del estado de Arizona, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de usuario `ambitionmagician`. Se trata de un fine-tuning de SmolLM3-3B de Hugging Face, con un adaptador de dominio dedicado a procedimiento civil de Arizona, fusionado en los pesos base y cuantizado a GGUF Q4_K_M para ejecución local sin conexión.

El modelo cubre el ciclo de un caso civil en Arizona: notificación (service), deberes de revelación (disclosure) bajo las reglas estatales, práctica de mociones y comparación con la práctica federal. Su propuesta de valor es el despliegue offline en hardware convencional: el repositorio pesa 1,9 GB en Q4_K_M y se puede cargar con `llama.cpp`, Ollama o cualquier runner compatible, sin cuenta ni nube.

Es relevante ahora por su enfoque de "un tema por modelo" con una evaluación sellada previa al entrenamiento: el autor reporta una mejora de +0,6364 en F1 de conjuntos de tokens en un examen sintético retenido de litigio civil de Arizona. El propio autor advierte de que el entrenamiento es sintético y con plantillas, por lo que la delta mide aprendizaje sobre esa distribución y no dominio del mundo real. No es asesoramiento legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles internos del adaptador no disponibles) |
| Parámetros totales | 3.075.098.624 (~3,08 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única publicada en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de 3.075.098.624 parámetros. Sobre esa base se aplica un adaptador de dominio especializado en litigio civil de Arizona, que después se fusiona en los pesos y se cuantiza a GGUF Q4_K_M. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO; únicamente indica que el entrenamiento es sintético y generado con plantillas ("templated synthetic training").

La innovación declarada no es arquitectónica sino metodológica: un "examen sellado" (sealed exam) congelado antes del entrenamiento, sobre el que se mide la mejora en F1 de conjuntos de tokens. El autor reporta una delta de +0,6364 frente a un umbral de aceptación de +0,05, lo que documenta el aprendizaje sobre esa distribución sintética concreta. No se mencionan técnicas de decodificación especulativa, atención lineal ni optimizaciones de inferencia adicionales.

## Capacidades

- Generación de texto conversacional en inglés orientada a procedimiento civil de Arizona.
- Explicación de los deberes de disclosure bajo las reglas de Arizona y su contraste con el discovery federal.
- Descripción del recorrido procesal de un caso civil: desde la notificación hasta la sentencia, incluyendo la secuencia posterior a una declaración de rebeldía (default).
- Práctica de mociones: comparación entre la práctica de mociones de Arizona y la federal.
- Plazos y obligaciones de revelación de opiniones de peritos (expert disclosure).
- Formato conversacional compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecución local offline con `llama.cpp` y Ollama, sin dependencia de nube ni cuenta.
- No se declaran capacidades de visión, audio, tool calling, uso de agentes ni modo de razonamiento extendido.

## Casos de uso

- Consulta rápida sobre disclosure: un paralegal pregunta cómo difiere la regla de disclosure de Arizona del discovery federal y obtiene una síntesis ejecutiva que luego verifica contra las reglas estatales. El modelo está entrenado específicamente en esa comparación.
- Orientación procesal para casos de default: el usuario necesita reconstruir la secuencia de actuaciones tras una rebeldía en Arizona; el modelo puede esbozar el mapa de pasos como punto de partida para la investigación.
- Planificación de plazos de peritos: para identificar cuándo deben revelarse las opiniones de perito según las reglas de Arizona, como recordatorio previo a la consulta de la norma primaria.
- Formación de personal de despacho: un despacho pequeño puede desplegar el GGUF en local con Ollama para que los becarios exploren el flujo de un caso de principio a fin sin enviar datos a terceros.
- Borradores de estructura de moción: generar un esqueleto de secciones para comparar la práctica de mociones estatal y federal, que el abogado reescribe y sustenta con fuentes primarias.
- Despliegue en entornos aislados: estudios jurídicos o entidades con requisitos de confidencialidad que no permiten llamadas a la nube pueden ejecutar el modelo en CPU con llama.cpp por su tamaño de 1,9 GB.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la del examen sellado del autor:

| Evaluación | Métrica | Resultado | Umbral |
|---|---|---|---|
| Examen sellado de litigio civil de Arizona (retenido, sintético) | Delta de F1 de conjuntos de tokens | +0,6364 | ≥ +0,05 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El propio autor advierte de que la delta mide aprendizaje sobre una distribución sintética y no dominio real del tema.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 1,9 GB; la inferencia requiere aproximadamente 2-3 GB de memoria, incluido el overhead del contexto.
- GPU recomendadas: no se especifican. Por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; también modelos de 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 3-4 GB de VRAM. También es viable en CPU, dado el tamaño reducido.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-az-civil-litigation`) y cualquier runner compatible con llama.cpp. Los tags del Hub indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-az-civil-litigation | 3,08 B | No disponible | Litigio civil de Arizona | Apache-2.0 | Hugging Face (GGUF), Ollama |
| HuggingFaceTB/SmolLM3-3B | ~3 B | No disponible en esta ficha | Generalista multilingüe | Apache-2.0 (base) | Hugging Face |
| Otros especialistas legales del mismo autor | No disponible | No disponible | Un tema por modelo | Apache-2.0 declarada en este | Colección del autor en Hugging Face |

La comparación directa con el modelo base es la más pertinente: este especialista sacrifica cobertura generalista a cambio de un ajuste fino en procedimiento civil de Arizona, cuantizado para despliegue local. No se dispone de otros modelos comparables de la misma categoría (especialistas legales de 3 B en GGUF) en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento es sintético y con plantillas; el propio autor señala que la métrica del examen sellado no demuestra dominio del mundo real.
- Riesgo de alucinación explícito en la model card: "puede ser fluido y estar equivocado". Cualquier dato crítico debe verificarse contra fuentes primarias.
- No es asesoramiento legal: el autor recomienda consultar a un abogado admitido en Arizona para asuntos concretos.
- Cobertura de un único tema (litigio civil de Arizona) y de un único idioma (inglés); no está destinado a otras jurisdicciones ni a otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o análisis de expedientes extensos.
- Licencia Apache-2.0: permite uso comercial y modificación, con las obligaciones estándar de atribución y aviso de licencia.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión ni de menor tamaño en el repositorio.
- El repositorio tiene 181 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa significativa.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-az-civil-litigation
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-az-civil-litigation
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Página de kits del autor: https://drbrentallenjensen.gumroad.com
