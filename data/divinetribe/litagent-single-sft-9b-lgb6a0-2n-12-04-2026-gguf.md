# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es la conversion a formato GGUF del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicado por el usuario divinetribe. El modelo original lo desarrolla allenai y esta orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), es decir, modelos conversacionales capaces de procesar imagenes junto con instrucciones en lenguaje natural. El paquete GGUF permite ejecutarlo en llama.cpp y en todos los entornos construidos sobre el (Ollama, LM Studio, Jan, koboldcpp, llama-server) en Windows, Linux y macOS, con CUDA, ROCm, Vulkan, Metal o CPU.

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration` con aproximadamente 9.700 millones de parametros, segun indica la model card del autor de la cuantizacion (los metadatos del Hub registran 9.197.093.888 parametros de pesos completos). La relevancia actual de esta publicacion radica en que pone a disposicion un modelo multimodal de ~9B en cuantizaciones GGUF de 5,8 a 9,8 GB, con projector de vision separado (F16) y verificacion empirica de carga y calidad basica en llama-server. El repositorio acumula unas 20.000 descargas y ocupa 59,0 GB en el Hub, lo que indica que incluye varias cuantizaciones y archivos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, imagen-texto-a-texto) |
| Parametros totales | 9,7B (model card); 9.197.093.888 pesos completos (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) y build MLX 4-bit en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | GGUF (conversion via `convert_hf_to_gguf.py` a BF16 y posterior `llama-quantize`); projector de vision en `mmproj-...-F16.gguf`; MLX 4-bit en repo aparte |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura declarada por el autor en la model card: `Qwen3_5ForConditionalGeneration`, con 9,7B parametros y capacidad multimodal de imagen-texto-a-texto. La conversion a GGUF se realizo con llama.cpp en el commit `859587a`, primero a BF16 y despues a cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0. Para el procesamiento de imagenes se requiere el archivo projector `mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf`, que debe situarse junto al modelo en llama.cpp o dejarse que LM Studio y Ollama lo detecten automaticamente desde el repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas del modelo base. El sufijo del nombre ("Single-SFT") sugiere una etapa de fine-tuning supervisado individual, pero no hay documentacion en la model card proporcionada que lo confirme ni que detalle su metodologia.

## Capacidades

- Generacion de texto conversacional: las pruebas del autor en llama-server confirman respuestas correctas en aritmetica simple con decodificacion greedy ("17 x 23" devuelve 391).
- Comprension de imagenes: el modelo describe contenido visual (formas, colores y texto presente en una imagen de prueba).
- Conversacion multimodal imagen-texto-a-texto: la pipeline oficial del repositorio es `image-text-to-text`.
- Razonamiento y matematicas: no hay documentacion detallada ni benchmarks, solo una verificacion aritmetica basica.
- Soporte de codigo, tool calling, function calling o agentes multietapa: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Etiquetas think, modo de razonamiento o capacidades de audio: no disponible.

## Casos de uso

- Despliegue local de un asistente multimodal en equipos sin GPU NVIDIA: los GGUF Q4_K_M (5,8 GB) y Q5_K_M (6,7 GB) se cargan en llama.cpp con 16 GB de RAM/VRAM y funcionan en CPU, Metal, ROCm o Vulkan, lo que permite correr el modelo en portatiles modestos y en macOS.
- Analisis de capturas o imagenes de bajo volumen en escritorio: con LM Studio o Ollama el modelo puede describir imagenes (formas, colores, texto visible) sin enviar datos a la nube, usando el projector F16 incluido en el repositorio.
- Integracion en pipelines de Ollama o llama-server: el repositorio es compatible con `endpoints_compatible`, de modo que puede exponerse como servidor HTTP local (`llama-server -hf ...`) y usarse como backend de aplicaciones conversacionales privadas.
- Prototipado de agentes locales en macOS: existe un build MLX 4-bit en un repositorio hermano (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit) que la model card recomienda por rendimiento superior en Mac frente a los GGUF en Metal.
- Pruebas comparativas de cuantizacion: al ofrecer cuatro niveles (Q4_K_M, Q5_K_M, Q6_K, Q8_0) de 5,8 a 9,8 GB, sirve para medir la perdida de calidad frente al uso de memoria y el speed (el autor reporta 20,0 tok/s en texto con Q4_K_M en M5 y 37,6 tok/s con Q5_K_M).
- Entornos de investigacion con requisitos de soberania de datos: un modelo multimodal de ~9B ejecutable offline en CPU o GPU consumer permite experimentar con imagen-texto sin dependencias externas, aun cuando la licencia `other` exige revisar los terminos antes de un uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos pruebas manuales en llama-server sobre un MacBook Pro M5 de 128 GB con decodificacion greedy:

| Prueba | Resultado | Estado |
|---|---|---|
| "What is 17 times 23? Reply with just the number." | 391 | pass |
| Descripcion de imagen (circulo rojo, cuadrado azul, texto "MLX 42") | Descripcion correcta de formas, colores y texto | pass |

Rendimiento declarado en M5 (llama-server, greedy): Q4_K_M 20,0 tok/s en texto y 31,6 tok/s con imagen; Q5_K_M 37,6 tok/s; Q6_K 17,4 tok/s; Q8_0 10,5 tok/s. No se indican MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion, segun la tabla del autor: Q4_K_M 5,8 GB de archivo y ~16 GB de memoria; Q5_K_M 6,7 GB y ~16 GB; Q6_K 7,6 GB y ~16 GB; Q8_0 9,8 GB y ~24 GB. La memoria indicada incluye margen sobre el tamano del archivo.
- GPU recomendadas: no se enumeran modelos concretos de GPU; el autor indica soporte de CUDA (NVIDIA), ROCm/Vulkan (AMD), Metal (Apple) y CPU. La unica plataforma medida es un MacBook Pro M5 con 128 GB.
- Cabe en GPU consumer: si, con Q4_K_M o Q5_K_M en tarjetas de 16 GB o mas; Q8_0 requiere ~24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/divinetribe/...`), LM Studio, Jan, koboldcpp; builds MLX para macOS en el repositorio hermano; vLLM y TGI no estan mencionados en la informacion disponible.
- Para vision es imprescindible descargar `mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf` y pasarlo con `--mmproj` en llama.cpp.
- Latencia/throughput: 10,5 a 37,6 tok/s en Apple M5 segun cuantizacion (valores del autor, decodificacion greedy); sin mediciones en GPU discreta.

## Comparativa con modelos similares

No hay datos de benchmarks ni descripciones de los modelos comparados en la informacion disponible; la comparativa se limita a los parametros estructurales conocidos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF (este) | 9,7B (model card) | no disponible | other | GGUF, MLX 4-bit (repo aparte) | ~20.000 descargas, 59 GB |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | no indicado en la informacion disponible | no disponible | other | no disponible | repo Hugging Face de allenai |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit | 9,7B (presumiblemente identico al base) | no disponible | other | MLX 4-bit | repo Hugging Face del autor |

No se han identificado en la informacion proporcionada otras alternativas comparables (mismo tamano y modalidad) con las que contrastar rendimiento.

## Limitaciones y advertencias

- Licencia `other`: heredada del modelo base de allenai; no se detallan sus terminos en la model card. Antes de cualquier uso comercial debe consultarse la licencia original del repositorio allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026.
- Sin benchmarks publicados: no hay MMLU, HumanEval, GSM8K, MMMU ni evaluaciones de seguridad; las unicas pruebas son dos preguntas manuales con decodificacion greedy.
- Riesgo de alucinacion no evaluado; tampoco se documenta comportamiento en tareas de larga duracion o contextos extensos, cuya longitud ademas es desconocida.
- Idiomas soportados no disponibles: la model card no declara lenguas, por lo que no puede confirmarse calidad en castellano ni en otros idiomas distintos del ingles.
- Vision dependiente del projector: sin el archivo `mmproj-...-F16.gguf` la capacidad multimodal no funciona; los errores en la carga de este archivo son un punto de fallo frecuente.
- Repositorio de 59,0 GB: incluye varias cuantizaciones; conviene descargar solo el archivo necesario para evitar consumir disco innecesario.
- Los valores de rendimiento (tok/s) provienen de una unica plataforma (Apple M5) y no estan verificados en GPU NVIDIA o AMD.
- La model card no documenta sesgos, filtros de seguridad, temperature recomendada ni uso de plantillas de prompt; deben validarse antes de produccion.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build MLX 4-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio GitHub asociado: https://github.com/nicedreamzapp/claude-code-local
- llama.cpp (herramienta de conversion y ejecucion): https://github.com/ggml-org/llama.cpp
- Ollama (ejecucion del modelo): https://ollama.com
- LM Studio (ejecucion grafica): https://lmstudio.ai
