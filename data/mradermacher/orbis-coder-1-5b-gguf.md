# mradermacher/orbis-coder-1.5b-GGUF

## Resumen

Orbis-coder-1.5b-GGUF es la distribucion en formato GGUF del modelo base `owel-ai/orbis-coder-1.5b`, un modelo de lenguaje especializado en codigo con 1.543.714.304 parametros (aproximadamente 1,5 mil millones). La cuantizacion la ha realizado mradermacher, un conocido publicador de versiones GGUF en Hugging Face, y esta pensada para su uso con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) en hardware modesto. El modelo base es un fine-tune orientado a tareas de programacion, segun indican las etiquetas `code` y `fine-tune` de la model card.

El modelo resuelve el problema de ejecutar un asistente de codigo en equipos sin GPU de gran capacidad: gracias a las cuantizaciones disponibles, el peso de los ficheros oscila entre 0,8 GB (Q2_K) y 3,2 GB (f16), lo que permite la inferencia en CPU y en GPUs de consumo. La licencia Apache 2.0 facilita su adopcion tanto en proyectos personales como comerciales.

La relevancia actual de esta ficha radica en que el modelo base original no publica detalles sobre arquitectura, datos de entrenamiento ni benchmarks en la informacion disponible; esta distribucion GGUF es, por tanto, la via practica de acceso al modelo. El contexto, los idiomas (solo ingles declarado) y las capacidades exactas deben contrastarse con el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: owel-ai/orbis-coder-1.5b) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |
| Tamano del repo | 14,2 GB (incluye todas las cuantizaciones) |
| Cuantizado por | mradermacher |
| Modelo base | owel-ai/orbis-coder-1.5b |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `owel-ai/orbis-coder-1.5b` en los datos proporcionados. Por el tamano (1,5 B parametros) y la etiqueta `transformers`, se trata presumiblemente de un transformer decoder-only, pero no se confirma en la model card. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Las etiquetas `code` y `fine-tune` indican que el modelo base parte de otro modelo y ha sido ajustado para tareas de programacion.

La aportacion tecnica de esta distribucion concreta es la cuantizacion estatica a GGUF realizada por mradermacher, que incluye 12 variantes de precision. Segun la propia model card, las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion, por lo que todas las versiones son estaticas. Se recomienda Q4_K_M o Q4_K_S para un equilibrio entre velocidad y calidad, y Q6_K o Q8_0 cuando la fidelidad respecto al modelo original sea prioritaria.

## Capacidades

- Generacion de codigo: el modelo esta etiquetado como `code` y `fine-tune`, por lo que su proposito principal es la asistencia en programacion (autocompletado, generacion de funciones, explicacion de codigo).
- Conversacion: la etiqueta `conversational` sugiere soporte de dialogos multi-turno, aunque no se detalla el formato de plantilla de chat.
- Inferencia en CPU y GPU de consumo: gracias al formato GGUF y a las cuantizaciones de bajo bit-width.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`; no se declara soporte de castellano.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en el editor: con cuantizacion Q4_K_M (1,1 GB) el modelo puede ejecutarse en local integrado en plugins de VS Code o Neovim mediante llama.cpp, ofreciendo sugerencias de linea o de funcion con baja latencia en CPU.
- Asistencia de programacion en equipos sin GPU: la version Q2_K (0,8 GB) permite desplegar un asistente de codigo en portatiles modestos o entornos CI sin acelerador hardware.
- Generacion de tests unitarios: el modelo puede producir esqueletos de tests a partir de firmas de funciones, util en pipelines de integracion continua donde se requiera un modelo ligero y con licencia permisiva.
- Documentacion de codigo: generacion de docstrings y comentarios a partir de fragmentos de codigo, aprovechando su especializacion en el dominio de programacion.
- Prototipado rapido de scripts: uso como asistente conversacional para escribir scripts de automatizacion o utilidades de linea de comandos en ingles.
- Educacion y aprendizaje: explicacion de fragmentos de codigo o traduccion de pseudocodigo a un lenguaje concreto en entornos docentes, donde el bajo coste de despliegue es determinante.
- Despliegue en Hugging Face Inference Endpoints: la etiqueta `endpoints_compatible` permite servir el modelo como API sin gestionar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del GGUF ni los metadatos proporcionados incluyen resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~0,8 GB
  - Q3_K_S / Q3_K_M: ~0,9 GB
  - Q3_K_L / IQ4_XS / Q4_K_S: ~1,0 GB
  - Q4_K_M: ~1,1 GB
  - Q5_K_S / Q5_K_M: ~1,2 GB
  - Q6_K: ~1,4 GB
  - Q8_0: ~1,7 GB
  - f16: ~3,2 GB
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4; una RTX 3060, RTX 4060 o superior permite cargar el modelo completo en GPU con margen para contexto. En A100 o H100 el modelo ocupa una fraccion minima de memoria y el cuello de botella sera el ancho de banda, no la capacidad.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer de los ultimos anos; tambien en CPU con 2-4 GB de RAM libre para las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para un modelo de 1,5 B en Q4_K_M, en la practica se espera una generacion fluida en CPU moderna y muy rapida en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| orbis-coder-1.5b-GGUF | ~1,5 B | no disponible | Apache 2.0 | GGUF | Especializado en codigo, solo ingles |
| Qwen2.5-Coder-1.5B | ~1,5 B | 32.768 tokens (segun su model card publica) | Apache 2.0 | safetensors, GGUF | Referencia de la categoria; multilingue y con benchmarks publicos |
| DeepSeek-Coder-1.3B | ~1,3 B | 16.384 tokens (segun su model card publica) | DeepSeek License | safetensors, GGUF | Especializado en codigo, multilingue |

La comparativa se limita a caracteristicas estructurales; no se dispone de benchmarks del modelo orbis que permitan una comparacion cuantitativa de rendimiento. Los datos de los modelos alternativos provienen de sus model cards publicas y deben verificarse en sus repositorios.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado predominantemente en ingles y en codigo, es probable que presente sesgos derivados de esos corpus, pero no se aporta evidencia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; en generacion de codigo puede producir APIs inexistentes o logica incorrecta. Requiere validacion mediante tests.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base `owel-ai/orbis-coder-1.5b` por si impusiera condiciones adicionales.
- Cuantizaciones estaticas: la model card indica que no hay cuantizaciones ponderadas/imatrix; las versiones de 2 y 3 bits pueden degradar notablemente la calidad en tareas de codigo, donde los errores de tokenizacion son criticos.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento, por lo que la idoneidad para produccion debe evaluarse empiricamente antes de adoptarlo.
- Fecha de creacion: el repositorio figura creado el 2026-12-01, dato que conviene verificar por si se trata de un error de metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/orbis-coder-1.5b-GGUF
- Modelo base: https://huggingface.co/owel-ai/orbis-coder-1.5b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#orbis-coder-1.5b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
