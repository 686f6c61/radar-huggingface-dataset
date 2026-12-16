# mradermacher/WazoCore-8B-GGUF

## Resumen

WazoCore-8B-GGUF es la version cuantizada en formato GGUF de WazoCore-8B, un modelo de lenguaje de 8.153.141.312 parametros (~8,15B) desarrollado originalmente por Quantile Labs y convertido a GGUF por mradermacher. El modelo esta orientado a la traduccion y el procesamiento de lenguas africanas de bajos recursos, concretamente yoruba (yo), hausa (ha) e igbo (ig), con ingles (en) como idioma puente. Su rasgo diferencial es la expansion del vocabulario y del tokenizer para cubrir mejor estas lenguas, historicamente infrarrepresentadas en los tokenizers de los modelos base.

La arquitectura subyacente es de tipo Llama 3 (segun las etiquetas del repositorio), lo que facilita su integracion en el ecosistema llama.cpp y en herramientas compatibles con GGUF. El pipeline declarado en el Hub es "translation", y el modelo se publica con la licencia n-atlas-open-source-research-and-innovation-license.

Este repositorio resulta relevante porque ofrece 12 cuantizaciones estaticas (desde Q2_K de 3,4 GB hasta f16 de 16,4 GB) que permiten ejecutar un modelo de 8B en hardware de consumo, algo especialmente util para desarrolladores que trabajan con lenguas africanas y no disponen de GPUs de datacenter. El repositorio acumula 2.773 descargas y fue creado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (segun etiquetas del repositorio) |
| Parametros totales | 8.153.141.312 (~8,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | yoruba (yo), hausa (ha), igbo (ig), ingles (en) |
| Licencia | n-atlas-open-source-research-and-innovation-license |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base quantile-labs/WazoCore-8B sigue una arquitectura transformer de tipo Llama 3, con 8,15B de parametros. Las etiquetas del repositorio indican explicitamente "llama-3" y "vocabulary-expansion", lo que sugiere que el trabajo principal sobre el modelo consistio en ampliar el vocabulario del tokenizer original para representar de forma mas eficiente yoruba, hausa e igbo, reduciendo la fragmentacion de tokens en estas lenguas.

Los datasets declarados en la model card son google/smol y openai/gsm8k. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada. El pipeline del Hub es "translation", lo que apunta a un ajuste orientado a tareas de traduccion. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Traduccion entre yoruba, hausa, igbo e ingles, tarea principal declarada en el pipeline del Hub.
- Generacion de texto conversacional (etiqueta "conversational").
- Procesamiento de lenguas africanas de bajos recursos gracias a la expansion del vocabulario y del tokenizer.
- Razonamiento matematico basico, inferido del uso del dataset openai/gsm8k en el entrenamiento (no se detalla el alcance).
- Compatibilidad con el ecosistema llama.cpp y endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Traduccion automatica yoruba-ingles, hausa-ingles e igbo-ingles en aplicaciones de mensajeria o webs de servicios publicos: el modelo esta ajustado especificamente para estas direcciones y su tokenizer ampliado reduce la fragmentacion, lo que mejora la fidelidad en lenguas de bajos recursos.
- Localizacion de contenido para ONG y organismos publicos en Nigeria: permite traducir materiales de salud, educacion o administracion a yoruba, hausa e igbo ejecutando el modelo en local con cuantizaciones Q4_K_M de 5,1 GB.
- Asistentes conversacionales en lenguas africanas desplegados en entornos con hardware limitado: la version Q4_K_S (4,9 GB) cabe en GPUs de consumo de 8 GB de VRAM, lo que facilita prototipos y despliegues edge.
- Investigacion en PLN para lenguas de bajos recursos: el repositorio sirve como punto de partida reproducible para evaluar tecnicas de expansion de vocabulario y comparar cuantizaciones sobre el mismo modelo base.
- Generacion de datos sinteticos y aumento de corpus en yoruba, hausa e igbo: el modelo puede producir texto en estas lenguas para alimentar pipelines de entrenamiento de modelos mas pequenos o clasificadores.
- Integracion en pipelines de traduccion por lotes mediante llama.cpp: las cuantizaciones Q6_K (6,8 GB) y Q8_0 (8,8 GB) ofrecen un equilibrio entre calidad y velocidad adecuado para procesar documentos completos en servidores sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes que permiten medir el impacto de la cuantizacion en tareas de traduccion sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y overhead de contexto): Q2_K ~3,4 GB de pesos, Q4_K_M ~5,1 GB, Q8_0 ~8,8 GB, f16 ~16,4 GB; anadir entre 1 y 2 GB adicionales para la cache KV segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB para cuantizaciones Q4_K_M a Q8_0; A100 o H100 si se necesita f16 y alto throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_S o Q4_K_M, y en tarjetas de 12 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con endpoints GGUF; el modelo base en safetensors puede servirse con transformers y, potencialmente, vLLM o TGI si la arquitectura Llama 3 es compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WazoCore-8B-GGUF | ~8,15B | no disponible | yo, ha, ig, en | n-atlas-open-source-research-and-innovation-license | GGUF y safetensors en HF |
| Llama 3 8B | 8B | 8K (segun version) | multilingue general | Llama 3 Community License | amplia, multiples cuantizaciones |
| Qwen2.5 7B | 7,6B | 32K | multilingue general | Apache 2.0 (segun variante) | amplia, multiples cuantizaciones |
| Mistral 7B | 7,3B | 8K | multilingue general | Apache 2.0 | amplia, multiples cuantizaciones |

La comparativa con modelos generalistas es orientativa: WazoCore-8B se diferencia por su especializacion en yoruba, hausa e igbo mediante expansion de vocabulario, mientras que los modelos citados cubren mas idiomas pero con tokenizers menos eficientes para estas lenguas. No se dispone de datos de rendimiento comparativo en benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datasets como google/smol y openai/gsm8k, puede heredar sesgos de estas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo de 8B; especialmente relevante en traduccion de terminologia tecnica o cultural especifica.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a yo, ha, ig y en, sin garantias para otras lenguas africanas.
- Restricciones de licencia: la licencia n-atlas-open-source-research-and-innovation-license es de tipo "other"; es imprescindible revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad en tareas de traduccion; se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion segun el autor de la cuantizacion.
- El repositorio tiene 0 likes y 2.773 descargas, lo que indica una validacion comunitaria limitada; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WazoCore-8B-GGUF
- Modelo base: https://huggingface.co/quantile-labs/WazoCore-8B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#WazoCore-8B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
