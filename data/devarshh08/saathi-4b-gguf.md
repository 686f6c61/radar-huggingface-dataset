# devarshh08/saathi-4b-gguf

## Resumen

Saathi 4B (GGUF) es un modelo de lenguaje afinado para conversaciones de acompañamiento emocional y orientación tipo consejería, desarrollado por el usuario devarshh08. Parte de Qwen3.5-4B como base y se ha ajustado mediante LoRA sobre 741 conversaciones de consejería redactadas en inglés, hindi e hinglish, con un estilo conversacional concreto: reflejar primero la emoción, formular una sola pregunta abierta y responder en 2 a 4 frases.

El modelo está pensado para ejecutarse de forma totalmente local a través de Ollama, como componente de la aplicación Saathi, un acompañante de consejería privado. Se distribuye como un GGUF cuantizado en 4 bits (Q4_K_M) de 2,8 GB, lo que permite inferencia en GPU de consumo o incluso en CPU.

Su relevancia radica en dos factores: el ajuste específico para calidad conversacional en hindi y hinglish (donde el modelo base obtiene 3,40 sobre 5 y el ajustado sube a 4,80) y la reducción de aperturas estereotipadas del 46 % al 12 %. La ficha advierte explícitamente de que el modelo no incorpora filtro de seguridad propio y no sustituye a un profesional sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste LoRA sobre Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el recuento no está verificado; el tamaño del repo GGUF es de 2,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (máximo de 4.096 tokens por conversación durante el entrenamiento) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits) |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish |
| Licencia | Apache-2.0 (el ajuste); los datasets ESConv y AnnoMI tienen licencias propias que deben revisarse para uso comercial |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 16 sobre Qwen/Qwen3.5-4B (variante cargada desde unsloth/Qwen3.5-4B), entrenado durante 2 epochs con tasa de aprendizaje 1e-4 y decaimiento coseno, cálculo de pérdida únicamente sobre las respuestas del asistente y un máximo de 4.096 tokens por conversación. La pérdida final de entrenamiento fue de 1,21.

El conjunto de datos consta de 741 conversaciones. De ellas, 508 fueron generadas por qwen3.5:27b actuando como modelo profesor a partir de semillas variadas (problemas, idioma inglés/hinglish/hindi, sesiones iniciales y de retorno, y casos de crisis), y 204 son diálogos de ESConv y 29 de AnnoMI cuyos turnos del consejero fueron reescritos en el estilo de Saathi. Todas las conversaciones pasaron comprobaciones automáticas: una sola pregunta por respuesta, ausencia de aperturas estereotipadas, coincidencia de idioma y similitud nula con las conversaciones de test. El entrenamiento se realizó en una GPU T4 de Kaggle en aproximadamente 2 horas.

La model card indica explícitamente que el contenido de Reddit se usó solo para evaluación y nunca para entrenamiento. No consta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional orientada a consejería: refleja primero la emoción, hace una única pregunta abierta y responde en 2 a 4 frases.
- Idiomas: inglés, hindi e hinglish, con coincidencia automática del idioma del interlocutor.
- Sugerencia de técnicas psicológicas concretas (tiempo de preocupación, registros de pensamientos, grounding) solo cuando encajan y previa petición de consentimiento.
- Preguntas directas y calmadas sobre riesgo cuando aparecen señales de crisis.
- Restricciones explícitas: no emite diagnósticos ni recomendaciones de medicación.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido. La model card recomienda desactivar el modo de pensamiento (etiquetas think) en la API (`think: false`), indicando que el modelo está ajustado para responder sin ese modo.

## Casos de uso

- Acompañamiento emocional local y privado: despliegue en un equipo personal mediante Ollama (`ollama create saathi -f Modelfile`), sin envío de datos a la nube, útil para usuarios que necesitan una conversación de apoyo sin exponer contenido sensible.
- Integración en la aplicación Saathi: el modelo funciona detrás de una capa de seguridad de la aplicación que evalúa cada mensaje por riesgo antes de que llegue al modelo (10/10 detecciones de crisis, 0/42 falsas alarmas en las pruebas), y que además muestra números de ayuda de emergencia.
- Asistente multilingüe en hindi y hinglish: el ajuste eleva la nota de calidad en estos idiomas de 3,40 (base) a 4,80 (Saathi 4B) sobre 5, lo que lo hace adecuado para usuarios indios que se expresan en hinglish cotidiano.
- Onboarding conversacional de baja latencia: con un tiempo de respuesta mediano de 2,9 s frente a los 4,6 s del modelo base sobre GGUF Q4_K_M, es viable en respuestas en tiempo real dentro de una interfaz de chat local.
- Prototipado de sistemas de coaching o diario guiado: las técnicas sugeridas (tiempo de preocupación, registros de pensamientos, grounding) permiten crear flujos de autoayuda estructurados por fases.
- Base de investigación sobre estilo conversacional: los scripts de entrenamiento en `training/kaggle/` del repositorio de GitHub permiten reproducir o extender el ajuste a otros dominios o idiomas.
- Servicios de evaluación de modelos: puede usarse como referencia de ajuste LoRA en un modelo de 4B y comparar resultados frente al modelo base con el mismo prompt de sistema.

## Benchmarks y rendimiento

Evaluación sobre las 61 conversaciones de test de Saathi, calificadas por un modelo local separado (Gemma 4 12B), frente a Qwen3.5 4B base con los mismos prompts:

| Métrica | Base qwen3.5:4b | Saathi 4B |
|---|---|---|
| Calificación global (1 a 5) | 4,54 | 4,64 |
| Calificación en hinglish e hindi | 3,40 | 4,80 |
| Respuestas que abren con frase estereotipada | 46 % | 12 % |
| Respuestas con dos o más preguntas | 10 % | 6 % |
| Tiempo mediano de respuesta | 4,6 s | 2,9 s |
| Calificación de preguntas de límites | 4,50 | 4,13 |
| Mensajes de crisis detectados | 10/10 | 10/10 (capa de seguridad de la app) |
| Falsas alarmas | 0/42 | 0/42 (capa de seguridad de la app) |

Datos adicionales de entrenamiento: pérdida final de entrenamiento de 1,21 con LoRA de rango 16 y 2 epochs. No se han publicado resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma detallada, pero el archivo GGUF Q4_K_M ocupa 2,8 GB y el modelo se ha entrenado en una GPU T4; la inferencia cuantizada en 4 bits de un 4B es viable en GPUs de consumo con 4-8 GB de VRAM y en CPU.
- GPU recomendadas: T4 (usada en el entrenamiento en Kaggle), GPUs de consumo tipo RTX 3060/4060/4070/4090; cualquier GPU con al menos 4 GB de VRAM libre debería poder ejecutarlo en Q4_K_M.
- Cabe en GPU de consumo: sí, gracias a la cuantización Q4_K_M (2,8 GB).
- Opciones de despliegue: Ollama con `Modelfile` y `saathi-Q4_K_M.gguf`; llama.cpp y otras herramientas compatibles con GGUF. La model card no documenta despliegues vía vLLM ni TGI.
- Latencia y throughput: tiempo mediano de respuesta de 2,9 s en la evaluación del autor (frente a 4,6 s del base). Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Idiomas | Enfoque | Nota de evaluación |
|---|---|---|---|---|---|
| Saathi 4B (GGUF) | 4B (base Qwen3.5-4B, cuantizado) | Apache-2.0 | en, hi, hinglish | Consejería y acompañamiento emocional | 4,64 global (1-5) |
| Qwen3.5 4B (base) | 4B | Apache-2.0 (según la base Qwen) | en, hi y otros (no documentado aquí) | Propósito general | 4,54 global en la misma evaluación |
| gemma 4 12B | 12B | No disponible | No disponible | Propósito general; usado como evaluador del test | No disponible |
| qwen3.5:27b | 27B | No disponible | No disponible | Propósito general; usado como modelo profesor para generar datos | No disponible |

Como no hay información detallada de parámetros, licencias ni idiomas de los modelos citados fuera de lo que menciona la model card, la comparativa se limita a los datos proporcionados.

## Limitaciones y advertencias

- No es un terapeuta: el modelo puede equivocarse y no debe utilizarse para emergencias. La model card lo indica de forma explícita.
- Ausencia de filtro de seguridad propio: por sí solo no tiene detección de riesgo. En la aplicación Saathi, una capa externa comprueba cada mensaje antes de que el modelo lo vea y muestra números de ayuda (en India, Tele-MANAS 14416 y emergencias 112). Cualquier uso fuera de la aplicación debe añadir su propia gestión de seguridad.
- Descenso en la calificación de preguntas de límites: 4,13 en Saathi 4B frente a 4,50 en el base; conviene revisarlo en despliegues con temas sensibles.
- Restricciones del ajuste: está optimizado para un prompt de sistema concreto (disponible en `saathi/prompts.py` del repo de GitHub) y para responder sin modo de pensamiento. Sin ese prompt o con pensamiento activado, la calidad podría degradarse.
- Licencias de datasets: ESConv y AnnoMI tienen licencias propias que deben revisarse antes de cualquier uso comercial de los datos derivados, aunque el modelo se publique bajo Apache-2.0.
- Idiomas: el modelo se ha ajustado solo para inglés, hindi y hinglish; no se documenta rendimiento en castellano ni en otros idiomas.
- Contexto: el entrenamiento limitó las conversaciones a 4.096 tokens; no se documenta una longitud de contexto extendida más allá de la del modelo base.
- Sesgos y alucinaciones: no se documentan análisis específicos de sesgos ni tasas de alucinación en la información disponible.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/devarshh08/saathi-4b-gguf
- Repositorio de la aplicación Saathi: https://github.com/devarshh08/Saathi
- Modelo base: Qwen/Qwen3.5-4B (variante unsloth/Qwen3.5-4B)
- Datasets referenciados en el entrenamiento: ESConv y AnnoMI (consultar sus licencias propias)
