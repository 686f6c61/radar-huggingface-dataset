# mradermacher/Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Egzakta, distribuido originalmente en formato transformers y quantizado a GGUF por mradermacher. El nombre indica una arquitectura con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, si bien los pesos reales en safetensors del repositorio base suman 56.376.690.560 parametros, lo que sugiere una discrepancia entre la denominacion comercial y el conteo efectivo de tensores. El modelo esta etiquetado como orientado al razonamiento eficiente (efficient-reasoning) y se apoya en tecnologias identificadas en sus tags como qwen4, mtp y kvark.

La relevancia de esta ficha radica en que se trata de la version cuantizada en GGUF de un modelo base poco documentado publicamente: la model card del repositorio de mradermacher es puramente generica de su pipeline de quantizacion y no incluye informacion sobre entrenamiento, datos, benchmarks ni capacidades detalladas. Por tanto, gran parte de las especificaciones tecnicas de esta ficha se derivan de los metadatos del repositorio y de los nombres de los ficheros, no de documentacion oficial del autor del modelo.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0, ademas de un modulo multimodal mmproj, lo convierten en un candidato practico para despliegue local en hardware de consumo, siempre que se valide su calidad real mediante evaluacion propia dado que no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con soporte de multi-token prediction (MTP) segun tags; familia qwen4 segun tags |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); denominacion comercial 35B |
| Parametros activos | Aproximadamente 3B segun la denominacion A3B (no confirmado en documentacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo actual); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se presenta como una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que en teoria permite un coste computacional por token cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo mucho mayor. Los tags incluyen referencias a qwen4 (probablemente la familia arquitectonica de la que deriva), mtp (multi-token prediction) y kvark, ademas de etiquetas de razonamiento eficiente. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica mas destacable, a partir de los metadatos, es la combinacion de MoE con multi-token prediction, que puede acelerar la generacion al predecir varios tokens por paso. La presencia de un modulo mmproj en el repositorio GGUF indica que el modelo base incorpora capacidades multimodales (vision), aunque la model card del cuantizador no detalla el alcance de dichas capacidades. Toda la informacion sobre entrenamiento y arquitectura interna debe considerarse no verificada, ya que no proviene de documentacion oficial de Egzakta.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational y la pipeline de transformers.
- Razonamiento explicito y razonamiento eficiente, segun los tags reasoning y efficient-reasoning.
- Capacidades multimodales (vision) inferidas de la presencia de ficheros mmproj Q8_0 y f16 en el repositorio.
- Prediccion multi-token (MTP) como mecanismo de aceleracion de la decodificacion.
- Soporte de etiquetas think para modos de razonamiento (mencionado en los tags de razonamiento, no confirmado en la model card).
- Soporte de tool calling y function calling: no disponible como dato confirmado.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato confirmado.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Razonamiento asistido en local: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (36,7 GB) o Q3_K_M (29,6 GB), adecuado para tareas de analisis y resolucion de problemas donde se prioriza la privacidad de los datos.
- Procesamiento de documentos con imagenes: gracias al modulo mmproj, puede emplearse en pipelines de extraccion de informacion de capturas, formularios o diagramas, combinando vision y generacion de texto en un unico modelo.
- Prototipado de asistentes conversacionales en ingles: su formato GGUF y compatibilidad con llama.cpp permiten desplegar un chatbot multi-turno en entornos sin infraestructura cloud.
- Investigacion en eficiencia de MoE: con 3B parametros activos sobre 35B totales, es un banco de pruebas util para estudiar tecnicas de enrutamiento de expertos y decodificacion especulativa mediante MTP.
- Generacion de codigo y matematicas en entornos aislados: aunque no hay benchmarks publicados, el perfil de razonamiento y su tamano permiten usarlo como asistente de programacion offline en maquinas con 32-48 GB de VRAM o RAM unificada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once niveles de cuantizacion, lo que facilita estudios de degradacion de calidad frente a tamano en cargas de trabajo reales.
- Despliegue en servidores con multiples GPUs: las versiones Q6_K (51,8 GB) y Q8_0 (60,4 GB) permiten servir el modelo con calidad casi completa en nodos con dos GPU de 48 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. El modulo mmproj anade 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para Q4_K_M y superiores, A100 80 GB, H100 80 GB o dos RTX 4090 (24 GB cada una) con reparto de capas. Para Q3_K_M o inferiores, una unica RTX 4090 o RTX 3090 de 24 GB puede ser insuficiente en VRAM pura, pero viable con offload parcial a RAM del sistema.
- Cabe en GPU de consumo: si, en configuraciones con offload CPU/GPU parcial para las cuantizaciones Q3 y Q4; las cuantizaciones Q2_K y Q3_K_S son las mas cercanas a los 24 GB de una RTX 4090, aunque requieren gestion cuidadosa de la cache KV.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con endpoints; para el modelo base en safetensors, transformers o vLLM (sujeto a soporte de la arquitectura MoE concreta).
- Latencia y throughput estimados: no disponibles; dependeran del numero de parametros activos, del hardware y de si se aprovecha MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,4B (nominal 35B) / ~3B | no disponible | Apache 2.0 | GGUF, safetensors | Modelo base poco documentado; sin benchmarks publicados |
| Modelos MoE de ~30-40B con ~3B activos de la familia Qwen (segun tag qwen4) | ~30-40B / ~3B | no disponible | variable | safetensors, GGUF | Referencia arquitectonica probable, sin datos verificados en esta ficha |
| Modelos densos de 7-8B | 7-8B / 7-8B | variable | variable | safetensors, GGUF | Menor capacidad total pero menor huella de VRAM y amplio soporte de herramientas |

La comparativa cuantitativa con alternativas concretas no esta disponible porque no se han publicado resultados de benchmarks del modelo ni de sus competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion de entrenamiento: no es posible verificar la calidad real del modelo ni su comportamiento en tareas especificas.
- Discrepancia entre la denominacion 35B y los 56,4B parametros reales en safetensors: conviene validar el conteo de parametros activos antes de dimensionar infraestructura.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos web en ingles, es probable que herede sesgos de ese corpus, pero no hay evidencia publicada.
- Riesgo de alucinacion: no cuantificado; sin evaluaciones de fidelidad, debe asumirse un riesgo estandar de los modelos generativos.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Capacidades multimodales no documentadas en detalle: el modulo mmproj existe, pero se desconoce el alcance y la calidad de la vision.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Egzakta/Kvark-Sparkle-2.0-35B-A3B debe verificarse por si tuviera terminos adicionales no reflejados en esta ficha.
- Cuantizaciones estaticas sin imatrix: el autor indica que no hay cuantizaciones ponderadas por imatrix, lo que puede implicar mayor perdida de calidad en Q2 y Q3 frente a alternativas ponderadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: senal de escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kvark-Sparkle-2.0-35B-A3B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
