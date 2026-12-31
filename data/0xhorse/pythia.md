# 0xHorse/Pythia

## Resumen

Pythia es un repositorio de 0xHorse que distribuye el motor homonimo escrito en Rust junto con un modelo propio minimo: Pythia 3M, un transformer con arquitectura Llama de 3,1 millones de parametros entrenado desde cero sobre 6,5 millones de tokens de dominio publico en ingles y frances (libros de Project Gutenberg, discursos presidenciales estadounidenses y debates del Parlamento Europeo). El paquete combina el runtime (ejecutable de escritorio, terminal y build de WebAssembly de 2,3 MB) con los pesos del modelo en safetensors y GGUF, de modo que todo el flujo de inferencia y entrenamiento se ejecuta sin PyTorch, sin CUDA y sin Python en tiempo de ejecucion.

Su relevancia no esta en las marcas de rendimiento de lenguaje natural, sino en el planteamiento de ingenieria: inferencia sobre CPU, GPU via wgpu (Vulkan, DirectX 12, Metal) y navegador via WebAssembly; ajuste en caliente con LoRA sobre los pesos del propio usuario; y compatibilidad con checkpoints de Llama, Mistral, Qwen2, Qwen3 y Gemma 3 a partir de `config.json` mas safetensors, exportables a GGUF para llama.cpp, Ollama o LM Studio. Es, por tanto, una pieza didactica y de despliegue ligero mas que un modelo de proposito general.

El contexto es de 512 tokens, el vocabulario de 4.096 tokens BPE byte-level y la licencia MIT. La model card es explicita: Pythia 3M escribe texto con el estilo de lo que ha leido, pero no responde preguntas. Con 2 likes y 0 descargas en el momento de redactar la ficha, se trata de un lanzamiento muy reciente y poco validado por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 6 capas, dimension 192, FFN 512, 6 cabezas de atencion (2 para keys y values), RoPE, embeddings atados (tied embeddings) |
| Parametros totales | ~3,1 millones (denominacion "3M"); el recuento no esta verificado por Hugging Face |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | f32, f16, Q8, Q4 (distribuidos en GGUF; f16 en el ejemplo `pythia-3m-f16.gguf`) |
| Idiomas soportados | ingles, frances |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y GGUF (`pythia-3m-f16.gguf`) |

Otros datos: vocabulario de 4.096 tokens BPE byte-level entrenado junto con el modelo; archivos complementarios `config.json` y `tokenizer.json`; debe especificarse integramente el `model.safetensors` sin gguf porque no hay `pythia-3m-guf`... el repositorio incluye ambos formatos. Punto de pipeline: `text-generation`. Biblioteca declarada: `pythia`.

## Arquitectura y entrenamiento

Pythia 3M sigue la arquitectura Llama en su forma canonica: decodificador transformer con normalizacion previa a la atencion, RoPE para codificacion posicional, 6 cabezas de consulta con 2 cabezas dedicadas a keys y values (grouped-query attention), FFN de 512 unidades y atados de embeddings de entrada y salida. El objetivo de entrenamiento es la prediccion auto-regresiva de siguiente token con el objetivo estandar de entropia cruzada. El modelo se entreno en una sola pasada de datos desde inicializacion aleatoria, sin etapa de ajuste alineado: no se menciona RLHF, DPO ni SFT en la informacion disponible.

Los datos son 6,5 millones de tokens de dominio publico en ingles y frances mezclados (Project Gutenberg, discursos presidenciales estadounidenses y debates del Parlamento Europeo), tokenizados con un BPE byte-level de 4.096 entradas entrenado junto con el modelo. El parcelado de datos esta descrita en la model card. La innovacion destacable no esta en el entrenamiento de Pythia 3M sino en el motor que lo acompana: Rust con backend CPU y GPU mediante wgpu, build WebAssembly de 2,3 MB, implementacion propia de LoRA para "enseñar" correcciones al modelo en segundos, y verificacion numerica contra librerias de referencia (la model card afirma que la perdida y los gradientes quedan dentro de 3,0e-6 respecto a PyTorch + PEFT, y que el texto generado coincide con llama.cpp en decodificacion codiciosa con los mismos GGUF).

## Capacidades

- Generacion de texto autoregresiva en ingles y frances dentro de la ventana de 512 tokens.
- Continuacion estilistica de texto en el estilo de las fuentes de entrenamiento (literatura y documentos parlamentarios).
- Ajuste fino en el dispositivo con LoRA (r=16 en los benchmarks) mediante la accion "Teach" del motor, sin salir del equipo.
- Apertura y ejecucion de checkpoints externos de Llama, Mistral, Qwen2, Qwen3 y Gemma 3 leidos desde `config.json` + safetensors, con sus chat templates propios.
- Exportacion de resultados a GGUF (para llama.cpp, Ollama, LM Studio), a adaptador PEFT y a carpeta fusionada estilo Hugging Face.
- Inferencia sobre CPU, sobre GPU a traves de wgpu (Vulkan, DirectX 12, Metal) y en navegador mediante WebAssembly.
- No dispone, segun la model card, de respuesta a preguntas, tool calling, razonamiento multi-paso, vision, audio, ni capacidad de agente.

## Casos de uso

- Educacion y docencia de modelos de lenguaje: Pythia 3M acompana un curso incluido en el repositorio que explica el funcionamiento interno de un transformer real, coste de entrenamiento de aproximadamente una hora en un portatil, lo que permite ver el efecto de cada cambio de hiperparametro.
- Demostracion practica en navegador: el modelo se carga en una pestaña via WebAssembly (build de 2,3 MB) para ilustrar el ciclo completo de inferencia y ajuste sin instalacion, util en talleres y charlas.
- Experimentacion rapida con LoRA: al escribir una correccion y pulsar "Teach", el ajuste se materializa en pesos del usuario en segundos, lo que resulta adecuado para estudiar sobreajuste, olvido catastrofico y tasa de aprendizaje con un coste computacional minimo.
- Pruebas de infraestructura de inferencia: el motor sirve como banco de pruebas ligero para validar pipelines de cuantizacion (f32, f16, Q8, Q4) y la equivalencia de texto de salida con llama.cpp antes de escalar a modelos mayores.
- Prototipado de aplicaciones de escritorio en Rust: quienes desarrollan clientes locales pueden enlazar el runtime de Pythia y reutilizar su cargador de safetensors y GGUF, con soporte multiplataforma de GPU, sin arrastrar Python ni CUDA.
- Linea base academica de referencia: al ser un modelo entrenado desde cero con arquitectura Llama estandar, sirve para estudiar escalado, tokenizacion de 4.096 entradas o dinamica de aprendizaje antes de pasar a modelos de mayor escala.
- Generacion de continuaciones de texto de estilo literario o parlamentario en ingles o frances, util para prototipos de pruebas con corpus de pequeños artistas.

## Benchmarks y rendimiento

La model card publica dos experimentos, ninguno de los cuales evalua calidad linguistica de Pythia 3M frente a modelos comparables. El primero mide el motor con LoRA r=16 sobre la arquitectura SmolLM2-135M, batch 4 x 256 tokens, en la misma CPU de 2 nucleos:

| Implementacion | Tokens/s | Memoria pico |
|---|---|---|
| PyTorch 2.16 + PEFT (fp32) | 373 | 3,7 GB |
| Pythia | 255 | 1,9 GB |

El segundo mide el coste de la cuantizacion en Pythia 3M mediante perplejidad sobre un conjunto de evaluacion:

| Precision | Perplejidad |
|---|---|
| f32 | 64,75 |
| f16 | 64,75 |
| Q8 | 64,78 |
| Q4 | 67,08 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; por el tamano de 3,1 millones de pesos, la huella de pesos ronda los 12 MB en f32, 6 MB en f16, 3 MB en Q8 y 1,5 MB en Q4, y cabe en cualquier equipo moderno, incluidos moviles recientes con WebAssembly.
- GPU recomendadas: no hay requisitos especificos en la model card; el motor usa wgpu y funciona sobre cualquier GPU con Vulkan, DirectX 12 o Metal, ademas de CPU.
- GPU de consumo: si, caben en todas las GPU consumer actuales y en la mayoria de integradas; tambien se ejecuta sin GPU.
- Opciones de despliegue: ejecutable de terminal y aplicacion de escritorio del proyecto (releases de GitHub), inferencia en navegador via WebAssembly, exportacion a GGUF para llama.cpp, Ollama y LM Studio, y exportacion a adaptadores PEFT integrables en flujos Python.
- Latencia y throughput: no se han publicado cifras para Pythia 3M; las unicas mediciones disponibles son las del motor con LoRA r=16 sobre SmolLM2-135M (255 tokens/s y 1,9 GB de memoria pico en una CPU de 2 nucleos).
- Sistema operativo: la model card indica versiones para Windows y Linux; el build WebAssembly se ejecuta en cualquier navegador moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| 0xHorse/Pythia 3M | ~3,1 M | 512 | en, fr | MIT | no disponible en benchmarks estandar; perplejidad 64,75 en f32 |
| SmolLM2-135M | 135 M | no disponible en la model card | no disponible | no disponible | Referencia usada por Pythia como modelo de prueba; no se publican comparativas de calidad |
| Llama, Mistral, Qwen2, Qwen3, Gemma 3 | N/A (abiertos por Pythia Kai...) | N/A | N/A | sus propias licencias | Pythia los carga, no los evalua |

La comparativa de calidad frente a modelos de su franja no se puede realizar con los datos publicados; el proyecto lo trata como modelo de ensenanza y no como competidor de modelos generalistas.

## Limitaciones y advertencias

- Calidad linguistica muy limitada: 6,5 millones de tokens de entrenamiento y 3,1 millones de parametros producen unicamente texto que imita el estilo de las fuentes; la model card advierte que no responde preguntas.
- Ventana de contexto de 512 tokens, insuficiente para tareas que requieran documentos largos, historial extenso o razonamiento multi-paso.
- Solo ingles y frances, con cobertura sesgada hacia literatura de dominio publico y discurso politico europeo y estadounidense; no hay cobertura de castellano.
- Sin etapa de alineacion conocida (no se menciona RLHF ni DPO en la documentacion), con riesgo de continuaciones incoherentes o inapropiadas derivadas del corpus.
- El recuento de parametros de Hugging Face figura como no verificado; el tamano del repositorio aparece como 0,0 GB en el listado, lo cual no concuerda con la existencia de los archivos de pesos citados en la model card.
- El metadato de etiquetas de Pythia incluye `llama` y la etiqueta `pythia`, pero no hay resultados de calidad publicados por terceros; el modelo prescribe indicando sus propias comprobaciones, no evaluaciones independientes.
- Al ser un lanzamiento con 0 descargas y 2 likes en el momento de la ficha, no hay evidencia externa de uso en produccion.
- Licencia MIT sin restricciones comerciales explicitas; no obstante, el contenido de entrenamiento (obras de dominio publico y discursos) puede arrastrar sesgos politicos de las fuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xHorse/Pythia
- Repositorio GitHub del motor Pythia: https://github.com/PythiaLearning/pythia
- Curso de funcionamiento interno del modelo: https://github.com/PythiaLearning/pythia/tree/main/learn
- Demo web en navegador: https://pythialearning.fun/#/try
- Version publica del proyecto: https://pythialearning.fun
- Ultima release de la aplicacion de escritorio: https://github.com/PythiaLearning/pythia/releases/latest
- Seccion de comprobaciones contra librerias de referencia: https://github.com/PythiaLearning/pythia#verified-against-the-reference-implementations
- Archivo de pytest / pesos dentro del repositorio Hugging Face: carpeta `pythia-3m/` (model.safetensors, config.json, tokenizer.json, pythia-3m-f16.gguf)
