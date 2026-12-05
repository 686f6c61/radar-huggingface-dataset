# lazarenkod/gemma4-e2b-es-fluent-books

## Resumen

Gemma 4 E2B Español for Fluent Books es un ajuste fino de `google/gemma-4-E2B-it` desarrollado por el usuario lazarenkod para una función muy concreta: traducir frases de novelas en español al ruso en dispositivo. No es un modelo conversacional ni un traductor de propósito general; está entrenado para responder a una única instrucción de la aplicación Fluent Books y devolver solo la traducción. Se distribuye como GGUF cuantizado Q5_K_M (1.760.370.208 bytes) para su uso con llama.cpp en equipos con 6 GB de memoria o más.

El modelo parte de la familia Gemma 4 de Google (licencia Apache-2.0) con un vocabulario recortado a 48.000 tokens para español y ruso, y se ha afinado con LoRA sobre 38.336 filas de frases de novelas de dominio público traducidas por agentes de modelos mayores (Gemma y Claude), seguidas de una segunda época con 15.157 filas adicionales centradas en expresiones fijas y trampas lingüísticas. El resultado es un modelo de 2.380.914.211 parámetros totales que prioriza la fluidez literaria y el tratamiento de modismos sobre la cobertura general.

Su relevancia actual radica en el nicho: traducción literaria es→ru de bajo coste computacional, ejecutable en CPU con unos 2,2 GB de memoria en contexto de 2.048 tokens, y con métricas propias publicadas frente a alternativas como Apple Translation. La contrapartida es un alcance muy limitado: no elige acepciones, no explica significados y falla en refranes y jerga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste fino con LoRA y vocabulario recortado a 48.000 tokens |
| Parámetros totales | 2.380.914.211 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (contexto usado en las mediciones de memoria) |
| Tipos de cuantización | Q5_K_M (GGUF); repo con calibración imatrix |
| Idiomas soportados | es, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instructivo `google/gemma-4-E2B-it`, de arquitectura transformer decoder-only, sobre el que se aplicaron dos modificaciones principales: el recorte del vocabulario a 48.000 tokens para cubrir español y ruso, y un entrenamiento LoRA. El proceso consta de tres etapas documentadas: primero el recorte de vocabulario; después el ajuste sobre 38.336 filas de frases de novelas españolas de dominio público (Project Gutenberg) traducidas por agentes de Gemma y Claude, con filas revisadas para trampas, expresiones fijas, colocaciones y nombres (versión ES2); y finalmente una época adicional sobre 15.157 filas que combinan 1.657 filas juzgadas con expresiones fijas, 1.500 filas de decisión sobre si una expresión aparece en una frase y 12.000 filas de los datos anteriores (versión ES3b, este modelo).

Los datos auxiliares provienen de Wiktionary y Wikipedia (CC BY-SA) para formas, frases y frecuencias, y de listas de frases y etiquetas de diccionarios de aprendizaje y fraseológicos con licencia propiedad de los autores, cuyo texto no se distribuye. No se entrenó con ninguna frase de los conjuntos de evaluación. Tras el ajuste, el modelo se fusionó y cuantizó a Q5_K_M con imatrix. No se documenta uso de RLHF ni DPO, ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Traducción de una sola frase de novela del español al ruso, con instrucción fija de sistema y salida únicamente de la traducción.
- Tratamiento de expresiones fijas, modismos y colocaciones en el par es→ru, con mejora medida frente a la versión anterior ES2 en expresiones no vistas.
- Manejo de nombres propios y de trampas gramaticales (género, tratamiento, aspecto, ser/estar, clíticos) dentro de las frases.
- Ejecución en dispositivo con llama.cpp en CPU, con un consumo de memoria de aproximadamente 2,2 GB en contexto de 2.048 tokens.
- Restricción de tokens de letras latinas sueltas en la respuesta, aplicada por la aplicación para evitar mezclas de alfabetos dentro de palabras rusas.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (la model card indica "Gemma 4 turns, no thinking").
- No es un modelo de chat ni un traductor general: no elige acepciones ni explica significados.

## Casos de uso

- Traducción integrada en la aplicación Fluent Books: el modelo recibe una frase de una novela española y devuelve su traducción al ruso, que la app muestra al lector; su tamaño y consumo de memoria lo hacen viable en dispositivos de 6 GB o más.
- Lectura asistida de narrativa en español para lectores rusófonos: al traducir frase a frase con contexto de 2.048 tokens, permite seguir una novela completa sin conexión ni servicios en la nube.
- Despliegue en dispositivos de bajos recursos: con unos 2,2 GB en CPU y llama.cpp, encaja en portátiles y equipos sin GPU dedicada, lo que reduce costes frente a APIs de traducción.
- Procesamiento por lotes de frases de novelas de dominio público: útil para generar corpus paralelos es→ru a partir de textos de Project Gutenberg, siempre que se validen las salidas por la tasa de error en refranes y jerga.
- Prototipado de traductores literarios especializados: sirve como base para experimentar con instrucciones fijas y restricciones de salida en pipelines de traducción de un solo turno.
- Filtrado y preedición en flujos editoriales: puede producir un primer borrador de traducción de frases para revisión humana, dado su rendimiento en expresiones fijas (70 % en el conjunto propio de 161 expresiones) y su bajo coste.
- Evaluación comparativa de traducción en dispositivo: útil como referencia ligera frente a soluciones del sistema como Apple Translation en tareas de modismos y refranes.

## Benchmarks y rendimiento

| Métrica | ES3b (este modelo) | Modelo ligero | Apple Translation |
|---|---|---|---|
| 87 expresiones fijas no vistas (Buitrago, DLE) | 56 (64 %) | 43 (49 %) | 39 (45 %) |
| 161 expresiones fijas e idioms (conjunto propio; ES2: 106) | 113 (70 %) | no disponible | no disponible |
| 143 refranes en frases de novelas (Sbarbi) | 64 (45 %) | 48 (34 %) | 42 (29 %) |
| FLORES-200 es→ru, chrF++ (1.012 frases, greedy) | 44,41 | 39,53 | no disponible |

Datos adicionales de la model card: la versión ES2 obtuvo 364 de 454 (80 %) en seis conjuntos propios de trampas, expresiones, colocaciones y nombres; en el resto de medidas ES3b está a la par de ES2 (FLORES chrF++ 44,41 frente a 44,43; elección de acepción 340 frente a 341 de 418; refranes 64 frente a 69 de 143, sin diferencia significativa) y mejora en expresiones no vistas (6 frente a 0 filas distintas, p = 0,03, en las 87 expresiones; 11 frente a 4 en las 161).

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,2 GB en llama.cpp sobre CPU, con contexto de 2.048 tokens y una frase de entrada.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y en dispositivos con 6 GB de memoria o más. El rendimiento con Metal no se ha medido.
- GPU de consumo: no hay datos publicados; por tamaño (1,76 GB de pesos Q5_K_M) cabría en GPUs de consumo con suficiente memoria, pero no se ha validado.
- Opciones de despliegue: llama.cpp con una compilación que soporte Gemma 4; el repo incluye calibración imatrix y tags de endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento es→ru | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B ES3b (este) | 2.380.914.211 | 2.048 tokens (medido) | FLORES chrF++ 44,41; 64 % expresiones no vistas | Apache-2.0 | GGUF en Hugging Face |
| gemma4-e2b-es-compact-fluent-books | no disponible | no disponible | 49 % expresiones no vistas; FLORES chrF++ 39,53 | no disponible | Hugging Face |
| Apple Translation | no disponible (sistema) | no disponible | 45 % expresiones no vistas; 29 % refranes | propietaria | integrado en Apple |

## Limitaciones y advertencias

- Refranes: menos de la mitad se convierten en un dicho ruso; el resto se traduce literalmente (45 % en el conjunto de 143 refranes).
- Jerga, palabras regionales y frases muy largas: en una comprobación de 31 frases de un diccionario de jerga, aproximadamente una cuarta parte resultó correcta.
- Solo traduce la frase: no elige la acepción de una palabra ni la explica; la aplicación no dispone aún de diccionario español.
- Mezcla de alfabetos: el modelo pequeño puede introducir letras latinas dentro de una palabra rusa; la aplicación prohíbe tokens de letras latinas sueltas en la respuesta y las mediciones usan la misma prohibición.
- Los conjuntos de evaluación son propios y pequeños, y los jueces fueron agentes de modelos de lenguaje, no evaluadores humanos.
- No es un modelo de chat ni un traductor general: usarlo fuera de la instrucción prevista puede degradar la calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es de Google y los datos auxiliares incluyen Wiktionary y Wikipedia (CC BY-SA), lo que conviene revisar en producción.
- Riesgo de alucinación en nombres propios y expresiones culturales no cubiertas por el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lazarenkod/gemma4-e2b-es-fluent-books
- Modelo ligero alternativo: https://huggingface.co/lazarenkod/gemma4-e2b-es-compact-fluent-books
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Project Gutenberg: https://www.gutenberg.org
- Wiktionary: https://www.wiktionary.org
- Wikipedia: https://www.wikipedia.org
