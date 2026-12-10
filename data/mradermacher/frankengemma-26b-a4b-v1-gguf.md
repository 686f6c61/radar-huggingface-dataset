# mradermacher/FrankenGemma-26B-A4B-v1-GGUF

## Resumen

FrankenGemma-26B-A4B-v1 es un modelo de lenguaje derivado de la familia Gemma, publicado por EldritchLabs y distribuido en formato GGUF por mradermacher. Se trata de una fusión (merge) de modelos Gemma realizada con mergekit en su variante experimental, orientada especificamente a la generacion creativa de ficcion, el roleplay y la escritura narrativa vivida. El sufijo "A4B" indica que la arquitectura es de tipo mezcla de expertos (MoE) con aproximadamente 4 mil millones de parametros activos por token sobre un total de unos 26 mil millones.

El modelo esta afinado en la practica para generos como terror, romance, ciencia ficcion, suspense y narrativa oscura, e incluye etiquetas que indican que es "uncensored" y tolerante con lenguaje soez, lo que lo posiciona en el nicho de la generacion literaria sin restricciones editoriales fuertes. Su licencia Apache 2.0 facilita el uso comercial, aunque el modelo base y el proceso de merge condicionan las garantias reales.

La relevancia actual de esta ficha radica en que ofrece una via practica de ejecutar un modelo de ~26B con activacion de ~4B en hardware de consumo mediante cuantizacion GGUF, con una ventana de contexto heredada de la familia Gemma. No obstante, la informacion publica disponible en la model card es muy limitada: no se detallan datos de entrenamiento, benchmarks ni longitud de contexto explicita, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma; fusion via mergekit (mergekit-exp) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y F16 en el repo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es una fusion de modelos de la familia Gemma construida con mergekit en su variante experimental, lo que produce una arquitectura MoE con aproximadamente 26B parametros totales y unos 4B activos por token. La etiqueta "dense" en el repo convive con "moe" y "moe_della", lo que sugiere que el merge combina componentes densos y expertos; la model card no aclara el detalle exacto del proceso de mezcla ni los modelos de origen individuales mas alla de la referencia a Gemma.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El proceso de cuantizacion realizado por mradermacher emplea cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) y ofrece tambien una variante con cuantizacion ponderada/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto narrativo y creativo en ingles, con enfasis en ficcion, terror, romance, ciencia ficcion y suspense.
- Escritura vivida ("vivid writing", "vivid prosing") orientada a descripciones sensoriales y prosa elaborada.
- Roleplay y roleplaying conversacional multi-turno.
- Generacion de tramas, subtramas y continuacion de escenas ("scene continue").
- Estilo "uncensored" y tolerante con lenguaje soez y tematicas oscuras.
- Conversacion general en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Generacion de ficcion por entregas: el modelo puede continuar escenas y mantener coherencia de trama y personajes en narrativa larga, aprovechando su enfoque en "scene continue" y generacion de subtramas.
- Roleplay conversacional: adecuado para personajes con personalidad marcada y dialogos extensos, gracias a su entrenamiento orientado a roleplaying y su tolerancia a tematicas adultas.
- Escritura de terror y suspense: su especializacion en "dark writing" y horror lo hace util para generar atmosferas y tension narrativa en relatos cortos.
- Asistencia a guionistas y novelistas: borradores rapidos de capitulos, variaciones de escenas y exploracion de tramas alternativas en ingles.
- Creacion de contenido para videojuegos narrativos: generacion de dialogos y descripciones para mods o prototipos de aventuras conversacionales.
- Generacion de romance y ficcion romantica: produccion de escenas y arcos romanticos con prosa vivida.
- Prototipado de chatbots de personaje: despliegue local en GGUF para experimentar con agentes conversacionales de ficcion sin depender de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11 GB, Q4_K_M ~17 GB, Q6_K ~23 GB, Q8_0 ~28 GB (tamanos de fichero; la VRAM real requiere margen adicional para contexto y cache KV).
- GPU recomendadas: para Q4_K_M en adelante, GPU con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100). Para Q2_K y Q3 puede intentarse en GPU de 12-16 GB con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4-Q5; en GPUs de 12 GB solo con Q2_K/Q3 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el repositorio base en safetensors puede servirse con vLLM o TGI si la arquitectura MoE es compatible.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~4B activos, se espera un throughput superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FrankenGemma-26B-A4B-v1 (este) | ~26B | ~4B | no disponible | Apache 2.0 | GGUF / safetensors |
| Gemma 2 27B (referencia de familia) | 27B | denso | 8K (tipico) | Gemma license | safetensors / GGUF |
| Mixtral 8x7B (MoE comparable) | ~47B | ~13B | 32K | Apache 2.0 | safetensors / GGUF |
| Qwen2.5 32B (denso comparable) | 32B | denso | 128K | Apache 2.0 | safetensors / GGUF |

La comparativa es orientativa: no hay benchmarks publicados de FrankenGemma que permitan contrastar calidad frente a estas alternativas. Su ventaja principal es la relacion entre parametros totales y activos (~4B), que reduce el coste de inferencia frente a densos de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una fusion de Gemma y estar orientado a ficcion oscura, puede reproducir estereotipos presentes en datos de entrenamiento no verificados.
- Riesgo de alucinacion: alto en tareas factuales, ya que el modelo esta optimizado para creatividad y no para precision.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma y los componentes fusionados pueden imponer condiciones adicionales que la model card no detalla; conviene verificar la licencia del modelo base de EldritchLabs.
- Contenido "uncensored": puede generar material adulto, violento o soez; requiere moderacion en produccion.
- Proceso de merge experimental: la calidad puede ser irregular entre generos y no hay evaluacion publica que la respalde.
- Cuantizaciones bajas (Q2_K, Q3) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FrankenGemma-26B-A4B-v1-GGUF
- Modelo base: https://huggingface.co/EldritchLabs/FrankenGemma-26B-A4B-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/FrankenGemma-26B-A4B-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#FrankenGemma-26B-A4B-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
