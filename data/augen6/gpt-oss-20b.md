# augen6/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje abierto de tipo mezcla de expertos (MoE) desarrollado por OpenAI, publicado bajo licencia Apache 2.0. Forma parte de la serie gpt-oss junto al modelo mayor gpt-oss-120b, y está disenado para casos de uso con baja latencia, despliegue local o especializado. Cuenta con 21.000 millones de parámetros totales y 3.600 millones de parámetros activos por token, lo que le permite ejecutarse dentro de 16 GB de memoria gracias a la cuantización MXFP4 de los pesos MoE.

El modelo se entrena sobre el formato de respuesta harmony de OpenAI y debe usarse exclusivamente con dicho formato para funcionar correctamente. Ofrece razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento y capacidades agénticas nativas como function calling, navegación web y ejecución de código Python. Su licencia permisiva sin copyleft lo hace adecuado tanto para experimentación como para despliegue comercial.

La relevancia actual del modelo reside en su combinación de tamano contenido, cuantización agresiva y capacidades de razonamiento y agentes, que lo sitúan como una opción viable para inferencia en hardware de consumo y en entornos con restricciones de memoria. La ficha que sigue se basa en la model card del repositorio augen6/gpt-oss-20b, que replica el modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | 3.600 millones (3.6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos MoE), 8-bit; soporte de safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, MXFP4, 8-bit |

## Arquitectura y entrenamiento

gpt-oss-20b emplea una arquitectura transformer con mezcla de expertos (MoE), con 21.000 millones de parámetros totales de los que 3.600 millones se activan por token. Los pesos MoE se cuantizan en MXFP4 tras el post-entrenamiento, lo que permite ejecutar el modelo dentro de 16 GB de memoria. El modelo se entrena sobre el formato de respuesta harmony, que estructura las conversaciones y las llamadas a herramientas; la model card advierte que el modelo no funciona correctamente fuera de dicho formato.

El entrenamiento incluye razonamiento configurable en tres niveles (bajo, medio, alto) y acceso completo a la cadena de pensamiento, pensada para depuración y no para mostrarse al usuario final. La model card menciona la posibilidad de ajuste fino de parámetros, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible para depuración y auditoría.
- Capacidades agénticas nativas: function calling, navegación web y ejecución de código Python.
- Salidas estructuradas (Structured Outputs).
- Soporte de tool calling integrado en el formato harmony.
- Razonamiento multi-paso orientado a tareas de agente.
- Ajuste fino de parámetros para personalización.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de razonamiento local: el modelo puede ejecutarse en equipos con 16 GB de memoria y ofrecer respuestas razonadas con esfuerzo configurable, útil para prototipos y entornos sin GPU de datacenter.
- Agentes con herramientas: gracias al function calling nativo y al formato harmony, se puede integrar en pipelines que invocan APIs externas, bases de datos o servicios web de forma estructurada.
- Ejecución de código asistida: la capacidad de ejecutar Python permite usarlo en cuadernos o entornos de análisis donde el modelo genera y valida código en un bucle agéntico.
- Atención al cliente automatizada: con razonamiento de esfuerzo bajo o medio y salidas estructuradas, puede gestionar conversaciones multi-turno y derivar a herramientas internas.
- Depuración de razonamiento: la cadena de pensamiento completa permite auditar por qué el modelo llega a una conclusión, útil en investigación y evaluación de sesgos.
- Despliegue en el borde: al caber en 16 GB, es adecuado para servidores modestos o estaciones de trabajo con una sola GPU de consumo, con vLLM u Ollama.
- Generación de código en producción: el soporte de tool calling y salidas estructuradas facilita su integración en pipelines de CI/CD para revisión o generación de parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB con cuantización MXFP4 de los pesos MoE.
- GPU recomendadas: NVIDIA H100 o AMD MI300X para el modelo mayor; para gpt-oss-20b, una GPU con al menos 16 GB de memoria es suficiente según la model card.
- Cabe en GPU de consumo: sí, dentro de 16 GB (por ejemplo, RTX 4090 de 24 GB o GPUs de 16 GB).
- Opciones de despliegue: Transformers, vLLM (versión 0.10.1+gptoss), Ollama (`gpt-oss:20b`), LM Studio, PyTorch/Triton con implementaciones de referencia, y `transformers serve` para servidor compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Hugging Face (openai/gpt-oss-20b y réplica augen6) |
| gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face (openai/gpt-oss-120b) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card únicamente compara con gpt-oss-120b, el modelo mayor de la misma familia, orientado a producción y razonamiento alto en una sola GPU de 80 GB. No se proporcionan datos de rendimiento comparativo con otros modelos.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony; fuera de él no funciona correctamente.
- La cadena de pensamiento completa no está pensada para mostrarse al usuario final.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial sin copyleft, pero se recomienda revisar los términos del modelo original de OpenAI.
- El repositorio augen6/gpt-oss-20b tiene 0 descargas y 0 likes, por lo que se trata de una réplica no oficial; conviene verificar la integridad de los pesos frente al repositorio original.
- No se dispone de datos sobre longitud de contexto, latencia ni throughput, lo que limita la planificación de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/gpt-oss-20b
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor: https://huggingface.co/openai/gpt-oss-120b
- Colección gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio oficial: https://gpt-oss.com
- Guías y cookbook: https://cookbook.openai.com/topic/gpt-oss
- Model card (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
