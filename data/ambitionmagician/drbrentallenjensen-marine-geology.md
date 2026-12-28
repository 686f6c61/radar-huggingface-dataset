# ambitionmagician/drbrentallenjensen-marine-geology

## Resumen

Marine Geology Specialist es un modelo de lenguaje especializado en geología marina, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-marine-geology`. Se trata de un ajuste fino del modelo base SmolLM3-3B de HuggingFaceTB, con un adaptador especializado fusionado y cuantizado en formato GGUF Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo localmente en hardware de consumo sin conexión a la nube.

El modelo está orientado a consultas sobre cuencas oceánicas, procesos costeros y formas del relieve submarino, con respuestas concisas en inglés. Su relevancia radica en su enfoque de nicho: en lugar de competir en capacidades generales, ofrece un asistente de estudio offline para geología marina que puede usarse en campo, en avión o en entornos sin conectividad. El autor lo presenta explícitamente como una versión de demostración gratuita, con una versión Pro de pago que incluye una biblioteca de referencia offline y ejemplos resueltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles de atención y capas no disponibles) |
| Parametros totales | 3.075.098.624 (aproximadamente 3,08 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer de aproximadamente 3,08 mil millones de parámetros desarrollado por HuggingFaceTB. Sobre esa base, el autor ha fusionado un adaptador especializado en geología marina y ha cuantizado el resultado a GGUF Q4_K_M, reduciendo el tamaño del repositorio a unos 1,9 GB. No se dispone de información detallada sobre el número de tokens de entrenamiento del adaptador, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El autor reporta una métrica propia denominada "sealed exam receipt": un delta de +0,6983 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de geología marina mantenido fuera del entrenamiento. El propio autor advierte que se trata de ejercicios plantillados en distribución y que una puntuación de simulacro no garantiza el rendimiento en campo real.

## Capacidades

- Generación de texto en inglés con enfoque en geología marina: cuencas oceánicas, procesos costeros, formas del relieve submarino, tectónica y clima.
- Explicaciones concisas de conceptos, comparación de opciones y resolución de ejemplos guiados.
- Formulación de preguntas de estudio y simulacros tipo examen.
- Ejecución local y offline mediante runners compatibles con llama.cpp y Ollama.
- Interfaz conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio y repaso de geología marina: el modelo actúa como compañero de estudio para explicar conceptos, comparar dos opciones y generar preguntas de examen antes de una prueba, gracias a su ajuste específico en la materia.
- Planificación de estudios de playa o puerto: puede ayudar a estructurar los aspectos a considerar en un estudio costero, al estar entrenado sobre procesos costeros y formas del relieve submarino.
- Interpretación de mapas del fondo marino: sirve como apoyo para entender cañones, dorsales y sedimentos en movimiento descritos en mapas batimétricos.
- Trabajo de campo sin conectividad: al ejecutarse offline en un portátil estándar con GGUF Q4_K_M (1,9 GB), es utilizable en campo, en avión o en zonas sin internet.
- Preparación de campañas de prospección marina: ayuda a redactar preguntas para un experto real y a organizar los temas de una encuesta marina.
- Docencia y divulgación: útil para generar explicaciones sencillas de conceptos de geología marina para estudiantes o público general.
- Borrador de preguntas para consultar a especialistas: el modelo puede ayudar a formular preguntas bien estructuradas antes de contactar con un profesional licenciado.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la métrica propia del autor:

| Metrica | Valor | Notas |
|---|---|---|
| Delta mean token-set F1 vs. SmolLM3-3B | +0,6983 | Examen de geología marina mantenido fuera del entrenamiento; ejercicios plantillados en distribución |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantización Q4_K_M (archivo de 1,9 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660); también funciona en CPU.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-geology`), llama.cpp y cualquier runner compatible con GGUF; también compatible con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marine Geology Specialist (este modelo) | 3,08 B | no disponible | Geología marina (ajuste fino de SmolLM3-3B) | Apache-2.0 | GGUF en HF y Ollama |
| SmolLM3-3B (modelo base) | 3,08 B | no disponible | Propósito general | Apache-2.0 | HF |
| Modelos generales de 3B (por ejemplo, familia Llama 3.2 3B) | aproximadamente 3 B | no disponible | Propósito general | licencia propia del fabricante | HF |

La comparativa se limita al modelo base y a modelos generales de tamaño similar; no se dispone de datos de benchmarks comparativos publicados para este ajuste especializado.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño de demostración que "puede ser fluido y estar equivocado"; no debe usarse como sustituto del juicio de un profesional licenciado, de normativas vigentes ni de procedimientos de sitio.
- Riesgo de alucinación: el autor recomienda verificar cualquier dato crítico contra fuentes primarias.
- La métrica de rendimiento reportada (+0,6983 F1) proviene de ejercicios plantillados en distribución y no garantiza el rendimiento en campo real.
- Soporte exclusivo de inglés; no se documentan capacidades multilingües.
- Longitud de contexto no disponible; no se recomienda para tareas que requieran ventanas de contexto extensas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se distribuye como demo gratuita y el autor comercializa una versión Pro separada.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-geology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-geology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/mrwjjj
