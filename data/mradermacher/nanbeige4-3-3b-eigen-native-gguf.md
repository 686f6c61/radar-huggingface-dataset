# mradermacher/Nanbeige4.3-3B-Eigen-Native-GGUF

## Resumen

Nanbeige4.3-3B-Eigen-Native-GGUF es la version cuantizada en formato GGUF del modelo JoaoZaokk/Nanbeige4.3-3B-Eigen-Native, un modelo de lenguaje de aproximadamente 3.000 millones de parametros derivado de la familia Nanbeige 4.3 y ajustado mediante tecnicas de razonamiento y transferencia nativa. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF listas para usar con llama.cpp, Ollama y otros runners locales.

El modelo esta orientado a tareas conversacionales y de razonamiento, con soporte para ingles y chino, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos. Su tamano compacto (3B) lo hace adecuado para inferencia en GPU de consumo, portatiles con GPU dedicada o incluso CPU con cuantizaciones agresivas.

La relevancia actual radica en la combinacion de un modelo pequeno, licencia permisiva y una bateria completa de cuantizaciones GGUF (desde Q2_K de 1,9 GB hasta f16 de 8,4 GB), lo que permite desplegarlo en entornos con recursos muy limitados sin renunciar a un modelo afinado para razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nanbeige 4.3, detalles no disponibles) |
| Parametros totales | ~3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer de la familia Nanbeige 4.3 con aproximadamente 3.000 millones de parametros. Los tags de la model card indican que el modelo base ha sido sometido a tecnicas de ajuste orientadas a razonamiento, incluyendo LoRA y GRPO (Group Relative Policy Optimization), ademas de un mecanismo denominado "native-transfer" o "cassandra" que sugiere una transferencia de capacidades desde un modelo mayor o desde un proceso de destilacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La cuantizacion GGUF realizada por mradermacher es estatica (no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion), lo que implica que las versiones Q4_K_M y superiores son las recomendadas para mantener calidad, mientras que las cuantizaciones por debajo de Q3 pueden degradar notablemente el rendimiento en tareas de razonamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento explicito, segun los tags `reasoning` y la naturaleza del ajuste con GRPO; la model card no detalla si emplea etiquetas think.
- Ajuste fino mediante LoRA y GRPO, lo que sugiere capacidad para seguir instrucciones y resolver problemas de varios pasos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita, aunque el tag `reasoning` apunta a cierta capacidad.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local en ingles o chino: el modelo puede ejecutarse en un portatil con GPU de 6-8 GB usando Q4_K_M (2,7 GB) o Q5_K_M (3,1 GB), ofreciendo respuestas en tiempo real sin depender de la nube.
- Razonamiento en entornos con recursos limitados: gracias a su tamano de 3B y a las cuantizaciones Q4/Q5, puede desplegarse en Raspberry Pi 5, mini-PC con CPU moderna o GPUs integradas para tareas de clasificacion, resumen y respuesta a preguntas.
- Generacion de codigo asistida en IDE local: con Q4_K_M o Q5_K_M se puede integrar en extensiones tipo Continue o llama.cpp server para autocompletado y explicacion de codigo en ingles.
- Prototipado rapido de agentes: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado para experimentar con pipelines de agentes y razonamiento multi-paso antes de escalar a modelos mayores.
- Filtrado y moderacion de contenido en chino e ingles: su ventana de contexto (no disponible) y su capacidad conversacional permiten clasificar y reescribir textos en pipelines de moderacion.
- Educacion y tutoria automatizada: el ajuste con GRPO orientado a razonamiento lo hace util para explicar conceptos paso a paso en ingles o chino, con la ventaja de poder ejecutarse offline en aulas o entornos sin conectividad.
- Traduccion asistida ingles-chino en documentos tecnicos: aunque no es un modelo dedicado a traduccion, su soporte bilingue permite tareas de traduccion y resumen en pipelines de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~1,9 GB; Q3_K_M ~2,3 GB; IQ4_XS ~2,5 GB; Q4_K_M ~2,7 GB; Q5_K_M ~3,1 GB; Q6_K ~3,5 GB; Q8_0 ~4,5 GB; f16 ~8,4 GB.
- Con overhead de contexto y KV cache, anadir aproximadamente 0,5-1,5 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090) puede ejecutar Q4_K_M o Q5_K_M con holgura. En GPU de datacenter (A100, H100) el modelo queda muy sobredimensionado en VRAM pero ofrece latencias muy bajas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas usando Q4_K_M; en GPUs de 4 GB es posible con Q3_K_S o Q2_K, con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; tambien es compatible con endpoints (tag `endpoints_compatible`). No se indica soporte nativo en vLLM o TGI para GGUF, aunque vLLM puede servir el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Eigen-Native-GGUF | ~3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas Q2_K a f16 |
| Qwen2.5-3B-Instruct | 3,1B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Multilingue amplio, muy extendido |
| Llama 3.2 3B Instruct | 3,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Ingles principalmente, licencia no Apache |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Buen rendimiento en razonamiento y codigo |

La comparativa con Qwen2.5-3B y Llama 3.2 3B es la mas directa por tamano; Nanbeige4.3-3B-Eigen-Native destaca por su licencia Apache 2.0 y su enfoque en razonamiento via GRPO, aunque carece de benchmarks publicados que permitan verificar su rendimiento frente a estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos hacia esos idiomas.
- Riesgo de alucinacion: como todo modelo de 3B, el riesgo es elevado en tareas factuales y de razonamiento complejo; conviene validar salidas en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a ingles y chino, sin garantia en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base podria tener condiciones adicionales no reflejadas en esta ficha.
- Cuantizaciones estaticas: no hay versiones ponderadas/imatrix, por lo que las cuantizaciones Q2_K y Q3_K pueden degradar significativamente el razonamiento; se recomienda Q4_K_M o superior para tareas que requieran precision.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del mismo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria; conviene evaluarlo en el caso de uso concreto antes de adoptarlo en produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad sin pruebas.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Eigen-Native-GGUF
- Modelo base: https://huggingface.co/JoaoZaokk/Nanbeige4.3-3B-Eigen-Native
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#Nanbeige4.3-3B-Eigen-Native-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
