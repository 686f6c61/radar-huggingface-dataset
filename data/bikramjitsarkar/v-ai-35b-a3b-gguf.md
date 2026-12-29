# bikramjitsarkar/V-AI-35B-A3B-GGUF

## Resumen

V-AI-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo V-AI-35B-A3B, un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts desarrollado por Vikramjit Sarkar. Empaquetado para su uso con llama.cpp, incluye archivos de 4 bits (Q4_K_M, 32,7 GB) y 8 bits (Q8_0 en dos partes, 60 GB), mas un proyector de vision F16 de 0,9 GB que habilita la lectura de imagenes. El modelo esta orientado a programacion, uso de herramientas y razonamiento dentro de agentes, con ejecucion local.

El modelo base se presenta con 35B de parametros totales en arquitectura MoE con aproximadamente 3B activos (segun la nomenclatura A3B) y una ventana de contexto anunciada de un millon de tokens en la model card. La cuantizacion se realizo con tecnicas de importancia (imatrix) y expone etiquetas think con niveles de esfuerzo de razonamiento configurables. Su relevancia actual radica en ofrecer un flujo de programacion asistida y agentes sobre hardware de consumo, sin dependencia de API y con pesos abiertos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transaccional, con proyector de vision separado (mmproj) para entrada de imagen |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (etiquetado comercial como 35B) |
| Parametros activos | No disponible de forma precisa (la nomenclatura del modelo indica A3B, aproximadamente 3B activos) |
| Longitud de contexto | Hasta 1.000.000 de tokens anunciada por el autor |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits), generadas con imatrix; existen variantes aparte en 2 bits (Lite y Mini) |
| Idiomas soportados | Ingles (etiqueta `en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj F16 para vision |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts del linaje Qwen4 (referenciado en las etiquetas como `qwen4-35b-a3b`), lo que implica que en cada token se activa solo una fraccion de la red. El autor no publica detalles tecnicos del backbone (numero de capas, dimension de los expertos o dimensiones de atencion), por lo que estos datos no estan disponibles. La distribucion GGUF incluye un proyector multimodal separado (`mmproj-V-AI-35B-A3B-v2-F16.gguf`) que se carga de forma opcional para la entrada de imagenes.

Segun la model card, el ajuste se realizo sobre 474 ejemplos propios de programacion, correccion de errores y uso de herramientas, verificados manualmente por el autor. En su evaluacion interna el modelo resuelve mas tareas que el modelo base (127 frente a 122 de 160) y termina el conjunto en menos tiempo (31 frente a 36 minutos). No se indica el numero de tokens de entrenamiento total, la composicion del dataset ni si se aplicaron RLHF o DPO. La model card tambien menciona un archivo adicional opcional de Multi-Token Prediction (Vikram-MTP) para acelerar la decodificacion, aunque no detalla su implementacion.

## Capacidades

- Generacion de texto y codigo en ingles, orientada a escribir programas completos y corregir errores.
- Razonamiento con modo de pensamiento configurable: niveles `reasoning_effort` alto y bajo, y posibilidad de desactivarlo por completo; las etiquetas think aparecen en el modelo.
- Uso de herramientas (tool calling) mediante plantillas Jinja y endpoint compatible con OpenAI en llama-server.
- Capacidades de agente y flujos multi-paso para tareas de programacion.
- Entrada de imagen a traves del proyector mmproj (image-text-to-text), activada al cargar el modelo con `--mmproj`.
- Ventana de contexto de hasta un millon de tokens anunciada, adecuada para repositorios y documentos extensos.
- No se declara soporte de audio ni de otros idiomas distintos del ingles.

## Casos de uso

- Asistencia de codigo local en IDE: el modelo puede autocompletar y generar funciones enteras sin enviar el codigo a la nube, gracias a la licencia Apache 2.0 y al peso de 32,7 GB en Q4_K_M que cabe en GPUs de consumo.
- Refactorizacion y correccion de errores en repositorios: la ventana anunciada de un millon de tokens permite cargar varios archivos a la vez y analizar dependencias entre ellos.
- Agentes de programacion con tool calling: expuesto como servidor local compatible con OpenAI (`http://localhost:8080/v1`), puede integrarse en pipelines de pruebas continuas o scripts de automatizacion para ejecutar herramientas y parchear codigo.
- Revision de interfaces y capturas de pantalla: usando el proyector mmproj, el modelo puede leer imagenes para comparar disenos contra requisitos o generar codigo HTML/CSS a partir de una captura.
- Generacion rapida de prototipos web: la model card documenta demos de una sola instruccion (un juego en 35 segundos, una isla 3D y una aplicacion de presupuesto en 47 segundos cada una).
- Despliegue en entornos sin conectividad: adecuado para equipos con requisitos de confidencialidad, ya que toda la inferencia se ejecuta en la maquina local con llama.cpp.
- Chat interactivo con modo de razonamiento ajustable: se puede reducir la latencia desactivando el thinking (`enable_thinking: false`) para consultas cotidianas y activarlo para tareas complejas.

## Benchmarks y rendimiento

Los unicos datos publicados son comparativas internas entre V-AI y su modelo base:

| Metrica | V-AI | Modelo base |
|---|---|---|
| Tareas de programacion resueltas | 127/160 | 122/160 |
| Tiempo total del conjunto | 31 minutos | 36 minutos |
| Velocidad de escritura | 187 tokens/s | 177 tokens/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. En las variantes de 2 bits (V-AI Lite y V-AI Mini), el autor afirma que leen prompts largos seis veces mas rapido y escriben codigo 1,5 veces mas rapido que el archivo de 4 bits en su prueba de velocidad.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 33-36 GB para Q4_K_M (32,7 GB de archivo mas la KV cache); aproximadamente 60-65 GB para Q8_0; sumar 0,9 GB si se carga el proyector de vision F16.
- GPU recomendadas: A100 80 GB o H100 para 8 bits; dos RTX 4090 (48 GB en total) o una RTX 5090 (32 GB) para el 4 bits; para la variante 8 bits en consumer seria necesario repartir los pesos entre varias GPUs.
- Con tarjetas de 24 GB conviene usar las variantes de 2 bits (17,9 GB y 15,0 GB) o repartir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp (version b13043 o posterior), llama-server con `--jinja` y `--mmproj` para vision; el servidor expone una API compatible con OpenAI; no se mencionan vLLM, TGI ni Ollama en la documentacion.
- Latencia y throughput: la model card cita 187 tokens/s en su prueba de escritura, sin especificar el hardware empleado; el tiempo de lectura de prompts largos no esta cuantificado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| V-AI-35B-A3B (GGUF) | 35B etiquetados (56,4B segun metadatos), MoE | 1M anunciado | Apache 2.0 | Hugging Face, llama.cpp |
| Modelo base V-AI-35B-A3B | Mismo backbone | No disponible | Apache 2.0 | Hugging Face |
| V-AI Lite / V-AI Mini (2 bits) | Familia Qwen4 35B-A3B, cuantizacion 2 bits | No disponible | Apache 2.0 | Hugging Face |
| Otras variantes Qwen4 35B-A3B | No disponible en la informacion | No disponible | No disponible | No disponible |

No se dispone de datos publicados para comparar frente a modelos de otros fabricantes en la misma categoria; la informacion disponible solo permite comparar con los modelos de la propia familia del autor.

## Limitaciones y advertencias

- Modelo ajustado con solo 474 ejemplos propios; la mejora frente al base es modesta (127 frente a 122 de 160) y no se han aportado evaluaciones independientes.
- Solo declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La ventana de un millon de tokens es una afirmacion del autor sin verificacion publicada; el rendimiento en contextos extremadamente largos no esta medido.
- No se detallan sesgos conocidos, pero todos los modelos de lenguaje presentan riesgo de alucinacion y, en tareas de programacion, pueden generar APIs o dependencias inexistentes.
- La licencia Apache 2.0 permite uso comercial, con la obligacion de conservar el aviso de copyright y la licencia en las redistribuciones.
- La cuantizacion a 4 bits reduce la fidelidad respecto al original; para tareas largas de correccion de errores el autor recomienda el archivo de 4 bits, mientras que el 8 bits es el mas fiel.
- El soporte de vision depende de cargar el archivo mmproj F16 aparte; olvidarlo deshabilita la entrada de imagen silenciosamente.
- Algunos archivos referenciados en la model card pertenecen a otros repositorios del autor (variantes 2 bits, Vikram-MTP) y requieren descargas adicionales.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Modelo base: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Variante 2 bits Lite: https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF
- Variante 2 bits Mini: https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF
- Modulo MTP opcional: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Discusiones de la comunidad: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/discussions
- Demos: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF/tree/main/demos
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Canal de YouTube del autor: https://www.youtube.com/@IamVikramjit
- Discord del autor: https://discord.gg/C2HHMeweh9
