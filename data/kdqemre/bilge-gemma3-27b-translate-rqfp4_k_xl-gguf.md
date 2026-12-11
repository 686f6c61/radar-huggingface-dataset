# kdqemre/Bilge-gemma3-27b-translate-RQFP4_K_XL-GGUF

## Resumen

Bilge-gemma3-27b-translate-RQFP4_K_XL-GGUF es una cuantizacion comunitaria en formato GGUF del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un derivado de Gemma 3 27B desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica e informatica de defensa de Turquia) y especializado en traduccion bidireccional ingles-turco. Esta version concreta la publica el usuario kdqemre y aplica un formato de cuantizacion propietario denominado RQFP4_K_XL, definido en un fork de llama.cpp, que comprime los pesos hasta 5,6792 bits por peso y reduce el archivo a 19,189 GB.

El interes principal de esta ficha es practico: ofrece un modelo de traduccion de 27B de parametros que cabe en una unica GPU de 24 GB (RTX 4090) manteniendo hasta 16K de contexto con cache KV en q8_0, algo que las cuantizaciones estandar de llama.cpp no consiguen con la misma calidad declarada por el autor. La contrapartida es una dependencia fuerte del fork: el llama.cpp upstream no puede cargar el archivo porque el tipo de tensor RQFP4 (general.file_type = 150) no existe en la rama oficial.

El modelo base parte de google/gemma-3-27b-pt y ha sido afinado especificamente para traduccion, no como modelo conversacional general. La cuantizacion elimina el codificador de vision (808 tensores de texto, salida atada a token_embd), por lo que el resultado es estrictamente texto. La licencia combina los Terminos de Uso de Gemma con terminos adicionales del modelo Bilge, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3 27B), cuantizado a RQFP4_K_XL |
| Parametros totales | 27B (modelo base Gemma 3 27B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16K probados (4K, 8K, 16K con cache KV q8_0); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | RQFP4_K_XL (general.file_type = 150), 5,6792 bpw; requiere fork de llama.cpp |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Gemma Terms of Use + Bilge Additional Terms |
| Formato de pesos | GGUF (19.188.785.120 bytes / 17,871 GiB); solo texto, sin vision |
| Tamano del archivo | 19,189 GB (17,871 GiB) |
| Tensores | 808 tensores de texto; codificador de vision omitido; salida atada a token_embd |
| GPU recomendada | NVIDIA RTX 4090 24 GB (probada); otras GPU de 24 GB deberian caber |
| Libreria | llama.cpp (fork RQ) |

## Arquitectura y entrenamiento

El modelo base es un derivado de Gemma 3 27B, un transformer decoder-only de Google con atencion multi-cabeza estandar y plantilla de chat propia de Gemma 3 (turnos con etiquetas start_of_turn/end_of_turn). Sobre esa base, BILGEM-AI realizo un afinado especifico para traduccion bidireccional ingles-turco, orientado a producir traducciones literales sin comentarios adicionales. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica relevante de esta publicacion no esta en el modelo sino en la cuantizacion: RQFP4_K_XL es un preset de una sola orden dentro del fork llama.cpp-rq que mantiene los tensores de alta sensibilidad en mayor precision y comprime el resto, alcanzando 5,6792 bpw. Segun el autor, preserva la calidad de traduccion del modelo original mientras permite ejecutarlo en una GPU de 24 GB con hasta 16K de contexto usando cache KV en q8_0. La cuantizacion se genero y probo con el fork en el commit 89d1030; existe un binario compatible anterior en 3da3b53f6. El fork anade tipos de tensor RQ y kernels CUDA/CPU propios que no existen en llama.cpp upstream.

## Capacidades

- Traduccion bidireccional ingles-turco e ingles-turco, con instruccion explicita de traduccion sin explicaciones adicionales.
- Traduccion literal y tecnica con decodificacion determinista (temperature 0.0) para textos legales, tablas y contenido tecnico.
- Traduccion literaria o idiomatica con temperature 0.1-0.2 y repeat_penalty 1.0-1.05.
- Procesamiento de contexto largo (hasta 16K probados) para documentos completos o conversaciones multi-turno.
- Servidor compatible con la API OpenAI (endpoint /v1/chat/completions) mediante llama-server.
- Uso interactivo por CLI con plantilla Jinja embebida.
- Capacidad de tool calling / function calling: no disponible en la informacion.
- Capacidad de agentes y razonamiento multi-paso: no disponible; el modelo esta especializado en traduccion, no en tareas generales.
- Vision: no soportada (codificador de vision omitido en esta cuantizacion).
- Audio: no soportado.

## Casos de uso

- Traduccion de documentacion tecnica ingles-turco en pipelines de CI/CD: el modelo puede integrarse como servicio llama-server y traducir ficheros de documentacion o mensajes de commit con temperature 0.0, garantizando terminologia consistente y sin comentarios anadidos.
- Localizacion de interfaces y cadenas de aplicacion: dado su enfoque en traduccion literal, es adecuado para traducir ficheros de recursos (JSON, YAML, .po) donde se requiere fidelidad y no creatividad, con contexto de 16K para procesar lotes grandes por llamada.
- Traduccion de contratos y textos legales: con decodificacion determinista y repeat_penalty bajo, el modelo produce traducciones reproducibles y auditables, apropiadas para revision humana posterior en entornos juridicos turcos.
- Atencion al cliente bilingue turco-ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 16K) para traducir consultas y respuestas en tiempo real entre agentes y clientes.
- Traduccion de articulos academicos o periodisticos: con temperature 0.1-0.2 maneja texto idiomatico y literario, util para medios o editoriales que publican en ambos idiomas.
- Procesamiento por lotes en una sola GPU de consumo: al caber en una RTX 4090 de 24 GB, permite desplegar un servicio de traduccion interno sin infraestructura de centro de datos, con throughput razonable para volumenes medios.
- Traduccion de subtitulos o transcripciones: el contexto de 16K permite procesar segmentos largos manteniendo coherencia entre frases, aunque la ausencia de vision impide procesar subtitulos incrustados en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara que la cuantizacion RQFP4_K_XL "preserva la calidad de traduccion del modelo" y que se probaron contextos de 4K, 8K y 16K en una RTX 4090 de 24 GB con escritorio activo, sin aportar metricas BLEU, COMET, MMLU ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,2 GB para los pesos; con cache KV q8_0 y contexto 16K cabe en 24 GB. Con contexto 8K o 4K se reduce el consumo y hay mas margen.
- GPU recomendadas: NVIDIA RTX 4090 24 GB (probada por el autor); otras GPU de 24 GB (RTX 3090, A10G, L4 de 24 GB, A5000) deberian caber segun el autor.
- GPU de gama alta: A100 40/80 GB y H100 permiten contextos mayores y mayor paralelismo, aunque no son necesarias para el caso de uso previsto.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB; en GPU de 16 GB o menos no cabe sin reducir contexto o aplicar cuantizaciones adicionales no documentadas.
- Despliegue: obligatorio usar el fork llama.cpp-rq (https://github.com/kdqemre/llama.cpp-rq) con soporte de tipos RQ; llama-server, llama-cli y llama-completion del fork. No funciona con llama.cpp upstream, Ollama, vLLM ni TGI en su forma actual.
- Compilacion CUDA recomendada con -DGGML_CUDA=ON -DGGML_CUDA_FA=ON -DGGML_CUDA_GRAPHS=ON y -DCMAKE_CUDA_ARCHITECTURES=89 para RTX 4090.
- Inferencia solo CPU posible pero no practica para un modelo de 27B segun el autor.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-RQFP4_K_XL (este) | 27B | 16K probados | tr, en | Gemma + Bilge Additional Terms | GGUF RQFP4, requiere fork |
| Bilge-gemma3-27b-translate (base) | 27B | no disponible | tr, en | Gemma + Bilge Additional Terms | safetensors (Hugging Face) |
| Gemma 3 27B (google/gemma-3-27b-pt) | 27B | no disponible en la informacion | multilingue | Gemma Terms of Use | safetensors, GGUF oficiales |
| Modelos de traduccion especializados tipo NLLB o MADLAD | variable | variable | multilingue | varía (CC-BY-NC en algunos casos) | safetensors, CTranslate2 |

La comparativa se limita a lo que la informacion permite: no hay datos de rendimiento para contrastar calidad de traduccion frente a alternativas. La diferencia clave frente al base es el formato y el tamano (19,189 GB frente a pesos completos en safetensors), y frente a Gemma 3 27B original, la especializacion en traduccion y la eliminacion de vision.

## Limitaciones y advertencias

- Dependencia de un fork no oficial de llama.cpp: el archivo no carga en llama.cpp upstream, Ollama, vLLM ni TGI; esto complica el mantenimiento, la actualizacion y el despliegue en produccion.
- Es una cuantizacion comunitaria, no una publicacion oficial de TUBITAK BILGEM; la calidad y el soporte no estan garantizados por el autor del modelo base.
- Solo texto: el codificador de vision ha sido eliminado, por lo que no puede procesar imagenes aunque el Gemma 3 original sea multimodal.
- Solo dos idiomas (turco e ingles); no se ha documentado comportamiento en otros idiomas y es probable que degrade.
- Especializado en traduccion: no es adecuado como modelo conversacional general, de codigo o de razonamiento; las capacidades de tool calling y agentes no estan disponibles.
- Riesgo de alucinacion y de anadir comentarios si se usa temperature alta o se modifica la instruccion; el autor recomienda no anadir explicaciones a la instruccion de usuario.
- Licencia restrictiva: Gemma Terms of Use mas Bilge Additional Terms; es necesario revisar ambas antes de cualquier uso comercial, especialmente la clausula adicional de Bilge.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de traduccion frente al modelo base ni frente a alternativas.
- VRAM ajustada: en 24 GB con contexto 16K y cache q8_0 el margen es limitado; en produccion con concurrencia (-np mayor que 1) puede no caber.
- Fecha de creacion y actualizacion (2026-12-11) posterior a la fecha actual de referencia; verificar la vigencia del repositorio y del fork antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kdqemre/Bilge-gemma3-27b-translate-RQFP4_K_XL-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Modelo fundacional: https://huggingface.co/google/gemma-3-27b-pt
- Fork de llama.cpp con soporte RQ: https://github.com/kdqemre/llama.cpp-rq
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
