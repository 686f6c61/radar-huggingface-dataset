# mradermacher/Qwen3-1.7B-Abliterated-Zero-GGUF

## Resumen

Qwen3-1.7B-Abliterated-Zero-GGUF es una cuantizacion en formato GGUF del modelo 0xkaiken/Qwen3-1.7B-Abliterated-Zero, un derivado "abliterated" de Qwen3-1.7B. El termino "abliterated" hace referencia a la aplicacion de tecnicas de representacion (obliteratus, representation engineering, mechanistic interpretability) para eliminar o atenuar la direccion de rechazo del modelo, de modo que responda a peticiones que el modelo original rechazaria. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos de la comunidad.

El modelo base es Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros desarrollado por el equipo Qwen de Alibaba. Esta version concreta no aporta cambios de arquitectura ni de entrenamiento respecto al original: solo modifica el comportamiento mediante edicion de pesos y lo empaqueta en GGUF para inferencia con llama.cpp y entornos compatibles.

Su relevancia practica es doble: por un lado ofrece un modelo pequeno (1,7 mil millones de parametros) que cabe en GPUs de consumo y equipos modestos; por otro, la variante abliterated interesa a quienes investigan alineamiento, interpretabilidad mecanistica y comportamiento de rechazo, o necesitan un modelo sin filtros de seguridad para entornos controlados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, multilingual (segun etiquetas del autor) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer denso de tipo decoder-only con 1,7 mil millones de parametros. El detalle fino de capas, dimension oculta, cabezas de atencion y ventana de contexto no se especifica en la informacion proporcionada, por lo que no se puede confirmar aqui. Al ser un derivado de Qwen3, hereda el entrenamiento original del modelo Qwen3-1.7B, cuyos datos exactos (numero de tokens, composicion del corpus, fases de RLHF o DPO) no estan documentados en esta ficha.

La modificacion respecto al modelo base consiste en la aplicacion de tecnicas de representation engineering y mechanistic interpretability para atenuar la direccion de rechazo ("abliteration"). El autor del modelo base no publica en esta informacion el metodo exacto ni los hiperparametros empleados. La cuantizacion la realiza mradermacher con un pipeline de conversion HF a GGUF (convert_type: hf) y cuantizacion estatica (output_tensor_quantised: 1, quantize_version: 2). Existe ademas una version con cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (etiqueta multilingual).
- Razonamiento y respuesta a instrucciones heredadas de Qwen3-1.7B.
- Generacion de codigo y tareas basicas de matematicas, limitadas por el tamano de 1,7 B.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo original filtraria, lo que lo hace util para investigacion de alineamiento y red teaming.
- Compatible con llama.cpp y con endpoints compatibles (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.
- Capacidades de agente multi-paso: no confirmadas.

## Casos de uso

- Investigacion de alineamiento y seguridad: el modelo permite estudiar como se comporta una red cuando se elimina la direccion de rechazo, comparando respuestas con el Qwen3-1.7B original en experimentos controlados de red teaming.
- Experimentos de interpretabilidad mecanistica: sirve como sujeto de prueba para analizar representaciones internas y localizar las direcciones latentes asociadas al rechazo, dado que su version abliterated es el resultado de ese mismo tipo de analisis.
- Despliegue en hardware modesto: con cuantizaciones Q4_K_M (1,2 GB) o Q5_K_M (1,4 GB) cabe en GPUs de consumo y en CPU, lo que permite prototipar rapidamente asistentes conversacionales locales.
- Generacion de texto y resumen en ingles: adecuado para tareas de procesado de lenguaje natural de baja latencia donde no se requiere maxima calidad, como clasificacion, extraccion o resumenes cortos.
- Prototipado de pipelines con llama.cpp: su formato GGUF y su tamano permiten integrarlo en aplicaciones de escritorio o embebidas que usan llama.cpp como backend de inferencia.
- Generacion de codigo asistida en local: para autocompletado o generacion de fragmentos sencillos en entornos sin conexion, aceptando las limitaciones de un modelo de 1,7 B.
- Educacion y demos: util para mostrar en clase o en articulos como funciona un modelo abliterated y que efectos tiene sobre el comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 3,5 GB (f16) solo para los pesos; anadir overhead de contexto y KV cache (tipicamente 0,5-1 GB adicionales segun ventana).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible). vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Abliterated-Zero-GGUF | 1,7 B | no disponible | Apache 2.0 | GGUF | Version abliterated cuantizada |
| Qwen3-1.7B (original) | 1,7 B | no disponible | Apache 2.0 | safetensors | Modelo base con filtros de rechazo |
| Qwen3-1.7B-Abliterated-Zero (base) | 1,7 B | no disponible | Apache 2.0 | safetensors | Version abliterated sin cuantizar |
| Qwen3-1.7B-Abliterated-Zero-i1-GGUF | 1,7 B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, se ha atenuado deliberadamente su comportamiento de rechazo; puede generar contenido inapropiado, ofensivo o peligroso. No debe desplegarse en produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion elevado por su tamano reducido (1,7 B); no es fiable para tareas que requieran precision factual.
- Capacidad limitada en razonamiento complejo, matematicas avanzadas y codigo de larga extension en comparacion con modelos de mayor tamano.
- La ventana de contexto no esta confirmada en la informacion disponible; conviene verificarla antes de usarla en tareas de contexto largo.
- El soporte multilingue esta etiquetado pero no cuantificado; el rendimiento fuera del ingles puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo base no documenta en esta informacion los datos de entrenamiento ni los sesgos conocidos; se recomienda evaluacion propia antes de cualquier uso sensible.
- La cuantizacion introduce perdida de calidad adicional respecto al modelo en safetensors, especialmente en Q2_K y Q3_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-1.7B-Abliterated-Zero-GGUF
- Modelo base: https://huggingface.co/0xkaiken/Qwen3-1.7B-Abliterated-Zero
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3-1.7B-Abliterated-Zero-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-1.7B-Abliterated-Zero-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
