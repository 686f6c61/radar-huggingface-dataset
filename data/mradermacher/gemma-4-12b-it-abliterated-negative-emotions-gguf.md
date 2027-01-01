# mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF

## Resumen

`gemma-4-12B-it-abliterated-negative-emotions-GGUF` es la distribucion en formato GGUF, cuantizada por mradermacher, de `LLM-Exploring/gemma-4-12B-it-abliterated-negative-emotions`, una variante modificada del modelo instructivo Gemma 4 de 12B (11.907.350.576 parametros segun los metadatos del Hub). El modelo base combina dos tecnicas de manipulacion de comportamiento: "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y "steering" emocional orientado a suprimir emociones negativas en las respuestas del asistente.

El resultado es un modelo conversacional en ingles cuyo objetivo es reducir los rechazos de seguridad tipicos del modelo original y modular el tono afectivo de las respuestas. La distribucion GGUF facilita su ejecucion en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles, con cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), ademas de ficheros mmproj para componentes multimodales.

Es relevante ahora porque representa una linea de trabajo reproducible (etiquetas "reproducible", "heretic", "personality-steering") centrada en el control fino del comportamiento de modelos abiertos sin reentrenamiento completo, y porque permite desplegar una variante de 12B en equipos de sobremesa con GPU consumer. La licencia declarada es Apache 2.0, aunque la model card enlaza la licencia de Gemma 4 de Google, lo que introduce una ambiguedad legal relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 4; detalles finos no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (modelo base original en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 instructivo de aproximadamente 12B parametros. Sobre ese base, el autor original aplico dos modificaciones: abliteration, que identifica y elimina direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, y steering emocional ("negative-emotions"), que ajusta representaciones internas para modular la presencia de emociones negativas en la generacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO especificas en esta variante. La model card de la cuantizacion de mradermacher no documenta el proceso de entrenamiento del modelo base, limitandose a indicar que se trata de cuantizaciones estaticas del modelo de LLM-Exploring y a listar los ficheros proporcionados.

## Capacidades

- Generacion de texto conversacional en ingles.
- Reduccion de rechazos ante solicitudes que el modelo original filtraria (efecto esperado de la abliteration).
- Modulacion emocional de las respuestas orientada a la reduccion de tono negativo.
- Soporte de entrada multimodal: la presencia de ficheros `mmproj-f16` y `mmproj-Q8_0` indica componentes de proyeccion para vision (no se detalla el alcance).
- Uso mediante pipelines de transformers y motores compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades especificas de tool calling, agentes o razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Experimentacion en investigacion sobre control de comportamiento: permite estudiar el efecto de abliteration y steering emocional sobre las respuestas de un modelo de 12B sin necesidad de reentrenar, gracias a las etiquetas "reproducible" y "heretic".
- Personajes y asistentes conversacionales con tono controlado: util para prototipos donde se necesita un asistente con sesgo afectivo positivo, aprovechando el steering de emociones negativas.
- Despliegue local en estacion de trabajo con GPU consumer: las cuantizaciones Q4_K_S (7,1 GB) y Q4_K_M (7,5 GB) permiten ejecutar un modelo de ~12B en GPUs de 8-12 GB de VRAM.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF con tamanos y notas de calidad, lo que facilita estudios de degradacion de calidad frente a tamano.
- Integracion en entornos con restricciones de red o privacidad: al ejecutarse en local con llama.cpp u Ollama, es adecuado para escenarios donde no se puede enviar trafico a APIs externas.
- Demos de vision en local: los ficheros mmproj permiten probar entradas multimodales en motores GGUF compatibles, aunque el alcance exacto de la vision no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB (Q2_K), 6,8-7,5 GB (IQ4_XS a Q4_K_M, los recomendados), 8,4-9,9 GB (Q5_K_S a Q6_K) y 12,8 GB (Q8_0), sin contar la sobrecarga de contexto KV cache.
- GPU recomendadas: gama de 8-12 GB de VRAM para las cuantizaciones Q4; 16 GB o mas para Q8_0. No se proporcionan datos especificos sobre A100, H100, RTX 4090 ni otras GPU concretas.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (Q4_K_S/Q4_K_M); Q2_K y Q3 pueden caber en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo tambien se puede usar en formato transformers a partir del modelo base original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-12B-it-abliterated-negative-emotions-GGUF | 11.907.350.576 | no disponible | apache-2.0 / Gemma 4 | GGUF en HF |
| LLM-Exploring/gemma-4-12B-it-abliterated-negative-emotions | 11.907.350.576 | no disponible | apache-2.0 / Gemma 4 | transformers en HF |
| Gemma 4 12B instructivo original | ~12B | no disponible | Gemma 4 | HF (pesos oficiales) |

La comparativa con otros modelos de alrededor de 12B o con variantes abliterated de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: sin datos de benchmarks, no hay evidencia cuantitativa sobre la degradacion de la calidad tras la abliteration; las variantes abliterated suelen perder capacidades de instruccion y factualidad.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Licencia ambigua: la etiqueta del Hub indica Apache 2.0, pero la model card enlaza la licencia de Gemma 4 de Google, que impone terminos propios de uso; conviene verificar la licencia aplicable antes de un despliegue comercial.
- Seguridad: la abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido no deseado o danino y complica el cumplimiento normativo en produccion.
- Componente multimodal: la presencia de mmproj sugiere vision, pero no se documentan las capacidades exactas ni su calidad.
- Cualificacion de cuantizaciones: la model card advierte que Q3_K_M es de "lower quality" y sugiere Q4_K_S/Q4_K_M como opcion rapida y recomendada; las cuantizaciones de menor bit pueden degradar el comportamiento del steering.
- Repositorio grande: 83,7 GB en total, lo que obliga a descargar solo la variante GGUF deseada.
- No se dispone de informacion sobre longitud de contexto, requisitos de hardware por GPU ni rendimiento real en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Modelo base: https://huggingface.co/LLM-Exploring/gemma-4-12B-it-abliterated-negative-emotions
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Licencia enlazada en la model card: https://ai.google.dev/gemma/docs/gemma_4_license
