# mradermacher/Genave-2B-GGUF

## Resumen

Genave-2B-GGUF es la version cuantizada en formato GGUF del modelo Genave-2B, desarrollado originalmente por mzakersh y publicado en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 2.610 millones de parametros (2,614.341.888 segun los pesos en safetensors) especializado en persa (farsi) y orientado a tareas de edicion de texto y conversacion. La cuantizacion la ha realizado mradermacher, un colaborador habitual de la comunidad que publica versiones GGUF de modelos abiertos para facilitar su despliegue en hardware de consumo.

El modelo se construye sobre la licencia Gemma, lo que sugiere que parte de una arquitectura de la familia Gemma de Google y hereda sus restricciones de uso. El identificador de idioma es exclusivamente `fa` (persa), y el dataset de referencia es Farsi-Sare, de mzakersh, lo que indica un ajuste fino centrado en la calidad del texto en farsi. Su tamano compacto (2B) lo hace adecuado para inferencia local y entornos con recursos limitados.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo especializado en persa en equipos de consumo mediante llama.cpp u Ollama, con cuantizaciones que van desde 1,3 GB (Q2_K) hasta 5,3 GB (f16). Es, por tanto, una opcion util para desarrolladores que necesiten procesamiento de texto en farsi sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma, segun licencia y model card) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | persa (fa) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna mas alla de la herencia de la licencia Gemma y la etiqueta `transformers`. Por el identificador del modelo base (mzakersh/Genave-2B) y la licencia, cabe inferir una arquitectura transformer decoder-only de la familia Gemma, pero no se proporcionan datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la unica informacion disponible es el dataset Farsi-Sare (mzakersh/Farsi-Sare) y la orientacion a edicion de texto en persa. No se especifican el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales. Toda esta informacion debe considerarse no disponible en la documentacion consultada.

## Capacidades

- Generacion de texto en persa (farsi), con especial enfasis en tareas de edicion y refinamiento de texto.
- Edicion de texto: el tag `text-editing` y el dataset Farsi-Sare sugieren capacidad para reescribir, corregir o mejorar fragmentos en farsi.
- Conversacion multi-turno: el tag `conversational` indica uso previsto en dialogos.
- Capacidades multilingues: limitadas al persa segun el campo `language: fa`; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Edicion y correccion de textos en persa: el modelo puede recibir un fragmento en farsi y devolver una version refinada, aprovechando su ajuste sobre Farsi-Sare para tareas de estilo y correccion.
- Asistentes conversacionales en persa: su naturaleza conversacional permite integrarlo en chatbots de atencion al cliente para usuarios iranies o persohablantes, con inferencia local gracias a las cuantizaciones GGUF.
- Preprocesamiento de corpus en farsi: util para normalizar, reescribir o limpiar grandes volumenes de texto en persa antes de tareas de analisis o entrenamiento de otros modelos.
- Generacion de contenido editorial en farsi: redaccion de borradores, resumenes o parrafos que luego un editor humano revisa, en entornos con GPU de consumo.
- Despliegue en dispositivos con recursos limitados: con cuantizaciones Q4_K_S (1,7 GB) o Q2_K (1,3 GB) puede ejecutarse en portatiles o mini-PC sin GPU dedicada mediante llama.cpp.
- Prototipado rapido de aplicaciones NLP en persa: al ser un modelo de 2B, permite iterar rapidamente en local antes de escalar a modelos mayores o a la nube.
- Investigacion sobre modelos de bajo parametraje en lenguas de bajos recursos: sirve como referencia para estudiar el rendimiento de un 2B especializado en farsi frente a modelos multilingues genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,3 GB
  - Q4_K_S / Q4_K_M: ~1,7-1,8 GB
  - Q6_K: ~2,3 GB
  - Q8_0: ~2,9 GB
  - f16: ~5,3 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. El modelo es lo bastante pequeno para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4 GB o mas de VRAM; tambien en CPU mediante llama.cpp con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base sin cuantizar y con otras cuantizaciones del mismo autor, pero no con alternativas de la misma categoria en farsi.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Genave-2B-GGUF (este) | ~2,61 B | no disponible | gemma | GGUF | Hugging Face |
| mzakersh/Genave-2B (base) | ~2,61 B | no disponible | gemma | safetensors | Hugging Face |
| Alternativas en farsi | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus en persa, puede reflejar sesgos culturales o linguisticos de dicho corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al persa (`fa`); su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente. La longitud de contexto no se especifica.
- Restricciones de licencia: la licencia `gemma` impone los terminos de uso de Google para modelos Gemma, que incluyen restricciones de uso comercial y obligaciones de atribucion. Es imprescindible revisar la licencia Gemma antes de un despliegue en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. No hay benchmarks publicados ni documentacion sobre estabilidad, por lo que no se recomienda su uso en produccion sin una evaluacion propia previa.
- El modelo cuantizado es una derivacion estatica; el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion, lo que puede afectar ligeramente a la calidad frente a variantes ponderadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Genave-2B-GGUF
- Modelo base: https://huggingface.co/mzakersh/Genave-2B
- Dataset Farsi-Sare: https://huggingface.co/datasets/mzakersh/Farsi-Sare
- Pagina de descargas del autor: https://hf.tst.eu/model#Genave-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
