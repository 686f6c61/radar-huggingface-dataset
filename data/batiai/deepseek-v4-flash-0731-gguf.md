# batiai/DeepSeek-V4-Flash-0731-GGUF

## Resumen

DeepSeek-V4-Flash-0731 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek, en su version de refresco del 31 de julio de 2026. La ficha que nos ocupa es la cuantizacion GGUF publicada por BatiAI, un estudio especializado en IA on-device para coreano, que la distribuye con licencia MIT. El modelo resuelve el problema de ejecutar un modelo de frontera de gran tamano en hardware de consumo de gama alta, concretamente en Macs con memoria unificada abundante.

La arquitectura es un transformer MoE de 284.000 millones de parametros totales con 13.000 millones activos por token (284B-A13B), 43 capas, 256 expertos y un vocabulario de 129.280 tokens. Incorpora una atencion hibrida denominada CSA+HCA. El contexto declarado en la informacion disponible es limitado en la practica: los ejemplos de uso emplean `-c 8192`, y no se especifica la longitud maxima nativa.

La relevancia de esta publicacion es doble: por un lado, DeepSeek introduce en el refresco 0731 un nuevo formato de almacenamiento de expertos en INT8 con escalas UE8M0, lo que exige `torch>=2.7` para la conversion; por otro, BatiAI documenta y corrige un fallo de offload CUDA en su fork de llama.cpp (`bati.cpp`) que provocaba abortos en `ggml_cuda_op_concat`. Es, por tanto, una ficha util tanto para quien quiera evaluar el modelo base como para quien necesite ejecutarlo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida CSA+HCA, 43 capas, 256 expertos |
| Parametros totales | 284B (284.000 millones) |
| Parametros activos | 13B (A13B) |
| Longitud de contexto | No disponible (los ejemplos usan 8192 tokens) |
| Tipos de cuantizacion | Q3_K_M (135 GB, 4 shards), Q4_K_M (172 GB, 4 shards); Q5+ omitida deliberadamente |
| Idiomas soportados | Ingles, coreano, chino |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), derivado de pesos oficiales en FP8/INT8 con escalas UE8M0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 284.000 millones de parametros totales y 13.000 millones activos por token, distribuidos en 43 capas y 256 expertos. La innovacion arquitectonica declarada es una atencion hibrida CSA+HCA (no se detalla la expansion de las siglas en la informacion disponible). El vocabulario es de 129.280 tokens. El refresco 0731 mantiene la misma arquitectura que el V4-Flash original y cambia unicamente los pesos.

El cambio tecnico mas relevante del refresco afecta al almacenamiento: los expertos se guardan en INT8 con escalas UE8M0 (`scale_fmt: ue8m0`) en lugar de FP8 plano. Esto explica que los GGUF sean ligeramente mas grandes que los de la version anterior y que la conversion requiera `torch>=2.7` por el soporte del dtype E8M0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En el plano de la cuantizacion, BatiAI construye los GGUF directamente desde los pesos oficiales de DeepSeek pasando por un intermedio Q8_0, y firma los metadatos (`general.author: BatiAI`). No se trata de una recuantizacion de un GGUF de terceros.

## Capacidades

- Generacion de texto en ingles, coreano y chino, con fluidez verificada en coreano por el publicador.
- Razonamiento aritmetico basico: la prueba codiciosa `127+58=` devuelve `185`.
- Generacion de codigo, segun la etiqueta `coding` de la model card; no se aportan ejemplos concretos de codigo en la informacion disponible.
- Tool calling / function calling: la prueba verificada devuelve JSON exacto, `{"tool":"get_weather","args":{"city":"부산"}}`.
- Capacidades multilingues limitadas a los tres idiomas declarados; no se menciona soporte de castellano.
- No se documenta modo de razonamiento extendido (thinking mode), vision, audio ni soporte explicito de agentes multi-paso.

## Casos de uso

- Asistencia en coreano on-device: el modelo genera texto fluido en coreano sin mezcla de tokens ni bucles, lo que lo hace adecuado para aplicaciones de escritorio o moviles donde los prompts no deben salir del dispositivo, en la linea de BatiFlow.
- Tool calling en asistentes locales: la salida JSON exacta en pruebas permite integrarlo como planificador de llamadas a funciones en agentes de escritorio, con el formato `<｜User｜>...<｜Assistant｜>` gestionado por la aplicacion.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local sobre un Mac de gama alta, puede emplearse en tareas de autocompletado o refactorizacion sin enviar el codigo a la nube.
- Procesamiento de documentacion tecnica en chino e ingles: con 8.192 tokens de contexto en los ejemplos, sirve para resumir y extraer informacion de documentos de extension moderada.
- Prototipado e investigacion sobre MoE: el par Q3_K_M/Q4_K_M permite estudiar el comportamiento de un MoE de 284B en hardware de consumo, comparando la degradacion entre ambas cuantizaciones.
- Traduccion y localizacion entre los tres idiomas soportados, especialmente en el par chino-coreano, donde el publicador ha validado la calidad.
- Evaluacion comparativa de runtimes: util para contrastar `bati.cpp` frente a llama.cpp mainline (que incorporo `deepseek4` en b9840) en cargas MoE con offload CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta pruebas cualitativas codiciosas sobre la cuantizacion Q3_K_M:

| Prueba | Entrada | Salida verificada |
|---|---|---|
| Matemáticas | `127+58=` | `185` |
| Coreano | Prompts de cultura general | Texto fluido sobre Seul, bulgogi, bibimbap y kimchi, sin mezcla de tokens ni bucles |
| Tool call | Peticion de clima para Busan | `{"tool":"get_weather","args":{"city":"부산"}}` |

No se aportan datos de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada: Q3_K_M ocupa 135 GB en 4 shards; Q4_K_M ocupa 172 GB en 4 shards. El repositorio completo suma 44,9 GB de metadatos y ficheros auxiliares, pero el peso real de los pesos es el indicado por cuantizacion.
- GPU recomendadas: el publicador apunta a Macs con memoria unificada. Q3_K_M esta pensado para M4 Max de 128 GB (ajustado) hasta Mac Studio de 192 GB; Q4_K_M para M2 Ultra de 192 GB o servidores.
- Cabe en GPU de consumo: no en el sentido habitual. Requiere memoria unificada de 128-192 GB en Apple Silicon; no cabe en RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales sin offload masivo a RAM del sistema.
- Opciones de despliegue: `bati.cpp` (fork recomendado y probado por el publicador) y llama.cpp mainline desde la build b9840, que anadio soporte `deepseek4` pero no ha sido verificado por BatiAI con estos ficheros. Tambien es posible ejecutar en CPU o Metal.
- Latencia y throughput: no disponibles. La model card no aporta tokens por segundo.
- Nota critica de CUDA: el offload CUDA abortaba en `ggml_cuda_op_concat` con `GGML_ASSERT(src0->type == GGML_TYPE_F32)`; corregido en `bati.cpp`, que ahora declara soporte de concat solo para F32 y hace fallback a CPU. Los usuarios de Metal nunca se vieron afectados.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 (esta ficha, GGUF BatiAI) | 284B | 13B | No disponible | MIT | GGUF Q3_K_M / Q4_K_M | Expertos INT8 con escalas UE8M0; verificado en coreano |
| DeepSeek-V4-Flash (version original) | 284B | 13B | No disponible | MIT | GGUF previos de BatiAI | Misma arquitectura; expertos en FP8, ficheros mas pequenos |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No se aportan datos de modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- No se incluye plantilla de chat ni en el modelo original ni en el GGUF: es obligatorio aplicar manualmente el formato `<｜User｜>...<｜Assistant｜>`, lo que es una fuente frecuente de errores en produccion.
- El soporte en llama.cpp mainline no esta verificado por el publicador; hasta que lo confirme, el uso de `bati.cpp` es la via recomendada.
- El offload CUDA requiere la correccion de `ggml_cuda_op_concat`; versiones anteriores del runtime abortan.
- La cuantizacion Q3_K_M es agresiva para un MoE de 284B y puede degradar tareas de razonamiento complejo; no se aportan mediciones de esa degradacion.
- Solo se declaran ingles, coreano y chino: no hay soporte documentado de castellano, lo que limita su uso en el mercado hispanohablante sin evaluacion previa.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia MIT del modelo base se traslada a los pesos cuantizados, lo que permite uso comercial, pero conviene verificar los terminos del repositorio oficial de DeepSeek por si el refresco 0731 introduce condiciones adicionales no reflejadas aqui.
- El contexto practico documentado es de 8.192 tokens en los ejemplos; no se debe asumir una ventana mayor sin verificacion.
- El modelo tiene 156 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/batiai/DeepSeek-V4-Flash-0731-GGUF
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Runtime bati.cpp: https://github.com/batiai/bati.cpp
- Release de llama.cpp con soporte deepseek4 (b9840): https://github.com/ggml-org/llama.cpp/releases/tag/b9840
- BatiFlow (producto on-device de BatiAI): https://flow.bati.ai
- Sitio de BatiAI: https://bati.ai
- Perfil de BatiAI en Hugging Face: https://huggingface.co/batiai
- Modelo de speech-to-text relacionado: https://huggingface.co/batiai/batisay-ko-turbo
- Modelo de OCR relacionado: https://huggingface.co/batiai/batisee
