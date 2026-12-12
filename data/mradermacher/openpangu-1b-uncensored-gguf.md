# mradermacher/OpenPangu-1B-Uncensored-GGUF

## Resumen

OpenPangu-1B-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenPangu-1B-Uncensored, un modelo denso de aproximadamente 1.155 millones de parametros (1,16 B) publicado originalmente por el usuario SakitsunaAI en Hugging Face. La version que nos ocupa la ha generado mradermacher, un conocido cuantizador de la comunidad, que ofrece el modelo en multiples niveles de cuantizacion para su uso con llama.cpp y herramientas compatibles. El modelo se presenta como una variante "uncensored", "decensored" y "abliterated" de la familia OpenPangu, lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir el comportamiento de negativa ante peticiones sensibles.

El modelo base pertenece a la familia Pangu, desarrollada originalmente por Huawei, y esta orientado a tareas conversacionales en chino e ingles. Con solo 1,16 B de parametros, su interes principal es la eficiencia: puede ejecutarse en hardware modesto, incluso en CPU, y sirve como banco de pruebas para experimentos de alineacion, investigacion sobre modelos sin censura y despliegues de baja latencia en entornos con recursos limitados. La cuantizacion GGUF facilita su integracion en pipelines locales sin necesidad de GPU dedicada.

La relevancia actual del modelo radica en su tamano reducido combinado con la disponibilidad de cuantizaciones desde Q2_K (0,6 GB) hasta f16 (2,4 GB), lo que permite desplegarlo en practicamente cualquier equipo. No obstante, al tratarse de una variante abliterated de un modelo pequeno, su calidad de razonamiento y su fiabilidad factual son limitadas en comparacion con modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Dense), segun etiquetas del autor |
| Parametros totales | 1.155.912.192 (1,16 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1,16 B de parametros. La model card del repositorio GGUF no aporta detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario. La etiqueta "Dense" confirma que no se trata de una arquitectura de mezcla de expertos. La variante ha sido sometida a un proceso de "abliteration" (etiquetas heretic, uncensored, decensored, abliterated), una tecnica que identifica y elimina las direcciones del espacio de activaciones asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La cuantizacion la ha realizado mradermacher con su pipeline habitual (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1), generando cuantizaciones estaticas sin versiones ponderadas/imatrix en el momento de la publicacion. El autor indica que las cuantizaciones ponderadas podrian no estar disponibles y que pueden solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Respuestas sin filtros de rechazo gracias a la ablacion aplicada (comportamiento "uncensored").
- Uso como modelo base para experimentos de alineacion y evaluacion de sesgos.
- Ejecucion local en CPU y GPU mediante llama.cpp y derivados.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para servir el modelo via API.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Experimentacion en investigacion sobre alineacion: el modelo permite estudiar el efecto de la abliteration comparando respuestas con la version original, util en entornos academicos controlados.
- Despliegue en dispositivos de bajos recursos: con cuantizaciones de 0,6 a 0,9 GB, puede ejecutarse en Raspberry Pi, portatiles sin GPU o contenedores con poca memoria para tareas de generacion de texto simple.
- Prototipado rapido de chatbots: su naturaleza conversacional y su reducido tamano permiten iterar sobre prompts y flujos de dialogo sin coste de infraestructura.
- Generacion de texto creativo sin restricciones tematicas: util para escritura de ficcion o guiones donde se requiere explorar temas sensibles sin filtros.
- Pruebas de robustez y red teaming: sirve como caso de estudio para evaluar riesgos de modelos sin censura antes de desplegar sistemas de moderacion.
- Educacion y demostraciones de LLM: su tamano permite ejecutarlo en aulas o talleres para explicar el funcionamiento de un transformer y el efecto de las cuantizaciones.
- Inferencia en el edge con llama.cpp: integrable en aplicaciones de escritorio o moviles mediante bindings de llama.cpp, con latencia baja en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB (Q2_K), 0,8-0,9 GB (Q4), 1,1 GB (Q6_K), 1,3 GB (Q8_0) y 2,4 GB (f16), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, GTX 1660 o superiores para mayor comodidad; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible), asi como transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,16 B, se espera una generacion de decenas de tokens por segundo en CPU moderna y cientos en GPU consumer, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenPangu-1B-Uncensored-GGUF (este) | 1,16 B | no disponible | no disponible | GGUF | Variante abliterated, zh/en |
| SakitsunaAI/OpenPangu-1B-Uncensored | 1,16 B | no disponible | no disponible | safetensors | Modelo base sin cuantizar |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Modelo denso en ingles, ampliamente soportado |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mejor soporte multilingue y contexto largo |

La comparacion con TinyLlama y Qwen2.5 es orientativa: ambos son alternativas de tamano similar con licencias permisivas y ecosistema amplio. No hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de 1,16 B: capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a alucinaciones, especialmente en tareas complejas.
- La ablacion de rechazo puede aumentar la probabilidad de generar contenido ofensivo, ilegal o danino; no apto para produccion sin moderacion externa.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial; verificar la licencia del modelo base antes de cualquier despliegue.
- Longitud de contexto no documentada; asumir ventanas cortas y validar empiricamente.
- Sin benchmarks publicados; no hay evidencia de calidad frente a alternativas.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema minimo, sin garantias de mantenimiento.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenPangu-1B-Uncensored-GGUF
- Modelo base: https://huggingface.co/SakitsunaAI/OpenPangu-1B-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OpenPangu-1B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
