# Mihir-Karbelkar/tiny-30m-site-qa

## Resumen

Tiny 30M site QA es un modelo de lenguaje decoder de 30,5 millones de parametros entrenado desde cero por Mihir-Karbelkar para responder preguntas de visitantes a partir de pasajes que un sitio web recupera, y para rechazar la respuesta cuando los pasajes no la contienen. Se distribuye como un unico grafico ONNX cuantizado a int8 de 44 MB que se ejecuta en el navegador mediante el backend WASM de onnxruntime-web, sin necesidad de WebGPU. Es el modelo on-device experimental que da soporte al chat, de caracter opt-in, del sitio de portfolio del autor.

El modelo resuelve un problema acotado de RAG (retrieval-augmented generation) en el cliente: dado un conjunto de pasajes extraidos de un sitio y una pregunta, produce una respuesta con formato "evidencia primero", citando una fuente y un span literal antes de contestar, o bien una negativa explicita. La arquitectura es un transformer decoder de 8 capas con dimension oculta 512, RoPE, grouped-query attention (8 cabezas de consulta y 2 de clave-valor), QK-norm y SwiGLU, con un vocabulario de 16K tokens BPE byte-level.

Su relevancia es la demostracion de que un modelo de este tamano, entrenado con 2,5B tokens y ajustado con datos sinteticos generados por Qwen3-8B, puede ejecutarse en un movil de gama media a unas 43 tokens/s y aplicar politicas de rechazo calibradas (AUROC 0,99), aunque el propio autor advierte que en un sitio real solo acierta aproximadamente un tercio de las preguntas facticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (8 capas, d=512, RoPE, GQA 8/2, QK-norm, SwiGLU) |
| Parametros totales | 30,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda unos 2.000 caracteres de pasajes) |
| Tipos de cuantizacion | int8 dinamica con SmoothQuant en la proyeccion de salida del MLP; capas 3-4 de esa proyeccion en fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (decoder.int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de 8 capas y dimension 512, con atencion de grupos (8 cabezas de consulta, 2 de clave-valor), normalizacion QK, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). El vocabulario es un BPE byte-level de 16K tokens. El grafico ONNX unico se usa tanto para el prompt como para cada token nuevo: recibe `input_ids` int64 de forma (1, T) y un estado `past` float32 de forma (8, 2, 1, 2, 1+P, 64), y devuelve `logits` de forma (1, 16384) para la ultima posicion y `present` de forma (8, 2, 1, 2, 1+P+T, 64). La cache arranca con una ranura ficticia que el grafico enmascara, de modo que la primera llamada pasa `past` a ceros y despues se realimenta `present` token a token.

El preentrenamiento uso 2,5B tokens de FineWeb-Edu y FineWeb, con sesgo hacia paginas estructuradas (listas, precios, horarios, FAQ), y alcanzo una perdida en held-out de 3,30 nats/token. El ajuste fino se hizo sobre aproximadamente 171.000 ejemplos en formato "evidencia primero", todos generados con Qwen3-8B (Apache-2.0) sobre paginas de FineWeb y verificados: preguntas sobre paginas generales con el pasaje correcto entre pasajes de la misma y de otras paginas; preguntas en tercera persona sobre el sujeto de paginas de personas y empresas (biografias, portfolios, about-us), incluidas las que la pagina no responde; citas conservadas solo si aparecen literalmente en el pasaje; cada pregunta "no esta en el texto" revalidada contra la pagina completa; y small talk con respuesta breve sin hechos, con peticiones fuera de tema rechazadas. La exportacion aplica cuantizacion dinamica int8 con SmoothQuant en la proyeccion de salida del MLP, manteniendo en fp32 las capas 3-4 de esa proyeccion.

## Capacidades

- Generacion de texto extractiva orientada a question answering sobre pasajes recuperados.
- Respuesta con formato "evidencia primero": cita `Source N: "span literal"` seguida de `Answer: ...` en una o dos frases.
- Rechazo calibrado: emite `Source: none` y `Answer: The context does not say.` cuando los pasajes no contienen la respuesta.
- Deteccion de small talk: responde a saludos y agradecimientos con `Chat: ...` sin afirmar hechos.
- Politica de decodificacion recomendada: puntuar la probabilidad de `Source: none` tras el prompt y rechazar si es al menos 0,3; en caso contrario, decodificacion greedy con penalizacion de repeticion 1,1 y prohibicion de `:` inmediatamente despues del primer token `Source`, para forzar la cita de un numero de fuente.
- Verificacion de cita: el consumidor debe comprobar que la cita aparece realmente en la fuente citada antes de mostrar la respuesta.
- Soporte de cache KV por token, lo que permite generacion incremental en el navegador.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Chat de soporte en un portfolio o sitio corporativo: el modelo responde preguntas de visitantes sobre biografia, servicios o proyectos a partir de pasajes recuperados por el propio sitio, ejecutandose integramente en el navegador y sin enviar datos a un servidor.
- Asistente de FAQ en paginas de producto: con pasajes que contengan listas de precios, horarios o condiciones, el sesgo de preentrenamiento hacia paginas estructuradas favorece la extraccion de datos concretos.
- RAG on-device con requisitos de privacidad: al no requerir WebGPU y correr sobre WASM, encaja en entornos donde la consulta del usuario no puede salir del dispositivo, como intranets o aplicaciones de campo.
- Widget de documentacion tecnica: dado un conjunto de fragmentos de manual, responde preguntas puntuales citando el fragmento exacto, lo que facilita la trazabilidad de la respuesta.
- Filtro de abstención en pipelines RAG mayores: la cabeza de rechazo (AUROC 0,99) puede usarse como clasificador previo para decidir si conviene invocar un modelo mayor o mostrar directamente las fuentes.
- Demostracion educativa de entrenamiento y despliegue de LLM: el repositorio documenta el pipeline completo (preentrenamiento, generacion de datos sinteticos, cuantizacion y exportacion ONNX), util para cursos y prototipos.
- Respuesta a small talk en asistentes embebidos: la rama `Chat:` permite gestionar saludos y agradecimientos sin inventar hechos, reduciendo respuestas espurias en la interfaz.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC de rechazo (paginas held-out) | 0,99 |
| Rechazo correcto de preguntas no respondibles (umbral 0,3) | ~96 % |
| Rechazo incorrecto de preguntas respondibles (umbral 0,3) | ~5 % |
| Small talk con respuesta de chat | 99 % |
| Perdida en held-out (preentrenamiento) | 3,30 nats/token |
| Latencia de lectura del prompt (WASM, 4 hilos, 512 tokens, portatil) | ~0,25 s |
| Throughput en portatil (WASM, 4 hilos) | ~100 tokens/s |
| Latencia de lectura del prompt (Android de gama media) | ~0,6 s |
| Throughput en Android de gama media | ~43 tokens/s |
| Coste de la linea de evidencia | ~15-25 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 44 MB en int8, por lo que cabe holgadamente en cualquier GPU consumer y en memoria de dispositivo movil.
- GPU recomendadas: no requiere GPU; el backend objetivo es WASM de onnxruntime-web con 4 hilos. Puede ejecutarse tambien en CPU de portatil y en Android de gama media.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en telefonos moviles; el cuello de botella es la CPU y el numero de hilos WASM, no la VRAM.
- Opciones de despliegue: onnxruntime-web (WASM), onnxruntime nativo, y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,25 s para leer un prompt de 512 tokens y ~100 tokens/s en portatil; ~0,6 s y ~43 tokens/s en Android de gama media, con 4 hilos WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny 30M site QA | 30,5 M | no disponible (~2.000 caracteres de pasajes) | QA extractiva con rechazo, ONNX int8 en navegador | Apache-2.0 | Hugging Face |
| Qwen3-8B | 8B | no disponible en esta ficha | LLM generalista, generador de los datos de ajuste | Apache-2.0 | Hugging Face |
| FineWeb / FineWeb-Edu | no aplica (datasets) | no aplica | Corpus de preentrenamiento | ODC-By 1.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de QA on-device de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo califica como experimento, no como asistente de produccion.
- En un sitio personal real, donde todos los pasajes tratan de la misma persona, solo responde correctamente alrededor de un tercio de las preguntas facticas.
- Frecuentemente cita una frase real pero irrelevante y responde a partir de ella; la verificacion de que la cita existe en la fuente no detecta este fallo.
- Solo soporta ingles.
- Riesgo de alucinacion en la parte `Answer:` aunque la cita sea verificable; se recomienda mostrar siempre las fuentes junto a la respuesta.
- La ventana de contexto efectiva no se especifica; la model card solo indica que funcionan mejor unos 2.000 caracteres de pasajes.
- No dispone de tool calling, agentes, vision ni audio.
- La licencia Apache-2.0 permite uso comercial, pero los datos de preentrenamiento (FineWeb y FineWeb-Edu) estan bajo ODC-By 1.0 y sujetos a los terminos de Common Crawl, lo que exige atender a las obligaciones de atribucion de dichos corpus.
- Los datos de ajuste fino fueron generados con Qwen3-8B (Apache-2.0) sobre paginas de FineWeb; revisiones anteriores del repositorio usaron tambien OpenAssistant oasst2 (Apache-2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihir-Karbelkar/tiny-30m-site-qa
- Qwen3-8B (generador de los datos de ajuste fino): https://huggingface.co/Qwen/Qwen3-8B
- Licencia ODC-By 1.0 (datos de preentrenamiento): https://opendatacommons.org/licenses/by/1-0/
- Implementacion de referencia citada en la model card: `src/workers/tiny.worker.ts` del repositorio del portfolio del autor (no se proporciona URL directa en la informacion disponible).
