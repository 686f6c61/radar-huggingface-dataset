# mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF

## Resumen

EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF es la distribucion en formato GGUF del modelo EEU-Spark-X2.6-4B-DualMode-Abliterated, un modelo de lenguaje de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) desarrollado por EEU y cuantizado por mradermacher. El modelo base se presenta como un transformer conversacional con capacidades de razonamiento y de agente, con un contexto declarado de hasta 1 millon de tokens y un modo dual que alterna entre respuestas directas y razonamiento extendido. La variante "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para eliminar el comportamiento de negativa, y "biprojected" y "norm-preserving" describen el metodo de ablacion empleado.

Este repositorio concreto no contiene los pesos originales en safetensors, sino una coleccion de cuantizaciones estaticas en GGUF generadas por mradermacher, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. La licencia es Apache 2.0, lo que facilita su uso comercial, y los idiomas declarados son ingles y chino. Es relevante ahora porque combina un tamano pequeno (4B) con una ventana de contexto muy grande y un modo de razonamiento, lo que lo hace atractivo para despliegues locales y agentes con contexto largo.

La informacion disponible sobre el modelo base es escasa: la model card del repositorio GGUF es fundamentalmente una ficha de cuantizacion y no detalla composicion del dataset, numero de tokens de entrenamiento ni resultados de benchmarks. Por tanto, varios apartados de esta ficha se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); etiquetas del autor: dual-mode, reasoning, agent, custom_code |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1 millon de tokens (segun la etiqueta 1m-context del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); versiones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo base. Las etiquetas indican que se trata de un transformer con soporte de codigo personalizado (custom_code), un modo dual de razonamiento y capacidades de agente, pero no se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o alguna variante MoE. El dato de parametros totales (4.112.079.360) confirma un modelo denso de aproximadamente 4,1 B, aunque no se puede descartar una estructura MoE sin informacion adicional.

Respecto al entrenamiento, no se dispone del numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similares. La etiqueta "abliterated" sugiere que tras el entrenamiento se aplico una ablacion de direcciones de rechazo, descrita ademas como "biprojected" y "norm-preserving", lo que indica un metodo que preserva la norma de los pesos durante la proyeccion. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas. Todo ello debe considerarse no disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento extendido mediante un modo dual que alterna entre respuesta directa y razonamiento (etiquetas think, segun la etiqueta "reasoning").
- Capacidades de agente y razonamiento multi-paso, segun la etiqueta "agent".
- Soporte de contexto muy largo: hasta 1 millon de tokens declarado por el autor (etiqueta "1m-context").
- Multilinguee limitado a ingles y chino (en, zh).
- Comportamiento sin rechazos por la ablacion aplicada (variante "abliterated").
- No se confirma soporte de tool calling, vision, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Analisis de documentos largos: con una ventana declarada de 1 millon de tokens, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, lo que resulta util para resumen y extraccion de entidades en entornos locales.
- Agentes autonomos de multiples pasos: la etiqueta "agent" y el modo de razonamiento permiten encadenar pasos de planificacion y ejecucion en tareas como navegacion web o automatizacion de flujos, siempre que se valide el soporte real de tool calling.
- Asistente conversacional local: al ser un modelo de 4B cuantizado a Q4_K_M (2,7 GB), puede desplegarse en un portatil con GPU de consumo para atencion al cliente o asistencia interna sin depender de la nube.
- Generacion y revision de codigo en pipelines: el tag "custom_code" sugiere soporte de codigo personalizado; puede integrarse en herramientas de CI/CD para revisiones automatizadas, aunque no hay benchmarks que confirmen su calidad en programacion.
- Procesamiento bilinguee ingles-chino: util para traduccion, atencion al cliente en ambos idiomas o analisis de documentacion tecnica en chino.
- Investigacion sobre alineacion y seguridad: al ser una variante "abliterated", sirve para estudiar el comportamiento de modelos sin rechazos y comparar con la version original, en entornos controlados.
- Despliegue en dispositivos con poca VRAM: las cuantizaciones Q2_K (1,9 GB) y Q3_K_S (2,0 GB) permiten ejecucion en GPUs de 4 GB o incluso en CPU, lo que facilita prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 2,5-3 GB; Q4_K_M aproximadamente 3,5-4 GB; Q8_0 aproximadamente 5-6 GB; f16 aproximadamente 9-10 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas usando Q4_K_M o Q5_K_M; con Q2_K o Q3_K_S puede ejecutarse en GPUs de 4 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. El modelo base usa transformers con custom_code, por lo que la inferencia nativa requiere confiar en codigo remoto.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EEU-Spark-X2.6-4B-DualMode-Abliterated (este) | 4,1 B | 1 M (declarado) | Apache 2.0 | GGUF / safetensors | Variante abliterated, modo dual, agente |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (128 K con RoPE) | Apache 2.0 | safetensors, GGUF | Multilinguee amplio, muy extendido |
| Llama-3.2-3B-Instruct | 3,2 B | 128 K | Llama 3.2 Community | safetensors, GGUF | Buen equilibrio calidad/tamano |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | safetensors, GGUF | Enfocado en razonamiento y codigo |

La comparacion es orientativa: no hay benchmarks publicados de este modelo que permitan contrastar calidad frente a las alternativas. El contexto declarado de 1 M es superior al de los modelos comparados, pero debe validarse empiricamente.

## Limitaciones y advertencias

- La variante "abliterated" elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es adecuada para produccion sin filtros externos.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o contextos muy largos.
- El contexto de 1 millon de tokens es una etiqueta del autor; no se ha verificado la degradacion de calidad en ventanas extremas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- La model card del repositorio GGUF no documenta sesgos, dataset ni evaluaciones de seguridad.
- El modelo base requiere codigo personalizado (custom_code) con transformers, lo que implica ejecutar codigo remoto y revisar su procedencia antes de usarlo.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y condiciones del modelo base original antes de un uso comercial.
- El repositorio ocupa 37,5 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No hay informacion sobre tool calling ni soporte real de agentes mas alla de la etiqueta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF
- Modelo base: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
