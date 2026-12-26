# litert-community/sarashina2.2-0.5b-instruct-v0.1

## Resumen
sarashina2.2-0.5b-instruct-v0.1 es un modelo de generacion de texto en japones y ingles desarrollado por SB Intuitions, ajustado para preguntas y respuestas, y convertido por la comunidad litert-community al formato `.litertlm` para su ejecucion con LiteRT-LM de Google en CPU y GPU de moviles, Mac y PC, sin conexion a internet. El modelo original es un transformer denso de tipo Llama, de aproximadamente 500 millones de parametros, 24 capas, dimension oculta de 1280, atencion GQA con proporcion 16:8 y un vocabulario de 102.400 tokens no atados, entrenado principalmente para japones. No dispone de canal de razonamiento y funciona como modelo generalista de chat.

La relevancia de esta ficha radica en que el paquete litert-community distribuye la primera conversion a LiteRT-LM del modelo, con cuantizaciones int8 e int4, y mediciones reales en dispositivos como Galaxy S26 y Mac Studio M4 Max, lo que permite ejecutar un modelo de lenguaje japones de calidad razonable en dispositivos de borde. La licencia MIT y la disponibilidad de un demo web con WebGPU y de una aplicacion Android de Google (AI Edge Gallery) facilitan su integracion y evaluacion rapida por parte de desarrolladores de aplicaciones moviles y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de tipo Llama (24 capas, hidden 1280, GQA 16:8) |
| Parametros totales | ~0,5 B (500 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de KV cache; prefill signature de 1 a 1024 en 11 tramos |
| Tipos de cuantizacion | int8 dynamic (lineal + embeddings); int4 blockwise-32 + OCTAV (lineal), embeddings int8 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en Hugging Face |
| Vocabulario | 102.400 tokens no atados |
| Tamano de archivo | int8: 871 MB; int4: 534 MB (repo completa: 2,8 GB) |
| Libreria de ejecucion | litert-lm 0.16.x |
| Formato de chat | Etiquetas `<\|user\|>`, `<\|assistant\|>`, `<\|system\|>` y `</s>` como token de parada |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de arquitectura Llama con 24 capas, dimension oculta de 1280, atencion por cabezas agrupadas (GQA) con proporcion 16:8 y un vocabulario de 102.400 tokens con embeddings y matriz de salida independientes (no atados). Es un modelo generalista sin canal de razonamiento, orientado a conversacion en japones, y preentrenado y ajustado por instrucciones por SB Intuitions para el idioma japones.

La informacion disponible no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe decodificacion especulativa ni atencion lineal. La innovacion de esta ficha reside en la conversion al formato `.litertlm` de LiteRT-LM, que permite ejecutar el modelo en smartphones, Apple Silicon y CPU convencionales sin conexion. Se ofrecen dos cuantizaciones: int8 dinamica, que se recomienda como opcion principal por su proximidad a bf16 y por no ser mas lenta que int4 en los dispositivos medidos, e int4 blockwise-32 con OCTAV en las capas lineales y embeddings en int8, un 39 % mas pequena en disco (534 MB vs 871 MB).

## Capacidades
- Generacion de texto en japones y, en menor medida, en ingles mediante chat de turns multiples.
- Razonamiento basico: calculo aritmetico, comparacion de decimales, traduccion, antonimos, dias de la semana, preguntas de cultura general y geografia.
- Soporte de conversacion multi-turno con prompt de sistema, plantilla de chat incorporada y token de parada `</s>`.
- Capacidades multilingues limitadas: el modelo esta optimizado para japones; en ingles comete errores con mayor frecuencia segun las pruebas de la model card.
- No tiene modo de pensamiento (reasoning) ni capacidades de vision, audio o generacion de imagenes.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.
- Modo streaming de tokens compatible con emojis y caracteres de sustitucion; evaluado especificamente con «😀», «𠮷» y «☔» sin caracteres U+FFFD.
- Compatible con Android (Google AI Edge Gallery), Mac (LiteRT-LM) y demo web con WebGPU.

## Casos de uso
- Asistente japones offline en movil: la aplicacion Android puede ejecutar el modelo en un Galaxy S26 con decodificacion de 36 a 40 tokens por segundo en GPU, con 0,39 s de TTFT para prompts de 321 tokens, lo que hace viable un chat fluido sin conexion.
- Clasificacion y respuesta de preguntas en japones: por ejemplo, con el conjunto JCommonsenseQA, seleccionar entre varias opciones en menos de 1 s por pregunta a partir de decodificacion int8, util para filtros de contenido o formularios moviles.
- Chat integrado en aplicaciones de escritorio para macOS: en un Mac Studio M4 Max alcanza 197 tokens/s de decodificacion y 5722 a 5754 tokens/s de prefill, lo que permite integrar un asistente local en editores o herramientas de notas sin recurrir a la nube.
- Procesamiento por lotes en CPU en servidores sin GPU: con 20 tokens/s de decodificacion en Galaxy S26 y 16 a 20 tok/s en configuraciones CPU de movil, se pueden generar resumenes breves de correos o notas japoneses en lotes nocturnos.
- Prototipado de chatbots de nicho con licencia MIT: se puede integrar un chatbot japones en una app de atencion al cliente o en sistemas de formularios de pedidos con total libertad para uso comercial, sin coste de API.
- Investigacion sobre inferencia en el borde (edge computing): el modelo sirve como caso de estudio para evaluar int8 frente a int4 en dispositivos, porque la model card documenta comparativas de precision (int8 62/100 frente a int4 65/100 en JCommonsenseQA) y de rendimiento.
- Pruebas de integracion en aplicaciones multimedia en movil: la plantilla de chat integrada y el token de parada permiten construir demos de generacion de texto en apps de notas o mensajeria sin servidor.

## Benchmarks y rendimiento

### Precision (JCommonsenseQA, primeros 100 preguntas, greedy, harness propio de la model card)
Este harness solo es comparable consigo mismo; no es equivalente a los valores oficiales de JGLUE.

| Configuracion | Aciertos |
|---|---|
| PyTorch bf16 (referencia, MPS) | 65/100 |
| LiteRT int8 (CPU) | 62/100 |
| LiteRT int4 block-32 (CPU) | 65/100 |

### Pruebas de 8 preguntas en Mac Studio M4 Max (litert-lm 0.16, greedy, 1 proceso por pregunta)

| Configuracion | Ingles | Japones |
|---|---|---|
| int8 CPU | 7/8 | 7/8 |
| int8 GPU | 6/8 | 7/8 |
| int4 CPU | 6/8 | 8/8 |
| int4 GPU | 6/8 | 8/8 |
| bf16 PyTorch (referencia) | 6/8 | 8/8 |

### Rendimiento en Galaxy S26 (SM-S942Q, Adreno, litert-lm 0.16.0, prompt de 321 tokens, 2 repeticiones)

| Archivo | Backend | Prefill (321) | Decode | TTFT | RSS pico |
|---|---|---|---|---|---|
| int8 | GPU (OpenCL) | 862–895 tok/s | 36,2–36,5 tok/s | 0,39–0,40 s | 848–849 MiB |
| int8 | CPU | 295–349 tok/s | 20,1–21,0 tok/s | 0,97–1,14 s | 1623–1625 MiB |
| int4 | GPU (OpenCL) | 661–903 tok/s | 31,8–40,3 tok/s | 0,38–0,52 s | 882–883 MiB |
| int4 | CPU | 133–135 tok/s | 18,8–19,5 tok/s | 2,44–2,47 s | 1316–1400 MiB |

En Mac Studio M4 Max con litert-lm 0.16 (GPU): decodificacion de 197 tokens/s y prefill de 5754 tok/s para int4; 197,1 tok/s de decodificacion y 5722 tok/s de prefill para int8; TTFT de 58 ms. La model card publica tambien resultados en Pixel 8a, aunque el fragmento disponible solo indica que los 1066 operadores fueron delegados a GPU sin cifras de rendimiento.

### Metricas oficiales del modelo base (segun la model card)
- Japanese MT Bench: 4,55
- Elyza-tasks-100: 2,38

## Requisitos de hardware
- VRAM/RAM estimada en inferencia: 534 MB para int4 y 871 MB para int8 en disco; el RSS pico medido en movil es de 848 a 883 MiB en GPU y de 1316 a 1625 MiB en CPU.
- Recomendacion de GPU: Apple Silicon (M4 Max), Adreno de Android (Galaxy S26) y Pixel 8a; no se han publicado resultados para A100, H100 ni RTX 4090, aunque al ser un modelo de 0,5 B cualquier GPU moderna seria suficiente.
- Cabe en GPU de consumo y en moviles: si; en Apple M4 Max funciona por GPU sin problemas, y en Android el backend GPU (OpenCL) delega los 1066 operadores de LiteRT-CL, lo que reduce latencia.
- Despliegue: LiteRT-LM (0.16.x) para CPU/GPU en moviles y Mac; web demo con WebGPU; Google AI Edge Gallery en Android. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.litertlm`; para dichas herramientas habria que usar el modelo base en formato Hugging Face.
- LATENCIA estimada: en Galaxy S26, TTFT de 0,38 a 0,52 s en GPU y de 0,97 a 2,47 s en CPU; en Mac Studio M4 Max, TTFT de 58 ms. En GPU de Galaxy S26 se alcanzan 36 a 40 tok/s de decodificacion.
- Repositorio completo: 2,8 GB, aunque solo los archivos necesarios son 534 MB (int4) u 871 MB (int8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/Libreria | Disponibilidad |
|---|---|---|---|---|---|---|
| sarashina2.2-0.5b-instruct-v0.1 (LiteRT) | ~0,5 B | 4096 | ja, en | MIT | `.litertlm` / LiteRT-LM | Hugging Face (litert-community) |
| sbintuitions/sarashina2.2-0.5b-instruct-v0.1 (base) | ~0,5 B | no disponible en la informacion | ja, en | MIT | safetensors / PyTorch (Hugging Face) | Hugging Face (sbintuitions) |
| Modelos tipo 0,5 B en formato GGUF para edge (por ejemplo Qwen2.5-0.5B-Instruct, Llama 3.2 1B) | 0,5–1 B | no disponible en la informacion | varios | variable | GGUF / llama.cpp | no verificados en esta busqueda |

No se dispone de benchmarks comparativos publicados en la informacion suministrada entre este modelo y alternativas de la misma categoria; la unica referencia cuantitativa es la tabla de JCommonsenseQA propia de la model card y las pruebas de 8 preguntas en Mac.

## Limitaciones y advertencias
- Sesgos y limitaciones de idioma: el modelo esta ajustado para japones; la model card advierte que, en su demo web, una misma pregunta obtuvo respuesta correcta en japones y sin sentido en ingles. No se han documentado sesgos concretos, pero al ser un modelo preentrenado con datos principalmente japoneses puede presentar sesgos propios de esos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasas de alucinacion. La model card menciona errores en ingles derivados del modelo base, incluso en bf16.
- Problema conocido con prompts largos en GPU: la model card advierte que en GPU, con los ajustes predeterminados y prompts por encima de unos 2048 tokens (incluyendo sistema e historial), pueden producirse repeticiones de caracteres y errores al copiar numeros largos sin mensaje de error; en esos casos recomiendan CPU.
- Vocabulario de 102.400 tokens: los embeddings y la capa de salida son costosos computacionalmente para el tamano del modelo, lo que explica por que int4 no es mas rapido que int8 en los dispositivos probados.
- Licencia MIT: permite uso comercial, redistribucion y modificacion con atribucion; no se han identificado restricciones adicionales en la informacion disponible.
- Formato propietario `.litertlm`: no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; para esos ecosistemas hay que usar el modelo base.
- Sin canal de razonamiento: no es adecuado como modelo de cadena de pensamiento para tareas de matematicas complejas, planificacion multi-paso o agentes avanzados.
- Prestaciones de GPU sin detalle completo: las cifras de Pixel 8a solo indican delegacion de operadores; no se han publicado datos de latencia para ese dispositivo.
- No hay resultados publicados de benchmarks comparativos frente a modelos de la competencia en el material disponible.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/litert-community/sarashina2.2-0.5b-instruct-v0.1
- Modelo base de SB Intuitions: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- LiteRT-LM (repositorio de Google): https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-0.5b-instruct-v0.1
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Registro de pruebas int4 en edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-0.5b-instruct-v0.1-int4/CARD.md
- Registro de pruebas int8 en edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-0.5b-instruct-v0.1-int8/CARD.md
