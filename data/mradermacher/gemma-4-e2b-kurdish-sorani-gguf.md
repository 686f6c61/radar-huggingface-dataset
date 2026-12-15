# mradermacher/Gemma-4-E2B-Kurdish-Sorani-GGUF

## Resumen

Gemma-4-E2B-Kurdish-Sorani-GGUF es la version cuantizada en formato GGUF del modelo SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani, un ajuste fino del modelo Gemma 4 E2B de Google orientado al kurdo sorani (ckb, kurdo central). La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos populares listas para su uso en llama.cpp, Ollama y otros motores de inferencia local. El modelo base se entrena con un pipeline que combina continued pre-training (CPT), supervised fine-tuning (SFT) y DPO sobre el dataset SoftMaxRD/kurdish-sorani-tier-c.

El modelo cuenta con aproximadamente 4.628 millones de parametros en pesos completos y esta etiquetado como conversacional y compatible con endpoints. Su relevancia radica en cubrir un nicho linguistico poco representado: el kurdo sorani, una lengua indoeuropea hablada principalmente en el norte de Irak y el oeste de Iran. Al estar disponible en multiples cuantizaciones GGUF (desde Q2_K hasta f16), permite desplegar un asistente conversacional en kurdo sorani en hardware de consumo, algo poco habitual en modelos de codigo abierto.

La licencia Apache 2.0 del modelo base facilita su uso comercial y su integracion en productos, siempre que se respeten las condiciones de atribucion. El repositorio ocupa 49,4 GB en total debido a la multiplicidad de cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16; versiones imatrix en repo i1-GGUF |
| Idiomas soportados | ckb (kurdo sorani), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base original |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 en su variante E2B, un transformer decoder-only. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o lineal) ni si emplea tecnicas como decodificacion especulativa. El modelo base original se distribuye en formato safetensors con la libreria transformers.

El entrenamiento del modelo base SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani sigue un pipeline de tres fases: continued pre-training (CPT) para adaptar el modelo al kurdo sorani, supervised fine-tuning (SFT) para tareas conversacionales y DPO (Direct Preference Optimization) para alinear las respuestas con preferencias humanas. El dataset utilizado es SoftMaxRD/kurdish-sorani-tier-c. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros empleados. La cuantizacion GGUF se ha realizado con imatrix (matriz de importancia) para las versiones i1, lo que suele mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en kurdo sorani (ckb) e ingles.
- Razonamiento y respuesta a instrucciones en un contexto de dialogo multi-turno (etiquetado como conversational).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, lo que sugiere soporte de vision en el modelo base, aunque no se detallan las capacidades exactas.
- Compatible con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue detras de APIs compatibles con OpenAI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ckb y en segun los metadatos del modelo.

## Casos de uso

- Atencion al cliente en kurdo sorani: el modelo puede gestionar conversaciones multi-turno con usuarios que escriben en kurdo central, ofreciendo respuestas en su idioma nativo sin necesidad de traduccion intermedia. Es adecuado porque ha sido ajustado especificamente sobre kurdo sorani con SFT y DPO.
- Traduccion y localizacion de contenidos entre kurdo sorani e ingles: util para organizaciones que publican documentacion, noticias o materiales educativos en la region del Kurdistan iraqui e irani.
- Asistentes educativos para ensenanza del kurdo sorani: el modelo puede generar explicaciones, ejercicios y correcciones en kurdo, apoyando programas de alfabetizacion o aprendizaje de la lengua.
- Chatbots de servicio publico en administraciones locales: dado su licencia Apache 2.0, puede integrarse en portales de ayuntamientos o entidades que atienden a poblacion kurdo-hablante.
- Generacion de contenido en redes sociales y medios locales: redaccion de publicaciones, resumenes y respuestas en kurdo sorani para medios de comunicacion regionales.
- Procesamiento de documentos en kurdo sorani: extraccion de informacion, resumenes y clasificacion de textos en kurdo central, aprovechando la cuantizacion Q4_K_M o Q5_K_M para despliegue en servidores modestos.
- Prototipado rapido con Ollama: al estar disponible en GGUF y con etiqueta ollama, permite probar el modelo en local con un solo comando, ideal para investigadores que quieran evaluar su calidad antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,1 GB (Q2_K) y 9,4 GB (f16) para los pesos del modelo; anadir aproximadamente 0,7-1,1 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4_K_M o Q5_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas segun el presupuesto.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM usando cuantizaciones Q4 o superiores; en tarjetas con 4 GB solo caben cuantizaciones Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama presente), y cualquier motor compatible con GGUF como LM Studio o kobold.cpp; para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E2B-Kurdish-Sorani-GGUF (este) | 4.628 M | no disponible | ckb, en | Apache 2.0 | GGUF |
| Gemma 4 E2B (base original de Google) | ~2B (variante E2B) | no disponible | multilingue | Gemma Terms | safetensors, GGUF |
| SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani (modelo base) | 4.628 M | no disponible | ckb, en | Apache 2.0 | safetensors |
| Otros modelos ajustados a kurdo sorani | no disponible | no disponible | ckb | variable | variable |

La comparativa se limita a las variantes del mismo modelo, ya que no se dispone de informacion sobre otros modelos ajustados a kurdo sorani en la informacion proporcionada. La principal diferencia frente al modelo base es el formato GGUF y la disponibilidad de cuantizaciones para inferencia local; frente al Gemma 4 E2B original, el ajuste fino aporta cobertura del kurdo sorani a costa de un posible deterioro en otros idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo original, que no se detallan.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de ~2B-4,6B parametros; especialmente en kurdo sorani, donde los datos de entrenamiento son mas escasos que en ingles.
- Limitaciones de contexto o idioma: solo se declaran ckb y en como idiomas soportados; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no se especifica, por lo que no se puede asumir una ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; sin embargo, el modelo base de Google (Gemma) puede tener terminos adicionales que conviene revisar antes de uso comercial.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion. La falta de benchmarks publicados impide validar el rendimiento real frente a alternativas. El modelo esta etiquetado como conversacional pero no se detallan capacidades de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Gemma-4-E2B-Kurdish-Sorani-GGUF
- Modelo base: https://huggingface.co/SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani
- Version imatrix: https://huggingface.co/mradermacher/Gemma-4-E2B-Kurdish-Sorani-i1-GGUF
- Pagina de vista general de cuantizaciones: https://hf.tst.eu/model#Gemma-4-E2B-Kurdish-Sorani-GGUF
- Repositorio de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
