# mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-GGUF

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile es un modelo de lenguaje causal de pequeno tamano (361.821.120 parametros segun los pesos en safetensors) desarrollado por KrynexLabs y orientado a inferencia en dispositivos locales, moviles y entornos edge. Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, que facilita su ejecucion mediante llama.cpp y herramientas compatibles sin necesidad de infraestructura de GPU dedicada. El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para ingles, frances y chino.

Se trata de un modelo instructivo (chat) derivado de una base etiquetada como "Mobile", con arquitectura de tipo llama y pesos en bfloat16 en su version original. La relevancia actual del modelo reside en su reducido coste computacional: con cuantizaciones que ocupan entre 0,3 y 0,5 GB, puede desplegarse en telefonos, navegadores (via transformers.js) y sistemas embebidos, lo que lo hace util para prototipado rapido, asistentes offline y tareas de generacion de texto de baja latencia donde no es viable un modelo de mayor escala.

La informacion publica disponible es limitada: la model card del repositorio GGUF es fundamentalmente una ficha de cuantizacion generada automaticamente y no incluye detalles sobre datos de entrenamiento, ventana de contexto ni resultados de evaluacion. Esta ficha refleja esa escasez de datos de forma explicita y no inventa cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo llama, segun tags del repositorio) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors y bfloat16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base KrynexAI-1.6-350M-Instruct-Mobile se presenta como un transformer causal de tipo llama, segun las etiquetas del repositorio, con aproximadamente 361,8 millones de parametros almacenados en bfloat16. La version aqui documentada es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), que preserva la arquitectura original y solo reduce la precision de los pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni innovaciones tecnicas especificas como atencion lineal o decodificacion especulativa.

La model card del repositorio GGUF no incluye la model card del modelo base, por lo que los detalles de entrenamiento del modelo original no estan disponibles en la informacion proporcionada. El autor de la cuantizacion indica que no hay cuantizaciones ponderadas ni con imatrix disponibles en el momento de la publicacion, y que podrian solicitarse mediante una discusion en la comunidad. El repositorio incluye ademas referencias a TensorBoard y ONNX en las etiquetas, lo que sugiere que el modelo base podria haberse publicado con artefactos de entrenamiento y exportaciones a ONNX, aunque no se detalla su contenido.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como instructivo y de chat, por lo que esta pensado para mantener dialogos de tipo pregunta-respuesta.
- Generacion de texto general: al ser un modelo causal de lenguaje, puede completar y redactar texto libre.
- Multilingue limitado: declara soporte para ingles, frances y chino; no se menciona el espanol.
- Inferencia en dispositivo: disenado para ejecucion local y en entornos edge, con pesos ligeros y cuantizaciones de menos de 1 GB.
- Compatibilidad con transformers.js: la etiqueta sugiere que puede ejecutarse en navegador mediante esta libreria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Asistentes conversacionales offline en movil: el modelo puede integrarse en una aplicacion iOS o Android mediante llama.cpp para ofrecer respuestas de chat sin conexion, gracias a que las cuantizaciones Q4_K_S ocupan unos 0,4 GB y caben en la memoria de un telefono moderno.
- Prototipado rapido de interfaces de chat: un desarrollador puede levantar un servidor local con llama.cpp u Ollama y validar flujos conversacionales antes de migrar a un modelo mayor, reduciendo costes de GPU.
- Generacion de texto en navegador: mediante transformers.js y pesos GGUF o cuantizados, puede ejecutarse del lado del cliente para tareas de autocompletado o resumen de textos cortos sin enviar datos a un servidor.
- Educacion y demostraciones: su tamano reducido permite ilustrar el funcionamiento de un LLM en cursos y talleres, ejecutandolo en portatiles sin GPU dedicada.
- Filtrado y clasificacion de texto ligero: puede emplearse para tareas de etiquetado o reformulacion de frases en ingles, frances o chino dentro de pipelines de bajo coste.
- Sistemas embebidos y IoT con capacidad de texto: en dispositivos con poca RAM, una cuantizacion Q2_K de 0,3 GB permite generar respuestas breves o mensajes predefinidos en aplicaciones de domotica o asistentes de voz locales.
- Traduccion basica entre ingles, frances y chino: aunque no se documenta calidad, el soporte declarado de estos tres idiomas permite experimentar con traduccion de frases cortas en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB con Q2_K, 0,4 GB con Q4_K_S o Q4_K_M, 0,5 GB con Q8_0 y 0,8 GB con f16, segun los tamanos de archivo indicados en la model card.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 2 GB o mas de VRAM, como GTX 1050 Ti, RTX 3050, RTX 4060 o superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en muchas integradas.
- Opciones de despliegue: llama.cpp, Ollama, y herramientas compatibles con GGUF; el modelo base incluye etiquetas para transformers, ONNX y transformers.js.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en CPU y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile (GGUF) | 361,8 M | no disponible | Apache 2.0 | Hugging Face (GGUF) | Modelo instructivo ligero para edge; sin benchmarks publicados |
| Qwen2.5-0.5B-Instruct | 0,49 B | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face, GGUF, Ollama | Alternativa consolidada con contexto amplio y benchmarks publicados |
| SmolLM2-360M-Instruct | 360 M | 8 192 tokens (segun documentacion publica de Hugging Face) | Apache 2.0 | Hugging Face, GGUF | Modelo pequeno de Hugging Face con evaluaciones publicadas |
| TinyLlama-1.1B-Chat | 1,1 B | 2 048 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face, GGUF | Mayor tamano y contexto mas corto; requiere mas recursos |

Nota: los datos de contexto de los modelos comparativos provienen de su documentacion publica y no de la informacion proporcionada para este modelo; se incluyen solo como referencia orientativa. Para KrynexAI-1.6-350M-Instruct-Mobile no se dispone de datos de contexto ni de rendimiento que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta ninguna evaluacion de sesgo.
- Riesgo de alucinacion: alto esperable por el reducido tamano del modelo (361,8 M de parametros) y la ausencia de datos de alineacion publicados; no debe usarse para tareas que requieran precision factual sin verificacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte linguistico se limita a ingles, frances y chino, sin espanol declarado.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile por si difiere.
- Caveats para produccion: no hay benchmarks publicados, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card del GGUF es una ficha de cuantizacion automatica sin informacion sobre entrenamiento o evaluacion. No se recomienda su uso en produccion sin una evaluacion propia previa.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_S, con 0,3 GB, degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio entre velocidad y calidad.
- Ausencia de cuantizaciones ponderadas: no hay quants con imatrix disponibles, lo que puede afectar a la calidad en comparacion con otras publicaciones del mismo autor.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la cuantizacion: https://www.nethype.de/
