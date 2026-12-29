# meetara-lab/meetara-qwen3-4b-instruct-gguf

## Resumen

meeTARA Qwen3-4B-Instruct GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario meetara-lab. El repositorio no contiene un modelo entrenado desde cero, sino una conversión cuantizada del checkpoint instruct de 4B parámetros de la familia Qwen3, orientada a ejecución local y offline mediante llama.cpp, Ollama y runtimes compatibles.

Su rasgo diferencial es que la chat template incrustada en el GGUF incorpora un sistema de detección de 20 capas (patrones de rechazo, análisis de n-gramas, clústeres semánticos, detección de intención, emoción, tono, tipo de pregunta y longitud de respuesta, entre otras) que adapta el comportamiento del asistente sin necesidad de código backend adicional. El modelo se presenta como el núcleo conversacional del asistente empático meeTARA.

Con 4.022.468.096 parámetros, licencia Apache-2.0 y un único archivo Q4_K_M de 2,33 GiB, está pensado para despliegues en hardware de consumo y entornos sin conectividad. El repositorio tiene un uso muy limitado en el Hub (142 descargas, 1 like a fecha de actualización), por lo que debe tratarse como una build comunitaria y no como un release oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, instruct-tuned) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de la model card usa n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (la model card menciona deteccion de idioma no ingles en la capa 18 de la chat template) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B-Instruct-2507, un transformer de 4B parámetros ajustado para instrucciones por el equipo de Qwen. Esta build concreta es una cuantización Q4_K_M realizada por meetara-lab: no se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el ajuste original empleó RLHF o DPO; esos datos corresponden a la model card del modelo base.

La innovación técnica declarada por el autor no está en los pesos, sino en la chat template incrustada en el GGUF, que implementa 20 capas de "inteligencia standalone": detección de patrones de rechazo por seguridad, desambiguación por frases multi-palabra, n-gramas (bigramas y trigramas), clústeres semánticos, patrones de entidad (contexto personal, sensibilidad temporal, nivel principiante/experto), señales de intención (aprender, corregir, decidir, crear, validar), mezcla de emociones, detección de tono, tipo de pregunta, control de longitud de respuesta, puntuación ponderada de dominio con penalizaciones por palabras clave negativas, memoria de conversación multi-turno, avisos automáticos de seguridad para salud, legal y crisis, saludos/cierres, respuestas estructuradas, calibración de persona y detección de idioma. Todo ello se ejecuta en el propio motor de plantillas Jinja del runtime, sin código backend.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y, según la model card, adaptación al idioma del usuario mediante detección de indicios no ingleses.
- Razonamiento instructivo y respuestas estructuradas adaptadas al tipo de pregunta (sí/no, cómo hacer, comparación).
- Detección de dominio e intención integrada en la plantilla, con selección por puntuación ponderada y penalización de falsos positivos entre dominios.
- Detección de emociones co-ocurrentes y ajuste de tono (casual, formal, técnico).
- Calibración del nivel de experiencia del interlocutor (principiante, intermedio, experto).
- Avisos de seguridad automáticos para consultas de salud, legales o de crisis.
- Gestión de flujo conversacional: saludos y cierres específicos por dominio y seguimiento de profundidad multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Vision, audio o modo "thinking": no disponibles en la información proporcionada.

## Casos de uso

- Asistente empático local: el modelo está diseñado como núcleo de meeTARA, por lo que puede gestionar conversaciones de apoyo con detección de emociones y ajuste de tono sin conexión, gracias a la lógica de 20 capas embebida en la plantilla.
- Atención al cliente offline en entornos sin red: con 2,33 GiB de archivo y ejecución en llama.cpp u Ollama, puede desplegarse en equipos de oficina o kioscos locales para respuestas estructuradas por dominio.
- Primer nivel de orientación en salud o asuntos legales: la capa 14 añade avisos automáticos en consultas sensibles, lo que permite usarlo como punto de entrada informativo con derivación a profesionales.
- Asistente de productividad personal: el ejemplo de la model card ("tres formas prácticas de planificar mi día") ilustra su uso en planificación diaria con respuestas adaptadas a la longitud solicitada.
- Educación y tutoría con calibración de nivel: la capa 17 ajusta la explicación a principiante, intermedio o experto, útil en herramientas de estudio locales.
- Prototipado de chatbots en investigación: al ejecutarse con llama-cpp-python y exponer una API compatible con OpenAI mediante `llama-server`, sirve para experimentar con plantillas conversacionales y evaluación de sesgos sin coste de API.
- Despliegue en dispositivos con recursos limitados: al caber en GPU de consumo y en CPU con 4-8 GB de RAM, es adecuado para aplicaciones de escritorio o embebidas con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_K_M ocupa 2,33 GiB; el propio autor indica que el tamaño del archivo no es el requisito de memoria y que este no se ha medido. Como referencia práctica, el modelo completo en Q4_K_M suele requerir del orden de 3-5 GB de RAM/VRAM según longitud de contexto y offload.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con 6-8 GB de VRAM o más es candidata, pero el autor no publica mediciones.
- ¿Cabe en GPU de consumo? Sí, por tamaño de archivo (2,33 GiB), aunque no hay datos de rendimiento medidos en RTX 3060, RTX 4090 u otras.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja`), Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3-4b-instruct-gguf:Q4_K_M`), llama-cpp-python; la model card pide versiones recientes que soporten la arquitectura y la plantilla de chat incrustada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| meetara-qwen3-4b-instruct-gguf | 4,02B | no disponible | GGUF Q4_K_M | Apache-2.0 | Cuantización comunitaria con chat template de 20 capas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta informacion | safetensors y GGUF oficiales | Apache-2.0 | Modelo base upstream; referencia para comparar calidad |
| Alternativas de 4B tipo Llama 3.2 3B o Gemma 3 4B | ~3-4B | no disponible en esta informacion | GGUF, safetensors | licencias propias | No se dispone de datos comparativos en la informacion proporcionada |

Los datos de rendimiento comparativo entre estas opciones no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede degradar la calidad de salida respecto al modelo base; el autor recomienda validar calidad y seguridad antes de desplegar.
- El modelo puede generar respuestas inexactas y no sustituye asesoramiento profesional cualificado (médico, legal o de crisis), según la propia model card.
- La procedencia exacta de la build no está documentada: no se publican revisión del modelo fuente, comandos de conversión ni checksums, por lo que conviene verificarlos antes de reproducirla.
- La chat template de 20 capas es lógica heurística basada en patrones (palabras clave, n-gramas, clústeres) y no un mecanismo aprendido; puede fallar ante entradas ambiguas, irónicas o en idiomas distintos del inglés.
- Los datos de idiomas soportados no están disponibles; la detección de idioma se limita a "indicios no ingleses" según la model card.
- La longitud de contexto efectiva no está documentada; el ejemplo usa 4096 tokens y valores superiores no están validados.
- El soporte de tool calling, agentes y razonamiento multi-paso no está documentado, por lo que no debe asumirse en producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen tiene sus propios términos que deben consultarse.
- El repositorio tiene un uso muy bajo en el Hub (142 descargas, 1 like), lo que reduce la evidencia pública de calidad y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3-4b-instruct-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
