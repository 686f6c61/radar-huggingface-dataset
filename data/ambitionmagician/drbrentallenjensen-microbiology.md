# ambitionmagician/drbrentallenjensen-microbiology

## Resumen

drbrentallenjensen-microbiology es un modelo especializado en microbiología publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador ambitionmagician/drbrentallenjensen-microbiology. Se construye a partir del modelo base HuggingFaceTB/SmolLM3-3B, al que se le ha fusionado un adaptador especializado en microbiología y posteriormente cuantizado a GGUF Q4_K_M. El resultado es un modelo de 3.075.098.624 parámetros (alrededor de 3,08 mil millones) orientado a generación de texto conversacional en inglés.

El modelo resuelve un problema concreto: ofrecer respuestas centradas en taxonomía microbiana, mecanismos patogénicos y funciones ambientales de los microorganismos, ejecutándose de forma totalmente offline en hardware de consumo, sin servicios en la nube ni cuentas de usuario. Su relevancia actual radica en que demuestra el patrón de especialización mediante adaptadores fusionados sobre un modelo pequeño abierto, con una licencia permisiva (Apache-2.0) y un formato GGUF listo para ejecutarse en Ollama o llama.cpp.

El autor lo presenta explícitamente como una demo gratuita del kit Pro que comercializa por separado, y advierte de que se trata de un modelo pequeño que puede ser fluido y equivocado a la vez; debe usarse como ayuda de estudio y referencia, no como sustituto del juicio profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles del adaptador no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de HuggingFaceTB/SmolLM3-3B, un transformer de aproximadamente 3.000 millones de parámetros. Sobre ese base se ha fusionado ("merged in") un adaptador especializado en microbiología desarrollado por el autor, y el resultado se ha cuantizado a GGUF Q4_K_M, con un tamaño de repositorio de 1,9 GB. No se proporcionan datos sobre el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

Como única evidencia cuantitativa de entrenamiento, el autor reporta una "sealed exam receipt": un incremento de +0,6940 de F1 medio por conjunto de tokens (mean token-set F1) frente al modelo base en un examen de microbiología propio (held-out), compuesto por ejercicios plantillados en distribución (templated in-distribution drills). El propio autor advierte de que una puntuación en ejercicios no constituye una garantía de rendimiento en campo. No se documentan innovaciones técnicas adicionales más allá de la fusión del adaptador y la cuantización.

## Capacidades

- Generación de texto conversacional en inglés centrada en microbiología: taxonomía microbiana, mecanismos patogénicos y roles ambientales de los microorganismos.
- Explicación de conceptos de forma sencilla y comparación entre opciones o microorganismos.
- Resolución de ejemplos guiados (worked examples) y elaboración de preguntas de estudio o exámenes de práctica.
- Ejecución 100 % offline en hardware de consumo, sin servicios en la nube ni cuentas de usuario.
- Compatible con endpoints ("endpoints_compatible"). No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento explícito (no disponible).
- Capacidades de visión, audio o código: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Estudio y repaso académico: el modelo actúa como compañero de estudio para asignaturas de microbiología, explicando conceptos en lenguaje llano, comparando microorganismos y generando preguntas de práctica previas a un examen.
- Interpretación orientativa de resultados de laboratorio: el usuario puede solicitar explicaciones básicas sobre terminología microbiológica, siempre como apoyo a la comprensión y no como diagnóstico ni dictamen profesional.
- Apoyo a comprensión de salud pública y suelos: dada su especialización en roles ambientales de los microorganismos, sirve para repasar cómo los microbios intervienen en procesos de salud y edición del suelo.
- Uso en campo o sin conectividad: al ejecutarse offline en hardware de consumo con un GGUF de 1,9 GB, resulta adecuado en contextos sin internet (aviones, trabajo de campo, entornos aislados).
- Preparación de preguntas para consultar a un experto: el modelo ayuda a redactar consultas bien formuladas que el usuario llevará después a un profesional cualificado.
- Demostración de especialización por adaptadores: el modelo sirve como referencia técnica para quienes quieren evaluar el patrón de fusionar un adaptador especializado sobre SmolLM3-3B y cuantizar a GGUF Q4_K_M para despliegue local.
- Pruebas de concepto en entornos de desarrollo: al ser compatible con llama.cpp y Ollama, puede integrarse en prototipos locales de asistentes de dominio restringido sin infraestructura en la nube.

## Benchmarks y rendimiento

La única métrica reportada por el autor es el incremento de F1 medio por conjunto de tokens sobre el modelo base en su propio examen preliminar de microbiología (ejercicios plantillados en distribución):

| Evaluación | Base model (SmolLM3-3B) | drbrentallenjensen-microbiology | Delta |
|---|---|---|---|
| Examen de microbiología del autor (mean token-set F1) | referencia | +0,6940 | +0,6940 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los datos anteriores proceden de una evaluación interna, no estandarizada, y no permiten comparación directa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto publicado es GGUF Q4_K_M de aproximadamente 1,9 GB; la VRAM necesaria será ligeramente superior al tamaño del fichero más los estados de la caché KV, aunque no se publican cifras concretas (no disponible).
- GPU recomendadas: no disponibles. Dado el tamaño (3,08 mil millones de parámetros cuantizados a 4 bits), cabe razonablemente en GPUs de consumo (por ejemplo, tarjetas con 4-8 GB de VRAM), pero el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, al ser un GGUF Q4_K_M de 1,9 GB; también es viable en CPU mediante llama.cpp, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: Ollama (el autor indica `ollama run ambitionmagician/drbrentallenjensen-microbiology`) y cualquier runner compatible con llama.cpp. No se documenta vLLM, TGI ni otros motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-microbiology | 3.075.098.624 | no disponible | en | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | ~3.000 millones | no disponible | no disponible | no disponible | HF (no cuantizado) |
| Otros modelos especializados de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

Resultados de comparación: el autor reporta una ventaja de +0,6940 de F1 medio por conjunto de tokens sobre el modelo base en su examen preliminar de microbiología. Para el resto de alternativas, no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la ficha; al ser un modelo pequeño especializado en inglés, es previsible que rinda peor fuera de ese dominio, aunque no hay evidencia publicada.
- Riesgo de alucinación: el propio autor advierte que el modelo puede ser fluido y estar equivocado ("fluent and wrong") y recomienda verificar cualquier dato crítico contra fuentes primarias.
- Limitaciones de contexto o idioma: el modelo está entrenado para inglés (según la model card) y no se publica la longitud de contexto; no debe asumirse capacidad multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; no obstante, el autor señala que la demo se ofrece como muestra de su kit Pro de pago, sin que ello restrinja la licencia del propio modelo.
- Caveats de producción: es explícitamente una demo y una ayuda de estudio, no un sustituto del juicio de un profesional cualificado, de normativa vigente ni de procedimientos sobre el terreno. La métrica reportada proviene de un examen interno con ejercicios plantillados en distribución y no garantiza el rendimiento en casos reales.
- Distribución única en Q4_K_M: al no publicarse otras cuantizaciones, no hay margen para ajustar precisión frente a tamaño sin recuantizar el modelo.
- Modelo pequeño (3,08 mil millones de parámetros): su capacidad de razonamiento complejo y de fundamentación factual es limitada por escala.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-microbiology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-microbiology
- Kit Pro del autor: https://drbrentallenjensen.gumroad.com/l/gnpmbn
- Modelo base: HuggingFaceTB/SmolLM3-3B (sin URL directa en la información proporcionada)
