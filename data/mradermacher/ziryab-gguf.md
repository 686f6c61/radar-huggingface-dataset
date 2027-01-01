# mradermacher/ziryab-GGUF

## Resumen

ziryab-GGUF es la version cuantizada en formato GGUF del modelo kuln4/ziryab, un modelo especializado en reconocimiento automatico del habla (ASR) para dariya marroqui (codigo de idioma `ary`) que tambien cubre arabe estandar (`ar`), frances (`fr`) e ingles (`en`). La cuantizacion la publica mradermacher, un conocido generador de quants GGUF, y esta pensada para ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo original parte de una base Qwen3-ASR y contiene 1.720.574.976 parametros (aproximadamente 1,7 mil millones), lo que lo situa en la gama pequena de modelos de audio y permite despliegues en GPU de consumo. Su proposito es resolver el reconocimiento de habla en un escenario linguistico especialmente dificil: el code-switching entre dariya, arabe, frances e ingles habitual en Marruecos.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas desde Q2_K (0,9 GB) hasta f16 (3,5 GB), cubriendo desde CPU y GPUs modestas hasta GPUs de gama alta, todo bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como qwen3-asr) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y mmproj f16 |
| Idiomas soportados | ary (dariya marroqui), ar (arabe), fr (frances), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta conversio­n no documenta la arquitectura interna ni el proceso de entrenamiento del modelo original. Los unicos datos disponibles indican que el modelo base es kuln4/ziryab, que se biblioteca como transformers y que los tags incluyen `qwen3-asr`, `speech-recognition`, `darija`, `moroccan-arabic` y `code-switching`, lo que apunta a una arquitectura de reconocimiento de voz construida sobre la línea Qwen3-ASR y disenada para datos multiidioma con alternancia de codigos.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni de innovaciones tecnicas especificas. Los archivos `mmproj` (multi-modal supplement) presentes en la conversio­n indican que el modelo procesa modalidades adicionales al texto, coherente con su naturaleza de ASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) en dariya marroqui y arabe.
- Manejo de code-switching entre dariya, arabe, frances e ingles, patron linguistico frecuente en Marruecos.
- Procesamiento multimodales mediante los archivos mmproj (suplemento multimodal incluido en la cuantizacion).
- Transcripcion de audio multilingue en las cuatro lenguas declaradas (`ary`, `ar`, `fr`, `en`).
- Compatibilidad con el ecosistema llama.cpp/GGUF y endpoints compatibles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes o thinking mode.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en Marruecos: el modelo reconoce conversaciones donde el agente y el cliente alternan dariya, arabe y frances en la misma llamada, algo que los sistemas ASR monofigui­sticos suelen fallar.
- Subtitulado y post-produccion de contenido audiovisual marroqui: series, videos de redes sociales y entrevistas que mezclan dariya con frances, usando la variante Q5_K_M o Q6_K para priorizar calidad de transcripcion.
- Analisis de grabaciones de centros sanitarios o administrativos: transcripcion de notas de voz de pacientes o ciudadanos que hablan dariya con terminologia en frances (por ejemplo, nombres de medicamentos o tramites).
- Sistemas de voz a texto en movil o dispositivos de borde: la variante Q3_K_M o Q4_K_S (1,0-1,2 GB) permite ejecucion local con consumo de memoria reducido sin subir audio a la nube.
- Investigacion linguistica y creacion de corpora: generacion de transcripciones anotadas de dariya y code-switching para estudios sociolinguisticos, aprovechando la licencia Apache 2.0.
- Prototipado de asistentes de voz locales: integracion en pipelines llama.cpp en servidores sin GPU dedicada, usando Q2_K (0,9 GB) o Q3_K_S (1,0 GB) para pruebas de concepto.
- Transcripcion de reuniones multilingues en empresas con presencia en el Magreb y Francia: el soporte simultaneo de `fr`, `ar` y `ary` cubre sesiones de trabajo mixtas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de archivo y cuantizacion): desde aproximadamente 0,9 GB (Q2_K) hasta 3,5 GB (f16), mas la sobrecarga del contexto y los archivos mmproj (0,5-0,7 GB adicionales si se usa el suplemento multimodal).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060, RTX 4060 y superiores cubren todas las variantes con holgura; A100, H100 o RTX 4090 son innecesarias para este tamano y solo aportarian mayor throughput.
- Cabe en GPU de consumo: si, practicamente en todas las GPU consumer modernas (incluso integradas con 4 GB o mas); las variantes Q2_K a Q4_K_M pueden ejecutarse tambien en CPU.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama, llama-cpp-python, y servidores compatibles con endpoints GGUF; el modelo base admite transformers (con el formato original, no la cuantizacion GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas ASR | Licencia | Formato |
|---|---|---|---|---|---|
| ziryab-GGUF (este) | 1,7 B | no disponible | ary, ar, fr, en | Apache 2.0 | GGUF |
| kuln4/ziryab (base) | 1,7 B | no disponible | ary, ar, fr, en | Apache 2.0 | transformers |
| Qwen3-ASR (familia base referenciada) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la familia que el tag `qwen3-asr` sugiere; no se dispone de cifras de rendimiento de ninguno de ellos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de benchmarks.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks ni evaluaciones cuantitativas en la informacion disponible, por lo que no se puede garantizar su calidad relativa frente a otros sistemas ASR.
- La cuantizacion introduce perdida de calidad: las variantes Q2_K y Q3_K_S reducen notoriamente la fidelidad respecto a Q6_K o f16; para transcripcion en produccion se recomienda Q5_K_M o superior.
- El modelo esta especializado en dariya marroqui y code-switching; su rendimiento en otras variantes de arabe (egipcio, levantino, golfo) o en espanol no esta documentado.
- No hay informacion sobre sesgos en la transcripcion (por ejemplo, hacia determinados acentos o registros), pero al tratarse de un modelo ASR cabe riesgo de alucinacion en audio ruidoso o con voces no vistas en el dataset.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, aunque conviene revisar la licencia efectiva del modelo base kuln4/ziryab.
- La model card no documenta contexto, arquitectura ni datos de entrenamiento, lo que dificulta evaluar su robustez en produccion sin pruebas propias.
- Las ramas de cuantizacion pondera­das/imatrix no estan disponibles segun el autor de la cuantizacion, solo las estaticas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula; probablemente se trate de una publicacion reciente o de escasa difusion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ziryab-GGUF
- Modelo base: https://huggingface.co/kuln4/ziryab
- Lista de descargas y vista general de cuantizaciones: https://hf.tst.eu/model#ziryab-GGUF
- Solicitudes y FAQ de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de ficheros GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
