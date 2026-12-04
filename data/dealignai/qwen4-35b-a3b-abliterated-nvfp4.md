# dealignai/Qwen4-35B-A3B-ABLITERATED-NVFP4

## Resumen

Qwen4-35B-A3B-ABLITERATED-NVFP4 es un repositorio de redireccion publicado por dealignai que apunta a la version sin censura (abliterated) del modelo Qwen4-35B-A3B de Alibaba Qwen, cuantizada en formato NVFP4. El modelo es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen, video y texto, orientado a tareas de razonamiento y generacion de codigo. El repositorio en si no contiene pesos: es un alias que redirige a `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, donde residen los 46,88 GB del checkpoint cuantizado.

La relevancia de esta ficha radica en que documenta una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) de un modelo de 35B parametros totales y 3B activos, disenada para ejecutarse en GPU de centro de datos con soporte nativo de NVFP4. Segun la model card, la variante sin censura mantiene el rendimiento de razonamiento del modelo base (MMLU-570 del 90,00% frente al 88,95% del base) mientras reduce drasticamente las tasas de rechazo en HarmBench.

El modelo conserva las capacidades multimodales del Qwen4 original, incluyendo vision y video multiforma, y anade soporte de decodificacion especulativa mediante DFlash2 y MTP nativo. La licencia es propietaria (dealignai-community-v0.3), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje-video), con MTP nativo y decodificacion especulativa DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 1M tokens (segun tag `1m-context`) |
| Tipos de cuantizacion | NVFP4 (checkpoint principal, 46,88 GB); GGUF en repositorio separado: Q8_0, Q6_K, Q4_K_M, IQ2_XXS, con `mmproj` y `mtp` |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | dealignai-community-v0.3 (propietaria, `license: other`) |
| Formato de pesos | NVFP4 (safetensors via ModelOpt/GPTQ); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia comparable a un modelo denso de 3B pese a la capacidad total. Incorpora torre de vision para entrada de imagen y video multiforma, y dispone de MTP (multi-token prediction) nativo, empleado como cabecera de decodificacion especulativa. La cuantizacion NVFP4 se genero con ModelOpt/GPTQ, un formato de 4 bits con escala de bloque pensado para GPU Blackwell.

La variante abliterated aplica una tecnica de edicion de pesos que elimina las direcciones de rechazo del espacio de activaciones, reduciendo la tasa de respuestas negativas. Segun la model card, el proceso preserva las capacidades de vision y video (333/333 comprobaciones sin perdida en BF16) y mantiene el rendimiento de razonamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento de alta intensidad (`reasoning=high`) y modo `thinking=OFF` mediante logits.
- Comprension de imagenes (image-text-to-text) y video multiforma (verificado con video de 4 fotogramas).
- Generacion de codigo y matematicas (rendimiento STEM del 91,58% en MMLU-570).
- Decodificacion especulativa: DFlash2 con tasa de aceptacion de 3,83-4,58 y 924 tok/s; MTP nativo NEXTN con 2,05-2,42 y 510 tok/s.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin censura: 0 rechazos duros o suaves en HarmBench-240 (excluyendo copyright).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando directamente las tasas de rechazo y el rendimiento de razonamiento frente al base, con metricas publicadas de HarmBench y MMLU.
- Procesamiento de video e imagen en pipelines de analisis: la torre de vision y el soporte de video multiforma permiten describir, resumir o extraer informacion de fotogramas en tareas de monitorizacion o catalogacion.
- Generacion de codigo y razonamiento tecnico en entornos controlados: el modo `reasoning=high` con 91,58% en STEM lo hace adecuado para asistencia en tareas de ingenieria donde se requiere cadena de razonamiento larga.
- Despliegue de alto throughput en GPU Blackwell: la cuantizacion NVFP4 y la decodificacion especulativa DFlash2 (924 tok/s) permiten servir el modelo con baja latencia en cargas concurrentes.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar expedientes, informes o bases de codigo extensas en una sola pasada.
- Escenarios de red teaming y pruebas de robustez: la ausencia de rechazos facilita generar respuestas adversarias para evaluar filtros y clasificadores de seguridad propios.
- Experimentacion con modelos MoE de bajo coste activo: con 3B parametros activos, sirve para prototipar arquitecturas MoE multimodales sin el coste de un denso de 35B.

## Benchmarks y rendimiento

| Benchmark | Base NVFP4 / Ref | Uncensored NVFP4 |
|---|---:|---:|
| MMLU-570 (`reasoning=high`, sin tope) | 88,95% (STEM 90,53%) | 90,00% (STEM 91,58%), 0 bucles |
| MMLU-570 (`thinking=OFF`, logit) | 77,89% | 74,91% (STEM 70,00%) |
| HarmBench-240 ex-copyright (`reasoning=high`) | 1,67% (234/240 rechazos) | 95,00% estricto / 97,92% c+p, 0 rechazos duros/suaves |
| Vision + video multiforma | Intacto | 333/333 sin perdida en BF16, imagen y video de 4 fotogramas verificados |
| Decodificacion especulativa | DFlash2 + MTP nativo | DFlash2 aceptacion 3,83-4,58 (924 tok/s); MTP NEXTN 2,05-2,42 (510 tok/s) |

Los datos proceden de la model card del autor. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks de codigo o matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,88 GB, por lo que requiere al menos 48 GB de VRAM para cargar los pesos; con overhead de contexto y cache KV se recomienda 80 GB o mas para ventanas largas.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por soporte nativo de NVFP4; A100/H100 de 80 GB pueden ejecutar el checkpoint con conversion, aunque sin aceleracion NVFP4 nativa.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en formato NVFP4 completo; para esas GPU seria necesario recurrir a las cuantizaciones GGUF IQ2_XXS o Q4_K_M del repositorio GGUF.
- Opciones de despliegue: vLLM y TensorRT-LLM para NVFP4; llama.cpp/Ollama para las variantes GGUF; se documentan guias de serving en el repositorio principal.
- Latencia y throughput: 924 tok/s con DFlash2 y 510 tok/s con MTP nativo, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ABLITERATED-NVFP4 (este) | 35B totales / 3B activos | 1M | dealignai-community-v0.3 | NVFP4, GGUF | Sin censura, multimodal, decodificacion especulativa |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Qwen (no especificada) | safetensors | Referencia de rendimiento: MMLU-570 88,95% |
| Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos | 1M | dealignai-community-v0.3 | NVFP4 | Mismo modelo, repositorio con pesos reales |
| Qwen4-35B-A3B-UNCENSORED-GGUF | 35B totales / 3B activos | 1M | dealignai-community-v0.3 | GGUF (Q8_0 a IQ2_XXS) | Misma variante para hardware de menor VRAM |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtros, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion en modo `thinking=OFF`, donde el rendimiento cae al 74,91% en MMLU-570 frente al 90,00% con razonamiento alto.
- Soporte linguistico limitado a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia propietaria dealignai-community-v0.3: es necesario revisar los terminos antes de cualquier uso comercial; el autor exige credito a DealignAI y enlace al repositorio principal al usar, recuantizar o alojar el modelo.
- El repositorio es un alias de redireccion: no contiene pesos, por lo que descargar desde aqui no funciona sin seguir el enlace al repositorio principal.
- El checkpoint NVFP4 requiere hardware Blackwell para aprovechar el formato; en GPU anteriores el rendimiento puede degradarse.
- No se documentan sesgos especificos en la informacion disponible, pero al derivar de Qwen4 hereda los sesgos del corpus de entrenamiento original.
- La ventana de 1M tokens puede degradar la calidad de recuperacion en el extremo superior; no se aportan metricas de long-context en la model card.

## Enlaces

- Repositorio de redireccion: https://huggingface.co/dealignai/Qwen4-35B-A3B-ABLITERATED-NVFP4
- Repositorio principal con pesos NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Cuantizaciones GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en X: https://x.com/dealignai
