# bcckfdn/cevher3-test-17

## Resumen

cevher3-test-17 es un modelo de lenguaje de 1.256 millones de parametros desarrollado por el usuario bcckfdn y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto basado en la arquitectura Gemma 3 con atencion de ventana deslizante (SWA, sliding window attention), entrenado principalmente para turco e ingles. El modelo sigue la estela de la familia Gemma 3 de Google, de la que hereda el diseno del bloque transformer y el tokenizador, aunque se trata de un entrenamiento independiente y no de un ajuste fino oficial.

Con 34 capas, una dimension oculta de 1792 y 28 cabezas de atencion frente a 4 cabezas KV (agrupacion de consultas), el modelo se situa en la gama de modelos pequenos, pensados para despliegue en hardware modesto. Su ventana de contexto de 8192 tokens y un vocabulario de 65.536 entradas lo hacen adecuado para tareas conversacionales y de generacion de texto de longitud media, no para razonamiento de contexto largo.

La relevancia actual del modelo radica en su caracter abierto y su licencia permisiva, que permite uso comercial sin restricciones, asi como en su enfoque en turco, un idioma con menos representacion en los modelos abiertos de gran escala. No obstante, se trata de un modelo en fase de prueba (el nombre incluye "test"), con un volumen de descargas muy bajo y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Gemma 3 con sliding window attention (SWA) |
| Parametros totales | 1.256.312.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimension oculta | 1792 |
| Cabezas de atencion (Q/KV) | 28 / 4 |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | 40.305 millones (40,305 B) |
| Mejor val loss | 2.7270 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de 34 capas con atencion de ventana deslizante, siguiendo el diseno de Gemma 3. La configuracion de atencion usa 28 cabezas de consulta y 4 cabezas de clave/valor, lo que reduce el coste de memoria del cache KV durante la inferencia. La dimension oculta es de 1792 y el vocabulario de 65.536 entradas, coherente con el tokenizador de la familia Gemma.

El entrenamiento se realizo sobre aproximadamente 40.305 millones de tokens, con un mejor valor de perdida de validacion de 2.7270. La model card no detalla la composicion del dataset, la mezcla de idiomas ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica si se uso decodificacion especulativa u otras optimizaciones de inferencia. La informacion disponible sobre el proceso de entrenamiento es, por tanto, limitada.

## Capacidades

- Generacion de texto en turco e ingles, con enfasis en el registro conversacional.
- Razonamiento basico y generacion de texto de complejidad media, limitado por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a turco e ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es unicamente de texto.
- Compatible con text-generation-inference y con endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Generacion de texto conversacional en turco: el modelo puede mantener dialogos multi-turno de longitud moderada gracias a su ventana de 8192 tokens, adecuado para asistentes de chat en aplicaciones de atencion al cliente en turco.
- Prototipado rapido de aplicaciones NLP: su tamano de 1.256 millones de parametros permite iterar en local o en una unica GPU, lo que lo hace util para experimentar con pipelines de generacion antes de escalar a modelos mayores.
- Generacion de contenido editorial en turco: redaccion de borradores, resumenes y parafraseo en turco, aprovechando su entrenamiento especifico en ese idioma.
- Traduccion asistida turco-ingles: aunque no es un modelo de traduccion dedicado, su cobertura bilingue permite generar borradores de traduccion que luego se revisan manualmente.
- Educacion y tutoria automatizada: generacion de explicaciones y respuestas en turco para plataformas de aprendizaje, con la ventaja de su licencia permisiva para uso comercial.
- Investigacion academica sobre modelos pequenos: sirve como linea base para estudiar el efecto de la atencion de ventana deslizante en modelos de menos de 2.000 millones de parametros.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en GPUs de consumo, lo que facilita su integracion en aplicaciones de escritorio o edge con requisitos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para pesos, mas el cache KV; en la practica, entre 4 y 6 GB para contextos de 8192 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1 GB para pesos (si se generan pesos GGUF, no publicados en el repositorio).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; cabe holgadamente en GPUs de consumo con 8 GB o mas.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (segun los tags del repositorio) y endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cevher3-test-17 | 1.256 M | 8192 | tr, en | Apache 2.0 | Hugging Face |
| Gemma 3 1B (Google) | ~1.000 M | 32.000 (aproximado) | multilingue | Gemma Terms | Hugging Face |
| Qwen2.5 1.5B | 1.500 M | 32.768 | multilingue | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1.240 M | 128.000 | multilingue | Llama Community License | Hugging Face |

La comparacion con Gemma 3 1B, Qwen2.5 1.5B y Llama 3.2 1B se basa en caracteristicas generales de estos modelos conocidos; no se dispone de datos de rendimiento de cevher3-test-17 para establecer una comparacion cuantitativa. El modelo destaca por su licencia Apache 2.0 y su enfoque en turco, pero su contexto de 8192 tokens es inferior al de sus alternativas y su volumen de entrenamiento (40.305 millones de tokens) es reducido en comparacion con modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo en fase de prueba: el nombre "test" sugiere que no es una version estable ni validada para produccion.
- Riesgo de alucinacion: con solo 40.305 millones de tokens de entrenamiento, la cobertura factual es limitada y la probabilidad de generar informacion incorrecta es alta.
- Sesgos conocidos: no se documentan en la model card; al entrenarse principalmente en turco e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Limitaciones de contexto: la ventana de 8192 tokens es inferior a la de modelos contemporaneos de tamano similar, lo que restringe tareas de contexto largo.
- Limitaciones de idioma: fuera de turco e ingles, el rendimiento es probablemente deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento.
- Caveat para produccion: sin benchmarks publicados ni documentacion sobre alineacion (RLHF/DPO), no se recomienda su uso en produccion sin una evaluacion exhaustiva previa.
- Compatibilidad: los tags indican compatibilidad con text-generation-inference y endpoints, pero no se confirma el soporte de otras herramientas como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-17
- Repositorio de Gemma 3 (arquitectura de referencia): https://huggingface.co/google/gemma-3-1b-it
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Text-generation-inference: https://github.com/huggingface/text-generation-inference
