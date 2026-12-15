# DevAlti/Gamma_Pulse_A2B

## Resumen

Gamma Pulse A2B es un modelo de lenguaje compacto orientado a razonamiento, desarrollado por Gamma Labs (division Gamma Minds) desde Katmandu, Nepal. Se construye sobre la arquitectura Gemma 4 y se ha afinado mediante QLoRA con Unsloth y Hugging Face TRL, incorporando un canal de pensamiento nativo de Gemma 4 (etiquetas think) que separa el razonamiento interno de la respuesta final al usuario.

El modelo resuelve el problema de disponer de capacidades de razonamiento paso a paso en entornos con recursos muy limitados: esta disenado para ejecutarse en portatiles con 8 GB de RAM y GPU unica mediante cuantizacion Q4_K_M en Ollama y llama.cpp. Su relevancia actual radica en que la mayoria de los modelos con modo de razonamiento estructurado exigen infraestructura de nube o VRAM elevada, mientras que Gamma Pulse A2B ofrece ese patron en un peso de aproximadamente 4.630 millones de parametros.

El ajuste combina aproximadamente 4.440 conversaciones curadas, mitad de trazas de razonamiento e instrucciones y mitad de ejemplos de identidad y robustez frente a premisas falsas. El repositorio ocupa 139,5 GB e incluye pesos en SafeTensors, adaptador LoRA y GGUF en F16 y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer) |
| Parametros totales | 4.628.569.635 (aprox. 4,63 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K soportados por la arquitectura Gemma 4; entrenado con longitud de secuencia de 1.536 |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; GGUF F16 y Q4_K_M en inferencia |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, adaptador LoRA, GGUF (F16 y Q4_K_M) |

## Arquitectura y entrenamiento

Gamma Pulse A2B emplea la arquitectura Gemma 4, un transformer con soporte nativo de canal de pensamiento estructurado mediante etiquetas think. El modelo se ha afinado con QLoRA sobre una base cuantizada a 4 bits, con rango r=16, lora_alpha=32 y enmascaramiento de perdida solo en respuestas (response-only loss masking), de modo que las actualizaciones de gradiente se concentran en los tokens de razonamiento y salida del asistente y no en el texto de plantilla del prompt.

El conjunto de entrenamiento consta de aproximadamente 4.440 conversaciones curadas, repartidas al 50% entre trazas de razonamiento multi-paso (analiticas, de codigo y de seguimiento de instrucciones) convertidas al formato de canal de pensamiento de Gemma 4, y ejemplos de identidad, atribucion y resistencia a premisas falsas. La optimizacion uso el optimizador adamw_8bit con una tasa de aprendizaje de 6e-5, decaimiento coseno y warmup, en precision mixta FP16/BF16 adaptada al hardware. El formato de pensamiento esperado es un bloque de etiquetas think con el razonamiento seguido de la respuesta final.

## Capacidades

- Generacion de texto general y respuesta a preguntas.
- Razonamiento paso a paso mediante canal de pensamiento nativo (etiquetas think).
- Razonamiento matematico y resolucion de problemas multi-paso.
- Generacion y asistencia de codigo.
- Seguimiento de instrucciones con alineacion de identidad hacia Gamma Labs.
- Comportamiento multi-turno limpio: separa el razonamiento interno de la respuesta final visible.
- Resistencia a premisas falsas y atribucion consistente de autoria.
- Despliegue en entornos de borde y locales (Ollama, llama.cpp).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistente local en portatil de 8 GB de RAM: el modelo cabe en cuantizacion Q4_K_M y permite ejecutar un asistente conversacional sin conexion con razonamiento interno, adecuado para entornos sin acceso a nube.
- Resolucion de problemas matematicos paso a paso: el canal de pensamiento permite desglosar el calculo antes de dar la respuesta, util en herramientas educativas o de apoyo al estudio.
- Asistencia de programacion en IDE local: genera y explica codigo en un flujo de desarrollo offline, con la ventaja de no enviar codigo propietario a servicios externos.
- Automatizacion de soporte tecnico de primer nivel: gestiona conversaciones multi-turno manteniendo el historial limpio gracias a la separacion entre razonamiento interno y respuesta al usuario.
- Prototipado rapido de agentes y flujos de razonamiento: sirve como banco de pruebas para validar prompts y formatos de canal de pensamiento antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde o entornos aislados: su huella ligera y su licencia Apache 2.0 facilitan la integracion en productos comerciales sin restricciones de licencia.
- Evaluacion de robustez frente a premisas falsas: los ejemplos de entrenamiento en resistencia a premisas falsas lo hacen util para pruebas de alineacion y atribucion en sistemas de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en Q4_K_M para los pesos; en F16 rondaria los 9-10 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070) para Q4_K_M; para F16 se recomienda una GPU de 12-16 GB o superior.
- Cabe en GPU consumer: si, en cuantizacion Q4_K_M en GPUs de 8 GB; el modelo esta disenado para portatiles con 8 GB de RAM en CPU.
- Opciones de despliegue: Ollama, llama.cpp, transformers; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gamma Pulse A2B | ~4,63 mil millones | 128K (entrenado a 1.536) | Apache 2.0 | Base Gemma 4, canal de pensamiento nativo, GGUF F16 y Q4_K_M |
| Gemma 2 2B | ~2,6 mil millones | 8K | Gemma Terms of Use | Modelo base de Google, sin canal de pensamiento nativo |
| Qwen2.5 3B | ~3,1 mil millones | 32K | Apache 2.0 | Buen rendimiento en codigo y matematicas, sin modo de razonamiento estructurado |
| Llama 3.2 3B | ~3,2 mil millones | 128K | Llama 3.2 Community License | Contexto largo, licencia con restricciones comerciales |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de resultados de benchmarks de Gamma Pulse A2B para contrastar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y con datos curados de identidad, puede presentar sesgos propios del conjunto de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el canal de pensamiento no elimina la posibilidad de respuestas incorrectas.
- Limitaciones de contexto: aunque la arquitectura soporta 128K, el entrenamiento se realizo con longitud de secuencia de 1.536, por lo que el rendimiento en contextos muy largos puede degradarse.
- Limitaciones de idioma: los metadatos solo declaran ingles; el soporte multilingue no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, al derivar de Gemma 4 conviene verificar las condiciones de la licencia base de Gemma.
- Caveat para produccion: el modelo esta afinado con ejemplos de identidad hacia Gamma Labs, lo que puede condicionar respuestas sobre autoria; el repositorio es grande (139,5 GB) por incluir multiples formatos.
- Soporte de tool calling y agentes no confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DevAlti/Gamma_Pulse_A2B
- Gamma Labs: https://gammalabs.pages.dev/
