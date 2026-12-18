# merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR-GGUF es la version cuantizada en formato GGUF del modelo Kıvılcım-Bilge-9B-Instruct-TR, un modelo de lenguaje de 9.031.693.312 parametros especializado en turco y orientado a instrucciones y conversacion. Lo publica el usuario de Hugging Face merterbak como trabajo comunitario independiente, derivado del modelo base Bilge-9B-Base desarrollado por TÜBİTAK BİLGEM (Turquia). El modelo original esta afinado para instrucciones y este repositorio distribuye conversiones a GGUF para su ejecucion local con llama.cpp, LM Studio y Ollama.

El repositorio ofrece cinco niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) con tamanos que van de 5,5 GB a 18,1 GB, lo que permite desplegar el modelo en GPU de consumo con cuantizaciones bajas o en hardware mas potente con Q8_0 o BF16. La relevancia actual radica en que cubre un nicho poco atendido: modelos de 9B con buen soporte del turco, ejecutables localmente sin depender de servicios en la nube, y con una licencia comunitaria especifica (bilge-community-1.0) que conviene revisar antes de uso comercial.

El modelo se distribuye bajo la licencia Bilge Community License 1.0, con 8.228 descargas y 4 likes en el momento de la consulta, y esta etiquetado como compatible con endpoints y con el pipeline de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Bilge-9B-Base; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 8192`, pero no se confirma como contexto maximo oficial) |
| Tipos de cuantizacion | Q4_K_M (5,5 GB), Q5_K_M (6,4 GB), Q6_K (7,4 GB), Q8_0 (9,6 GB), BF16 (18,1 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (pre-tokenizer `llama-bpe`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, atencion, normalizacion, etc.). Se sabe que Kıvılcım-Bilge-9B-Instruct-TR es un modelo afinado para instrucciones derivado de Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, y que esta version GGUF es una conversion del modelo Instruct original realizada con llama.cpp. El repositorio GGUF no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; para esos datos el autor remite a la pagina del modelo base.

Como innovacion tecnica destacable en este repositorio, los archivos se publican con el ajuste de pre-tokenizer `llama-bpe` para garantizar compatibilidad con versiones actuales de LM Studio, Ollama y llama.cpp. Ademas, el autor advierte de un detalle practico importante: en LM Studio debe desactivarse el Repeat Penalty o fijarse a 1.0, ya que el valor por defecto de 1.1 degrada respuestas de tablas, JSON, codigo y matematicas; llama.cpp y Ollama aplican los ajustes correctos desde el archivo.

## Capacidades

- Generacion de texto en turco orientada a instrucciones y conversacion multi-turno.
- Soporte de chat conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generacion de tablas, JSON, codigo y contenido matematico, segun las advertencias del autor sobre ajustes de generacion.
- Ejecucion local mediante llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco de forma local, lo que resulta adecuado para entornos con requisitos de privacidad de datos o sin acceso a APIs externas.
- Generacion de codigo y JSON en pipelines internos: con `temperature=0.6`, `top_p=0.9` y `repeat_penalty=1.0`, el modelo produce salidas estructuradas; util para tareas de extraccion de datos o generacion de configuraciones en turco.
- Asistente de documentacion tecnica en turco: redaccion y resumen de documentacion, con ejecucion en estacion de trabajo mediante Ollama o LM Studio.
- Prototipado de chatbots en entornos educativos o de investigacion: al ser un modelo de 9B cuantizado a Q4_K_M (5,5 GB), cabe en GPU de consumo y permite experimentar con fine-tuning o evaluacion sin infraestructura dedicada.
- Procesamiento de texto turco en entornos aislados (air-gapped): la distribucion GGUF permite desplegar el modelo en maquinas sin conexion a internet, algo relevante en administraciones publicas o sectores regulados.
- Evaluacion comparativa de modelos turcos: util como referencia de linea base para comparar calidad en turco frente a modelos multilingues mas grandes, gracias a sus cinco niveles de cuantizacion que permiten medir el impacto de la precision en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con Q4_K_M, 7-8 GB con Q5_K_M, 8-9 GB con Q6_K, 10-11 GB con Q8_0 y 19-20 GB con BF16 (estimacion a partir del tamano de archivo mas overhead de contexto; no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, Q4_K_M y Q5_K_M son aptos para GPU de consumo de 8-12 GB, Q8_0 para GPU de 12-16 GB y BF16 para GPU de 24 GB o superiores.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M a Q8_0 en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server -hf merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M --jinja -c 8192`), Ollama (`ollama run hf.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M`) y LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoria (9B, instrucciones, ejecucion local en GGUF) con otros modelos de 9B cuantizables, pero no hay datos de benchmarks que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible | bilge-community-1.0 | GGUF en Hugging Face |
| Alternativas de 9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como todo modelo de 9B, cabe esperar alucinaciones en tareas factuales, pero no hay evaluacion publicada.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al turco (idioma `tr`); no se garantiza un rendimiento adecuado en otros idiomas. La longitud de contexto maxima no esta confirmada.
- Restricciones de licencia: se distribuye bajo Bilge Community License 1.0 (`bilge-community-1.0`), una licencia "other" con terminos propios; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial.
- El modelo es un trabajo comunitario independiente y no esta afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM, segun indica el propio autor.
- Ajuste critico en LM Studio: desactivar Repeat Penalty o fijarlo a 1.0; el valor por defecto de 1.1 rompe tablas, JSON, codigo y matematicas.
- El repositorio ocupa 282,4 GB en total, aunque cada archivo individual es mucho menor; conviene descargar solo la cuantizacion necesaria.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF
- Modelo base (Instruct): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
