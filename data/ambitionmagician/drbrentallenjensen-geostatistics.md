# ambitionmagician/drbrentallenjensen-geostatistics

## Resumen

Geostatistics Specialist (Demo) es un modelo de lenguaje afinado a partir de HuggingFaceTB/SmolLM3-3B, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un especialista de dominio orientado a geoestadística y estadística espacial para datos de la Tierra, pensado para responder preguntas sobre variogramas, diseño de muestreo, incertidumbre en estimaciones de recursos y temas relacionados.

El modelo se distribuye como archivo GGUF cuantizado en Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo en hardware de consumo sin conexión a la nube ni cuentas de usuario. La model card lo presenta explícitamente como una demo gratuita, con una versión Pro de pago que combina un especialista de mayor tamaño con una biblioteca de referencia consultable.

Su relevancia radica en el nicho: es un ejemplo de adaptación de un modelo base pequeño (3B) a un dominio técnico concreto mediante un adaptador fusionado, con una métrica declarada por el autor (delta de +0,4778 en F1 de conjuntos de tokens sobre el modelo base en un examen interno de geoestadística).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles internos no disponibles) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parámetros, sobre el que se ha fusionado un adaptador especializado en geoestadística. El resultado se ha cuantizado a GGUF Q4_K_M para su distribución. No se han publicado detalles sobre el tamaño del adaptador, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La única información de entrenamiento disponible es la métrica declarada por el autor: un incremento de +0,4778 en F1 de conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de geoestadística mantenido fuera del entrenamiento. El propio autor advierte que se trata de ejercicios plantillados dentro de la distribución y que la puntuación no garantiza el rendimiento en campo.

## Capacidades

- Generación de texto en inglés sobre temas de geoestadística y estadística espacial.
- Explicación de conceptos como variogramas, kriging, muestreo espacial y cuantificación de incertidumbre en estimaciones de recursos.
- Resolución de preguntas conceptuales y comparación de opciones metodológicas.
- Desarrollo de ejemplos trabajados paso a paso.
- Generación de preguntas de estudio y modo de repaso tipo examen.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución completamente offline mediante Ollama o cualquier runner compatible con llama.cpp.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio y repaso de geoestadística: el modelo actúa como compañero de estudio para explicar conceptos como el variograma o el kriging y plantear preguntas de repaso antes de un examen.
- Diseño preliminar de campañas de muestreo: puede discutir dónde colocar los siguientes puntos de muestreo y justificar la lógica espacial, siempre con verificación posterior contra fuentes primarias.
- Formación de personal técnico en campo: al ejecutarse offline en hardware modesto, permite consultas en terreno o en zonas sin conectividad.
- Apoyo a la redacción de preguntas para expertos: ayuda a articular dudas técnicas concretas antes de consultar a un especialista licenciado.
- Explicación de la incertidumbre en estimaciones de recursos: sirve como apoyo docente para comunicar qué significa la incertidumbre en un informe preliminar.
- Preparación de material didáctico: generación de ejemplos trabajados y comparaciones metodológicas para cursos o talleres introductorios.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| F1 de conjuntos de tokens (examen interno de geoestadística) | +0,4778 respecto al modelo base | Ejercicios plantillados dentro de la distribución; no es una garantía de rendimiento en campo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para el archivo GGUF Q4_K_M, más overhead del runtime.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y también en CPU.
- GPU de mayor gama (A100, H100, RTX 4090) no son necesarias; el modelo está diseñado para hardware modesto.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geostatistics`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geostatistics Specialist (Demo) | 3B | no disponible | Geoestadística | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3B | no disponible | Generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de 3B (por ejemplo, Llama 3.2 3B) | 3B | no disponible | Generalista | Licencia propia del proveedor | Hugging Face |

El especialista se diferencia del modelo base por el adaptador de dominio fusionado y la cuantización GGUF lista para usar; frente a modelos generalistas del mismo tamaño, su ventaja declarada es el rendimiento en tareas de geoestadística, a costa de un alcance temático mucho más estrecho.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de demostración pequeño y que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato crítico contra fuentes primarias.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de sitio.
- Riesgo de alucinación en un dominio técnico donde las cifras y métodos incorrectos pueden tener consecuencias.
- La métrica declarada proviene de ejercicios plantillados dentro de la distribución y no garantiza el rendimiento en aplicaciones reales.
- Soporte exclusivo de inglés; no se documentan capacidades multilingües.
- Longitud de contexto no documentada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se ofrece como demo y el autor comercializa una versión Pro separada.
- Sin descargas ni likes registrados en el momento de la consulta; ecosistema de validación externa inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geostatistics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geostatistics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
