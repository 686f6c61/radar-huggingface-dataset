# Beefwelli/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es un modelo de lenguaje de aproximadamente 4.326 millones de parametros (4,3B) distribuido en formato GGUF por el usuario Beefwelli, a partir del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic. El nombre combina referencias a varias familias (DeepSeek, Qwen3.5) y a una intervencion de tipo "abliterated/decensored", es decir, un ajuste orientado a eliminar los mecanismos de rechazo del modelo original. La model card disponible es escasa y procede en su practica totalidad de la plantilla de cuantizacion de mradermacher, sin documentacion tecnica propia del autor.

El repositorio contiene unicamente pesos cuantizados en formato GGUF (desde Q2_K hasta f16, ademas de dos ficheros mmproj para un supuesto componente multimodal), con un tamano total de 41 GB. No se documentan datos de entrenamiento, tokens vistos, composicion del dataset ni proceso de alineacion. La licencia declarada es Apache 2.0 y los idiomas indicados son ingles, chino, coreano, japones, espanol y ruso.

Su relevancia practica es limitada y debe evaluarse con cautela: se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks ni model card tecnica, y cuyo nombre sugiere una construccion agregada de etiquetas mas que un linaje verificable. Resulta util, en todo caso, como ejemplo de cuantizacion GGUF de un modelo pequeno con capacidad de razonamiento declarada y para experimentacion local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas qwen3_5, transformers; sin detalle en la model card) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna. Las etiquetas del repositorio mencionan `qwen3_5`, `reasoning`, `distillation`, `deepseek`, `sft`, `mtp`, `math`, `stem`, `heretic`, `uncensored`, `decensored` y `abliterated`, lo que sugiere un transformer denso de aproximadamente 4,3B parametros sometido a un proceso de destilacion y ajuste supervisado, seguido de una intervencion de tipo abliteration para reducir los rechazos. No se especifica el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo RLHF o DPO.

La presencia de ficheros `mmproj` indica que el modelo base podria incluir un proyector multimodal para entrada de imagenes, aunque no se documenta su funcionamiento ni se aportan ejemplos. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento explicitos mas alla de la etiqueta `reasoning`. Todo lo relativo a entrenamiento debe considerarse no verificado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Razonamiento declarado mediante la etiqueta `reasoning`; no se detalla si emplea etiquetas think ni como activarlas.
- Capacidad matematica y STEM declarada por las etiquetas `math` y `stem`.
- Destilacion declarada (`distillation`), sin especificar modelo profesor.
- Supuesta capacidad multimodal por la presencia de ficheros mmproj, sin documentacion de uso.
- Multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Comportamiento "uncensored/abliterated": menor tendencia a rechazar peticiones, sin garantias tecnicas documentadas.
- Soporte de tool calling y function calling: no disponible (no documentado).

## Casos de uso

- Experimentacion local en hardware de consumo: las cuantizaciones Q4_K_M (2,9 GB) y Q4_K_S (2,7 GB) permiten ejecutar el modelo en GPU con 6-8 GB de VRAM o en CPU mediante llama.cpp, lo que facilita pruebas rapidas de generacion de texto sin infraestructura dedicada.
- Prototipado de asistentes conversacionales: su naturaleza conversacional y su tamano reducido permiten iterar rapidamente en el diseno de prompts y flujos multi-turno antes de migrar a un modelo mayor.
- Generacion de texto en espanol y otros idiomas declarados: util para pruebas de traduccion o redaccion en en, zh, ko, ja, es y ru, siempre con validacion humana por la falta de benchmarks.
- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio para analizar como afecta la eliminacion de rechazos a la calidad y seguridad de las respuestas en un modelo pequeno.
- Filtrado y clasificacion de texto en pipelines ligeros: con cuantizacion Q4 puede desplegarse en entornos con recursos limitados para tareas de etiquetado o resumen, aunque sin garantias de precision documentadas.
- Educacion y demos offline: al caber en un portatil con GPU modesta, permite demostraciones de IA generativa sin conexion ni coste de API, asumiendo la ausencia de soporte oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB (Q2_K), 2,9 GB (Q4_K_M), 3,7 GB (Q6_K), 4,7 GB (Q8_0) y 8,8 GB (f16), sin contar el contexto ni el proyector multimodal.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para cuantizaciones Q4; 8-12 GB para Q8_0; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad. En entornos profesionales, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; las cuantizaciones Q2_K y Q3 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta `text-generation-inference`) y transformers con soporte GGUF; vLLM no esta confirmado para este formato.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4,3B | no disponible | Apache 2.0 | GGUF | Sin benchmarks; etiquetas de razonamiento y abliteration |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo oficial con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | Llama 3.2 Community | safetensors, GGUF | Contexto largo y amplia adopcion |
| Phi-3.5-mini-instruct | 3,8B | 131.072 tokens | MIT | safetensors, GGUF | Buen rendimiento en razonamiento y codigo |

La comparativa es orientativa: no existen datos publicados de rendimiento para este modelo, por lo que no puede establecerse una equivalencia real con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card tecnica: no es posible verificar calidad, contexto ni comportamiento real.
- El nombre del modelo agrega referencias a familias distintas (DeepSeek, Qwen3.5) sin linaje documentado; tratar la procedencia con escepticismo.
- Modelo "uncensored/abliterated": puede generar contenido inapropiado, ofensivo o inseguro; no apto para produccion sin filtros adicionales.
- Riesgo elevado de alucinacion por el tamano reducido y la falta de datos de alineacion verificables.
- Idiomas declarados sin evaluacion: el soporte de espanol, coreano, japones y ruso no esta contrastado.
- Longitud de contexto desconocida: no planificar casos de uso que dependan de ventanas largas.
- La licencia Apache 2.0 se hereda del modelo base, pero la intervencion de abliteration puede plantear problemas legales o eticos segun el uso.
- Publicacion con cero descargas y cero likes: sin comunidad ni soporte; el mantenimiento no esta garantizado.
- Los ficheros mmproj sugieren multimodalidad, pero no hay instrucciones ni ejemplos de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beefwelli/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
