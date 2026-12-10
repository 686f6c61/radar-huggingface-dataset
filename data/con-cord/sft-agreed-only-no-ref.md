# con-cord/SFT-agreed-only-no-ref

## Resumen

con-cord/SFT-agreed-only-no-ref es un ajuste fino supervisado (SFT) del modelo multimodal google/gemma-3-4b-it, desarrollado por el usuario con-cord en el contexto del proyecto de investigacion ANR-MALADES. El modelo parte de la arquitectura Gemma 3 de Google, un transformer decoder-only de 4.300 millones de parametros con capacidad de procesamiento de imagen y texto, y se ha especializado en el dominio medico mediante entrenamiento sobre el dataset DiagTrace.

La particularidad del ajuste es que se ha entrenado exclusivamente con ejemplos en los que dos expertos medicos coincidieron en su anotacion, lo que reduce el ruido de etiquetado y busca mejorar la fiabilidad de las respuestas en tareas de diagnostico conversacional. No se trata de un modelo de referencia (el sufijo "no-ref" sugiere que se excluyeron ejemplos de referencia o de comparacion), sino de una linea base de SFT para experimentacion.

Es relevante para investigadores que trabajan en IA medica porque proporciona un punto de partida reproducible sobre un modelo base abierto y con licencia Apache 2.0, aunque su adopcion en produccion requiere validacion clinica adicional. El modelo soporta entrada image-text-to-text, lo que permite incorporar imagenes medicas junto a texto en las conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), con vision encoder |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | en, fr (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-4b-it: un transformer decoder-only con atencion por capas y un encoder de vision para el procesamiento conjunto de imagenes y texto. El ajuste fino se realizo mediante SFT (supervised fine-tuning) sobre el dataset ANR-MALADES/DiagTrace, restringiendo el conjunto de entrenamiento a aquellos ejemplos en los que dos expertos medicos alcanzaron un acuerdo en la anotacion. Esta decision de filtrado busca reducir la ambiguedad de las etiquetas y mejorar la consistencia de las respuestas generadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO posteriores. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de las que ya incorpora el modelo base Gemma 3.

## Capacidades

- Generacion de texto conversacional en ingles y frances, orientada a dominios medicos.
- Procesamiento de entrada multimodal image-text-to-text: puede recibir imagenes junto con texto y generar respuestas textuales.
- Razonamiento sobre casos clinicos y preguntas de diagnostico, entrenado sobre ejemplos con consenso entre expertos.
- Soporte de conversaciones multi-turno (heredado del modelo base instruct).
- Capacidades de tool calling y function calling: no confirmadas en la informacion disponible para este ajuste especifico.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y frances segun la model card.
- No se documentan modos especiales como thinking mode, audio o vision avanzada mas alla del pipeline declarado.

## Casos de uso

- Asistencia al diagnostico conversacional: el modelo puede mantener dialogos con profesionales sanitarios sobre casos clinicos, aprovechando su entrenamiento en ejemplos con consenso experto para ofrecer respuestas mas consistentes.
- Analisis de imagenes medicas combinadas con texto: al soportar image-text-to-text, permite formular preguntas sobre imagenes (por ejemplo, radiografias o fotografias clinicas) junto con contexto textual del paciente.
- Educacion medica y simulacion de casos: util como herramienta de practica para estudiantes, generando respuestas razonadas sobre escenarios clinicos en ingles y frances.
- Investigacion en IA medica: sirve como linea base reproducible para comparar estrategias de SFT y filtrado por acuerdo inter-anotador en el proyecto ANR-MALADES.
- Generacion de resumenes de historiales clinicos: puede procesar conversaciones o notas y producir resumenes estructurados en el dominio medico.
- Prototipado de asistentes clinicos multilingues: su soporte de ingles y frances lo hace adecuado para entornos sanitarios bilingues o para investigacion en paises francoparlantes.
- Evaluacion de sesgos y robustez en NLP medico: al ser un modelo abierto y pequeno (4.3B), facilita experimentos controlados sobre datos clinicos sensibles en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB de VRAM.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 4,3-5 GB para pesos.
- VRAM estimada con cuantizacion a 4 bits: aproximadamente 2,5-3 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con precision completa; RTX 4090 o RTX 3090 para desarrollo e inferencia local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (por ejemplo RTX 3060 12GB, RTX 4070 Ti, RTX 4090) y en tarjetas con 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| con-cord/SFT-agreed-only-no-ref | 4.300 M | no disponible | image-text-to-text | Apache 2.0 | Hugging Face |
| google/gemma-3-4b-it | 4.300 M | no disponible en esta ficha | image-text-to-text | Gemma Terms of Use | Hugging Face |
| MedGemma 4B (si disponible) | 4.000 M aprox. | no disponible | image-text-to-text | Health AI Developer Foundations | Hugging Face |
| Qwen2.5-VL-3B | 3.000 M aprox. | 32.768 tokens (segun documentacion publica) | image-text-to-text | Apache 2.0 | Hugging Face |

La comparativa con MedGemma y Qwen2.5-VL se ofrece como referencia de categoria; los datos de contexto y rendimiento de esos modelos no se han verificado en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Modelo de investigacion: no ha superado validacion clinica ni regulatoria; no debe usarse para decisiones medicas reales sin supervision profesional.
- Entrenado solo con ejemplos de consenso entre expertos, lo que puede reducir la cobertura de casos ambiguos o atipicos frecuentes en la practica clinica.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente grave en dominio medico; las respuestas deben verificarse siempre.
- Idiomas limitados a ingles y frances; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documentan sesgos especificos, pero al derivar de Gemma 3 y de un dataset medico concreto puede heredar sesgos demograficos y de representacion del corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 esta sujeto a los terminos de uso de Google; conviene revisar la compatibilidad de licencias antes de un despliegue comercial.
- El repositorio tiene un tamano de 17,2 GB, lo que incluye posiblemente checkpoints intermedios u otros artefactos; verificar los archivos antes de descargar.
- Solo 16 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin reportes independientes de calidad.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre el numero de tokens de entrenamiento, lo que dificulta estimar su robustez en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/con-cord/SFT-agreed-only-no-ref
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ANR-MALADES/DiagTrace
- Proyecto ANR-MALADES (referencia del dataset): no disponible en la informacion proporcionada
