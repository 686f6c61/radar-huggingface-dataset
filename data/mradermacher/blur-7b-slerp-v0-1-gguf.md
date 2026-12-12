# mradermacher/Blur-7B-slerp-v0.1-GGUF

## Resumen

Blur-7B-slerp-v0.1-GGUF es la version cuantizada en formato GGUF del modelo liminerity/Blur-7B-slerp-v0.1, un merge de modelos de 7B construido con la tecnica SLERP (spherical linear interpolation) mediante mergekit y lazymergekit. El encargado de la cuantizacion es mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face que publica versiones estaticas y con imatrix de numerosos modelos open source. El modelo original es un merge que combina OpenPipe/mistral-ft-optimized-1218 y mlabonne/Marcoro14-7B-slerp, ambos derivados de la familia Mistral.

El modelo resuelve el problema de disponer de un checkpoint de 7B en formato GGUF facil de ejecutar en hardware de consumo mediante llama.cpp, Ollama u otros runners compatibles con GGUF. Al tratarse de un merge SLERP de dos modelos afinados, el objetivo tipico es combinar las fortalezas de ambos (por ejemplo, calidad de instrucciones y capacidades de chat) en un unico checkpoint sin necesidad de reentrenar.

Es relevante ahora por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y por el amplio catalogo de cuantizaciones publicado (desde Q2_K hasta f16), lo que facilita su despliegue en GPU de consumo. No obstante, la informacion publica disponible es escasa: no hay datos de benchmarks, composicion del dataset de entrenamiento ni detalles del proceso de merge mas alla de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral, segun los modelos base del merge) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un merge SLERP de dos checkpoints de 7B: OpenPipe/mistral-ft-optimized-1218 y mlabonne/Marcoro14-7B-slerp. La tecnica SLERP interpola esfericamente los pesos de ambos modelos, produciendo un checkpoint combinado sin entrenamiento adicional. El proceso se realizo con mergekit y lazymergekit, segun las etiquetas del repositorio. Al derivar de Mistral, la arquitectura subyacente es un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y RoPE, aunque no se detalla la configuracion exacta en la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en los modelos base. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio merge. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, output_tensor_quantised), y existe una variante con imatrix (quants ponderados) publicada en un repositorio separado.

## Capacidades

- Generacion de texto en ingles: modelo de chat/instrucciones derivado de merges afinados de Mistral.
- Razonamiento basico y respuesta a instrucciones, heredado de los modelos base afinados.
- Generacion de codigo y matematicas: capacidad esperable por la familia Mistral, aunque no verificada con benchmarks publicados.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede ejecutarse en llama.cpp u Ollama con cuantizaciones Q4_K_M (4,5 GB), lo que permite probar flujos de chat en un portatil con GPU de consumo sin coste de API.
- Generacion de texto en ingles para tareas de redaccion y resumen: al ser un merge afinado para instrucciones, es adecuado para tareas de transformacion de texto en pipelines por lotes con throughput alto en GPU modesta.
- Evaluacion comparativa de merges: util como checkpoint de referencia para investigar el efecto de SLERP frente a otros metodos de merge en tareas de instrucciones.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones de otras licencias de modelos.
- Base para fine-tuning ligero: al estar disponible en safetensors (modelo base) y GGUF, puede servir como punto de partida para LoRA en ingles con recursos limitados.
- Experimentacion educativa con cuantizaciones: el catalogo de cuantizaciones (de Q2_K a f16) permite estudiar el impacto de la cuantizacion en la calidad de salida en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~2,8 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (por ejemplo, RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M; las cuantizaciones Q8_0 y f16 requieren 10-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de la version no cuantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Blur-7B-slerp-v0.1-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Merge SLERP de Mistral afinados; solo ingles |
| mlabonne/Marcoro14-7B-slerp | ~7B | no disponible | no disponible | safetensors | Uno de los modelos base del merge |
| OpenPipe/mistral-ft-optimized-1218 | ~7B | no disponible | no disponible | safetensors | Otro de los modelos base del merge |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32k | Apache 2.0 | safetensors, GGUF | Referencia de la familia Mistral; contexto documentado |

Los datos de rendimiento comparado no estan disponibles; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de 7B afinados, agravado por la ausencia de benchmarks que validen su calidad.
- No hay documentacion sobre sesgos; al derivar de modelos entrenados con datos web, es esperable que herede sesgos de esos corpus.
- La longitud de contexto no esta documentada; no debe asumirse la ventana de 32k de Mistral sin verificacion.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los modelos base del merge por si imponen condiciones adicionales.
- El repositorio tiene muy pocas descargas y likes (156 y 1 en el momento de la consulta), lo que indica escasa validacion por parte de la comunidad.
- La fecha de actualizacion del repositorio (2026-12-12) es posterior a la de creacion; verificar la integridad de los archivos antes de usarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Blur-7B-slerp-v0.1-GGUF
- Modelo base: https://huggingface.co/liminerity/Blur-7B-slerp-v0.1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Blur-7B-slerp-v0.1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Blur-7B-slerp-v0.1-GGUF
- Modelo base del merge (OpenPipe): https://huggingface.co/OpenPipe/mistral-ft-optimized-1218
- Modelo base del merge (mlabonne): https://huggingface.co/mlabonne/Marcoro14-7B-slerp
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
