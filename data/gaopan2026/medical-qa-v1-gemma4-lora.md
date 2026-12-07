# Gaopan2026/medical-qa-v1-gemma4-lora

## Resumen

medical-qa-v1-gemma4-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Gaopan2026 en Hugging Face, entrenado sobre el modelo base google/gemma-4-E2B-it. Se trata de un ajuste fino supervisado (SFT) orientado a generacion de texto conversacional en el ambito medico, segun indica el identificador del repositorio ("medical-qa"). El artefacto publicado no contiene pesos completos, sino unicamente los pesos del adaptador en formato safetensors compatibles con la libreria PEFT, con un tamano de repositorio de aproximadamente 0,1 GB.

El modelo base, gemma-4-E2B-it, pertenece a la familia Gemma 4 de Google en su variante "E2B" (presumiblemente una configuracion eficiente de aproximadamente 2 mil millones de parametros, aunque no se confirma en la informacion disponible) y en version instruida. El adaptador hereda por tanto la arquitectura, la ventana de contexto y las capacidades del modelo base, y anade un ajuste especifico para preguntas y respuestas medicas.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de adaptador comunitario de bajo coste para dominios verticales. La model card esta practicamente vacia (plantilla sin rellenar), no hay descargas ni likes, y no se documentan datos de entrenamiento, hiperparametros ni evaluacion. Cualquier uso en produccion exige una validacion independiente y una revision cuidadosa de las implicaciones regulatorias del ambito sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base google/gemma-4-E2B-it) |
| Parametros totales | no disponible (adaptador de ~0,1 GB; el total depende del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) con las librerias transformers y TRL, segun las etiquetas del repositorio. La arquitectura subyacente es la del modelo base google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4; no se dispone de detalles sobre el rango del adaptador, las capas objetivo ni el valor de alpha. El repositorio incluye una referencia a un directorio local del autor (`/mnt/workspace/models/google/gemma-4-E2B-it`) como base del adaptador, lo que sugiere un entrenamiento en un entorno de workspace propio y no en infraestructura publica documentada.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset medico, la existencia de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]". La version de PEFT empleada fue la 0.22.0.

## Capacidades

- Generacion de texto conversacional en el dominio medico, presumiblemente orientada a pares pregunta-respuesta.
- Hereda las capacidades generales del modelo base gemma-4-E2B-it (razonamiento basico, generacion de texto, conversacion multi-turno), aunque no se documentan explicitamente.
- Soporte de tool calling o function calling: no disponible (no confirmado para el adaptador ni documentado para el base en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de preguntas medicas: el adaptador puede emplearse como capa de especializacion sobre gemma-4-E2B-it para experimentar con respuestas a consultas clinicas genericas en entornos de laboratorio, siempre con supervision humana.
- Educacion sanitaria para pacientes: generacion de explicaciones divulgativas sobre terminos medicos, condiciones o procedimientos, aprovechando el ajuste al registro del dominio.
- Clasificacion y resumen de notas clinicas: uso del modelo para condensar historiales o extraer entidades relevantes en pipelines de procesamiento de texto medico, previa validacion del comportamiento.
- Investigacion en NLP clinico: punto de partida para experimentos de ajuste fino incremental (continuar el entrenamiento con datos propios) gracias a que el adaptador es ligero y facil de reentrenar.
- Generacion de preguntas de evaluacion (quiz medico): utilidad en plataformas de formacion para estudiantes de medicina, generando items de practica a partir de material de referencia.
- Chatbot de triaje informativo no diagnostico: integrado en una aplicacion de orientacion sanitaria, con mensajes claros de que no sustituye a un profesional y derivacion a servicios reales.
- Base para evaluacion comparativa de adaptadores LoRA: por su tamano reducido, sirve como caso de estudio en la comparacion de tecnicas de fine-tuning en dominios verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador ocupa ~0,1 GB; el consumo dominante corresponde al modelo base gemma-4-E2B-it, cuyos requisitos exactos no se documentan. Como referencia orientativa para un modelo de ~2B parametros: en bf16/fp16 requiere en torno a 4-5 GB de VRAM, y en cuantizacion de 4 bits puede situarse en torno a 1,5-2,5 GB, aunque estos valores son estimaciones y no estan confirmados para este modelo concreto.
- GPU recomendadas: no disponibles. Para un modelo de este orden de magnitud, una RTX 3060/4060 con 8-12 GB o superior seria suficiente en cuantizacion, pero no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente si, asumiendo el tamano del modelo base, pero no confirmado.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base mediante transformers + PEFT. Para servir en produccion se podria combinar con vLLM (con soporte de adaptadores LoRA), TGI o llama.cpp (tras fusionar el adaptador con el modelo base y convertirlo a GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| medical-qa-v1-gemma4-lora (este) | Adaptador sobre ~2B (no confirmado) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador LoRA SFT, model card vacia |
| Modelos medicos abiertos tipo Meditron, BioMistral o similares | 7B-70B | 4K-32K segun variante | variable (Llama, Mistral, etc.) | Hugging Face, ampliamente descargados | Entrenados con corpus medico a gran escala y evaluacion publicada |
| Modelos base generalistas pequenos (Gemma 2B, Qwen 2.5 1.5B) | 1,5B-2B | 8K-32K | permisivas (Gemma Terms, Apache 2.0 segun caso) | Hugging Face | Sin especializacion medica; referencia de rendimiento general |

La comparacion directa es dificil porque este artefacto es un adaptador sin evaluacion publicada y con model card sin contenido; los modelos medicos abiertos mencionados cuentan con documentacion de entrenamiento y benchmarks que permiten una evaluacion objetiva.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, procedencia del corpus medico, hiperparametros ni evaluacion, lo que impide auditar el modelo.
- Riesgo elevado de alucinacion en contenido medico: sin evaluacion publicada no hay evidencia de que las respuestas sean factualmente correctas; en ambito sanitario esto es critico.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos demograficos, geograficos o de otro tipo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, el modelo base Gemma 4 esta sujeto a los terminos de uso de Google, que deben respetarse independientemente de la licencia del adaptador.
- Limitaciones de contexto e idioma no documentadas: se desconoce si el ajuste ha degradado capacidades multilingues o de contexto largo del modelo base.
- Cumplimiento regulatorio: un modelo medico sin validacion clinica no puede emplearse para diagnostico, tratamiento ni decisiones sanitarias; en la UE quedaria sujeto a las obligaciones de la AI Act para sistemas de alto riesgo.
- Procedencia incierta: el autor es un usuario individual sin historial publico verificable (0 descargas, 0 likes) y el repositorio contiene referencias a rutas locales de entrenamiento, lo que sugiere un experimento personal mas que un artefacto mantenido.
- Sin garantias de mantenimiento: no hay versionado, changelog ni contacto documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gaopan2026/medical-qa-v1-gemma4-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
