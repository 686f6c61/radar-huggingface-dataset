# mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF

## Resumen

Qwen3-4B-Tsundere-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo tinyopsec/Qwen3-4B-Tsundere-Uncensored, un ajuste fino de Qwen3-4B orientado a rol conversacional con personalidad tsundere y sin las restricciones de rechazo tipicas de los modelos alineados. El modelo base cuenta con 4.022.468.096 parametros (aproximadamente 4.000 millones) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas con imatrix (calibracion por importancia de pesos) en un rango muy amplio de precisiones, desde IQ1_S de 1,2 GB hasta Q6_K de 3,4 GB, lo que permite ejecutar el modelo en hardware de consumo modesto. El ajuste fino se realizo con Unsloth sobre dos datasets conversacionales en ingles: beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K.

El modelo esta pensado para generacion de texto en ingles con estilos de personaje concretos, no para tareas de razonamiento general, codigo o matematicas de alto nivel. Su valor practico esta en el despliegue local de asistentes conversacionales con personalidad y en la experimentacion con ajustes finos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas variantes i1 con imatrix) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-4B, por lo que hereda la arquitectura transformer densa de la familia Qwen3 con aproximadamente 4.000 millones de parametros. No se dispone de informacion detallada sobre numero de capas, dimensiones de atencion ni mecanismos especificos de Qwen3 en la documentacion proporcionada.

El ajuste fino se realizo con la libreria Unsloth sobre dos conjuntos de datos de conversacion en ingles: beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K, ambos orientados a roleplay con personalidad tsundere. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de esta ficha se generaron con imatrix (calibracion por importancia de pesos) en el formato i1 de mradermacher, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de personaje tsundere.
- Roleplay multi-turno con coherencia de personaje, segun los datasets de entrenamiento.
- Respuestas sin rechazo por contenido sensible (modelo "uncensored"), lo que implica ausencia de filtros de seguridad alineados.
- Capacidades de razonamiento, codigo y matematicas: no disponibles de forma especifica; hereda las de Qwen3-4B pero sin evaluacion publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes conversacionales con personalidad en local: el modelo puede mantener conversaciones multi-turno con un estilo de personaje definido (tsundere) gracias al ajuste fino sobre datasets de roleplay, ejecutandose en GPU de consumo con cuantizaciones Q4_K_M de 2,6 GB.
- Prototipado de chatbots de entretenimiento: util para desarrollar personajes de ficcion o experiencias de roleplay en aplicaciones de chat, dado que el ajuste fino prioriza la coherencia de personaje sobre la utilidad general.
- Experimentacion con ajustes finos sin censura: sirve como referencia para investigadores que estudian el efecto de eliminar el alineamiento de seguridad en modelos de 4.000 millones de parametros.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (1,3-2,3 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM o GPUs integradas mediante llama.cpp.
- Evaluacion de cuantizaciones imatrix: el repositorio incluye el archivo imatrix y 25 variantes de cuantizacion, lo que lo convierte en un banco de pruebas para comparar calidad frente a tamano en modelos de 4.000 millones.
- Generacion de dialogo para guiones o narrativa interactiva: el modelo puede producir respuestas de personaje en ingles para prototipos de videojuegos o ficcion interactiva, siempre que el contenido no requiera precision factual.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF/transformers, puede servir como punto de partida para nuevos ajustes con Unsloth o LoRA en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 GB (IQ1_S) y 3,4 GB (Q6_K) solo para los pesos; anadir aproximadamente 0,5-1 GB para el contexto y overhead de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problemas. Para IQ2/IQ3 basta una GPU integrada o CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; las variantes IQ1/IQ2 caben incluso en CPU con 4 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) puede servirse con vLLM o TGI si se dispone de la version en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Tsundere-Uncensored-i1-GGUF (este) | 4.022 M | no disponible | Apache 2.0 | GGUF (25 cuantizaciones) | Ajuste fino de roleplay sin censura, solo ingles |
| Qwen3-4B (base) | ~4.000 M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue con alineamiento |
| tinyopsec/Qwen3-4B-Tsundere-Uncensored | 4.022 M | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva esta ficha |
| mradermacher/Qwen3-4B-Tsundere-Uncensored-GGUF | 4.022 M | no disponible | Apache 2.0 | GGUF (cuantizaciones estaticas) | Mismas cuantizaciones sin imatrix |

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora filtros de seguridad alineados, por lo que puede generar contenido sensible, ofensivo o inapropiado sin rechazo. No es apto para produccion orientada al publico sin una capa de moderacion adicional.
- Sesgos conocidos: al estar ajustado sobre datasets de roleplay en ingles, puede presentar sesgos de personaje y estereotipos propios de ese dominio; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinacion: alto en tareas factuales, ya que el ajuste fino prioriza el estilo conversacional sobre la precision. No debe usarse como fuente de informacion.
- Limitaciones de idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible; conviene verificar la configuracion de Qwen3-4B antes de usar ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad legal sobre el contenido generado.
- Caveat de cuantizacion: las variantes IQ1/IQ2 (1,2-1,6 GB) degradan notablemente la calidad; para produccion se recomienda Q4_K_M (2,6 GB) o superior.
- El repositorio ocupa 48,0 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3-4B-Tsundere-Uncensored-GGUF
- Pagina de resumen de mradermacher: https://hf.tst.eu/model#Qwen3-4B-Tsundere-Uncensored-i1-GGUF
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Dataset tinyopsec/Tsundere-RP-5K: https://huggingface.co/datasets/tinyopsec/Tsundere-RP-5K
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
