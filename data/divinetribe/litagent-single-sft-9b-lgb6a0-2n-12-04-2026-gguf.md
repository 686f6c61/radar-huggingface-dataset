# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es una build en formato GGUF del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, publicado por el usuario `divinetribe`. Se trata de una cuantizacion orientada a `llama.cpp` y a todo el ecosistema construido sobre el (LM Studio, Ollama, Jan, koboldcpp, `llama-server`), con soporte de vision mediante un fichero proyector `mmproj` separado. El modelo base pertenece a la familia LitAgent de AllenAI y esta afinado con SFT en variante "Single".

La arquitectura declarada es `Qwen3_5ForConditionalGeneration` con aproximadamente 9,7 mil millones de parametros (el Hub reporta 9.197.093.888 parametros de pesos completos). El pipeline es `image-text-to-text`, por lo que acepta imagen y texto como entrada y genera texto. El repositorio pesa 59,0 GB e incluye cuatro cuantizaciones: Q4_K_M, Q5_K_M, Q6_K y Q8_0.

Su relevancia practica es que permite ejecutar un modelo multimodal de ~9B en hardware de consumo (16-24 GB de RAM o VRAM) con CUDA, ROCm/Vulkan, Metal o CPU, algo poco habitual en modelos de vision-lenguaje de este tamano. La licencia es `other` heredada del modelo base de AllenAI, por lo que hay que revisar los terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (multimodal imagen-texto) |
| Parametros totales | 9,7B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,8 GB), Q5_K_M (6,7 GB), Q6_K (7,6 GB), Q8_0 (9,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`) |
| Formato de pesos | GGUF (llama.cpp), mas fichero proyector `mmproj-...-F16.gguf` para vision |
| Libreria | gguf / llama.cpp |
| Modelo base | allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 |
| Herramienta de conversion | llama.cpp `859587a` (`convert_hf_to_gguf.py` a BF16 + `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo vision-lenguaje que combina un codificador de imagen con un modelo de lenguaje y un proyector intermedio. El repositorio GGUF no incluye el codificador visual dentro de los ficheros de cuantizacion principales: la vision se habilita cargando el proyector `mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf` junto al modelo (en LM Studio y Ollama se detecta automaticamente; en `llama.cpp` se pasa con `--mmproj`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El sufijo "SFT" del nombre indica que el modelo base paso por un ajuste supervisado, y "Single" sugiere una variante de un solo agente o un solo turno, pero la model card no detalla el procedimiento. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La unica informacion de entrenamiento disponible es que la cuantizacion se genero con `llama.cpp` a partir del checkpoint BF16 del modelo original.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Comprension de imagen: descripcion de escenas, identificacion de formas, colores y texto presente en la imagen (validado con una imagen de prueba con un circulo rojo, un cuadrado azul y el texto "MLX 42").
- Razonamiento aritmetico basico: la prueba de 17 x 23 devuelve 391 correctamente en decodificacion greedy.
- Entrada multimodal `image-text-to-text`: imagen mas prompt de texto.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, modo agente multi-paso, audio ni modo "thinking". No disponible.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar descripciones de una o dos frases de una imagen en un portatil con 16 GB de RAM usando Q4_K_M, sin depender de APIs externas.
- Extraccion de texto en imagenes (OCR ligero): en la prueba publicada el modelo lee correctamente el texto "MLX 42" de una imagen; es util para digitalizar capturas o etiquetas sencillas, aunque no se garantiza precision en documentos densos.
- Asistente multimodal de escritorio: integrado en LM Studio u Ollama, sirve como chatbot que acepta capturas de pantalla y preguntas sobre ellas, con un consumo de 5,8-9,8 GB segun cuantizacion.
- Clasificacion y verificacion visual en pipelines internos: con `llama-server` expuesto como endpoint compatible, se puede usar para etiquetar imagenes o responder preguntas de control de calidad en entornos sin GPU dedicada (CPU o Metal).
- Prototipado de agentes con vision: al ser un modelo de ~9B con salida conversacional, encaja en pruebas de concepto de flujos agente-vision antes de escalar a modelos mayores; el nombre "LitAgent" y el sufijo "Single" apuntan a ese uso.
- Educacion y demostraciones: su bajo requisito de memoria (16 GB con Q4_K_M/Q5_K_M/Q6_K) permite ejecutarlo en aulas o equipos de desarrollo para ensenar modelos multimodales sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas funcionales y velocidad en un MacBook Pro con chip M5 y 128 GB de RAM, con decodificacion greedy:

| Prueba | Resultado | Velocidad |
|---|---|---|
| 17 x 23 (texto) | 391 (pass) | 20,0 tok/s (Q4_K_M) |
| Descripcion de imagen (formas y texto) | pass | 31,6 tok/s con imagen (Q4_K_M) |
| Q5_K_M | pass en ambas pruebas | 37,6 tok/s |
| Q6_K | pass en ambas pruebas | 17,4 tok/s |
| Q8_0 | pass en ambas pruebas | 10,5 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: 16 GB para Q4_K_M (5,8 GB de pesos), Q5_K_M (6,7 GB) y Q6_K (7,6 GB); 24 GB para Q8_0 (9,8 GB). El resto del presupuesto se consume en contexto KV y en el proyector de vision.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU con 16 GB o mas (RTX 4080/4090, RTX 3090, A100, H100) ejecuta Q4_K_M a Q6_K con holgura. En Apple Silicon funciona via Metal (probado en M5).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con Q4_K_M/Q5_K_M/Q6_K; Q8_0 requiere 24 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (`ollama run hf.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF:Q4_K_M`), LM Studio, Jan, koboldcpp. Para vision hay que cargar el `mmproj-...-F16.gguf`. Existe una build MLX 4-bit del mismo autor para Mac.
- Latencia y throughput: 20,0 tok/s en texto y 31,6 tok/s con imagen en Q4_K_M sobre M5; 37,6 tok/s en Q5_K_M; 17,4 tok/s en Q6_K; 10,5 tok/s en Q8_0. No hay datos para GPU dedicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparativa de rendimiento fiable. A nivel de categoria (multimodal ~9B en GGUF), las alternativas habituales serian:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LitAgent-Single-SFT-9B (esta ficha) | 9,7B | no disponible | other | GGUF + mmproj |
| Qwen2.5-VL-7B | 7B | no disponible en esta ficha | Apache 2.0 (segun el proyecto Qwen) | safetensors, GGUF comunitario |
| Llama 3.2 Vision 11B | 11B | no disponible en esta ficha | Llama Community License | safetensors, GGUF comunitario |
| Gemma 3 12B (vision) | 12B | no disponible en esta ficha | Gemma Terms | safetensors, GGUF comunitario |

Los datos de contexto y rendimiento de las alternativas no se han verificado en la informacion proporcionada y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Licencia `other`: los terminos exactos no se detallan en la model card; hay que revisar la licencia del modelo base de AllenAI antes de cualquier uso comercial.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; las pruebas son dos preguntas aisladas con decodificacion greedy.
- Vision dependiente del proyector: sin el fichero `mmproj-...-F16.gguf` el modelo no procesa imagenes; en `llama.cpp` hay que pasarlo explicitamente con `--mmproj`.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento fuera del ingles.
- Longitud de contexto no disponible: no se debe planificar un uso con ventanas largas sin verificarla en el modelo base.
- Es una cuantizacion de terceros: el autor de la build es `divinetribe`, no AllenAI; la calidad depende de la conversion a BF16 y del proceso de cuantizacion de `llama.cpp`.
- El nombre incluye una fecha futura (12-04-2026) y el modelo fue creado el 2026-12-14; conviene verificar la procedencia y el estado del modelo base antes de adoptarlo en produccion.
- No se documenta soporte de tool calling ni de modo agente multi-paso, pese al nombre "LitAgent".

## Enlaces

- Repositorio GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build MLX 4-bit del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
