# flintglass/Gemma-4-E4B-PrismSQLAlchemy-GGUF

## Resumen

Gemma-4-E4B-PrismSQLAlchemy-GGUF es la versión cuantizada en formato GGUF del modelo Flintglass Gemma-4-E4B-PrismSQLAlchemy, un ajuste fino especializado en la generación de código Python con SQLAlchemy para desarrollo de backends. Lo publica el usuario flintglass bajo licencia Apache-2.0 y está pensado para ejecutarse localmente mediante llama.cpp u Ollama, con una única cuantización disponible (Q4_K_M, 4,94 GB).

El modelo parte de una base Gemma-4-E4B con aproximadamente 7.463 millones de parámetros según los metadatos del Hub, y ha sido entrenado sobre el corpus flintglass/PrismSQLAlchemy-Hard-Corpus. Según la model card, alcanza un 78,00 % de Pass@1 en el benchmark Both-DB SA2, lo que supone una mejora de 62,20 puntos respecto al modelo base, y un 97,40 % en SA2 Clean.

Su relevancia radica en ofrecer una alternativa ligera y de licencia permisiva para tareas de generación de código de acceso a bases de datos con SQLAlchemy, desplegable en hardware de consumo mediante cuantización de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; arquitectura del ajuste no detallada) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del ajuste. El modelo deriva de Gemma-4-E4B (según el prefijo del identificador y el modelo base declarado) y se ha especializado mediante ajuste fino sobre el dataset flintglass/PrismSQLAlchemy-Hard-Corpus, orientado a tareas de código Python con SQLAlchemy. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal documentada es el proceso de cuantización a GGUF Q4_K_M para permitir la ejecución con llama.cpp y Ollama. La model card reporta una mejora sustancial en el benchmark específico del dataset: 78,00 % de Pass@1 en Both-DB SA2 frente al modelo base, y 97,40 % en SA2 Clean.

## Capacidades

- Generación de texto y código, con especialización en Python y SQLAlchemy para backends.
- Generación de consultas y modelos de acceso a datos con SQLAlchemy según el benchmark del corpus de entrenamiento.
- Ejecución local mediante llama.cpp y Ollama (cuantización Q4_K_M).
- Soporte de conversación (tag conversational en los metadatos del Hub).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, agentes, visión, audio y modo de razonamiento extendido: no disponibles según la información proporcionada.

## Casos de uso

- Generación de modelos ORM con SQLAlchemy: el modelo puede producir definiciones de tablas, relaciones y consultas a partir de descripciones en lenguaje natural, aprovechando su ajuste específico sobre el corpus PrismSQLAlchemy-Hard-Corpus.
- Asistente de desarrollo de backends Python: integrado en el flujo de trabajo del desarrollador para autocompletar o revisar código de acceso a datos con SQLAlchemy, ejecutándose localmente con Ollama.
- Migración de consultas SQL a código SQLAlchemy: el modelo puede traducir consultas SQL existentes a expresiones del ORM, una tarea alineada con el benchmark Both-DB del corpus de entrenamiento.
- Prototipado de APIs con persistencia: generación de capas de acceso a datos para servicios web Python en entornos con requisitos de privacidad, al poder ejecutarse en local sin enviar código a servicios externos.
- Documentación y pruebas de código ORM: generación de ejemplos de uso y casos de prueba para funciones de SQLAlchemy a partir de firmas o descripciones.
- Despliegue en entornos con recursos limitados: al ocupar 4,94 GB en Q4_K_M, puede ejecutarse en equipos de desarrollo con GPU de consumo o incluso en CPU mediante llama.cpp.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Both-DB SA2 Pass@1 | 78,00 % | +62,20 puntos respecto al modelo base |
| SA2 Clean | 97,40 % | no disponible |

Los datos provienen de la model card y se evalúan sobre el dataset flintglass/PrismSQLAlchemy-Hard-Corpus. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (archivo de 4,94 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama (soportados oficialmente según la model card); vLLM y TGI no están documentados para este formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismSQLAlchemy-GGUF (este) | 7.463.013.674 | no disponible | 78,00 % Both-DB SA2 Pass@1 | Apache-2.0 | GGUF (Q4_K_M) en Hugging Face |
| Gemma-4-E4B-PrismSQLAlchemy (base del ajuste) | no disponible | no disponible | 15,80 % Both-DB SA2 Pass@1 (implícito por la mejora de +62,20 pts) | no disponible | Hugging Face |
| Alternativas generalistas de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Especialización estrecha: está ajustado para SQLAlchemy y Python; su rendimiento en tareas generales de código o texto puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs o métodos inexistentes de SQLAlchemy; se recomienda validar el código generado.
- Longitud de contexto: no documentada, lo que dificulta planificar casos de uso con archivos grandes.
- Licencia Apache-2.0: permisiva para uso comercial, pero deben respetarse las obligaciones de atribución y avisos de la licencia.
- Cuantización única: solo se ofrece Q4_K_M, con la consiguiente pérdida de precisión frente a pesos completos; no hay versiones de mayor precisión en este repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- No se documentan técnicas de seguridad, filtrado de contenido ni evaluación de sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLAlchemy-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLAlchemy
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
