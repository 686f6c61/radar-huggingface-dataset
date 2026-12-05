# litert-community/GLiClass-Edge-v3.0-LiteRT

## Resumen

GLiClass-Edge-v3.0-LiteRT es la conversion al formato LiteRT (antes TensorFlow Lite) del clasificador de texto zero-shot `knowledgator/gliclass-edge-v3.0`, un modelo de 32,7 millones de parametros construido sobre un encoder ModernBERT. El modelo original lo desarrolla Knowledgator, mientras que esta version la publica la comunidad litert-community, orientada a despliegue en dispositivos. Resuelve el problema de clasificar texto en etiquetas arbitrarias sin reentrenamiento: recibe un texto y hasta 25 etiquetas candidatas como una unica secuencia y puntua cada etiqueta en una sola pasada hacia delante.

La relevancia de esta version concreta esta en el empaquetado: los grafos `.tflite` incluyen el encoder de 10 capas, la lectura en el token `[CLS]` y en cada token de etiqueta, los proyectores y el scorer, mientras que el host se encarga de construir la peticion, tokenizar, hacer la busqueda de embeddings y aplicar softmax o sigmoid. El repositorio ocupa 0,2 GB e incluye variantes fp32 y con pesos float16, ademas de un host Python y una app de ejemplo en Android (Kotlin).

La verificacion publicada por el autor compara los grafos con la pipeline oficial `gliclass` 0.1.20 en 552 peticiones de prueba, con coincidencia total en modo monoetiqueta y multietiqueta y diferencias de logit inferiores a 0,009. El modelo esta pensado para clasificacion en el borde (edge), con latencias de milisegundos en movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (10 capas), con read-out en `[CLS]` y en tokens de etiqueta |
| Parametros totales | 32,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 o 256 tokens segun grafo (etiquetas, prompt y texto combinados) |
| Tipos de cuantizacion | fp32 y pesos float16 (wfp16); export ONNX int8 disponible en repo externo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT), tabla de embeddings float16 en `.bin`, `tokenizer.json` |
| Tamano de los grafos | 53,7 MB (s128 fp32), 54,0 MB (s256 fp32), 27,0 MB (s128 wfp16), 27,3 MB (s256 wfp16) |
| Etiquetas maximas por peticion | 25 |
| Libreria | litert (ai-edge-litert 2.1.6 en Python; LiteRT 2.2.0 en Android) |
| Conversion | litert-torch 0.9.3 |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 10 capas y 384 dimensiones de representacion (deducido del tamano de la tabla de embeddings `[50370, 384]`), con 32,7 M de parametros. La innovacion de GLiClass respecto a un clasificador clasico es que trata la clasificacion como una tarea de lectura: construye una secuencia que combina las etiquetas candidatas, un prompt y el texto de entrada, y el modelo produce un logit por cada slot de etiqueta en una sola pasada. El read-out se toma en el token `[CLS]` y en cada token `<<LABEL>>`, y dos proyectores mas un scorer convierten esas representaciones en puntuaciones por etiqueta. El host aplica softmax (monoetiqueta) o sigmoid (multietiqueta) sobre esos logits.

El grafo LiteRT contiene el encoder, el read-out, los proyectores y el scorer; el host externo se encarga de la tokenizacion, la busqueda de filas en la tabla de embeddings y el enrutado de etiquetas. Las variantes wfp16 almacenan los 78 pesos `FULLY_CONNECTED` en float16, cada uno detras de un operador `DEQUANTIZE`, y mantienen las activaciones en float32. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de texto zero-shot con hasta 25 etiquetas candidatas por peticion.
- Modo monoetiqueta (softmax) y modo multietiqueta (sigmoid con umbral 0,5).
- Puntuacion de todas las etiquetas en una sola pasada hacia delante.
- Funciona sin PyTorch, transformers ni el paquete `gliclass`: solo requiere numpy, tokenizers, ai-edge-litert y ml_dtypes.
- Despliegue en CPU de escritorio, GPU Metal en escritorio (grafo de 128 tokens con computo FP32 explicito) y GPU o CPU de movil Android.
- Host Android en Kotlin puro con tokenizador, constructor de peticion, busqueda en tabla float16, llamada LiteRT, softmax y sigmoid.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutado de tickets de soporte: el ejemplo de la model card clasifica una incidencia de router entre etiquetas como "connectivity problem", "hardware defect" o "billing issue", con puntuaciones de 0,856 en monoetiqueta y varias etiquetas por encima de 0,95 en multietiqueta. Adecuado por su latencia de milisegundos y su capacidad de trabajar con etiquetas definidas en tiempo de ejecucion.
- Moderacion de contenido en el dispositivo: clasificar comentarios o mensajes en categorias configurables sin enviar datos a un servidor, gracias a los grafos de 27 MB con pesos float16 que caben en movil.
- Clasificacion de correo entrante en apps de correo moviles: asignar etiquetas como "factura", "soporte" o "personal" en el propio telefono usando el host Kotlin incluido.
- Etiquetado de datos para pipelines de ML: preetiquetar grandes volumenes de texto con un conjunto de clases provisional, reduciendo el trabajo de anotacion manual antes de un ajuste fino supervisado.
- Filtrado y triaje en aplicaciones de campo sin conectividad: clasificar notas o formularios en dispositivos Android con CPU o GPU, sin depender de la nube.
- Deteccion de intencion en asistentes de voz o chat embebidos: puntuar la intencion del usuario contra un catalogo cerrado de acciones antes de derivar a un sistema mayor.
- Clasificacion por lotes en servidores de bajo coste: el grafo s256 fp32 de 54 MB se ejecuta en CPU de escritorio con la API CompiledModel de Python, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son de equivalencia y latencia:

| Prueba | Resultado |
|---|---|
| Equivalencia con pipeline oficial `gliclass` 0.1.20 (CPU escritorio, 552 peticiones, monoetiqueta y multietiqueta) | Coincidencia total; ningun logit difiere mas de 0,009 |
| Equivalencia en Galaxy S26 GPU con FP32 explicito (552 peticiones) | Coincidencia total con las respuestas oficiales |
| Latencia en Galaxy S26 GPU, grafo 128 tokens | Mediana de 5,86 ms |
| Latencia en Galaxy S26 GPU, grafo 256 tokens | Mediana de 8,23 ms |
| Efecto de pesos float16 sobre 552 peticiones | Cambia 2 respuestas, ambas en empates cercanos |

## Requisitos de hardware

- VRAM/RAM: los grafos fp32 ocupan unos 54 MB y los wfp16 unos 27 MB; la tabla de embeddings float16 anade 38,7 MB. En total, menos de 150 MB para los grafos fp32 mas los host assets.
- Cabe en cualquier GPU de consumo y en telefonos moviles; no requiere GPU dedicada.
- GPU recomendadas: no aplica para escritorio; el autor verifico Metal GPU en Apple M4 Max y GPU de Galaxy S26. Cualquier GPU moderna es suficiente.
- Despliegue: API CompiledModel de LiteRT en Python (CPU y Metal GPU), API CompiledModel de Kotlin en Android (GPU y CPU). Tambien existe export ONNX en `cnmoro/gliclass-edge-v3.0-onnx` y paquetes Core ML en `FluidInference/gliclass-edge-apps-coreml`.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI; no son aplicables a este formato.
- Latencia medida: 5,86 ms (128 tokens) y 8,23 ms (256 tokens) en GPU de movil. No se publica throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLiClass-Edge-v3.0-LiteRT (este) | 32,7 M | 128/256 tokens | tflite | apache-2.0 | Version edge en LiteRT, verificada contra la pipeline oficial |
| knowledgator/gliclass-edge-v3.0 | 32,7 M | no disponible | safetensors (PyTorch) | apache-2.0 | Modelo base; requiere PyTorch y transformers |
| cnmoro/gliclass-edge-v3.0-onnx | 32,7 M | no disponible | ONNX e int8 | no disponible | Export ONNX del mismo checkpoint |
| FluidInference/gliclass-edge-apps-coreml | no disponible | no disponible | Core ML | no disponible | Ajuste fino adicional del modelo antes de convertir; pesos distintos |

No se dispone de datos de benchmarks comparativos con otros clasificadores zero-shot en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta verificado.
- Ventana de contexto muy corta: 128 o 256 tokens en total, incluyendo etiquetas, prompt y texto. Textos largos deben truncarse o dividirse.
- Limite de 25 etiquetas candidatas por peticion.
- Las variantes con pesos float16 pueden alterar respuestas en empates cercanos (2 de 552 peticiones en las pruebas del autor).
- El host es responsabilidad del usuario: tokenizacion, busqueda de embeddings y aplicacion de softmax o sigmoid no estan dentro del grafo. Un host incorrecto produce resultados incorrectos.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un clasificador, el riesgo principal es la asignacion erronea de etiquetas en entradas ambiguas.
- La licencia apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribucion incluidos (`NOTICE`, `licenses/`).
- La version Core ML de FluidInference usa pesos ajustados adicionalmente y no es equivalente a este checkpoint.
- Las verificaciones se realizaron el 2026-10-02 con versiones concretas de ai-edge-litert (2.1.6 en Python, 2.2.0 en Android); otras versiones pueden cambiar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/GLiClass-Edge-v3.0-LiteRT
- Modelo base: https://huggingface.co/knowledgator/gliclass-edge-v3.0
- LiteRT (GitHub): https://github.com/google-ai-edge/litert
- Export ONNX: https://huggingface.co/cnmoro/gliclass-edge-v3.0-onnx
- Paquetes Core ML: https://huggingface.co/FluidInference/gliclass-edge-apps-coreml
- Reproduccion de artefactos y comprobaciones: archivo `REPRODUCE.md` dentro del repositorio
