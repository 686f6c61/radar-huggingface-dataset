# BH-Language-AI/bs-sft-1.2b-v5-GGUF

## Resumen

bs-sft-1.2b-v5-GGUF es la distribucion en formato GGUF del modelo de lenguaje bosnio bs-sft-1.2b-v5, desarrollado por BH-Language-AI. Se trata de un modelo de 1.233.992.448 parametros (aproximadamente 1,2 mil millones) entrenado desde cero especificamente para el idioma bosnio, no un fine-tuning de un modelo multilingue existente. Esta version GGUF esta pensada para su uso con llama.cpp y Ollama, lo que permite ejecutarlo en hardware de consumo.

El modelo resuelve la escasez de modelos de lenguaje nativos para bosnio, un idioma con recursos limitados en el ecosistema de IA. Incluye una fase de "repair SFT" (supervised fine-tuning de correccion) que, segun la model card, mejora tareas como clasificacion de intenciones, verificable en el ejemplo de clasificar una pregunta sobre coste de envio como "upit" (consulta).

La relevancia actual radica en su tamano reducido (745 MB en cuantizacion Q4_K_M) y su licencia Apache 2.0, que permite uso comercial sin restricciones. El modelo base fue evaluado en BosnianBench con un 62,06 % global y un 39,53 % en MC v3.1, aunque estas cifras se midieron con transformers, no con llama.cpp, y la propia model card advierte de una diferencia de aproximadamente un 10 % en predicciones entre ambos runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 1.233.992.448 (aprox. 1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo fue entrenado "desde cero" (od nule) para bosnio, seguido de una fase de repair SFT. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La arquitectura es de tipo transformer, aunque no se detallan variantes como attention lineal o decodificacion especulativa.

La model card incluye verificaciones tecnicas del proceso de conversion a GGUF: se comprueba que las matrices q/k estan correctamente en el orden interleave de llama.cpp y que v/o/mlp no estan permutadas, siguiendo el mismo pipeline que la version v4. Tambien se verifica que el tokenizer produce los mismos IDs que bs-65k mediante llama-tokenize. El modelo base se distribuye en safetensors y esta cuantizado a GGUF en dos variantes.

## Capacidades

- Generacion de texto en bosnio: completa frases y responde preguntas, como demuestra el ejemplo "Glavni grad Bosne i Hercegovine je" -> "Sarajevo, koje je ujedno i najveci grad u drzavi."
- Clasificacion de intenciones: el ejemplo de la model card clasifica "Mozes li mi reci cijenu dostave?" como "upit" (consulta), una capacidad reforzada por el repair SFT de la version v5.
- Razonamiento basico y respuesta a preguntas: orientado a tareas de comprension en bosnio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al bosnio segun el campo language de la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en bosnio: el modelo puede clasificar consultas entrantes (como preguntas sobre envio) y generar respuestas basicas, aprovechando su capacidad de clasificacion de intenciones verificada en la model card.
- Clasificacion de tickets y correos: integrado en un pipeline que etiquete mensajes por categoria (consulta, queja, pedido) usando el modelo como clasificador ligero en local.
- Generacion de texto asistida en aplicaciones de escritorio: con 745 MB en Q4_K_M, cabe en un portatil con 2-4 GB de RAM y puede ofrecer autocompletado o redaccion basica sin conexion.
- Prototipado de NLP para bosnio: investigadores que necesiten un modelo base pequeno para experimentos de fine-tuning o evaluacion en un idioma de bajos recursos, con licencia Apache 2.0.
- Educacion y divulgacion: demostraciones de IA en bosnio en entornos con hardware limitado, usando Ollama con un solo comando.
- Procesamiento por lotes en CPU: tareas de generacion o clasificacion de volumen moderado en servidores sin GPU, gracias a la eficiencia de llama.cpp con cuantizacion Q4_K_M.
- Desarrollo de asistentes conversacionales locales: integracion en aplicaciones de chat sin dependencia de la nube, adecuada para escenarios de privacidad.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de BosnianBench para el modelo base v5, medidos con transformers (no con llama.cpp):

| Benchmark | Resultado |
|---|---|
| BosnianBench overall | 62,06 % |
| BosnianBench MC v3.1 | 39,53 % |

La model card advierte que existe una diferencia de aproximadamente un 10 % en predicciones entre GGUF y transformers debido a la numerica del runtime. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 2-4 GB de RAM; Q8_0 requiere 3-6 GB de RAM, segun la model card.
- GPU recomendadas: no se especifican; el modelo esta orientado a ejecucion en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM para Q4_K_M, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run hf.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base bs-sft-1.2b-v5 es un modelo nativo de bosnio de 1,2B parametros con licencia Apache 2.0; no se han encontrado en la informacion alternativas de la misma categoria para comparar parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse desde cero con datos no especificados, pueden existir sesgos propios del corpus bosnio utilizado.
- Riesgo de alucinacion: inherente a un modelo de 1,2B parametros; la generacion de hechos puede ser imprecisa, como en cualquier modelo de este tamano.
- Limitaciones de contexto e idioma: el modelo solo soporta bosnio y no se especifica la longitud de contexto; no debe esperarse un rendimiento multilingue.
- Diferencias GGUF vs transformers: la model card advierte de una discrepancia de aproximadamente un 10 % en predicciones entre ambos runtimes, por lo que los resultados de BosnianBench no son directamente transferibles a llama.cpp.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan obligaciones adicionales de atribucion en la informacion disponible.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere ausencia de validacion por parte de la comunidad; la fecha de creacion (2026-12-10) es futura respecto a la informacion convencional, lo que debe tenerse en cuenta.
- No se dispone de informacion sobre tool calling, agentes o modo thinking, por lo que no se recomienda asumir estas capacidades en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF
- Modelo base en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Repositorio llama.cpp (mencionado en la model card): no disponible como enlace directo en la informacion
- Ollama (mencionado en la model card): no disponible como enlace directo en la informacion
