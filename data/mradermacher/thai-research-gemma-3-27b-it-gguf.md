# mradermacher/thai-research-gemma-3-27b-it-GGUF

## Resumen

Esta ficha describe la coleccion de cuantizaciones GGUF publicada por mradermacher del modelo nectec/thai-research-gemma-3-27b-it, un ajuste fino de Gemma 3 de 27.000 millones de parametros desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia) y orientado a tareas de investigacion en tailandes e ingles. El modelo base es un transformer denso de 28.418.976.512 parametros, con licencia Gemma y soporte para los idiomas tailandes (th) e ingles (en).

El valor practico de este repositorio no reside en el modelo en si, sino en su empaquetado: mradermacher ofrece cuantizaciones estaticas en formato GGUF desde Q2_K (11,1 GB) hasta Q8_0 (30,3 GB), ademas de dos ficheros mmproj (Q8_0 y f16) para el componente multimodal. Esto permite ejecutar un modelo de 27B en GPUs de consumo mediante llama.cpp, Ollama o LM Studio, algo inviable con los pesos en precision completa.

El repositorio tiene 383 descargas y 0 likes en el momento de la consulta, y un tamano total de 197,3 GB (suma de todas las variantes). Es relevante para desarrolladores que necesiten un modelo con buen dominio del tailandes y capacidad multimodal (los ficheros mmproj confirman soporte de vision) sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Gemma 3) |
| Parametros totales | 28.418.976.512 (28,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16; variantes i1 (imatrix) en repo separado |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo subyacente, nectec/thai-research-gemma-3-27b-it, es un ajuste fino de Gemma 3 de 27B. Gemma 3 es una familia de transformers densos de Google con atencion por ventanas deslizantes y atencion global intercalada, entrenada con un pipeline que incluye preentrenamiento masivo, ajuste supervisado y optimizacion por preferencias. El ajuste de NECTEC anade datos y objetivos especificos para tailandes, manteniendo capacidades en ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste, la composicion exacta del dataset ni si se aplico RLHF/DPO especifico en la fase de NECTEC. Los ficheros mmproj incluidos en el repositorio confirman que el modelo conserva el componente de vision de Gemma 3, aunque el autor no documenta si el ajuste fino modifica el proyector multimodal. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y se ofrece un repositorio paralelo con cuantizaciones ponderadas/imatrix (i1-GGUF) de mayor calidad por bit.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles (etiqueta conversational).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct de Gemma 3.
- Capacidad multimodal (vision) gracias a los ficheros mmproj incluidos.
- Soporte de conversaciones multi-turno.
- Capacidades de codigo y matematicas heredadas del modelo base, aunque no documentadas especificamente para el ajuste tailandes.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers/llama.cpp.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con la fluidez de un ajuste especifico, desplegado con llama.cpp u Ollama en un servidor con una GPU de 24 GB usando Q4_K_M (17,4 GB).
- Traduccion y localizacion tailandes-ingles: util para equipos que necesitan traducir documentacion tecnica o contenidos de producto entre ambos idiomas, aprovechando el entrenamiento bilingue del ajuste.
- Procesamiento de documentos con imagenes: los ficheros mmproj permiten extraer texto de capturas, formularios o documentos escaneados en tailandes y responder preguntas sobre ellos.
- Asistentes de investigacion en tailandes: NECTEC orienta el modelo a investigacion; puede usarse para resumir articulos, generar borradores y responder consultas tecnicas en tailandes.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q3_K_S (12,9 GB) o IQ4_XS (15,7 GB) permiten ejecutar el modelo en GPUs de consumo de 16 GB, algo imposible con los pesos completos.
- Chatbot integrado en aplicaciones moviles o de escritorio: la compatibilidad con endpoints y GGUF facilita integrarlo en backends ligeros sin infraestructura de servidor dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion mas imatrix, ideal para medir el impacto de la cuantizacion en calidad y latencia en un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11 GB, Q3_K_S ~13 GB, IQ4_XS ~16 GB, Q4_K_M ~17,5 GB, Q5_K_M ~20,5 GB, Q6_K ~23,5 GB, Q8_0 ~30,5 GB.
- GPU recomendadas: Q4_K_M cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB); Q8_0 requiere A100 40 GB, H100 o dos GPUs de 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferior; en GPUs de 16 GB con Q3_K_S o IQ4_XS; en GPUs de 12 GB solo con Q2_K y contexto muy reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; el modelo base tambien es compatible con transformers y vLLM si se usan los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thai-research-gemma-3-27b-it (este) | 28,4B | no disponible | th, en | gemma | GGUF (11 variantes) + base |
| Gemma 3 27B IT | 27B | no disponible | multilingue | gemma | GGUF, safetensors |
| Qwen2.5 32B Instruct | 32,5B | no disponible | multilingue | Apache 2.0 | GGUF, safetensors |
| Typhoon 2 (SCB 10X) | ~8B-70B segun version | no disponible | th, en | depende de version | GGUF, safetensors |

El modelo se distingue por su especializacion en tailandes frente a Gemma 3 27B IT generico, y por una licencia Gemma mas restrictiva que la Apache 2.0 de Qwen2.5. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Licencia Gemma: impone restricciones de uso comercial y requiere aceptar los terminos de Google; revisar antes de desplegar en produccion.
- Riesgo de alucinacion: como todo LLM de 27B, puede generar contenido plausible pero incorrecto, especialmente en dominios tecnicos especializados.
- Cobertura idiomatica limitada a tailandes e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio autor; Q4_K_M se marca como recomendada por equilibrio calidad/tamano.
- El ajuste fino de NECTEC no documenta datos de entrenamiento ni evaluaciones, lo que dificulta estimar su robustez en dominios concretos.
- El repositorio tiene muy poca traccion (383 descargas, 0 likes); no hay evidencia comunitaria de calidad en produccion.
- El tamano del repo (197,3 GB) implica descargas largas si se quieren comparar varias cuantizaciones.
- No se documenta soporte de tool calling ni agentes, por lo que no debe asumirse en pipelines que lo requieran.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/thai-research-gemma-3-27b-it-GGUF
- Modelo base: https://huggingface.co/nectec/thai-research-gemma-3-27b-it
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/thai-research-gemma-3-27b-it-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#thai-research-gemma-3-27b-it-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
