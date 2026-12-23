# bhimaailabs/Ambedkar-v2

## Resumen

Ambedkar-v2 es un modelo de lenguaje de 2.213 millones de parámetros (2,2B) desarrollado por Bhima AI Labs, especializado en asistencia legal para el derecho indio dentro de pipelines de generación aumentada por recuperación (RAG). Se construye a partir de `unsloth/Qwen3.5-2B-Base` mediante un ajuste fino con LoRA (entrenado con Unsloth) que posteriormente se fusiona en el modelo base, y se entrena con el conjunto de datos `bhimaailabs/indian-legal-rag-29k`, de 29.500 filas, derivado de `vaquill/open-india-law`.

La particularidad clave del modelo es que está entrenado para el comportamiento, no para el conocimiento legal: aprende a responder a partir de los pasajes recuperados que se le suministran, citar la sección correspondiente, dar respuestas parciales indicando qué hechos faltan, formular preguntas aclaratorias (especialmente sobre si un delito ocurrió antes o después del 1 de julio de 2024, fecha de entrada en vigor del BNS frente al IPC) y rechazar peticiones ilícitas como la elaboración de documentos falsos.

Su relevancia radica en que aborda un problema muy concreto de los modelos pequeños en dominios regulados: la alucinación de números de sección y el exceso de rechazo cuando se dispone de contexto. La versión v2 se reentrenó desde el modelo base incluyendo pasajes recuperados en el prompt de entrenamiento precisamente para corregir esos dos fallos respecto a Ambedkar-v1. Es un modelo de 2,2B parámetros con licencia Apache-2.0, pensado para desplegarse detrás de un recuperador verificado y actualizado, nunca como autoridad legal autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B-Base); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 4,4 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (modelo fusionado; el modelo base y el corpus fuente tienen sus propias licencias y términos) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de 2,2B parámetros obtenido por ajuste fino supervisado (SFT) con LoRA sobre `unsloth/Qwen3.5-2B-Base`, usando Unsloth como framework de entrenamiento eficiente. El adaptador LoRA se fusiona posteriormente en el modelo base, dando lugar a un modelo completo estándar compatible con `transformers`. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

El entrenamiento se realizó sobre `bhimaailabs/indian-legal-rag-29k`, un dataset de 29.500 filas construido con un enfoque de extracción primero a partir de texto estatutario real de `vaquill/open-india-law`, complementado con filas basadas en plantillas para los comportamientos de respuesta parcial, aclaración, rechazo y mapeo entre códigos. La innovación técnica principal de la v2 es que los pasajes recuperados se incluyen en el prompt de entrenamiento, lo que permite al modelo aprender a fundamentar sus respuestas en el contexto suministrado y a citar la sección recibida, corrigiendo los problemas de sobre-rechazo y alucinación de números de sección de la v1. La pérdida final de entrenamiento fue muy baja, en torno a 0,034.

## Capacidades

- Generación de texto en inglés orientada a consultas legales de derecho indio.
- Respuesta fundamentada en pasajes: responde a partir del contexto recuperado y cita la sección proporcionada.
- Respuesta parcial: ofrece primero una respuesta parcial y después indica los hechos faltantes necesarios para decidir.
- Preguntas aclaratorias: solicita información cuando faltan hechos clave, en especial para determinar si un delito ocurrió antes o después del 1 de julio de 2024 (era IPC frente a BNS).
- Mapeo entre códigos: traduce referencias del código antiguo al nuevo en ejemplos de correspondencia, como IPC Sección 302 a BNS Sección 103 para delitos posteriores al 1 de julio de 2024.
- Rechazo controlado: rechaza de forma clara peticiones ilícitas, como redactar una orden judicial falsa, y ofrece una alternativa lícita.
- Capacidades multimodales de entrada: la etiqueta del pipeline es `image-text-to-text`, aunque la información disponible no detalla el uso de visión en el ajuste fino.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la información disponible.

## Casos de uso

- Asistente legal RAG detrás de un recuperador verificado: el modelo se sitúa como generador en un pipeline RAG donde un recuperador de legislación vigente (por ejemplo, India Code) suministra los pasajes; el modelo responde citando la sección recibida, lo que reduce la alucinación de referencias normativas.
- Triaje de consultas ciudadanas: ante una situación legal descrita por el usuario, el modelo da una respuesta parcial y enumera los hechos que faltan, lo que permite a un sistema de atención guiar al usuario hacia la información necesaria antes de derivar a un abogado.
- Desambiguación de era normativa: el modelo pregunta explícitamente si los hechos ocurrieron antes o después del 1 de julio de 2024, lo que resulta adecuado para aplicaciones que deben distinguir entre IPC/CrPC/Evidence Act y BNS/BNSS/BSA.
- Mapeo de secciones entre códigos: útil en herramientas de migración documental que convierten referencias del IPC a BNS en expedientes, plantillas o bases de conocimiento internas.
- Control de rechazo en aplicaciones sensibles: el modelo rechaza peticiones de documentos falsos u otras conductas ilícitas ofreciendo alternativas lícitas, lo que sirve como capa de seguridad en asistentes legales de cara al público.
- Investigación sobre comportamiento de modelos pequeños en RAG legal: el modelo y su dataset sirven como punto de partida para estudiar disciplina de citación, respuesta parcial, aclaración y control de rechazo, o para reajustes posteriores con datos revisados por abogados.
- Base para ajuste fino adicional: al ser un modelo de 2,2B con licencia Apache-2.0, puede reentrenarse con datos verificados por profesionales y fundamentados en jurisprudencia para dominios o estados concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona comprobaciones manuales y de muestra del entrenamiento, no un benchmark legal completo; la tabla de evaluación aparece truncada en la información proporcionada, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,2B parámetros, en FP16/BF16 rondaría los 4,4 GB de pesos, y en cuantizaciones de 8 o 4 bits sería sustancialmente menor (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPU de consumo, aunque la información no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño de 2,2B parámetros, aunque no se detallan modelos concretos ni requisitos de contexto.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles (`endpoints_compatible` en los tags); no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambedkar-v2 | 2,2B | No disponible | Asistente legal indio RAG (comportamiento) | Apache-2.0 | Hugging Face |
| Ambedkar-v1 | No disponible | No disponible | Versión previa del asistente legal indio | No disponible | Hugging Face |
| Qwen3.5-2B-Base (unsloth) | 2B (según nombre) | No disponible | Modelo base generalista | No disponible | Hugging Face |

La comparación con alternativas de la misma categoría (asistentes legales para derecho indio de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de la recuperación: el modelo está entrenado para usar los pasajes suministrados; si el recuperador devuelve una sección errónea, una disposición derogada o ningún pasaje, la respuesta puede ser incorrecta.
- Riesgo de sobreajuste a plantillas: los buckets de respuesta parcial, aclaración, rechazo y mapeo contienen plantillas repetidas y la pérdida final fue muy baja (en torno a 0,034), por lo que el modelo puede reproducir el estilo de plantilla incluso cuando se necesita una respuesta más completa.
- Respuestas parciales incompletas: en pruebas manuales, un ejemplo de robo no visto citó correctamente la BNS Sección 303 pero omitió la pena.
- Respuestas estatutarias verbosas: en pruebas manuales, una respuesta sobre la BNS Sección 106 dio la pena correcta (hasta cinco años y multa) pero repitió la sección y continuó con la siguiente en lugar de detenerse.
- No verificado por abogados: el dataset se preparó con enfoque de extracción primero a partir de texto estatutario real donde fue posible, con filas de plantilla para los comportamientos, y no ha sido revisado íntegramente por profesionales.
- Manejo de eras normativo delicado: las referencias a IPC, CrPC y Evidence Act pueden seguir siendo correctas para delitos antiguos, mientras que BNS, BNSS y BSA se aplican generalmente a delitos posteriores; el recuperador y el prompt deben aportar la era y las fechas correctas.
- Modelo pequeño: con 2,2B parámetros, cabe esperar errores en situaciones inusuales, estatutos largos, hechos con múltiples cuestiones y preguntas que requieran razonamiento jurisprudencial.
- Derecho estatal no cubierto de forma fiable: algunas plantillas de respuesta parcial mencionan temas como arrendamiento, salario y contrato, pero las normas estatales y el procedimiento local vigente no están cubiertos con fiabilidad.
- Restricciones de licencia: el modelo fusionado es Apache-2.0, pero deben respetarse también las licencias y términos del modelo base y del corpus fuente.
- Uso fuera de alcance: no debe emplearse como asesoramiento legal ni como autoridad legal autónoma, ni sin un recuperador de legislación vigente, ni en decisiones de alto riesgo sin revisión de un abogado cualificado, ni en situaciones sensibles o urgentes sin tratamiento revisado por profesionales.
- Riesgo de alucinación: aunque el entrenamiento con pasajes reduce la invención de secciones, las salidas pueden ser erróneas, incompletas o estar desactualizadas; se recomienda mostrar los pasajes citados, incluir un descargo claro, limitar la longitud de generación y detenerse en el token de fin de turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhimaailabs/Ambedkar-v2
- Versión anterior (Ambedkar-v1): https://huggingface.co/bhimaailabs/Ambedkar-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/bhimaailabs/indian-legal-rag-29k
- Corpus fuente: https://huggingface.co/datasets/vaquill/open-india-law
- Demo: ninguna disponible
