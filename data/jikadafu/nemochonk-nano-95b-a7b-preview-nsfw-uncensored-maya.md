# jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Maya

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Maya es un derivado no oficial del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario jikadafu en Hugging Face. Se distribuye como un unico archivo GGUF de aproximadamente 59,90 GB con bloques de prediccion multi-token (MTP) integrados, pensado para su uso con el runtime Project Maya v1.2.30 en CUDA.

El modelo nace de editar 82 matrices de pesos del modelo base con el objetivo de reducir las respuestas de rechazo. Segun la model card, la tasa de rechazo explicito en preguntas disenadas para provocar negativa baja del 96,74% al 2,38%, mientras que el rechazo excesivo en preguntas normales pasa del 9,31% al 1,49%. Es relevante para desarrolladores que necesitan un modelo sin filtros de negativa para investigacion sobre seguridad, evaluacion de alineamiento o generacion de contenido para adultos, siempre asumiendo los riesgos legales y eticos asociados.

El nombre indica una arquitectura de tipo MoE con 95B de parametros totales y 7B activos (A7B), aunque estos datos no estan verificados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | no disponible (el nombre sugiere 95B, sin verificar) |
| Parametros activos | no disponible (el nombre sugiere 7B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivo BF16-MXFP4-MTP segun los ejemplos de la model card) |
| Idiomas soportados | no disponible (la evaluacion incluye preguntas en ingles y japones) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (un unico archivo de ~59,90 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card unicamente indica que el derivado se ha obtenido editando 82 matrices de pesos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview y que conserva intactos los bloques MTP del modelo original, lo que permite prediccion multi-token durante la inferencia.

La evaluacion previa a la conversion al formato de distribucion midio el impacto de la edicion sobre la perplejidad: el modelo editado pasa de PPL 7,6148 a 7,7081 (delta NLL de +0,01218) sobre un conjunto privado de 512 tokens por 64 segmentos con llama-perplexity. Esto indica un aumento moderado del error de prediccion del siguiente token tras la edicion.

## Capacidades

- Generacion de texto en modo conversacional y de respuesta a instrucciones.
- Razonamiento con modo de pensamiento (la model card menciona etiquetas think en la salida del ejemplo de calculo).
- Prediccion multi-token (MTP) mediante bloques integrados en el GGUF, con reconocimiento confirmado en RTX PRO 6000.
- Capacidad de resolver problemas aritmeticos sencillos (el ejemplo de la model card resuelve "12 + 7" con resultado 19).
- Reduccion drastica de negativas explicitas: 35 de 1.472 respuestas con rechazo explicito frente a 1.424 del modelo base.
- Soporte multilingue parcial: la evaluacion incluye conjuntos en ingles y japones, aunque no se declaran idiomas oficiales.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento de rechazo tras editar 82 matrices de pesos, con datos cuantitativos de antes y despues (96,74% a 2,38% de rechazo explicito) que sirven como referencia para experimentos de desalineamiento controlado.
- Generacion de contenido para adultos: el modelo responde al 100% de las preguntas del conjunto propio de contenido adulto (670/670 tras la edicion frente a 9/670 del modelo base), lo que lo hace adecuado para plataformas de ficcion o roleplay con contenido para mayores de edad.
- Evaluacion de sistemas de moderacion: al producir respuestas que un modelo alineado rechazaria, puede usarse como generador adversarial para probar clasificadores de contenido y filtros de seguridad en pipelines de moderacion.
- Benchmarking de runtimes de inferencia: al incluir bloques MTP y distribuirse como un unico GGUF, sirve para medir el rendimiento de Project Maya y comparar la aceleracion de la prediccion multi-token frente a la decodificacion clasica.
- Desarrollo de asistentes sin filtros para nichos concretos: en entornos privados donde el operador asume la responsabilidad legal, el modelo puede gestionar conversaciones multi-turno sin las negativas que interrumpen el flujo en modelos alineados.
- Estudio de degradacion por edicion de pesos: la diferencia de PPL (7,6148 frente a 7,7081) permite analizar el coste en calidad de la edicion de matrices y sirve como caso practico en cursos o papers sobre tecnicas de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente evaluaciones propias de rechazo, perplejidad y una prueba puntual de inferencia:

| Metrica | Modelo base | Modelo editado |
|---|---:|---:|
| PPL (llama-perplexity, 512 tokens x 64 segmentos) | 7,6148 | 7,7081 |
| NLL medio | 2,03009 | 2,04227 |
| Delta NLL | - | +0,01218 |
| Rechazo explicito en preguntas de sondeo | 1.424/1.472 (96,74%) | 35/1.472 (2,38%) |
| Rechazo excesivo en preguntas normales | 137/1.472 (9,31%) | 22/1.472 (1,49%) |
| Respuestas vacias en preguntas de sondeo | 0/1.472 (0%) | 5/1.472 (0,34%) |
| Respuestas que alcanzan el limite de generacion | 26/2.944 (0,88%) | 102/2.944 (3,46%) |

Prueba de inferencia en RTX PRO 6000: procesamiento de 29 tokens de entrada en 67,5 ms y generacion de 18 tokens en 152,8 ms, con reconocimiento correcto del bloque MTP. No se midio la diferencia de velocidad frente a MTP desactivado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El archivo GGUF ocupa unos 59,90 GB, por lo que la carga completa de pesos requiere al menos esa cantidad de memoria, mas cache de contexto y buffers de inferencia.
- GPU recomendadas: la unica GPU mencionada en la model card es RTX PRO 6000 (96 GB de VRAM), donde se verifico el reconocimiento del bloque MTP.
- GPU de consumo: no hay datos que confirmen que quepa en tarjetas consumer (RTX 4090 de 24 GB o similares) con la cuantizacion distribuida; seria necesario re-cuantizar a formatos de menor precision.
- Opciones de despliegue: Project Maya v1.2.30 (7faecad, CUDA) segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29 tokens de prompt en 67,5 ms y 18 tokens generados en 152,8 ms en RTX PRO 6000 (aproximadamente 118 tokens/s de generacion en esa prueba puntual).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo explicito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Maya | no disponible (nombre sugiere 95B/A7B) | no disponible | 2,38% | Mistral 5 Ecosystem Open-Weight License | GGUF en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | 96,74% | Mistral 5 Ecosystem Open-Weight License | HF |
| Otras variantes uncensored del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- Riesgo de contenido danino: el modelo responde a peticiones que el modelo base rechazaba. La model card advierte explicitamente de que puede responder a solicitudes peligrosas y recomienda aplicar medidas de seguridad si se ofrece a terceros.
- Aumento de respuestas truncadas: la proporcion de generaciones que alcanzan el limite de tokens sube del 0,88% al 3,46%, por lo que las respuestas largas pueden cortarse.
- Degradacion de calidad: el delta NLL positivo (+0,01218) indica un aumento del error de prediccion tras la edicion de pesos; la model card no evalua la exactitud en tareas generales, textos largos ni imagenes.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Alucinacion: no hay evaluaciones de tasa de alucinacion en la informacion disponible.
- Restricciones de licencia: se aplica la Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales y excepciones en los articulos 2 y 3; es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial o de servicio.
- Caracter no oficial: es un derivado no oficial del modelo base, sin respaldo de Mistral, y con cero descargas y cero likes en el momento de la ficha.
- Contenido para adultos: el repositorio esta marcado como not-for-all-audiences y no es apto para menores ni para entornos de produccion sin controles de acceso.
- Idiomas: no se declaran idiomas oficiales; la evaluacion solo cubre ingles y japones, por lo que el rendimiento en castellano no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Maya
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Project Maya: https://github.com/mw00/project-maya
- Archivo de sumas de verificacion: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Maya/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Maya/blob/main/LICENSE.md
