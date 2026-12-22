# harry121/BharatGPT-Instruct-v3.1-GGUF

## Resumen

BharatGPT-Instruct-v3.1-GGUF es una cuantizacion en formato GGUF del modelo BharatGPT-Instruct v3.1, un asistente conversacional desarrollado por CoRover.ai (Bengaluru, India) y publicado en Hugging Face por el usuario harry121. El modelo esta afinado sobre google/gemma-4-E2B-it, un modelo base de Google con aproximadamente 4.647 millones de parametros, y esta disenado especificamente como asistente conversacional con identidad y hechos de CoRover integrados en la plantilla de chat.

La relevancia de esta ficha radica en que el modelo se distribuye en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) pensadas para ejecucion local en telefonos y servidores mediante llama.cpp, con un consumo de memoria estimado de 2,5 a 3,5 GB en ejecucion. El modelo soporta ingles e hindi, lo que lo orienta al mercado indio, y se publica bajo licencia Apache 2.0.

El autor reporta un 97 % de acierto en 100 preguntas no vistas usando la cuantizacion Q4_K_M, evaluando identidad, hechos de CoRover, personas, productos y conocimiento general. No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E2B-it; familia Gemma 4) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (recomendado en la model card) |
| Tipos de cuantizacion | GGUF: Q4_K_M (~3,2 GB), Q5_K_M (~3,4 GB), Q8_0 (~4,7 GB); cuantizacion con imatrix |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los metadatos indican que el modelo base es google/gemma-4-E2B-it, de la familia Gemma 4 de Google, con 4.647.450.147 parametros totales. El tag "gemma4" y la nomenclatura "E2B" sugieren una variante de la familia Gemma 4, pero no se confirma si emplea arquitectura transformer densa, MoE u otra variante hibrida.

El proceso de entrenamiento tampoco esta documentado en la informacion disponible: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La model card indica que la identidad y los hechos de CoRover estan integrados en la plantilla de chat (jinja), lo que implica un ajuste fino orientado a conversacion con datos especificos del asistente. Las cuantizaciones se generaron con imatrix, una tecnica de cuantizacion que usa una matriz de importancia para preservar la calidad de los pesos.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Asistente con identidad predefinida de BharatGPT y conocimiento integrado sobre CoRover.ai, sus personas y productos.
- Conversacion multi-turno mediante plantilla de chat jinja integrada.
- Razonamiento general y conocimiento general segun la evaluacion del autor (97 % en 100 preguntas no vistas).
- Compatible con endpoints de la API de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente en hindi e ingles: el modelo puede gestionar conversaciones multi-turno con una ventana de 4096 tokens, adecuada para consultas de soporte de longitud media, y responde con la identidad de BharatGPT integrada en la plantilla.
- Asistente movil offline: con la cuantizacion Q4_K_M (~3,2 GB) y un consumo de 2,5-3,5 GB de RAM, puede ejecutarse en telefonos con 6 GB o mas de RAM mediante llama.cpp o llama.rn, sin conexion a la nube.
- Demo y prototipado rapido: la carga directa con `llama-server -hf harry121/BharatGPT-Instruct-v3.1-GGUF:Q4_K_M --jinja` permite levantar un servidor conversacional en minutos para validar flujos de producto.
- Chatbot de marca para el mercado indio: al estar afinado con hechos de CoRover y soportar hindi, es adecuado para asistentes de marca dirigidos a usuarios hispanohablantes de la India sin necesidad de un system prompt adicional.
- Despliegue en servidores con Q8_0: la variante Q8_0 (~4,7 GB) ofrece calidad casi sin perdida para entornos de servidor con GPU o CPU con suficiente memoria, manteniendo el formato GGUF para integracion con llama.cpp.
- Integracion en aplicaciones react-native: mediante llama.rn con `jinja: true`, el modelo puede embeberse en apps moviles multiplataforma para asistencia conversacional local.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Acierto global | 97 % | Q4_K_M, 100 preguntas no vistas; identidad, hechos de CoRover, personas, productos y conocimiento general |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es la evaluacion interna del autor descrita en la tabla.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,5-3,5 GB de RAM en ejecucion con Q4_K_M; el archivo Q4_K_M ocupa ~3,2 GB, Q5_K_M ~3,4 GB y Q8_0 ~4,7 GB.
- GPU recomendadas: no disponible. El modelo esta orientado a ejecucion en CPU y moviles; no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no se documenta, pero por tamano (4,6B parametros) cabe en GPU de consumo con 8 GB o mas de VRAM en cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama.rn`), con soporte de plantilla jinja (`--jinja` o `jinja: true`). No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.
- Dispositivos moviles: telefonos con 6 GB o mas de RAM (recomendado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BharatGPT-Instruct-v3.1-GGUF | 4.647.450.147 | 4096 | en, hi | Apache 2.0 | GGUF |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de referencia es el modelo base google/gemma-4-E2B-it, del que no se detallan especificaciones en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar orientado al mercado indio y entrenado con hechos de CoRover, puede presentar sesgo hacia contenido de marca y contexto indio.
- Riesgo de alucinacion: no evaluado de forma independiente; el 97 % reportado por el autor procede de una evaluacion interna de 100 preguntas, sin metodologia publicada.
- Limitaciones de contexto: ventana recomendada de 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Limitaciones de idioma: solo ingles e hindi; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, cuya licencia no se detalla en la informacion disponible.
- Caveat de produccion: el modelo requiere usar la plantilla de chat jinja integrada y enviar solo el mensaje del usuario (sin system prompt), ya que la identidad y los hechos de CoRover estan embebidos en la plantilla. Omitir esto puede degradar las respuestas.
- Popularidad minima: 1 descarga y 0 likes en el momento de la consulta; no hay validacion comunitaria ni mantenimiento garantizado.
- Parametros de inferencia recomendados: temperatura 0.4, top_p 0.9, contexto 4096, thinking off.

## Enlaces

- Hugging Face: https://huggingface.co/harry121/BharatGPT-Instruct-v3.1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- CoRover.ai: no disponible en la informacion proporcionada
- Paper, blog, repositorio y demos: no disponibles en la informacion proporcionada
