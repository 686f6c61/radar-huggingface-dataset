# mradermacher/EVA-Qwen2.5-32B-v0.0-GGUF

## Resumen

EVA-Qwen2.5-32B-v0.0-GGUF es la distribucion en formato GGUF de los pesos cuantizados del modelo EVA-Qwen2.5-32B-v0.0, desarrollado por EVA-UNIT-01 y cuantizado por mradermacher. Se trata de un modelo ajustado (fine-tuned) a partir de la arquitectura Qwen2.5 de 32B, orientado a generacion de texto conversacional, escritura creativa y roleplay, entrenado con una mezcla de datasets de instrucciones, roleplay y prompts de escritura en ingles.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en multiples niveles de precision (desde Q2_K hasta Q8_0), lo que permite ejecutar un modelo de 32.763.876.352 de parametros en hardware de consumo y en entornos con recursos limitados mediante llama.cpp y derivados. El modelo base conserva la licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

Al tratarse de una cuantizacion estatica (no imatrix), conviene revisar la version i1-GGUF del mismo autor si se busca maxima calidad por tamano. Los benchmarks y capacidades detalladas del modelo base no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5, modelo base EVA-Qwen2.5-32B-v0.0) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; versiones imatrix en repo i1-GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato original del modelo base: transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo base EVA-Qwen2.5-32B-v0.0 sigue la arquitectura Qwen2.5 de 32B parametros (transformer denso), reentrenada o ajustada mediante `Trainer` (`generated_from_trainer` en los metadatos). La mezcla de datos de entrenamiento declarada incluye nueve datasets:

- `anthracite-org/kalo-opus-instruct-22k-no-refusal`
- `Nopm/Opus_WritingStruct`
- `Gryphe/Sonnet3.5-SlimOrcaDedupCleaned`
- `Gryphe/Sonnet3.5-Charcard-Roleplay`
- `Gryphe/ChatGPT-4o-Writing-Prompts`
- `Epiculous/Synthstruct-Gens-v1.1-Filtered-n-Cleaned`
- `Epiculous/SynthRP-Gens-v1.1-Filtered-n-Cleaned`
- `nothingiisreal/Reddit-Dirty-And-WritingPrompts`
- `allura-org/Celeste-1.x-data-mixture`

Esta composicion indica un enfoque claro hacia instrucciones generales, escritura creativa, roleplay y generacion de ficcion en ingles. No se especifica el numero de tokens de entrenamiento, si hubo RLHF/DPO ni detalles del procedimiento de ajuste. La cuantizacion la realiza mradermacher con herramientas de conversion a GGUF y cuantizacion estatica (cuantizacion de tensores de salida, `output_tensor_quantised: 1`, `quantize_version: 2`), sin pesos imatrix en este repositorio; las versiones ponderadas/imatrix estan en un repositorio i1-GGUF separado.

## Capacidades

- Generacion de texto en ingles con estilistica conversacional y creativa.
- Escritura creativa: ficcion, narrativa, prompts de escritura y roleplay.
- Conversaciones multi-turno (etiquetado como `conversational`).
- Instrucciones generales derivadas de mezclas tipo SlimOrca y Synthstruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en llama.cpp y otros motores compatibles con GGUF.
- No se dispone de informacion sobre tool calling, vision, audio ni razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Escritura de ficcion y narrativa en ingles: el modelo se ha ajustado con prompts de escritura y datos de ilustracion creativa, por lo que resulta adecuado para generar relatos, dialogos y estructuras narrativas.
- Roleplay y personajes conversacionales: la presencia de datasets como CharCard-Roleplay y SynthRP lo hace adecuado para chatbots de personaje en aplicaciones de entretenimiento.
- Asistentes conversacionales generales en ingles: mezclas tipo SlimOrca y Synthstruct aportan capacidad de instrucciones generales en un contexto de chat.
- Generacion de contenido creativo de forma local: las cuantizaciones Q4_K_M (20,0 GB) y Q5_K_M (23,4 GB) permiten desplegar el modelo en equipos con GPU de consumo o estaciones de trabajo sin acceso a la nube.
- Experimentacion en investigacion: disponer de multiples niveles de cuantizacion facilita estudios de degradacion de calidad (perplejidad frente a tamano) y evaluacion de memoria.
- Prototipado de productos con licencia permisiva: Apache 2.0 permite integrar el modelo en aplicaciones comerciales con cuantizaciones de 18-20 GB, reduciendo costes frente a APIs de pago.
- Generacion de dialogos y guiones: prompts de escritura y Reddit WritingPrompts entrenan el modelo para producir dialogos y premisas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): desde ~12,4 GB en Q2_K hasta ~34,9 GB en Q8_0.
- Recomendadas para pureza: Q8_0 (34,9 GB) en A100 40GB o H100; Q6_K (27,0 GB) y Q5_K_M (23,4 GB) en RTX 3090/4090 24GB con margen limitado para contexto.
- En GPU de consumo: Q4_K_M (20,0 GB) y Q4_K_S (18,9 GB) caben en RTX 3090/4090 24GB; Q3_K_M (16,0 GB) y Q2_K (12,4 GB) permiten ejecucion parcial con tamaños de contexto reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion (que requieren normalmente safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion del autor: Q4_K_S y Q4_K_M etiquetados como "fast, recommended"; Q8_0 como "fast, best quality"; Q6_K como "very good quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVA-Qwen2.5-32B-v0.0-GGUF (este) | 32,76B | No disponible | Benchmarks no disponibles | Apache 2.0 | GGUF, multiples cuantizaciones |
| EVA-Qwen2.5-32B-v0.0 (base) | 32,76B | No disponible | Benchmarks no disponibles | Apache 2.0 | Safetensors/transformers |
| Qwen2.5-32B original | ~32B | No disponible | No disponible en esta fuente | Apache 2.0 | Safetensors, GGUF (terceros) |
| EVA-Qwen2.5-32B-v0.0-i1-GGUF | 32,76B | No disponible | No disponible | Apache 2.0 | Cuantizaciones imatrix |

La comparativa cuantitativa con modelos similares no esta disponible en la informacion proporcionada; los repositorios i1-GGUF y EVA-Qwen2.5-32B-v0.0 base se listan como alternativas directas.

## Limitaciones y advertencias

- Entrenado y declarado unicamente en ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- No hay benchmarks publicados, por lo que la calidad relativa frente al modelo base Qwen2.5-32B o frente al original EVA-Qwen2.5-32B-v0.0 no se puede verificar numericamente.
- Las cuantizaciones bajas (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L) pueden degradar la coherencia; el propio autor indica "lower quality" para Q3_K_M.
- Los cuantizados estaticos pueden ofrecer peor calidad por tamano que las versiones imatrix; consultar el repo i1-GGUF para produccion.
- Riesgo de alucinacion y sesgos propio de modelos de 32B en datos de roleplay/Reddit; la mezcla `Reddit-Dirty-And-WritingPrompts` puede introducir contenido inapropiado o de baja calidad.
- La licencia Apache 2.0 es permisiva, pero el uso comercial debe evaluar el contenido generado con fines sensibles (roleplay, escritura creativa).
- Tamaño del repositorio: 224,0 GB, con multiples archivos; revisar espacio en disco antes de descargar.
- El uso de cuantizaciones Q4 y superiores con contexto largo puede exceder la VRAM de GPUs de 24GB dependiendo de la longitud de contexto efectiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EVA-Qwen2.5-32B-v0.0-GGUF
- Repositorio imatrix (recomendado para calidad superior): https://huggingface.co/mradermacher/EVA-Qwen2.5-32B-v0.0-i1-GGUF
- Modelo base: https://huggingface.co/EVA-UNIT-01/EVA-Qwen2.5-32B-v0.0
- Pagina del modelo del autor: https://hf.tst.eu/model#EVA-Qwen2.5-32B-v0.0-GGUF
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
