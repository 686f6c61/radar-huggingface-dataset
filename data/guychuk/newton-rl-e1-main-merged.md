# guychuk/newton-rl-e1-main-merged

## Resumen

newton-rl-e1-main-merged es un ajuste fino (fine-tune) del modelo openai/gpt-oss-20b, publicado por el usuario guychuk en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de arquitectura Mixture-of-Experts (MoE) con 20.914.757.184 parámetros totales, de los cuales aproximadamente 3.600 millones están activos por token según las especificaciones del modelo base. El repositorio ocupa 41,9 GB y los pesos se distribuyen en formato safetensors.

El modelo hereda las capacidades del gpt-oss-20b original de OpenAI: razonamiento configurable en distintos niveles de esfuerzo, acceso completo a la cadena de pensamiento, soporte nativo de function calling, ejecución de código Python y navegación web, además de un formato de respuesta propietario denominado harmony que debe respetarse para un funcionamiento correcto. La naturaleza del ajuste fino aplicado por guychuk no está documentada en la model card, que reproduce íntegramente el contenido del modelo base sin añadir detalles sobre el proceso de entrenamiento, los datos utilizados ni los objetivos del ajuste.

La relevancia de esta ficha radica en que el modelo base gpt-oss-20b es una de las apuestas más destacadas de OpenAI en el terreno de los pesos abiertos, con cuantización nativa MXFP4 que permite ejecutarlo en torno a 16 GB de memoria. Este fine-tune concreto, sin embargo, carece de documentación específica, benchmarks propios y casos de uso validados, por lo que debe evaluarse con cautela antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, formato de respuesta harmony |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | Aproximadamente 3.6B por token (según especificaciones del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 nativa en la capa MoE; otras cuantizaciones (GGUF, etc.) no documentadas para este fine-tune |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/gpt-oss-20b |
| Tamano del repositorio | 41.9 GB |
| Libreria | transformers |
| Etiquetas | vllm, unsloth, halo, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura del gpt-oss-20b de OpenAI, un transformer con capas Mixture-of-Experts en el que cada token activa aproximadamente 3.600 millones de parámetros de un total de 21.000 millones. El modelo base fue entrenado con cuantización nativa MXFP4 en la capa MoE, lo que reduce drásticamente los requisitos de memoria y permite su ejecución en torno a 16 GB. Emplea el formato de respuesta harmony, un esquema de plantilla de conversación propietario que estructura los turnos, las llamadas a herramientas y los bloques de razonamiento; fuera de este formato el modelo no funciona correctamente.

En cuanto al proceso de ajuste fino que da lugar a newton-rl-e1-main-merged, la información disponible no documenta el número de tokens de entrenamiento, la composición del dataset, la técnica empleada (SFT, RLHF, DPO u otra) ni las innovaciones introducidas por el autor. Las etiquetas del repositorio mencionan vllm, unsloth y halo, lo que sugiere que el ajuste pudo realizarse con la librería Unsloth y orientarse a inferencia con vLLM, pero no se proporcionan detalles verificables. Tampoco se especifica la longitud de contexto soportada ni los idiomas cubiertos.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base.
- Razonamiento con esfuerzo configurable (bajo, medio, alto), ajustable según latencia y complejidad.
- Acceso completo a la cadena de pensamiento mediante etiquetas think, útil para depuración y auditoría.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas: navegación web y ejecución de código Python.
- Salidas estructuradas (Structured Outputs) para integración en pipelines.
- Ajuste fino adicional posible sobre este modelo (fine-tunable).
- Capacidades multilingües: no documentadas específicamente para este fine-tune.

## Casos de uso

- Asistentes conversacionales con razonamiento controlado: el modelo permite ajustar el esfuerzo de razonamiento entre bajo, medio y alto, de modo que se puede emplear un modo rápido para consultas simples y un modo profundo para preguntas complejas, optimizando latencia y coste computacional.
- Automatización de agentes con herramientas: gracias al soporte nativo de function calling y salidas estructuradas, puede integrarse en flujos donde el modelo decida qué API invocar, ejecute código Python y encadene varios pasos de razonamiento.
- Ejecución local en hardware de consumo: la cuantización MXFP4 nativa del modelo base permite desplegarlo en equipos con aproximadamente 16 GB de memoria, lo que habilita prototipos y aplicaciones de escritorio sin dependencia de la nube.
- Depuración y auditoría de razonamiento: el acceso completo a la cadena de pensamiento facilita la inspección de cómo llega el modelo a sus conclusiones, útil en entornos de investigación y en la validación de respuestas sensibles.
- Generación de código asistida: el modelo base está orientado a tareas de razonamiento y código; este fine-tune puede emplearse en asistentes de programación, aunque sin benchmarks propios que confirmen su rendimiento.
- Experimentación e investigación sobre ajuste fino: al ser un fine-tune de un modelo abierto con licencia Apache 2.0, sirve como punto de partida para estudiar técnicas de personalización (las etiquetas sugieren Unsloth) y comparar comportamientos frente al modelo original.
- Extracción de información estructurada: mediante salidas estructuradas puede transformar texto libre en JSON u otros formatos definidos, integrándose en pipelines de procesamiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 16 GB con la cuantización MXFP4 nativa del modelo base; el repositorio completo en safetensors ocupa 41,9 GB, por lo que la carga en precisión completa requiere bastante más memoria.
- GPU recomendadas: el modelo base se diseñó para ejecutarse en una única GPU H100 en el caso del 120b; para el 20b, una GPU con 16-24 GB de VRAM es suficiente en MXFP4. GPUs consumer como RTX 4090 (24 GB) o RTX 3090 (24 GB) son adecuadas.
- Cabe en GPU consumer: sí, en tarjetas con al menos 16 GB de VRAM, siempre que se use la cuantización MXFP4 o una equivalente.
- Opciones de despliegue: vLLM (con la versión específica para gpt-oss), Transformers, Ollama, LM Studio, PyTorch/Triton con las implementaciones de referencia del repositorio gpt-oss.
- Latencia y throughput estimados: no disponibles para este fine-tune concreto; el modelo base está orientado a baja latencia por su reducido número de parámetros activos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| newton-rl-e1-main-merged | ~21B | ~3.6B | No disponible | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b | ~21B | ~3.6B | No disponible | Apache 2.0 | Hugging Face, Ollama, vLLM |
| openai/gpt-oss-120b | ~117B | ~5.1B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el propio modelo base openai/gpt-oss-20b, del que este fine-tune hereda arquitectura, licencia y capacidades, pero sin documentación sobre las diferencias introducidas. El gpt-oss-120b es la variante mayor de la misma familia, orientada a producción y razonamiento de alta exigencia, con un único H100 como objetivo de despliegue.

## Limitaciones y advertencias

- Ausencia total de documentación específica sobre el ajuste fino: no se detallan datos de entrenamiento, objetivos ni evaluación, lo que impide conocer qué comportamientos se han modificado respecto al modelo base.
- Sin benchmarks publicados: no hay evidencia de rendimiento que respalde su uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluación.
- Sesgos conocidos del modelo base no documentados en esta ficha; el fine-tune podría introducir sesgos adicionales no evaluados.
- Dependencia estricta del formato harmony: usar otra plantilla de conversación puede producir respuestas incorrectas.
- Idiomas y longitud de contexto no especificados para este fine-tune.
- Licencia Apache 2.0 permite uso comercial, pero el autor del fine-tune no ofrece garantías ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La cadena de pensamiento no debe mostrarse a usuarios finales según las indicaciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guychuk/newton-rl-e1-main-merged
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante mayor: https://huggingface.co/openai/gpt-oss-120b
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- System card: https://openai.com/index/gpt-oss-model-card
- Blog de presentación: https://openai.com/index/introducing-gpt-oss/
- Sitio oficial: https://gpt-oss.com
- Lista de recursos de la comunidad: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
