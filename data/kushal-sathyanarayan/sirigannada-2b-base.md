# kushal-sathyanarayan/Sirigannada-2B-base

## Resumen

Sirigannada 2B es un modelo de lenguaje base derivado de google/gemma-2-2b mediante preentrenamiento continuado (continued pretraining) en kannada. Lo desarrolla kushal-sathyanarayan y su objetivo es dotar a Gemma 2 2B de competencia real en kannada sin perder el ingles: se entrenaron adaptadores LoRA sobre 300 millones de tokens de kannada verificado y 43 millones de tokens de ingles de replay, y se fusionaron en los pesos finales. El nombre proviene de ಸಿರಿಗನ್ನಡ, "kannada prospero".

El modelo conserva exactamente la arquitectura de Gemma 2 2B (2.614.341.888 parametros, sin cambios de capas, tamano ni tokenizer), por lo que es un reemplazo directo del modelo original y sus capas y posiciones se alinean con el. Es un modelo base: continua texto, no sigue instrucciones y no tiene plantilla de chat. Se distribuye solo con los pesos del modelo de lenguaje, sin el controlador de alucinaciones ni otros componentes del proyecto para el que fue construido.

Su relevancia actual esta en el coste: parte de un modelo de 2B que corre en un portatil y reduce la perplejidad en kannada de 5,33 a 3,10 (un tercio menos) manteniendo el ingles practicamente intacto, lo que lo convierte en un punto de partida barato para fine-tuning en kannada (instrucciones, chat, resumen o clasificacion) con mucho menos datos y computo que partiendo de Gemma 2 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), identica a google/gemma-2-2b |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 2 2B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en bfloat16 |
| Idiomas soportados | Kannada (kn) e ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 2 2B sin modificaciones: mismo numero de capas, mismo tamano y mismo tokenizer, de modo que es un drop-in replacement de google/gemma-2-2b (revision c5ebcd40) y sus capas y posiciones coinciden con las del original. El entrenamiento consistio en preentrenamiento continuado con LoRA de rango 64 aplicado a las 182 matrices de proyeccion, seguido de la fusion de los adaptadores en los pesos. Los datos fueron 300 millones de tokens de kannada verificado del dataset Sangraha (ai4bharat) en una sola pasada, mas 43 millones de tokens de ingles verificado como replay para no olvidar el ingles. Todo el entrenamiento se hizo en una unica NVIDIA A100 de 40 GB en 23,5 horas (unas 26 GPU-hora contando comprobaciones y una pausa forzada).

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un modelo base sin ajuste por instrucciones. La innovacion principal es metodologica: demostrar que un LoRA de continued pretraining fusionado basta para mejorar sustancialmente un idioma de bajos recursos en un modelo pequeno sin degradar el ingles.

## Capacidades

- Generacion y continuacion de texto en kannada e ingles (completion, sugerencias de teclado, redaccion, escritura creativa).
- Respuesta a preguntas a partir de un pasaje suministrado en el prompt, con rendimiento superior a Gemma 2 2B en IndicQA kannada.
- Traduccion ingles-kannada y kannada-ingles con unos pocos ejemplos en el prompt (few-shot).
- Puntuacion y evaluacion de calidad de texto kannada: filtrar o limpiar datasets, detectar texto corrupto, reordenar salidas de ASR u OCR.
- Conocimiento de la escritura y gramatica kannada, lo que facilita el fine-tuning posterior con pocos datos.
- No soporta tool calling ni function calling de forma nativa (no esta en la informacion disponible y, al ser modelo base, no se documenta).
- No soporta modo agente ni razonamiento multi-paso como tal; es un modelo base de continuacion de texto.
- No es un asistente conversacional: no sigue instrucciones ni tiene plantilla de chat.

## Casos de uso

- Punto de partida para fine-tuning en kannada: al conocer ya la escritura y gramatica kannada, el ajuste para instrucciones, chat, resumen o clasificacion requiere muchos menos datos y computo que partir de Gemma 2 2B; el adaptador Grounded QA del mismo autor es un ejemplo de una hora de entrenamiento LoRA sobre esta base.
- Respuesta a preguntas sobre documentos propios: con el pasaje en el contexto responde mejor que Gemma 2 2B (F1 47,6 frente a 41,6 en IndicQA), por lo que sirve para QA extractiva sobre corpus kannada, preferiblemente con el adaptador Grounded QA para que sepa decir cuando el pasaje no contiene la respuesta.
- Generacion de texto kannada en local: con unos 2,6 mil millones de parametros corre en un portatil, adecuado para autocompletado, sugerencias de teclado y borradores en aplicaciones de escritorio o moviles con recursos limitados.
- Traduccion asistida ingles-kannada: con unos pocos ejemplos en el prompt puede traducir en ambos sentidos, util para localizacion de contenido o preprocesado de corpus bilingues.
- Limpieza y curacion de datasets kannada: puntuar la calidad del texto para filtrar corpus, detectar texto garbled o reordenar candidatos de reconocimiento de voz y OCR.
- Investigacion comparativa entre idiomas: al compartir arquitectura exacta con Gemma 2 2B, permite estudiar que cambia el continued pretraining capa a capa y comparar el comportamiento kannada-ingles dentro de un mismo modelo.
- Investigacion sobre alucinacion en kannada: sirve como banco de pruebas controlado frente al modelo original para medir el efecto del preentrenamiento en idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La entropia cruzada es la media por token en texto de Sangraha no visto en entrenamiento; la perplejidad es su exponencial (menor es mejor).

| Prueba | Gemma 2 2B | Sirigannada 2B |
|---|---|---|
| Kannada, filas de evaluacion del entrenamiento (128 filas de 2.048 tokens): cross entropy | 1,6734 (perplejidad 5,330) | 1,1306 (perplejidad 3,098) |
| Ingles, filas de evaluacion del entrenamiento (128 filas de 2.048 tokens): cross entropy | 2,3167 (perplejidad 10,142) | 2,2586 (perplejidad 9,570) |
| Kannada, comprobacion separada (32 filas de 1.024 tokens, 32.708 tokens): cross entropy | 1,7183 (perplejidad 5,575) | 1,1754 (perplejidad 3,239) |
| IndicQA kannada, respuesta con el pasaje (252 preguntas): token F1 | 41,6 | 47,6 |
| IndicQA kannada, respuesta con el pasaje (252 preguntas): exact match | 25,0 | 29,8 |
| Preguntas factuales kannada a libro cerrado (3.471 preguntas sobre India) | no disponible | 77 acertadas (2,2%) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 5,2 GB solo para pesos (2,614 mil millones de parametros a 2 bytes), mas cache KV y overhead; el repositorio ocupa 5,3 GB.
- En cuantizacion de 8 bits cabria en GPUs consumer de 8 GB; en 4 bits, en torno a 1,5-2 GB de pesos, apto para GPUs de 4-6 GB (estimacion a partir del tamano, no publicada por el autor).
- GPU recomendadas: A100 40 GB (la usada para entrenar), H100 para mayor throughput; en consumer, RTX 4090, RTX 3090 y tarjetas de 8 GB o mas segun cuantizacion.
- Cabe en GPU consumer: si, dado su tamano de 2B; el autor indica que corre en un portatil.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp, Ollama y vLLM mediante conversion a GGUF u otros formatos, aunque la informacion disponible no documenta conversiones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de coste, el entrenamiento completo consumio unas 26 GPU-hora en una A100 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Kannada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sirigannada 2B | 2,61 mil millones | no disponible (heredado de Gemma 2 2B) | Perplejidad 3,10; F1 47,6 en IndicQA | Gemma Terms of Use | Hugging Face |
| google/gemma-2-2b | 2,61 mil millones | no disponible en la informacion | Perplejidad 5,33; F1 41,6 en IndicQA | Gemma Terms of Use | Hugging Face |
| Sirigannada 2B Grounded QA | 2,61 mil millones (adaptador sobre esta base) | no disponible | Orientado a QA con pasaje y a decir "no lo se" | Gemma Terms of Use | Hugging Face |

La comparativa con otros modelos indicos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente: es un modelo base sin ajuste por instrucciones ni plantilla de chat; continua texto en lugar de obedecer peticiones.
- Alucinacion factual: a libro cerrado solo conoce 77 de 3.471 preguntas sobre India (2,2%); no debe usarse para responder hechos de memoria, especialmente en kannada.
- No sabe decir "no lo se": ante un pasaje que no contiene la respuesta, casi siempre responde igualmente; para eso existe el adaptador Grounded QA.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de Gemma 2 2B y entrenarse con Sangraha, hereda los sesgos de ambas fuentes.
- Limitaciones de idioma: el entrenamiento se centra en kannada e ingles; el rendimiento en otros idiomas no esta documentado y puede degradarse respecto al original.
- Licencia: Gemma Terms of Use, con la Gemma Prohibited Use Policy aplicable; hay que revisar las restricciones para uso comercial antes de desplegarlo en produccion.
- Uso de alto riesgo: no apto para consejo medico, legal o financiero ni para usos prohibidos por la politica de Gemma.
- Solo pesos: el repositorio no incluye el controlador de alucinaciones ni otros componentes del proyecto original, por lo que no debe esperarse ese comportamiento.
- Benchmarks no verificados: todos los resultados son declarados por el autor y no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kushal-sathyanarayan/Sirigannada-2B-base
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Adaptador Grounded QA: https://huggingface.co/kushal-sathyanarayan/Sirigannada-2B-Grounded-QA
- Dataset Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Paper de Sangraha (arXiv 2408.00118): https://arxiv.org/abs/2408.00118
- Referencia arXiv 2608.15535: https://arxiv.org/abs/2608.15535
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
