# Grawnch/Inkling-2-Mini-WV-SM120

## Resumen

Inkling-2-Mini-WV-SM120 es un checkpoint cuantizado y empaquetado para inferencia del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario Grawnch bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de una distribucion optimizada del modelo base que incluye pesos en formato safetensors (10,12 GB en total, 19,2 GB de repositorio completo) junto con un runtime de inferencia propietario denominado Weave (wv_runtime) y wheels SASS precompilados para arquitecturas NVIDIA Blackwell (sm_120 y sm_120a).

El modelo resuelve el problema de ejecutar un transformer multimodal con arquitectura MoE en GPUs de consumo con memoria limitada. Segun la model card, permite ejecucion completa en VRAM de 16 GB con contexto de 32K a 128K tokens, y un modo de streaming CPU-GPU con presupuesto de 6,80 GiB que habilita GPUs de 8 GB. Incorpora decodificacion especulativa integrada y un servidor local compatible con las APIs de OpenAI y Anthropic.

La relevancia actual reside en la combinacion de contexto extremo (hasta 1.048.576 tokens segun config.json), vision nativa en BF16 y un motor de inferencia afinado para Blackwell, con metricas de throughput publicadas sobre RTX PRO 6000 y RTX 5060 Ti. El checkpoint esta pensado para Python 3.13 (cp313) y depende del runtime Weave para funcionar, lo que condiciona su portabilidad frente a formatos estandar como GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP (multi-token prediction) y decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el ratio) |
| Longitud de contexto | 1.048.576 tokens (config.json model_max_length); operativo verificado 32K-128K en 16 GB y 1M en A100 80GB |
| Tipos de cuantizacion | Pesos cuantizados propietarios (9,43 GiB); vision tower en BF16 nativo; KV cache en bf16 o q8_global |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards: embed_head_global, layers_00_05, layers_06_11, layers_12_17, layers_18_23, mtp_wv63, vision_bf16) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto a salida texto. El checkpoint WV-SM120 no reentrena el modelo: aplica cuantizacion (probablemente via NVIDIA ModelOpt, segun el tag modelopt) y lo empaqueta con pesos divididos por bloques de capas mas un modulo MTP (multi-token prediction) usado para decodificacion especulativa. Incluye una torre de vision en BF16 sin cuantizar (vision_bf16.safetensors, 636,5 MB) con paridad exacta de 0 ULP entre ejecucion en GPU y streaming por capas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO. La model card documenta que la cuantizacion mantiene una divergencia KL de 0,068819 frente al profesor FP de referencia, con un 92,422 % de acuerdo Top-1, y perplexity de validacion de 5,39794 frente a 5,30031 del profesor. La atencion usa log-scaling (n_floor=8192, alpha=0.1) para extender el contexto hasta 1M tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (verificado hasta 128K en 16 GB y 1M en A100).
- Razonamiento y matematicas: la model card reporta mejoras en decodificacion especulativa en tareas de math y code.
- Generacion de codigo, incluyendo continuacion de codigo (code_cont_512 y code_cont_2048 con throughput superior).
- Vision multimodal: entrada de imagen mas texto, con soporte de image_url, image de Anthropic e input_image de la API Responses.
- Decodificacion especulativa integrada con MTP-8, con ganancias de throughput de 1,3x a 3x segun tarea.
- Servidor local compatible con OpenAI y Anthropic (chat completions, SSE, JSON).
- Capacidad de needle-in-a-haystack a 1M tokens con recall 3/3 en posiciones 10 %, 50 % y 90 %.
- Soporte de modo thinking: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de hasta 1M tokens en un A100 80GB, o 128K en una RTX 5060 Ti de 16 GB, gracias a la ventana de contexto extendida con attention log-scaling.
- Asistencia conversacional con imagenes: al aceptar entrada image-text-to-text, sirve para soporte tecnico donde el usuario adjunta capturas de pantalla o fotos de productos, con servidor local compatible con OpenAI.
- Generacion de codigo en pipelines locales: el modo de decodificacion especulativa alcanza 646,90 tok/s en code_cont_512 sobre RTX PRO 6000, lo que lo hace viable para autocompletado en IDE o generacion de tests en CI/CD.
- Despliegue en estaciones de trabajo con GPU de 8 GB: el modo 8gb_tiered con presupuesto de 6,80 GiB permite ejecutar el modelo con vision en GPUs de gama media, util para prototipos y demos en portatiles.
- Servidor de inferencia multiusuario: con continuous batching B=32 alcanza 1.603,3 tok/s en RTX PRO 6000, adecuado para servir a varios usuarios concurrentes via API compatible.
- Recuperacion de informacion en corpus masivos: la capacidad de needle-in-a-haystack a 1M tokens con recall 3/3 lo hace apto para busqueda semantica sobre archivos de logs o bases documentales largas.
- Procesamiento de imagenes medicas o tecnicas en local: la torre de vision BF16 con paridad exacta entre modos permite analisis de imagenes sin depender de servicios en la nube, con licencia Apache-2.0.

## Benchmarks y rendimiento

| Metrica | Contexto / lote | Resultado medido |
|---|---|---|
| Decode simple M=1 | B=1 | 205,17 tok/s (RTX PRO 6000) |
| Decode especulativo | B=1, code | 275,18 tok/s |
| Decode especulativo | B=1, math | 340,03 tok/s |
| Decode especulativo | B=1, json | 287,52 tok/s |
| Decode especulativo | B=1, prose | 294,81 tok/s |
| Decode especulativo | B=1, code_cont_512 | 646,90 tok/s |
| Decode especulativo | B=1, code_cont_2048 | 550,11 tok/s |
| Decode batched | B=4 / B=8 / B=16 (2K ctx) | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill | S=512 | 8.268,2 tok/s (61,92 ms) |
| Prefill | S=2048 | 11.868,3 tok/s (172,56 ms) |
| Prefill | S=8192 | 12.411,1 tok/s (660,06 ms) |
| Prefill | S=32768 | 11.304,3 tok/s (2.898,73 ms) |
| RTX 5060 Ti 16 GB | 128K ctx, temp=1.0 | 101,85 tok/s (13,65 GiB VRAM) |
| RTX 5060 Ti 16 GB | 128K ctx, temp=0.6 | 115-130+ tok/s |
| RTX PRO 6000 | B=1 greedy | 145,96 tok/s |
| RTX PRO 6000 | B=1 especulativo | 232,91 tok/s (media 3 prompts) |
| RTX PRO 6000 | B=32 continuous batching | 1.603,3 tok/s |
| Modo 8 GB tiered | <= 6,80 GiB | 6,55 GiB pico, 123,05 tok/s especulativo |
| Servidor HTTP | Chat JSON especulativo | 273,8+ tok/s |
| Servidor HTTP | 4 streams SSE | 2,89 s (256 tokens x 4) |
| Calidad KLD vs profesor | 16.376 tokens | 0,068819 (92,422 % Top-1) |
| Perplexity All_Val | - | 5,39794 (profesor 5,30031) |
| NIAH 1M bf16 | A100 80GB | 3/3 recall, 48,41 GiB, 994,20 s prefill, 14,89 tok/s decode |
| NIAH 1M q8_global | A100 80GB | 3/3 recall, 30,97 GiB, 1.008,15 s prefill, 13,20 tok/s decode |

## Requisitos de hardware

- VRAM estimada: 13,65 GiB en modo all_vram para 128K contexto en RTX 5060 Ti; 6,55 GiB pico en modo 8gb_tiered; 48,41 GiB (bf16) o 30,97 GiB (q8_global) para 1M contexto en A100.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sm_120a) para maximo throughput; RTX 5060 Ti 16 GB para consumo; A100-SXM4-80GB para contexto de 1M tokens; arquitecturas sm_80 a sm_120a soportadas por el runtime.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB (modo all_vram) y en GPUs de 8 GB (modo tiered con streaming CPU-GPU).
- Opciones de despliegue: runtime Weave (wv_runtime v1.5.11+), servidor qfn-inkling2-serve v1.3.0, wheels SASS precompilados para win_amd64 y linux_x86_64 sobre Python 3.13. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 8.268 tok/s a S=512 y 11.304 tok/s a S=32768 en RTX PRO 6000; decode especulativo de 232-340 tok/s segun tarea; 123,05 tok/s en modo 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-WV-SM120 | no disponible (MoE) | 1.048.576 | Apache-2.0 | Runtime Weave propietario | Vision BF16, decodificacion especulativa, optimizado para Blackwell |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | Apache-2.0 | Frameworks estandar (transformers) | Modelo original sin cuantizar ni runtime especifico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia del runtime Weave: el checkpoint no es directamente cargable con transformers, vLLM o llama.cpp; requiere wv_runtime y wheels SASS especificos, lo que limita la portabilidad y ata el despliegue a las versiones publicadas por el autor.
- Compatibilidad de hardware restringida: el runtime esta compilado para sm_80 a sm_120a; GPUs mas antiguas o no NVIDIA no estan soportadas.
- Idiomas soportados no documentados: no se especifica cobertura multilingue, por lo que el rendimiento fuera del ingles es incierto.
- Riesgo de alucinacion: inherente a los modelos generativos; la model card no documenta evaluaciones de factualidad ni de sesgos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el runtime Weave y los wheels asociados podrian tener condiciones propias no detalladas en la model card.
- El checkpoint es una cuantizacion: aunque la KLD es baja (0,068819), existe una perdida de calidad medible frente al modelo FP (perplexity 5,39794 vs 5,30031).
- El modo 8 GB usa streaming CPU-GPU, con latencia mayor y dependencia del ancho de banda PCIe.
- No se documentan capacidades de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin validacion previa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Weave (binarios y requirements): https://huggingface.co/Grawnch/wv-runtime-binaries
