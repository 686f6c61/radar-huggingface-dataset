# mradermacher/Zawali-1-7B-GGUF

## Resumen

Zawali-1-7B-GGUF es la version cuantizada en formato GGUF del modelo Zawali-1-7B, un modelo de lenguaje de 7B de parametros orientado al arabe, el darija argelino (arq), el frances y el ingles, con especial enfasis en el ambito medico y en el abandono del tabaquismo. El modelo original lo desarrolla The-Overfitter y esta cuantizacion la produce mradermacher, que publica una bateria estandar de cuantizaciones estaticas (Q2_K a f16) para su uso en entornos de inferencia local con llama.cpp y derivados.

El modelo se presenta como un merge de modelos de la familia Jais (Jais-3, K2 Horizon), con soporte declarado de tool use y orientado a investigacion. Su relevancia principal radica en cubrir un nicho poco atendido: el arabe dialectal argelino y el arabizi en tareas conversacionales y medicas, algo que la mayoria de modelos multilingues generalistas no cubren con calidad. La licencia es research-use-only, lo que restringe su uso comercial.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador solo documenta el proceso de cuantizacion y los ficheros GGUF, no las caracteristicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Jais; detalles no disponibles) |
| Parametros totales | 8.999.178.240 (aprox. 9B segun metadatos del Hub; el nombre indica 7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | arabe (ar), darija argelino (arq), frances (fr), ingles (en) |
| Licencia | research-use-only (other) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Los metadatos indican que deriva de la familia Jais (etiquetas jais, jais-3, k2_horizon) y que es un model-merge, es decir, una fusion de pesos de modelos existentes, no un entrenamiento desde cero. El recuento de parametros en metadatos del Hub es de 8.999.178.240, ligeramente superior a los 7B que sugiere el nombre, lo que puede deberse a embeddings multilingues ampliados o a la fusion de cabezas.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador no incluye esta informacion, y no se ha accedido a la model card del modelo base The-Overfitter/Zawali-1-7B en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en arabe, darija argelino, frances e ingles.
- Soporte declarado de tool use / function calling (etiqueta tool-use).
- Capacidades medicas orientadas al abandono del tabaquismo (smoking-cessation, medical).
- Manejo de arabizi (escritura arabe con caracteres latinos y numeros).
- Razonamiento multi-turno en contexto conversacional.
- Capacidad de fusion de modelos (model-merge) como origen, no como capacidad de inferencia.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Atencion al paciente en darija argelino: el modelo puede mantener conversaciones multi-turno en dialecto argelino y arabizi, un nicho que los modelos generalistas rara vez cubren, adecuado para triaje inicial o informacion sanitaria en contextos magrebies.
- Programas de abandono del tabaquismo: el modelo esta etiquetado especificamente para smoking-cessation, por lo que puede usarse como asistente conversacional de apoyo conductual en arabe y frances, con seguimiento de objetivos y refuerzo de pautas.
- Traduccion y normalizacion arabe-darija-frances: util para preprocesar texto dialectal en pipelines de datos o para generar respuestas bilingues en aplicaciones de servicios publicos.
- Asistentes con tool calling en entornos de investigacion: la etiqueta tool-use indica soporte de llamadas a funciones, util para prototipos de agentes que consultan APIs medicas o de agenda.
- Investigacion linguistica sobre dialectos arabes: como modelo abierto con licencia de investigacion, sirve para estudiar el rendimiento en arabe dialectal y arabizi frente a arabe estandar.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (5,5 GB) y Q4_K_M (5,7 GB) permiten ejecutar el modelo en GPU de consumo o incluso CPU con llama.cpp, util para prototipado sin infraestructura cloud.
- Generacion de material educativo sanitario en frances y arabe: redaccion de folletos o respuestas frecuentes en contextos de salud publica en Argelia o comunidades magrebies en Francia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye evaluaciones (MMLU, HumanEval, GSM8K ni especificos de arabe como ArabicMMLU o AraBench), y no se ha proporcionado la model card del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,9 GB; Q3_K_S ~4,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,7 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,7 GB; f16 ~18,1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca throughput alto o f16.
- Cabe en GPU de consumo: si, con Q4_K_S/Q4_K_M en tarjetas de 8 GB o superiores; Q2_K/Q3_K en tarjetas de 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas clave | Licencia | Formato |
|---|---|---|---|---|---|
| Zawali-1-7B-GGUF | ~9B (metadatos) | no disponible | ar, arq, fr, en | research-use-only | GGUF |
| Jais-3 (familia) | no disponible | no disponible | ar, en | no disponible | no disponible |
| K2 Horizon | no disponible | no disponible | ar, en | no disponible | no disponible |
| Modelos multilingues generalistas 7B | ~7B | 8K-128K tipico | multilingue | variable | safetensors, GGUF |

La comparativa cuantitativa no esta disponible porque no se han proporcionado especificaciones de los modelos de la familia Jais ni de alternativas concretas. La principal diferencia de Zawali es su cobertura declarada de darija argelino y arabizi, junto con su enfoque medico, frente a modelos multilingues generalistas que rara vez incluyen dialectos magrebies.

## Limitaciones y advertencias

- Licencia research-use-only: no permite uso comercial sin autorizacion expresa; revisar los terminos del modelo base The-Overfitter/Zawali-1-7B.
- Riesgo de alucinacion en contenido medico: el modelo esta orientado a salud y abandono del tabaquismo, por lo que cualquier salida debe validarse por profesionales antes de uso real.
- Contexto maximo no documentado: no se conoce la ventana de contexto, lo que limita el diseno de aplicaciones multi-turno largas.
- Cobertura linguistica limitada a ar, arq, fr y en; no se garantiza calidad en otros dialectos arabes (egipcio, levantino, marroqui) ni en arabe estandar formal.
- Modelo merge: la fusion de pesos puede introducir degradaciones dificiles de diagnosticar sin evaluaciones publicadas.
- Sin benchmarks: no hay evidencia publicada de rendimiento frente a alternativas, lo que complica la seleccion para produccion.
- Cuantizaciones bajas (Q2_K, Q3_K_S) con perdida de calidad notable; para uso serio se recomienda Q4_K_M o superior.
- El cuantizador indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.
- Repositorio de 81,5 GB: incluye todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Zawali-1-7B-GGUF
- Modelo base: https://huggingface.co/The-Overfitter/Zawali-1-7B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Zawali-1-7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
