# ajay-pundir/bns-code

## Resumen

BNS Code (identificador de secciones de la Bharatiya Nyaya Sanhita) es un sistema de identificacion de secciones legales para el codigo penal indio BNS 2023, publicado en Hugging Face por el usuario ajay-pundir. No es un modelo de lenguaje entrenado desde cero, sino un pipeline de recuperacion aumentada (RAG) que combina un embedder afinado con LoRA, un indice hibrido FAISS + BM25, un reranker opcional y un LLM selector afinado con LoRA, todo envuelto por un validador de salida. El principio de diseno es explicito: la recuperacion propone, el LLM elige y el validador verifica, de modo que el sistema no debe inventar numeros de seccion a partir de memoria.

El repositorio describe dos flujos: uno offline (parseo del PDF/HTML oficial del BNS, construccion de una base de secciones, generacion de consultas sinteticas, control de calidad, entrenamiento del embedder y del LLM selector, e indexacion FAISS + BM25) y otro online (preprocesado de la consulta, recuperacion hibrida, reranking con cross-encoder, seleccion por el LLM y validacion de la respuesta). La model card no especifica el modelo base sobre el que se aplica el LoRA, ni el tamano de parametros, ni la longitud de contexto.

La relevancia del proyecto es de nicho: automatiza la localizacion de la seccion aplicable del BNS para consultas en ingles e hindi, con metricas de compuerta de release como recall_at_5, primary_exact_match, hallucination_rate y oos_rejection_accuracy. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG: embedder + indice hibrido FAISS/BM25 + reranker cross-encoder opcional + LLM selector con LoRA + validador de salida |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio distribuye scripts y configuraciones; los artefactos se publican en repos del Hub propios) |

## Arquitectura y entrenamiento

El sistema se organiza en un pipeline offline y otro online. El offline parte del PDF o HTML oficial del BNS 2023, lo parsea a una base de secciones (sections.jsonl, publicable como dataset bns-sections con la etiqueta law-v1), genera consultas sinteticas, aplica control de calidad y construye los splits de entrenamiento y evaluacion. Sobre esos datos se afinan un embedder y un LLM selector mediante LoRA, y se construye un indice hibrido que combina busqueda densa con FAISS y busqueda lexica con BM25.

El pipeline online recibe la consulta del usuario, la preprocesa, lanza la recuperacion hibrida, aplica opcionalmente un cross-encoder para reordenar candidatos, pasa el resultado al LLM selector afinado y somete la salida a un validador que verifica la grounding antes de devolver la respuesta. La model card no detalla el modelo base del embedder ni del LLM selector, el numero de tokens de entrenamiento, la composicion exacta del dataset sintetico ni si se aplico RLHF o DPO; esos datos figuran como no disponibles.

La infraestructura esta pensada para ejecutarse integramente en Hugging Face: los scripts incluyen metadatos PEP 723 para lanzarse como Hugging Face Jobs (por ejemplo, con flavor a10g-small), y el despliegue se ofrece como API FastAPI (endpoints /identify, /feedback, /health y /version), Space Gradio con ZeroGPU o contenedor Docker en el puerto 7860.

## Capacidades

- Identificacion de secciones del Bharatiya Nyaya Sanhita 2023 a partir de consultas en lenguaje natural en ingles e hindi.
- Recuperacion hibrida densa y lexica (FAISS + BM25) con reranking opcional mediante cross-encoder.
- Seleccion grounded: el LLM selector elige entre candidatos recuperados y un validador comprueba la respuesta antes de emitirla.
- Rechazo de consultas fuera de dominio (oos_rejection_accuracy) para evitar respuestas sobre materias ajenas al BNS.
- Generacion de datos sinteticos de entrenamiento a partir del corpus legal parseado.
- Evaluacion automatizada con compuertas de release que hacen fallar la build si no se alcanzan los umbrales de recall_at_5, primary_exact_match, hallucination_rate u oos_rejection_accuracy.
- Soporte de API REST, interfaz Gradio y contenedor Docker para despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistencia a profesionales juridicos: dado un supuesto de hecho descrito en ingles o hindi, el sistema devuelve la seccion del BNS potencialmente aplicable, con la recuperacion hibrida como primera capa de filtrado y el validador como garantia de que la seccion existe en la base.
- Sistemas de triaje en bufetes y clinicas juridicas: la API /identify permite clasificar consultas entrantes por seccion del BNS y derivarlas al area correspondiente, con rechazo explicito de las consultas fuera de dominio.
- Busqueda semantica sobre el codigo penal: el indice FAISS + BM25 puede exponerse como buscador interno para que el personal localice secciones por descripcion en lugar de por numero.
- Construccion de bases de conocimiento legales: el pipeline offline genera sections.jsonl y consultas sinteticas que pueden reutilizarse para otros codigos o jurisdicciones con el mismo esquema de parser y control de calidad.
- Evaluacion de robustez de sistemas legales: las compuertas de release y las metricas de alucinacion y rechazo fuera de dominio sirven como plantilla para validar cualquier asistente juridico antes de produccion.
- Despliegue en infraestructura Hugging Face: un Space Gradio con ZeroGPU o un contenedor Docker en el puerto 7860 permite publicar una demo o un servicio interno sin salir del ecosistema HF.
- Formacion y divulgacion: la demo interactiva ayuda a estudiantes de derecho a explorar la correspondencia entre supuestos y secciones del BNS 2023.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define las metricas de evaluacion (recall_at_5, primary_exact_match, hallucination_rate, oos_rejection_accuracy) y sus umbrales en configs/eval.yaml, pero no incluye los valores obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no declararse el modelo base del embedder ni del LLM selector.
- GPU recomendadas: la model card cita el flavor a10g-small de Hugging Face Jobs para el entrenamiento; no se especifican GPU para inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: API FastAPI (make serve), Space Gradio con ZeroGPU (make gradio) y contenedor Docker (docker/Dockerfile, puerto 7860).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de identificacion de secciones legales ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- El sistema esta acotado al BNS 2023 indio; no cubre otros codigos ni jurisdicciones y rechaza consultas fuera de dominio por diseno.
- Solo soporta ingles e hindi; no hay evidencia de cobertura de otras lenguas.
- Al depender de un corpus parseado del PDF oficial, errores de parseo pueden propagarse a la base de secciones y a las respuestas.
- La model card no identifica el modelo base ni los pesos publicados, lo que dificulta auditar sesgos, reproducir el entrenamiento o estimar requisitos de hardware.
- Riesgo de alucinacion mitigado por el validador, pero no eliminado: la calidad final depende de la cobertura del indice y de los umbrales configurados.
- Proyecto sin descargas ni likes en el momento de la consulta y con un unico autor; no hay evidencia de mantenimiento a largo plazo.
- No debe usarse como asesoramiento juridico: es una herramienta de localizacion de secciones que requiere revision por un profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajay-pundir/bns-code
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
