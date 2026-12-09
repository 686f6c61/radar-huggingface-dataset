# mradermacher/PrismCode-27B-v2-GGUF

## Resumen

PrismCode-27B-v2-GGUF es la distribucion en formato GGUF del modelo PrismCode-27B-v2, desarrollado originalmente por flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje especializado en generacion de codigo, afinado mediante tecnicas de aprendizaje por refuerzo con verificacion (RLVR) y optimizacion de politica proximal relativa al grupo (GRPO), partiendo de una base Qwen3. El modelo cuenta con 27.320.697.856 parametros totales, lo que lo situa en la categoria de modelos densos de aproximadamente 27B.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad un conjunto completo de cuantizaciones estaticas (desde Q2_K hasta Q8_0, pasando por IQ4_XS), lo que permite ejecutar un modelo de codigo de gran tamano en hardware de consumo. El repositorio incluye ademas ficheros mmproj (multi-modal supplement), lo que sugiere capacidades de vision integradas en el modelo base.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta disenado principalmente para tareas de programacion en Python, con enfasis en la resolucion de problemas verificables mediante tests (EvalPlus). La ficha se centra en la version cuantizada, aunque la mayoria de caracteristicas tecnicas provienen del modelo base flintglass/PrismCode-27B-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso derivado de la familia Qwen3, con 27,3 mil millones de parametros. El proceso de entrenamiento combina un ajuste supervisado inicial con una fase de aprendizaje por refuerzo con verificacion (RLVR) y GRPO, una variante de optimizacion de politica que emplea recompensas verificables (tipicamente la ejecucion de tests unitarios sobre el codigo generado). El dataset de entrenamiento declarado es flintglass/PrismCode-Hard-Corpus, orientado a problemas de codigo de dificultad elevada, y la evaluacion se apoya en EvalPlus.

La cuantizacion la realiza mradermacher mediante herramientas estandar de conversion a GGUF (convert_type: hf), con cuantizaciones estaticas y una version alternativa con imatrix (i1) disponible en un repositorio separado. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del corpus ni la existencia de fases de DPO o RLHF adicionales mas alla de RLVR/GRPO.

## Capacidades

- Generacion de codigo, con especial enfasis en Python y en la resolucion de problemas de programacion verificables.
- Razonamiento multi-paso orientado a tareas de codigo, entrenado mediante RLVR sobre problemas dificiles.
- Capacidades multimodales: la presencia de ficheros mmproj indica soporte de entrada de imagenes en el modelo base.
- Conversacional: el modelo esta etiquetado como conversational, con soporte de dialogos multi-turno.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue mediante APIs compatibles con OpenAI.
- Idiomas: ingles como unico idioma declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y generar funciones Python dentro de editores como VS Code o Neovim mediante integraciones basadas en llama.cpp u Ollama, aprovechando su entrenamiento en problemas de codigo verificables.
- Generacion de tests unitarios: dado que el modelo fue afinado con RLVR sobre problemas verificables con tests, es adecuado para generar casos de prueba a partir de especificaciones o de codigo existente.
- Revision de codigo automatizada en CI/CD: puede integrarse en pipelines para detectar errores logicos o proponer correcciones en pull requests, ejecutandose en un servidor con GPU.
- Reparacion de bugs (bug fixing): su entrenamiento sobre problemas de dificultad alta lo hace util para tareas de localizacion y correccion de errores en bases de codigo.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (16-17 GB) permiten ejecutar el modelo en GPUs de gama alta para consumidores, habilitando asistentes de codigo locales sin dependencia de la nube.
- Educacion y tutoria de programacion: puede explicar soluciones y guiar a estudiantes en la resolucion de ejercicios, con la ventaja de ejecucion local y privacidad.
- Procesamiento de capturas de pantalla o diagramas de codigo: gracias a los ficheros mmproj, puede recibir imagenes como entrada para tareas como transcribir codigo desde capturas o interpretar diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo base referencia EvalPlus como marco de evaluacion, pero no se proporcionan cifras concretas en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero, requiere margen adicional para contexto y KV cache):
  - Q2_K: ~11,4 GB
  - Q3_K_S: ~12,4 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~15,1 GB
  - IQ4_XS: ~15,8 GB
  - Q4_K_S: ~16,0 GB
  - Q4_K_M: ~17,1 GB
  - Q5_K_S: ~19,1 GB
  - Q5_K_M: ~19,8 GB
  - Q6_K: ~22,6 GB
  - Q8_0: ~29,2 GB
  - mmproj-Q8_0: ~0,7 GB; mmproj-f16: ~1,0 GB (solo para entrada multimodal)
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0 con contexto amplio; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M en GPUs de 24 GB; Q3_K_M en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con endpoints (el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI). Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: los ficheros GGUF de gran tamano pueden estar divididos en varias partes; consultar las instrucciones de union de ficheros multi-parte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-27B-v2-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Especializado en codigo, RLVR/GRPO, multimodal |
| Qwen3 (base) | segun variante | no disponible | Apache 2.0 (variantes) | safetensors, GGUF | Modelo base del que deriva; capacidades generales |
| Modelos de codigo ~30B de la competencia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion: al estar afinado para codigo (especialmente Python), su rendimiento en tareas generales de lenguaje puede ser inferior al de un modelo de proposito general del mismo tamano.
- Alucinacion: como todo modelo generativo, puede producir codigo plausible pero incorrecto; la verificacion mediante tests es recomendable en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el corpus de entrenamiento (problemas de codigo) puede introducir sesgos hacia ciertos estilos de programacion.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita la planificacion para tareas con documentos largos.
- Cuantizacion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus de entrenamiento por si existieran restricciones adicionales no reflejadas.
- Multimodalidad: los ficheros mmproj requieren un runtime que soporte entrada de imagenes en GGUF (por ejemplo, llama.cpp con soporte multimodal); su funcionamiento no esta documentado en detalle.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-27B-v2
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/PrismCode-27B-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismCode-27B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
