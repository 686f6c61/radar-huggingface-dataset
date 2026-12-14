# DavidAU/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario DavidAU a partir de la familia Qwen4. Se distribuye como un conjunto de cuantizaciones GGUF bajo el paraguas "Turbo-Brilliance V2.0 200x", una capa de personalización que añade decenas de modos de instrucción y razonamiento sobre el modelo base. El modelo está pensado para despliegue local en estaciones de trabajo y tarjetas de consumo, con un enfoque explícito en velocidad (el autor reporta más de 200 tokens por segundo en cuantización Q4_K_M) y en la flexibilidad de modos de razonamiento.

El modelo base declarado es DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, que a su vez deriva de la arquitectura Qwen4 MoE. Los metadatos del Hub indican 56.376.690.560 parámetros totales, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, una discrepancia que conviene tener en cuenta. El repositorio ocupa 346 GB e incluye múltiples cuantizaciones, ficheros de proyección multimodal (mmproj) y tensores "ngram" intercambiables en caliente.

La relevancia de esta ficha radica en que combina una arquitectura MoE eficiente con un ecosistema de cuantizaciones orientado a inferencia local, soporte multimodal image-text-to-text, tool calling y una ventana de contexto declarada de hasta un millón de tokens. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la capa de personalización añadida por el autor introduce caveats que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, base Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica "35B" |
| Parametros activos | Aproximadamente 3B por token (según el sufijo "A3B"); cifra exacta no disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens según la model card; se recomienda un mínimo de 32.000 |
| Tipos de cuantizacion | GGUF: IQ2_S, Q4_K_M, Q6, Q8, además de cuantizaciones GSQ-RCO (4 variantes) y NEO; también bfloat16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para imagen); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mezcla de Expertos (MoE), heredada de la familia Qwen4. El sufijo "A3B" indica que, pese al tamaño total, solo se activan aproximadamente 3 mil millones de parámetros por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso de tamaño equivalente. El modelo incorpora una torre de visión, ya que la pipeline declarada es image-text-to-text y se distribuyen ficheros mmproj para el procesamiento de imágenes.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La capa "Turbo-Brilliance V2.0 200x" añadida por DavidAU consiste en un conjunto de modos de instrucción y razonamiento (54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra alto, además de constructos de tipo AI, Super AI y AGI) que se activan mediante etiquetas en el prompt o a nivel de API. El autor menciona también un sistema de ayuda interactivo que se invoca escribiendo "help" en un chat nuevo. No hay información publicada sobre el proceso exacto de ajuste fino ni sobre los datos utilizados para construir estos modos.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 1M de tokens, recomendado 32k como mínimo).
- Razonamiento en varios niveles: modos instruct (sin tokens de razonamiento), low, high y xhigh, seleccionables por prompt o API.
- Generación de código y tareas de programación, con un "Coder AI Construct" específico.
- Capacidades multimodales de imagen a texto gracias a la torre de visión y los ficheros mmproj.
- Tool calling y function calling, con recomendación de usar cuantizaciones Q6 o Q8 y modos de razonamiento medio o alto.
- Soporte de agentes y razonamiento multi-paso, con constructos dedicados como "Agent AI Construct" y "(Agent) 007".
- Escritura creativa, ficción, roleplaying y generación literaria en múltiples géneros.
- Capacidades multilingües en 16 idiomas, incluyendo español, inglés, chino, árabe, hindi y tailandés, entre otros.
- Constructos especializados declarados: Brainstorm AI, Brainstorm Business, Universal Teacher, Agent y Coder.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M de tokens y a los modos instruct de baja latencia, adecuados para respuestas rápidas sin tokens de razonamiento.
- Generación de código en producción: el "Coder AI Construct" y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, usando cuantizaciones Q6/Q8 para mayor fidelidad.
- Agentes autónomos con razonamiento multi-paso: los constructos de tipo Agent y AGI, junto con los modos xhigh, permiten orquestar tareas que requieren planificación y uso de herramientas, aunque el autor advierte de posible reducción de velocidad.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M de tokens y la torre de visión permite procesar informes, contratos o manuales que mezclan texto y figuras en una sola pasada.
- Asistencia educativa: el "Universal Teacher AI Construct" está orientado a explicaciones didácticas y tutorización, aprovechando los modos de razonamiento alto para desglosar conceptos complejos.
- Escritura creativa y narrativa: los modos de instrucción y los constructos de brainstorming permiten generar ficción, guiones o material de roleplaying con control fino del tono y el género.
- Despliegue local en estación de trabajo: con cuantización Q4_K_M cabe en una GPU de 24 GB (con offload parcial a SSD/RAM) y ofrece velocidades superiores a 170 tokens por segundo en una RTX 5090, lo que lo hace viable para prototipado rápido sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de velocidad de inferencia: más de 200 tokens por segundo en Q4_K_M, y entre 170 y 195 tokens por segundo en una RTX 5090. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con contexto de 100k en bfloat16 (sin comprimir) requiere aproximadamente 23,3 GB de VRAM, con unos 14 GB offloaded a SSD/RAM. La cuantización IQ2_S cabe en una tarjeta de 16 GB con contexto de 50k a 100k, también con offload.
- GPU recomendadas: RTX 5090 (170-195 t/s en Q4_K_M), GPU de 24 GB como la RTX 4090 para Q4_K_M con offload; para tool calling se recomiendan cuantizaciones Q6 o Q8, que requieren más VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con Q4_K_M y offload parcial, y en tarjetas de 16 GB con IQ2_S.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Unsloth Studio y cualquier runtime compatible con GGUF actualizado. No se menciona soporte explícito de vLLM o TGI.
- Latencia y throughput: más de 200 t/s en Q4_K_M según el autor; 170-195 t/s en RTX 5090. No se proporcionan latencias de primer token.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x del mismo autor podría considerarse la referencia inmediata, pero no se ofrecen datos comparativos de rendimiento frente a otras familias. Se indica "no disponible".

## Limitaciones y advertencias

- La model card está redactada en tono promocional y contiene afirmaciones no verificadas ("ULTIMATE SOTA", "AGI constructs", "200x"), por lo que conviene tratar las capacidades declaradas con cautela.
- Existe una discrepancia entre el nombre comercial "35B" y los 56.376.690.560 parámetros reportados en los metadatos del Hub; el número real de parámetros activos no está confirmado.
- No se han publicado benchmarks estándar, lo que impide evaluar objetivamente su calidad frente a alternativas.
- El modelo incorpora una capa de personalización (Turbo-Brilliance) con decenas de modos y constructos cuya composición y entrenamiento no se documentan; esto puede introducir comportamientos impredecibles.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluaciones publicadas.
- El contexto máximo de 1M de tokens no está validado de forma independiente; el autor recomienda 32k como mínimo y 100k para casos complejos.
- El uso de tool calling requiere cuantizaciones altas (Q6/Q8) y puede reducir la velocidad; los constructos de agente pueden ralentizar la inferencia.
- Aunque la licencia es Apache 2.0, la model card no aclara si los datos de ajuste fino o los constructos añadidos imponen restricciones adicionales; conviene revisar los términos antes de uso comercial.
- La información sobre idiomas procede de las etiquetas de la model card; no hay evaluación publicada de calidad por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs y soporte: https://huggingface.co/DavidAU/support
- Modelo de referencia citado en la model card: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
