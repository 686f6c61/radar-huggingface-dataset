# mradermacher/qwen-1.5b-abliterated-GGUF

## Resumen

`mradermacher/qwen-1.5b-abliterated-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `ai-anytime/qwen-1.5b-abliterated`, un Qwen de 1,5 B de parametros sometido a una tecnica de ablacion direccional (*abliteration*) para eliminar componentes de rechazo de la representacion interna. El resultado es un modelo conversacional "sin censura" orientado a investigacion en mecanica de interpretabilidad y en evaluacion de tecnicas de seguridad.

La ficha corresponde a la version cuantizada por mradermacher, que distribuye 12 archivos GGUF entre 0,8 GB (Q2_K) y 3,2 GB (f16), todos derivados estaticamente del checkpoint original sin imatrix. Con 1.543.714.304 parametros y licencia Apache 2.0, es adecuado para ejecucion local en GPU de consumo y en CPU, y resulta relevante como caso de estudio reproducible de como la ablacion afecta al comportamiento de rechazo y a la calidad general del modelo.

Al tratarse de un modelo base pequeno (gama 1,5 B) los usos en produccion son limitados; su interes principal es academico y experimental, mas que como sustituto de modelos instructivos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen; detalles especificos no disponibles) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers no esta incluido en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen con 1,543 B de parametros. Sobre ese checkpoint se ha aplicado *directional ablation* (abliteration): se identifica la direccion en el espacio de activaciones asociada al comportamiento de rechazo y se proyecta fuera de los pesos/activaciones, de modo que el modelo pierde la tendencia a negarse a responder. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO.

Las cuantizaciones son "static quants" generadas por mradermacher sin imatrix; la model card indica que las versiones ponderadas por importancia no estaban disponibles en el momento de publicacion. La cuantizacion se realizo presumiblemente con llama.cpp sobre la conversion a formato HF (`convert_type: hf`, `output_tensor_quantised: 1`, `quantize_version: 2`), aunque los parametros concretos del proceso no se detallan.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento basico y respuesta a preguntas de cultura general, limitada por el tamano de 1,5 B.
- Generacion de codigo simple y explicaciones tecnicas breves.
- Comportamiento "uncensored": responde a solicitudes que el modelo original rechazaria, al haberse eliminado la direccion de rechazo.
- Compatible con endpoints tipo OpenAI (`endpoints_compatible`).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo agente, vision, audio ni *thinking mode*.
- No se documenta soporte multilingue distinto del ingles.

## Casos de uso

- Investigacion en mecanica de interpretabilidad: analizar como la ablacion direccional modifica las representaciones internas y el comportamiento de rechazo, comparando activaciones antes y despues de la ablacion.
- Evaluacion de seguridad de modelos: servir como baseline "uncensored" en estudios que comparan tasas de cumplimiento de solicitudes peligrosas frente a modelos alineados.
- Experimentos academicos de *red teaming*: generar respuestas potencialmente dañinas en un entorno controlado para entrenar clasificadores de seguridad o construir datasets de evaluacion.
- Prototipado local en CPU/GPU de consumo: con Q4_K_M (~1,1 GB) se puede ejecutar en portatiles sin GPU dedicada, lo que facilita demos rapidas de los efectos de la ablacion.
- Pruebas de pipelines de cuantizacion: validar el impacto de distintos niveles (Q2_K a f16) en la calidad de un modelo abliterado concreto.
- Educacion y divulgacion: ilustrar en charlas o talleres como funcionan las tecnicas de ablacion y que trade-offs introducen en un modelo pequeno.
- Evaluacion comparativa de alineacion: medir el impacto de la ablacion sobre benchmarks estandar (MMLU, HumanEval) frente al Qwen original de 1,5 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, aproximadamente igual al tamano del archivo GGUF mas overhead):
  - Q2_K (~0,8 GB): ~1 GB.
  - Q4_K_M (~1,1 GB): ~1,3-1,5 GB.
  - Q8_0 (~1,7 GB): ~2 GB.
  - f16 (~3,2 GB): ~3,5-4 GB.
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090) para cuantizaciones Q4-Q8; A100/H100 sobradamente suficientes pero innecesarias.
- Cabe en GPU de consumo y tambien en CPU; las cuantizaciones Q4_K_S/Q4_K_M estan marcadas como "fast, recommended" en la model card.
- Opciones de despliegue: llama.cpp (nativo del formato GGUF), Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de OpenAI; no se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/qwen-1.5b-abliterated-GGUF | 1,54 B | no disponible | Apache 2.0 | GGUF | Version abliterada y cuantizada del Qwen 1,5 B |
| ai-anytime/qwen-1.5b-abliterated | 1,54 B | no disponible | Apache 2.0 | Transformers | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen 1,5 B original (Qwen/Qwen2.5-1.5B) | 1,54 B | depende de la version (no disponible aqui) | Apache 2.0 (segun el modelo Qwen 1,5 B, no verificado en esta informacion) | safetensors / GGUF | Version alineada, con rechazos activos |

No se dispone de otros modelos abliterados de 1,5 B en la informacion proporcionada para comparar de forma mas amplia.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o sensible sin advertencia. Su uso en produccion de cara al publico no es recomendable sin una capa de moderacion adicional.
- La ablacion suele degradar capacidades generales (razonamiento, coherencia, conocimiento factual); no hay datos en esta informacion para cuantificar el impacto.
- Modelo de 1,5 B: alta probabilidad de alucinacion, respuestas superficiales y errores en tareas complejas; no apto para tareas que requieran fiabilidad elevada.
- Solo ingles; no se garantiza comportamiento en castellano u otros idiomas.
- Contexto maximo no documentado; no asumir ventanas largas.
- Las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad; para uso serio, preferir Q4_K_M o superiores.
- Aunque la licencia es Apache 2.0, el autor del modelo base no aparece en esta informacion; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Publicado el 2026-12-25 con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia empirica de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/qwen-1.5b-abliterated-GGUF
- Modelo base: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Pagina de descargas rapidas del autor: https://hf.tst.eu/model#qwen-1.5b-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora del autor: https://www.nethype.de/
