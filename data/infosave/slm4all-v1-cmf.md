# infosave/SLM4ALL-v1-cmf

## Resumen

SLM4ALL-v1-cmf es la distribucion cuantizada en formato CMF del modelo SLM4ALL-v1, un modelo de lenguaje de 135 millones de parametros orientado a chat en ingles y disenado para ejecucion local y en dispositivos edge. Lo publica el usuario infosave sobre el modelo base slm4all/SLM4ALL-v1, y el repositorio contiene dos ficheros autonomos empaquetados para `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning.

El interes de esta ficha radica en que el modelo no se distribuye como safetensors ni GGUF, sino en un formato propietario del ecosistema cortiq (CMF) con dos niveles de cuantizacion: 8 bits (q8_2f, 145 MB) y 4 bits con GPTQ y embeddings en 8 bits (q4tp, 87 MB). La perplexity en WikiText-2 es de 15,96 y 17,29 respectivamente, frente a 15,85 de los pesos originales, lo que indica una degradacion muy contenida.

Su relevancia actual es practica: demuestra que un modelo de 135M puede ejecutarse integramente en GPU (Metal, CUDA o Vulkan) o en CPU con un consumo de memoria inferior a 1 GB incluso con prompts de 7.000 tokens, y exponerse mediante una API compatible con OpenAI con un unico binario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 135M parametros; detalles de la arquitectura no publicados en la informacion disponible) |
| Parametros totales | 135M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks cubren prompts de hasta 7.000 tokens |
| Tipos de cuantizacion | q8_2f (8 bits, por defecto) y q4tp (4 bits con GPTQ, embeddings en 8 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato del motor cortiq); ficheros `SLM4ALL-v1-q8_2f.cmf` (145 MB) y `SLM4ALL-v1-q4tp.cmf` (87 MB) con sumas SHA-256 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base slm4all/SLM4ALL-v1 mas alla de su naturaleza de modelo de lenguaje de 135M parametros para chat en ingles. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion destacable de esta distribucion es el formato y el runtime: los ficheros CMF se ejecutan en `cortiq` (version 0.9.41 o superior), un motor en Rust que selecciona backend por variable de entorno (`CMF_GPU=cuda`, `CMF_GPU=0` para CPU) y que en Mac usa Metal y en el resto de plataformas Vulkan o DX12. La variante q4tp aplica cuantizacion GPTQ a 4 bits manteniendo los embeddings en 8 bits, lo que reduce el peso a 87 MB con una perdida de perplexity de 1,33 puntos respecto a los pesos originales.

## Capacidades

- Generacion de texto y conversacion en ingles con plantilla de chat propia del modelo.
- Responde preguntas factuales sencillas (capitales, simbolos quimicos, datos basicos) y definiciones breves.
- Resumen extractivo de parrafos cortos en una frase.
- Generacion de codigo basico: el ejemplo de la model card produce una funcion Python correcta (`is_even`).
- Inferencia en modo greedy reproducible (`--greedy`) y con temperatura configurable via API.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming de respuestas y dashboard web.
- Ejecucion integra en GPU (Metal, CUDA, Vulkan, DX12) o en CPU.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente local en dispositivos edge: con 87-145 MB de pesos y menos de 1 GB de memoria pico, el modelo cabe en Raspberry Pi, portatiles sin GPU dedicada o navegadores embebidos, y responde consultas factuales y resumenes sin conexion a red.
- Servidor de chat autoalojado en una sola maquina: `cortiq serve` expone una API compatible con OpenAI en el puerto 8080, de modo que cualquier cliente Python (`openai` con `base_url` local) puede consumirlo sin reescribir integraciones existentes.
- Clasificacion y resumen de textos cortos en pipelines de datos: la ventana de contexto verificada hasta 7.000 tokens permite procesar articulos o tickets y condensarlos en una frase con latencias de primera token inferiores a 2 segundos incluso en CPU.
- Generacion de codigo auxiliar en editores y scripts: el modelo produce funciones Python sencillas; puede integrarse como autocompletado local en entornos sin acceso a APIs externas.
- Prototipado y evaluacion de motores de inferencia: al ser un modelo pequeno con dos cuantizaciones y benchmarks publicados, sirve como banco de pruebas para medir rendimiento de `cortiq` en Metal, CUDA, Vulkan y CPU antes de desplegar modelos mayores.
- Educacion y demostraciones de IA en el aula: el binario unico en Rust, sin Python ni frameworks ML, simplifica la instalacion y permite mostrar el ciclo completo de descarga, verificacion SHA-256, ejecucion y servicio HTTP en minutos.
- Chat de bajo consumo en MacBook Air M4: con 315-436 tok/s en GPU Metal y 0,21-0,81 GB de memoria pico segun longitud de prompt, es adecuado para asistentes personales que deben convivir con otras aplicaciones.

## Benchmarks y rendimiento

Calidad (perplexity en WikiText-2, 4.096 tokens):

| Modelo | Perplexity |
|---|---:|
| SLM4ALL-v1 (pesos originales) | 15,85 |
| SLM4ALL-v1-q8_2f | 15,96 |
| SLM4ALL-v1-q4tp | 17,29 |

Rendimiento en Apple M4 (MacBook Air, 24 GB, Metal, mediana de tres rondas, 192 tokens generados):

| Prompt (tokens) | Primer token q8_2f (ms) | Primer token q4tp (ms) | Decode q8_2f (tok/s) | Decode q4tp (tok/s) | Memoria pico q8_2f (GB) | Memoria pico q4tp (GB) |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 27 | 27 | 405 | 348 | 0,21 | 0,21 |
| 512 | 62 | 58 | 436 | 442 | 0,28 | 0,27 |
| 1.024 | 131 | 128 | 410 | 408 | 0,34 | 0,34 |
| 2.048 | 303 | 282 | 374 | 379 | 0,44 | 0,43 |
| 4.096 | 726 | 692 | 315 | 322 | 0,66 | 0,65 |
| 7.000 | 1.556 | 1.505 | 261 | 262 | 0,81 | 0,80 |

Rendimiento en CPU (mismo MacBook Air M4, `CMF_GPU=0`):

| Prompt (tokens) | Primer token q8_2f (ms) | Primer token q4tp (ms) | Decode q8_2f (tok/s) | Decode q4tp (tok/s) | Memoria pico q8_2f (GB) | Memoria pico q4tp (GB) |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 40 | 50 | 362 | 361 | 0,06 | 0,06 |
| 512 | 187 | 174 | 315 | 313 | 0,11 | 0,10 |
| 1.024 | 432 | 400 | 268 | 264 | 0,15 | 0,14 |
| 2.048 | 1.028 | 973 | 203 | 201 | 0,23 | 0,22 |
| 4.096 | 2.869 | 2.714 | 134 | 134 | 0,39 | 0,38 |
| 7.000 | 6.485 | 6.312 | 92 | 90 | 0,47 | 0,46 |

En NVIDIA A100-SXM4-40GB con backend CUDA la model card anuncia una seccion de resultados, pero la tabla no aparece en la informacion proporcionada; los datos concretos de A100 no estan disponibles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/GPU: el modelo completo cabe en cualquier GPU moderna. En M4 con Metal el proceso consume 0,21-0,81 GB segun longitud de prompt; en CPU, 0,06-0,47 GB.
- GPU recomendadas: funciona en Apple Silicon (Metal), NVIDIA (CUDA, con build `--features cuda`) y GPUs con Vulkan o DX12. Se ha medido en Apple M4 y en NVIDIA A100-SXM4-40GB; por tamano, cualquier GPU consumer como RTX 3060 o superior es sobrada.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU sin GPU dedicada.
- Opciones de despliegue: `cortiq-cli` (Rust, `cargo install cortiq-cli`), con subcomandos `run` y `serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es especifico de cortiq.
- Latencia y throughput: en M4 con Metal, 261-436 tok/s de decode y primer token de 27 ms (prompt de 64 tokens) a 1.556 ms (prompt de 7.000 tokens); en CPU M4, 90-362 tok/s y primer token de 40 ms a 6.485 ms. Los datos de A100 no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| SLM4ALL-v1-cmf (q8_2f / q4tp) | 135M | no disponible (probado hasta 7.000 tokens) | Apache 2.0 | CMF / cortiq (Rust) | Perplexity 15,96 / 17,29 en WikiText-2 |
| SLM4ALL-v1 (original) | 135M | no disponible | Apache 2.0 | pesos originales | Perplexity 15,85 |
| SLM4ALL-v1-Turbo-cmf | no disponible | no disponible | no disponible | CMF / cortiq | Variante para chats largos en CPU con RAM fija, citada en la model card |
| Alternativas de la misma categoria (p. ej. modelos de 100-150M en GGUF) | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos externos comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio SLM4ALL-v1.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo de 135M parametros: el conocimiento factual es limitado y el riesgo de alucinacion en preguntas abiertas o especializadas es alto. Los ejemplos de la model card son consultas muy basicas.
- No se documenta soporte de tool calling, agentes, vision ni razonamiento extendido; no es adecuado para tareas que requieran estas capacidades.
- La longitud de contexto maxima no se declara explicitamente; los benchmarks llegan a 7.000 tokens, pero no se garantiza un limite oficial.
- El servidor `cortiq serve` no comprueba API key por defecto y escucha en todas las interfaces si no se pasa `--host 127.0.0.1`; en produccion debe aislarse en red local o detras de un proxy con autenticacion.
- El formato CMF solo es consumible por `cortiq` (0.9.41 o superior); no es portable a llama.cpp, vLLM, Ollama ni TGI, lo que limita la integracion con ecosistemas existentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y procedencia de los datos de entrenamiento del modelo base, no detallados en la informacion disponible.
- No se han publicado sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/SLM4ALL-v1-cmf
- Modelo base: https://huggingface.co/slm4all/SLM4ALL-v1
- Variante Turbo para CPU: https://huggingface.co/infosave/SLM4ALL-v1-Turbo-cmf
- Motor cortiq / formato CMF: https://github.com/infosave2007/cmf
- Imagenes de rendimiento Metal: https://huggingface.co/infosave/SLM4ALL-v1-cmf/resolve/main/assets/speed_metal_en.png
- Imagenes de rendimiento CPU: https://huggingface.co/infosave/SLM4ALL-v1-cmf/resolve/main/assets/speed_cpu_en.png
- Imagenes de rendimiento CUDA: https://huggingface.co/infosave/SLM4ALL-v1-cmf/resolve/main/assets/speed_cuda_en
