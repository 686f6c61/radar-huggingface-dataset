# bartowski/OPENZEKA_OpenZeka-Bilge-9B-V1.0-GGUF

## Resumen

OpenZeka-Bilge-9B-V1.0-GGUF es la version cuantizada en formato GGUF del modelo OpenZeka-Bilge-9B-V1.0, un modelo de chat e instrucciones bilingue (turco e ingles) con modo de razonamiento paso a paso opcional, desarrollado por OPENZEKA mediante ajuste fino del modelo base Bilge-9B-Base de TÜBİTAK BİLGEM. Esta publicacion concreta la mantiene bartowski, referente habitual en cuantizaciones GGUF con imatrix para llama.cpp.

El modelo resuelve la necesidad de un asistente conversacional "turkish-first" que cubra tanto tareas de seguimiento de instrucciones como razonamiento explicito y uso de herramientas, con una huella que cabe en GPUs de consumo gracias a las cuantizaciones disponibles (desde IQ4_XS de 5,11 GB hasta bf16 de 18,07 GB). Su relevancia ahora radica en que amplia el ecosistema de modelos open source para turco, un idioma historicamente poco cubierto por los modelos generalistas.

La arquitectura se etiqueta como Qwen3 en los metadatos, con un total de 9.031.693.312 parametros y soporte de formato de prompt ChatML. No se dispone de datos sobre la longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (segun etiqueta "qwen3" de la model card; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 (9B, checkpoint original) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L y otras inferiores (ver tabla de ficheros del repo) |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF generados con llama.cpp b13560, cuantizacion con imatrix |
| Tamano del repo | 128,6 GB (incluye todas las variantes) |
| Decodificacion especulativa | no |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card de la cuantizacion indica que el modelo original es un ajuste fino de OPENZEKA sobre Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, orientado a conversacion, seguimiento de instrucciones y razonamiento en turco e ingles. La etiqueta "qwen3" sugiere una arquitectura basada en la familia Qwen3, aunque la informacion proporcionada no detalla capas, atencion, dimensiones ni si emplea tecnicas como attention lineal o mezcla de expertos (el recuento de parametros totales coincide con el tamano del checkpoint, sin indicios de MoE).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. El proceso de publicacion añade cuantizacion GGUF con imatrix mediante llama.cpp release b13560, que mejora la calidad de las cuantizaciones de baja precision al ponderar la importancia de cada tensor.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en turco e ingles.
- Modo de razonamiento paso a paso opcional mediante etiquetas think en el prompt ChatML.
- Soporte de tool calling / function calling con las etiquetas tools y tool_call definidas en la model card.
- Formato de prompt ChatML con roles system, user y assistant.
- Capacidades de razonamiento multi-paso combinables con llamadas a herramientas.
- Capacidad multilingue limitada a turco e ingles.
- No se indica soporte de vision, audio ni modalidades adicionales; el input es solo texto.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con formato ChatML y system prompt customizable, ofreciendo respuestas en turco nativo para mercados turcos.
- Integracion de agentes con herramientas: gracias al soporte de function calling, se puede conectar a APIs (por ejemplo, consulta de precios bursatiles como el ejemplo "get_stock_price" de la model card) y recomponer la respuesta en un flujo multi-paso.
- Asistentes tecnicos bilingues: para equipos que operan en turco e ingles, el modelo responde en ambos idiomas sin cambiar de sistema, util en soporte interno o documentacion.
- Razonamiento explicito en tareas complejas: activando el modo think, el modelo expone su cadena de razonamiento para tareas de analisis o matematicas basicas, facilitando la depuracion de sus respuestas.
- Despliegue local en portatil o estacion de trabajo: la cuantizacion Q4_K_M (5,70 GB) permite ejecutar el modelo en GPUs de consumo o incluso CPU con llama.cpp, sin depender de la nube.
- Prototipado de aplicaciones conversacionales en turco: gracias a su licencia comunitaria y a la disponibilidad de multiples cuantizaciones, es adecuado para validar productos antes de invertir en modelos propietarios.
- Educacion y formacion en turco: respuestas paso a paso en turco para explicar conceptos tecnicos, con la posibilidad de auditor la traza de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada segun cuantizacion (sumando margen para KV cache e overhead): bf16 ~18 GB, Q8_0 ~10 GB, Q6_K ~8 GB, Q5_K_M ~7 GB, Q4_K_M ~6 GB, IQ4_XS ~5,5 GB, Q3_K_L ~4,5 GB.
- GPU recomendadas: A100 40GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para Q8_0 o bf16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para Q5_K_M o Q4_K_M.
- Cabe en GPU de consumo: si con cuantizaciones Q4_K_M (5,70 GB) o IQ4_XS (5,11 GB) en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) o incluso en CPU con llama.cpp, siempre que el contexto sea moderado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, llama-cpp-python y backends compatibles con GGUF. No se menciona soporte explicito de vLLM o TGI para este repo concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenZeka-Bilge-9B-V1.0 (este, GGUF) | 9B | no disponible | bilge-community-1.0 | GGUF en Hugging Face |
| OpenZeka-Bilge-9B-V1.0 (original) | 9B | no disponible | bilge-community-1.0 | Pesos originales en Hugging Face |
| Otros modelos turcos de ~9B | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos suficientes para una comparativa cuantitativa. Como referencia estructural solo se puede citar el checkpoint original OPENZEKA/OpenZeka-Bilge-9B-V1.0, del que esta publicacion es una cuantizacion GGUF.

## Limitaciones y advertencias

- Licencia bilge-community-1.0: es una licencia comunitaria "other" con condiciones especificas; conviene revisar el fichero LICENSE del repo antes de uso comercial.
- Cobertura linguistica limitada a turco e ingles: no hay garantia de calidad en otros idiomas como el castellano.
- Riesgo de alucinacion propio de modelos de 9B, especialmente en tareas factuales o con tool calling; validar en produccion.
- El modo de razonamiento mediante etiquetas think puede incrementar la longitud de la respuesta y el coste por consulta.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La cuantizacion introduce degradacion en precision respecto a bf16; para tareas criticas usar Q6_K o superiores.
- Longitud de contexto no confirmada; no asumir ventanas largas sin validacion empirica.
- Ausencia de benchmarks publicados impide garantizar rendimiento frente a otros modelos de 9B.

## Enlaces

- Repo GGUF: https://huggingface.co/bartowski/OPENZEKA_OpenZeka-Bilge-9B-V1.0-GGUF
- Modelo base: https://huggingface.co/OPENZEKA/OpenZeka-Bilge-9B-V1.0
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/OPENZEKA_OpenZeka-Bilge-9B-V1.0-GGUF/blob/main/OPENZEKA_OpenZeka-Bilge-9B-V1.0-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usado: https://github.com/ggml-org/llama.cpp/releases/tag/b13560
