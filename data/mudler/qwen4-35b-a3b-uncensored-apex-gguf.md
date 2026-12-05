# mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-GGUF es una coleccion de cuantizaciones GGUF del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de mezcla de expertos (MoE) multimodal derivado de Qwen4-35B-A3B de Qwen. Lo publica mudler, autor del proyecto LocalAI, mediante el pipeline de cuantizacion APEX, que asigna precision por rol y capa de tensor en lugar de aplicar un unico formato a todos los pesos. El resultado son ocho variantes con tamanos entre 23,64 GB y 38,01 GB que permiten ejecutar un MoE de clase 35B en hardware de gama alta de consumo.

El modelo base incorpora un bloque de prediccion multi-token (MTP) que habilita decodificacion especulativa nativa, y un proyector de vision BF16 separado (0,90 GB) que anade entrada de imagen. La nomenclatura "Uncensored" indica que el checkpoint de terceros elimina o atenua los mecanismos de rechazo del modelo original, aunque el autor de esta cuantizacion declara explicitamente que no ha evaluado ese comportamiento.

Es relevante ahora porque demuestra una via practica para servir modelos MoE multimodales grandes en un solo nodo: el autor reporta pruebas en su DGX Spark de 122 GB de memoria unificada, y las variantes Compact e I-Mini caben en configuraciones de GPU consumer con memoria agregada. La ficha debe leerse con cautela: el propio autor califica la release como "preview sin evaluar", sin perplexity, KL-divergence ni resultados de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con bloque MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato safetensors del checkpoint base); la nomenclatura comercial es 35B |
| Parametros activos | no disponible (la etiqueta A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF APEX por capas: Q5_K, IQ4_XS, Q3_K, IQ2_S, IQ2_XXS; pines Q8_0 en tensores nextn; F16 para blk.1.ple_conv1d.weight |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ocho tiers) + proyector mmproj BF16 GGUF |

Variantes disponibles y tamano en GB decimales:

| Tier | GB | Pesos de gate en capas intermedias |
|---|---:|---|
| Balanced | 38,01 | Q5_K |
| I-Balanced | 38,01 | Q5_K con guia imatrix |
| Quality | 35,43 | IQ4_XS |
| I-Quality | 35,43 | IQ4_XS con guia imatrix |
| Compact | 29,28 | Q3_K |
| I-Compact | 29,28 | Q3_K con guia imatrix |
| I-Mini | 26,22 | IQ2_S con guia imatrix |
| I-Nano | 23,64 | IQ2_XXS con guia imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento por token, adaptado al procesamiento conjunto de imagen y texto mediante un proyector multimodal separado. Incluye un bloque MTP (blk.40) con seis tensores nextn que permite decodificacion especulativa: el modelo redacta varios tokens candidatos y el decodificador principal los valida. La cuantizacion APEX preserva ese bloque en todos los tiers y fija las proyecciones eh_proj, hc_head_down y hc_head_up a Q8_0.

El checkpoint original Qwen4-35B-A3B fue entrenado por Qwen; la informacion proporcionada no detalla el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO. OpenUncensored publico una modificacion de terceros sobre ese checkpoint, y mudler convirtio los pesos indexados (incluidos los tensores MTP) a GGUF. Las variantes con prefijo I usan estadisticas de calibracion propias del checkpoint, que cubren los bloques 0 a 39; en los bloques 9 y 11 una de las 256 ranuras de experto quedo sin muestras en cada una de las tres matrices de expertos enrutados. El bloque 40 carece de cobertura imatrix, por lo que sus pesos se fijan a Q8_0 (excepto en I-Nano, donde solo las proyecciones nextn mantienen ese pin).

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla Jinja compatible con llama-server.
- Entrada de imagen: el proyector mmproj BF16 permite image-text-to-text; en la prueba del autor describio correctamente formas y colores de una imagen sintetica.
- Decodificacion especulativa mediante el bloque MTP (flag --spec-type draft-mtp en llama.cpp).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4, no verificadas en esta cuantizacion.
- Multilingue: probable herencia del modelo base, sin lista de idiomas confirmada.
- Tool calling y uso como agente: no confirmado en la informacion proporcionada.
- Modo "uncensored": el checkpoint de terceros busca reducir rechazos, pero el autor no lo ha evaluado.

## Casos de uso

- Despliegue local de un MoE multimodal en un solo nodo: con la variante Compact (29,28 GB) o I-Mini (26,22 GB) se puede servir el modelo en un servidor con 32-48 GB de VRAM o memoria unificada, cubriendo tareas de chat y descripcion de imagenes sin depender de API externa.
- Prototipado de asistentes con vision: cargando el proyector mmproj junto al GGUF en llama-mtmd-cli o llama-server se obtiene un pipeline image-text-to-text para clasificar capturas, describir diagramas o extraer informacion de documentos escaneados.
- Investigacion sobre cuantizacion: los ocho tiers permiten comparar el efecto de Q5_K, IQ4_XS, Q3_K, IQ2_S e IQ2_XXS sobre la calidad de un mismo checkpoint, util para estudiar degradacion por capas.
- Evaluacion de decodificacion especulativa: el bloque MTP conservado en todos los tiers sirve para medir la tasa de aceptacion de tokens redactados (el autor reporto 107 de 270 aceptados en una peticion con Compact) en distintos entornos de hardware.
- Generacion de codigo en pipelines internos: si se valida la calidad del modelo base, la variante Balanced (38,01 GB) ofrece la mayor fidelidad de pesos para tareas de autocompletado y refactorizacion en entornos con GPU de 48 GB o memoria unificada.
- Base para fine-tuning o destilacion: al estar en Apache 2.0, los pesos cuantizados y el checkpoint BF16 subyacente pueden usarse como punto de partida en proyectos comerciales, siempre que se respete la licencia del modelo original.
- Chat sin filtros en entornos controlados: la variante "uncensored" esta pensada para investigacion sobre comportamiento de rechazo, no para produccion orientada al publico sin moderacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los archivos son "unevaluated preview": solo se han sometido a pruebas de humo (smoke tests) y no hay perplexity, KL-divergence, calidad por tarea ni comparativas de velocidad. La unica metrica reportada es la aceptacion de 107 de 270 tokens redactados en una peticion con la variante Compact y decodificacion especulativa MTP.

## Requisitos de hardware

- VRAM estimada: entre 24 GB (I-Nano, 23,64 GB) y 40 GB (Balanced, 38,01 GB) solo para pesos; hay que sumar contexto, buffers y, si se usa vision, 0,90 GB del proyector.
- GPU recomendadas: A100 40/80 GB, H100, H200 o Blackwell para los tiers mayores; RTX 4090 (24 GB) solo alcanza I-Nano con contexto reducido; configuraciones multi-GPU o memoria unificada (DGX Spark con 122 GB, Apple Silicon de gama alta) son el objetivo natural.
- Cabe en consumer GPU: unicamente I-Nano (23,64 GB) en una RTX 4090, y con margen escaso; Compact e I-Mini requieren 32 GB o mas de memoria agregada.
- Opciones de despliegue: llama.cpp (revision 59b716523 verificada por el autor), llama-server con --jinja, llama-mtmd-cli para vision; el tag endpoints_compatible sugiere compatibilidad con APIs estilo OpenAI. vLLM, TGI y Ollama no estan verificados en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad; solo confirma que la decodificacion especulativa MTP funciono en Compact.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-APEX (este) | 56,4B totales (nominal 35B) | no disponible | Apache 2.0 | GGUF APEX, 8 tiers | Preview sin evaluar; vision via mmproj |
| Qwen4-35B-A3B (original) | 56,4B totales | no disponible | Apache 2.0 | safetensors | Modelo upstream de Qwen, sin modificacion "uncensored" |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales | no disponible | Apache 2.0 | safetensors y GGUF | Checkpoint de terceros con rechazos atenuados; fuente de esta cuantizacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks de ninguno de los tres modelos.

## Limitaciones y advertencias

- Release sin evaluar: no hay perplexity, KL-divergence ni resultados de tareas; los tiers no son rankings de calidad y el propio autor lo advierte.
- Cobertura imatrix incompleta: los bloques 9 y 11 tienen una ranura de experto sin muestras, y el bloque 40 (MTP) no tiene cobertura imatrix, con pesos fijados a Q8_0.
- Riesgo de alucinacion: no cuantificado; al no haber evaluacion, no puede descartarse degradacion adicional por la cuantizacion en los tiers bajos (IQ2_S, IQ2_XXS).
- Comportamiento "uncensored" no verificado: el autor no ha probado la tasa de rechazo; el uso en produccion orientada al publico exige moderacion externa.
- Idiomas y contexto sin confirmar: la model card no documenta lista de idiomas ni longitud de contexto, lo que impide planificar cargas de contexto largo con garantias.
- Herramientas de inferencia limitadas: solo se ha verificado llama.cpp en una revision concreta; builds anteriores no estan probados y otros motores (vLLM, TGI, Ollama) no aparecen validados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint OpenUncensored y del modelo Qwen original, ya que la modificacion de terceros puede introducir obligaciones adicionales no documentadas aqui.
- Repositorio de 256,2 GB: descargar el conjunto completo es costoso; conviene bajar solo el tier y el proyector necesarios.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Release GGUF del publicador (proyector BF16): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF/tree/81a0b3d826fcfb27cdc3a04ee91df94218a451d7
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Revision de llama.cpp verificada: https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
