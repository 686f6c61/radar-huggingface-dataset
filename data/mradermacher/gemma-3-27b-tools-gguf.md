# mradermacher/gemma-3-27b-tools-GGUF

## Resumen

gemma-3-27b-tools-GGUF es la distribucion en formato GGUF del modelo ZySec-AI/gemma-3-27b-tools, un ajuste fino de Gemma 3 de 27.000 millones de parametros orientado especificamente al uso de herramientas (tool calling / function calling). El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF en Hugging Face, que ofrece tanto cuantizaciones estaticas (este repositorio) como cuantizaciones con imatrix en un repositorio hermano.

El modelo parte de la arquitectura Gemma 3 de Google DeepMind, un transformer decoder-only multimodal con 27.009.346.304 parametros totales segun los pesos en safetensors. Su proposito es servir como motor de agentes que necesitan invocar funciones de forma fiable, y la cuantizacion GGUF facilita su despliegue en entornos con llama.cpp, Ollama y herramientas compatibles, incluyendo el componente multimodal mmproj para entrada de imagenes.

La relevancia actual radica en la combinacion de tres factores: un tamano de 27B que encaja en GPUs de gama alta de consumo con cuantizaciones agresivas, un enfoque especifico en tool calling que escasea en el ecosistema Gemma, y la disponibilidad de pesos GGUF listos para usar con distintos niveles de calidad y tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (base Gemma 3) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3, un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, disenado para manejar contexto largo con coste computacional contenido. Incluye un adaptador multimodal (mmproj en los ficheros GGUF) que permite procesar imagenes ademas de texto, coherente con la naturaleza multimodal de la familia Gemma 3.

El ajuste fino original de ZySec-AI se orienta al uso de herramientas, aunque la model card del repositorio de cuantizacion no detalla el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible no permite confirmar la composicion del corpus de ajuste ni las innovaciones de entrenamiento especificas. mradermacher indica que las cuantizaciones son estaticas y que existe una variante con imatrix (weighted/imatrix quants) en un repositorio separado, lo que sugiere que el ajuste fino conserva la estructura de pesos estandar de Gemma 3 sin modificaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: el ajuste fino esta especificamente orientado a invocar herramientas externas.
- Procesamiento multimodal de imagenes mediante el componente mmproj incluido en el repositorio.
- Razonamiento multi-paso y uso en pipelines de agentes, segun el enfoque del ajuste.
- Capacidades de codigo y matematicas heredadas de Gemma 3 (no verificadas en la informacion disponible para este ajuste).
- Soporte multilingue limitado: la model card declara unicamente ingles.
- No se documentan modos de pensamiento extendido (thinking) ni capacidades de audio en la informacion disponible.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo puede decidir que funcion invocar y con que argumentos en flujos de trabajo con APIs externas, aprovechando el ajuste especifico en herramientas.
- Asistentes de codigo integrados en IDE: con cuantizacion Q4_K_M o Q5_K_M puede ejecutarse en estaciones de trabajo con GPU de 24 GB y responder a peticiones de generacion y revision de codigo.
- Automatizacion de soporte tecnico: conversaciones multi-turno en ingles donde el modelo consulta bases de conocimiento o sistemas de tickets mediante llamadas a funciones.
- Procesamiento de documentos con imagenes: el componente mmproj permite extraer informacion de capturas, formularios o diagramas en pipelines de digitalizacion.
- Orquestacion de pipelines CI/CD: invocacion de herramientas de build, test y despliegue mediante function calling dentro de agentes de integracion.
- Despliegue local en entornos con privacidad estricta: al ser GGUF y ejecutable con llama.cpp u Ollama, permite inferencia sin conexion en maquinas con GPU consumer.
- Prototipado de agentes en investigacion: su tamano de 27B y su licencia Gemma lo hacen adecuado para experimentos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto):
  - Q2_K: aproximadamente 11-12 GB.
  - Q3_K_M: aproximadamente 14-15 GB.
  - Q4_K_M: aproximadamente 17-18 GB.
  - Q5_K_M: aproximadamente 20-21 GB.
  - Q6_K: aproximadamente 23-24 GB.
  - Q8_0: aproximadamente 29-31 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas cuantizaciones; A100 40 GB o H100 para Q8_0 y contextos largos; multiples GPUs para cuantizaciones altas con contexto extendido.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo Q2_K/Q3_K_S) y GPUs con 24 GB o mas para cuantizaciones medias.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el componente multimodal se requiere un runtime con soporte mmproj (llama.cpp reciente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-3-27b-tools (este) | 27B | no disponible | Tool calling sobre Gemma 3 | Gemma | GGUF |
| Gemma 3 27B instruct (Google) | 27B | no disponible en esta ficha | Uso general, multimodal | Gemma | safetensors, GGUF |
| Qwen2.5 32B instruct | 32B | no disponible en esta ficha | Uso general, tool calling | Apache 2.0 | safetensors, GGUF |
| Mistral Small 3.1 24B | 24B | no disponible en esta ficha | Uso general, multimodal | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a caracteristicas estructurales; no hay datos de benchmarks en la informacion proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles, por lo que el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; en tool calling puede traducirse en invocaciones con argumentos incorrectos o funciones inexistentes.
- Sesgos: no documentados en la informacion disponible, pero heredados del corpus de entrenamiento de Gemma 3.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use de Google, que incluyen restricciones de uso aceptable y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad y pueden afectar negativamente a la fiabilidad del tool calling, que requiere precision en la generacion de JSON y nombres de funciones.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; debe verificarse en el modelo base antes de disenar aplicaciones con ventanas largas.
- El repositorio de cuantizacion no documenta el proceso de ajuste fino original, por lo que no es posible evaluar la calidad del dataset de herramientas utilizado.
- Fecha de actualizacion del repositorio (2026-12-11) posterior a la de creacion; conviene comprobar si los ficheros han cambiado respecto a la version inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-3-27b-tools-GGUF
- Modelo base: https://huggingface.co/ZySec-AI/gemma-3-27b-tools
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/gemma-3-27b-tools-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-3-27b-tools-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
