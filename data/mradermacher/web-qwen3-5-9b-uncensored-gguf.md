# mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, un modelo de lenguaje de aproximadamente 8.950 millones de parametros desarrollado por master-is-six y cuantizado por mradermacher. El modelo base se presenta como un derivado de la familia Qwen3.5 orientado a tareas de desarrollo web, frontend, WebGL y Three.js, con un proceso de post-entrenamiento que combina SFT y RL, y con capacidades multimodales segun los tags del repositorio.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16, incluyendo variantes IQ), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama. El repositorio incluye ademas los ficheros mmproj necesarios para el procesamiento multimodal, lo que sugiere soporte de entrada de imagenes.

La informacion publica disponible es limitada: la model card del cuantizador es principalmente un listado de ficheros y no detalla arquitectura, contexto, datos de entrenamiento ni benchmarks. Los datos que se presentan a continuacion proceden de los metadatos del repositorio y de la model card; cualquier aspecto no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como qwen3.5; transformer presumiblemente, sin confirmar) |
| Parametros totales | 8.953.803.264 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en, zh (segun model card); metadatos de HF indican solo en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los tags indican "qwen3.5", lo que sugiere que deriva de la familia Qwen 3.5, y el modelo se describe como "multimodal" y "post-trained" con etapas de SFT y RL. El repositorio incluye ficheros mmproj, lo que confirma la existencia de un componente de proyeccion multimodal para entrada de imagenes, aunque no se detalla que codificador visual utiliza ni como se integra.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El calificativo "Uncensored" en el nombre indica que el modelo base ha sido sometido a un proceso de eliminacion o reduccion de los filtros de rechazo, pero no se aporta metodologia. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los idiomas declarados.
- Capacidades multimodales: presencia de ficheros mmproj sugiere procesamiento de imagenes como entrada, aunque no se detalla el alcance.
- Especializacion declarada en desarrollo web, frontend, WebGL y Three.js, segun los tags del repositorio.
- Post-entrenamiento con SFT y RL, lo que indica ajuste para seguir instrucciones.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, segun la denominacion del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia en desarrollo frontend: el modelo esta etiquetado especificamente para webdev y frontend, por lo que puede emplearse para generar y revisar componentes HTML, CSS y JavaScript en editores o asistentes integrados.
- Generacion de escenas WebGL y Three.js: los tags indican especializacion en estas tecnologias, lo que lo hace adecuado para producir codigo de graficos 3D en navegador y shaders.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB) permiten ejecutarlo en GPU de consumo con llama.cpp u Ollama para tareas de desarrollo sin depender de la nube.
- Prototipado de asistentes conversacionales: al ser un modelo de 9B con licencia Apache 2.0, puede integrarse en aplicaciones de chat multi-turno en ingles o chino.
- Analisis de capturas de interfaz: la presencia de mmproj permite, en principio, pasar imagenes al modelo para describir o razonar sobre maquetas y capturas de pantalla, aunque la calidad no esta documentada.
- Entornos de investigacion sobre alineacion: al ser una variante "uncensored", puede usarse para estudiar el comportamiento de modelos sin filtros de rechazo, siempre con las precauciones eticas correspondientes.
- Generacion de codigo en pipelines locales: con la cuantizacion Q8_0 (9,6 GB) se obtiene la mejor calidad dentro del formato GGUF para tareas de autocompletado o generacion de snippets en herramientas de CI/CD locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del cuantizador ni los metadatos del repositorio incluyen datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF mas overhead de contexto):
  - Q2_K: ~4,0 GB de pesos; ~5-6 GB en total.
  - Q4_K_M: ~5,8 GB de pesos; ~7-8 GB en total.
  - Q6_K: ~7,5 GB de pesos; ~9-10 GB en total.
  - Q8_0: ~9,6 GB de pesos; ~11-12 GB en total.
  - f16: ~18,0 GB de pesos; ~20 GB en total.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; RTX 4090 24 GB para f16 o Q8_0 con contexto amplio; A100/H100 no necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs con 12-16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers o vLLM (no confirmado para esta variante).
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored (este) | ~8,95B | no disponible | Apache 2.0 | GGUF (cuantizado), safetensors (base) | Especializado en webdev, multimodal, uncensored |
| Qwen2.5-Coder-7B | 7,6B | 32K (128K con RoPE) | Apache 2.0 | safetensors, GGUF | Referencia en generacion de codigo; sin capacidades multimodales |
| Llama 3.1 8B | 8,0B | 128K | Llama 3.1 Community | safetensors, GGUF | Modelo generalista; contexto amplio; restricciones de licencia |
| Mistral 7B v0.3 | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Generalista; sin especializacion web ni vision |

La comparativa de rendimiento real no esta disponible al no existir benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas de forma objetiva.
- La model card del cuantizador no documenta arquitectura, contexto, datos de entrenamiento ni proceso de alineacion; la informacion sobre el modelo base es escasa.
- Al ser una variante "uncensored", es previsible que genere contenido que otros modelos rechazarian; requiere moderacion adicional en produccion y revision de cumplimiento legal.
- Riesgo de alucinacion no cuantificado; al no haber evaluaciones, debe validarse en el dominio de uso antes de desplegarlo.
- Idiomas declarados en, zh; el castellano no figura como idioma soportado, por lo que su calidad en espanol es incierta.
- La licencia Apache 2.0 permite uso comercial, pero el origen y la trazabilidad del modelo base (master-is-six/Web-Qwen3.5-9B-Uncensored) no estan documentados en detalle.
- El tag "qwen3.5" sugiere derivacion de Qwen, pero no se confirma oficialmente la relacion con Alibaba; conviene verificar antes de asumir compatibilidad con herramientas del ecosistema Qwen.
- La especializacion en webdev/WebGL/Three.js procede unicamente de los tags; no hay evaluaciones que la respalden.
- El repositorio ocupa 83,5 GB por incluir todas las cuantizaciones; la descarga debe hacerse fichero a fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Web-Qwen3.5-9B-Uncensored-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
