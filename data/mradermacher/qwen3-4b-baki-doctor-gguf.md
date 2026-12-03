# mradermacher/qwen3-4b-baki-doctor-GGUF

## Resumen

qwen3-4b-baki-doctor-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo ThomasPieniazek/qwen3-4b-baki-doctor, un ajuste fino de Qwen3-4B orientado a roleplay, parodia y satira con tematica del manga Baki. El trabajo de cuantizacion lo realiza mradermacher, un conocido empaquetador de pesos GGUF para llama.cpp y ecosistemas compatibles. El modelo base parte de la arquitectura Qwen3 de 4.022 millones de parametros, publicada por Alibaba Qwen con licencia Apache 2.0.

El modelo no es un asistente generalista: sus etiquetas (parody, roleplay, satire, baki, not-for-medical-use) indican que esta disenado para personificar al "doctor" del universo Baki en conversaciones de rol, con un tono exagerado y humoristico. Resulta relevante para desarrolladores interesados en personajes sinteticos, prototipado rapido de agentes conversacionales con personalidad y experimentacion con cuantizaciones pequenas que caben en GPU de consumo.

Al estar cuantizado en GGUF, el modelo puede ejecutarse en CPU y GPU modestas, con variantes desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que lo hace accesible para pruebas locales sin infraestructura dedicada. Su licencia Apache 2.0 permite uso comercial del artefacto, aunque el contenido generado puede ser inapropiado para contextos profesionales o sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only denso con atencion por cabezas y mecanismos propios de la familia Qwen3 (posiblemente con modos de razonamiento etiquetados como think, aunque la model card no lo confirma). El ajuste fino se realizo sobre el checkpoint base Qwen3-4B para especializarlo en roleplay tematico de Baki; no se dispone de informacion sobre el dataset de ajuste, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion de mradermacher: cuantizaciones estaticas (no imatrix) generadas con llama.cpp, con nota explicita de que las versiones ponderadas/imatrix no estan disponibles por el momento. El autor indica que los quants IQ suelen ser preferibles a los no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles con personalidad de rol (doctor del universo Baki).
- Roleplay multi-turno y mantenimiento de personaje dentro de la conversacion.
- Tono satirico y parodico, adecuado para entretenimiento y prototipado creativo.
- Capacidades generales heredadas de Qwen3-4B (comprension lectora, generacion basica), aunque degradadas por el ajuste fino tematico.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso.
- Multilingue limitado: solo ingles declarado.
- No se documentan capacidades de vision, audio ni thinking mode en esta ficha.

## Casos de uso

- Prototipado de personajes conversacionales: usar el modelo como base para un chatbot con personalidad exagerada en demos y pruebas de concepto, gracias a su ajuste especifico de rol.
- Entretenimiento y fan projects: integrar el modelo en una aplicacion de chat tematica de Baki para generar dialogos con el tono del personaje.
- Evaluacion de cuantizaciones: comparar la calidad de Q4_K_M frente a Q8_0 en una tarea de roleplay concreta, aprovechando la matriz de quants publicada.
- Pruebas de despliegue en hardware modesto: validar pipelines de llama.cpp u Ollama en portatiles o GPUs de consumo con la variante Q4_K_S (2,5 GB).
- Generacion de guiones satiricos: usar el modelo para borradores de sketches o parodias con estilos marcados, siempre con revision humana.
- Investigacion sobre sesgos en ajustes finos tematicos: analizar como un fine-tuning de rol afecta a la coherencia y seguridad del modelo base Qwen3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2-3 GB para Q4_K_M, 3-4 GB para Q6_K, 4-5 GB para Q8_0 y 8-9 GB para f16 (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU con 6 GB o mas para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para f16.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6-8 GB usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; en una RTX 4090 con Q4_K_M se puede esperar un rendimiento interactivo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3-4b-baki-doctor-GGUF | 4,02 B | no disponible | Apache 2.0 | GGUF | Roleplay tematico Baki, solo ingles |
| Qwen3-4B (base) | 4,02 B | no disponible | Apache 2.0 | safetensors, GGUF | Asistente generalista multilingue |
| Llama 3.2 3B Instruct | 3,2 B | 128k (segun model card oficial) | Llama 3.2 Community License | GGUF, safetensors | Asistente generalista, uso comercial con restricciones |
| Phi-3.5-mini-instruct | 3,8 B | 128k (segun model card oficial) | MIT | GGUF, safetensors | Asistente generalista, buen rendimiento en razonamiento |

## Limitaciones y advertencias

- Modelo de parodia: no debe usarse para consejo medico, diagnostico ni ninguna aplicacion sanitaria; la propia etiqueta not-for-medical-use lo advierte.
- Riesgo alto de alucinacion y de respuestas incoherentes fuera del personaje o del dominio de rol.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado ni documentado.
- El ajuste fino tematico puede degradar capacidades generales del Qwen3-4B original (codigo, matematicas, instrucciones).
- Contenido potencialmente ofensivo, violento o estereotipado derivado de la tematica Baki y del tono satirico.
- Aunque la licencia es Apache 2.0, el uso comercial del contenido generado requiere revision legal y de politica de contenido propia.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No hay garantias de soporte ni mantenimiento por parte del autor del modelo base ni del cuantizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/qwen3-4b-baki-doctor-GGUF
- Modelo base: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#qwen3-4b-baki-doctor-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
