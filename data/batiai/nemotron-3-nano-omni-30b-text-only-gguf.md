# batiai/Nemotron-3-Nano-Omni-30B-Text-Only-GGUF

## Resumen

Nemotron 3 Nano Omni 30B Text-Only GGUF es una extraccion del backbone de texto del modelo multimodal Nemotron 3 Nano Omni 30B-A3B-Reasoning de NVIDIA, empaquetado en formato GGUF por BatiAI para su uso en llama.cpp y Ollama. El modelo original combina un encoder de vision (ViT), un encoder de audio (Parakeet) y un backbone de lenguaje NemotronH MoE de 30B parametros totales con 3B activos por token. Como llama.cpp aun no soporta la arquitectura Omni completa, esta publicacion conserva unicamente el modelo de lenguaje, convertido a un `NemotronHForCausalLM` estandar.

El resultado es un modelo de razonamiento de aproximadamente 31.580 millones de parametros totales con activacion dispersa (3B activos por token), pensado para ejecucion local en Apple Silicon y otras plataformas compatibles con llama.cpp. La arquitectura hibrida Mamba + Attention permite un escalado lineal en contexto largo, y la variante Omni esta especificamente afinada para razonamiento paso a paso, lo que la diferencia del Nemotron 3 Nano estandar (orientado a uso agentico general).

Su relevancia practica radica en que ofrece capacidades de razonamiento de un modelo de 30B con un coste computacional de inferencia cercano a un 3B, y con cuantizaciones que caben en equipos de 24-36 GB de RAM unificada. La licencia NVIDIA Open Model permite uso comercial, lo que lo hace atractivo para despliegues on-device en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH MoE hibrida Mamba + Attention (extraccion text-only del backbone de Nemotron 3 Nano Omni) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B por token (30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q5_K_M (calibradas con imatrix, 200 chunks de wikitext-2) |
| Idiomas soportados | en, ko, ja, zh |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone es NemotronH, una arquitectura MoE hibrida que combina capas de espacio de estados (Mamba) con capas de atencion, lo que proporciona un escalado lineal en longitud de contexto y reduce el coste de memoria frente a un transformer denso equivalente. El modelo total tiene 31.580 millones de parametros con 3B activos por token, lo que reduce drasticamente el coste de inferencia respecto a un modelo denso del mismo tamano. La variante Omni incorpora ademas un encoder ViT para vision y un encoder Parakeet para audio, que en esta publicacion han sido eliminados: solo se conservan los tensores `language_model.*`, reempaquetados con la configuracion estandar `NemotronHForCausalLM`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la variante Omni esta "reasoning-tuned" y que produce salidas paso a paso mas fuertes que el Nemotron 3 Nano general, pero no aporta cifras. La cuantizacion se realizo directamente desde los pesos oficiales BF16 de NVIDIA con llama.cpp, usando calibracion imatrix sobre 200 chunks de wikitext-2. El autor firma los artefactos con `general.author=BatiAI`.

## Capacidades

- Generacion de texto y razonamiento paso a paso (variante especificamente afinada para razonamiento, con salidas encadenadas mas elaboradas que el Nano estandar).
- Razonamiento matematico y logico dentro de la ventana de contexto disponible.
- Generacion de codigo, aunque no se documentan benchmarks especificos de programacion.
- Soporte de tool calling / function calling (confirmado en la model card).
- Capacidades agenticas y uso en pipelines multi-paso.
- Multilinguee limitado a ingles, coreano, japones y chino.
- No incluye vision ni audio en esta publicacion (encoders eliminados); el modelo original si los soporta.
- Modo de razonamiento con etiquetas think en la variante Omni.

## Casos de uso

- Razonamiento local en Mac: ejecutar un modelo de 30B con razonamiento paso a paso en un Mac de 32 GB gracias a la cuantizacion IQ4_XS (17 GB) y a los 3B parametros activos por token, que mantienen la latencia baja.
- Automatizacion de escritorio con BatiFlow: el autor publica este modelo para su app BatiFlow, que integra mas de 57 herramientas (calendario, notas, recordatorios, archivos, correo, navegador, mensajeria); el soporte de tool calling permite encadenar acciones sobre esas herramientas de forma local y sin conexion.
- Asistente de razonamiento offline: usar Ollama (`ollama pull batiai/nemotron3-nano-omni-text:iq4`) para desplegar un asistente que resuelve problemas matematicos y logicos sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes multi-paso: el modelo puede planificar y ejecutar secuencias de llamadas a funciones en local, util para validar disenos de agentes antes de pasar a modelos mayores en produccion.
- Procesamiento de documentacion tecnica en ingles, coreano, japones o chino: resumen y extraccion de informacion de textos en esos cuatro idiomas, aprovechando el contexto largo que permite la arquitectura Mamba hibrida.
- Base para fine-tuning o evaluacion de razonamiento: al ser una extraccion text-only limpia en GGUF, sirve para comparar el comportamiento del backbone NemotronH frente a transformers densos en tareas de razonamiento, sin el coste de cargar los encoders multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM/RAM unificada estimada segun cuantizacion: IQ3_XXS ~17 GB (objetivo ~20 GB), IQ4_XS ~17 GB (objetivo ~20 GB), Q5_K_M ~25 GB (objetivo ~28 GB).
- Mac con 16 GB: IQ3_XXS e IQ4_XS funcionan con swap intenso; Q5_K_M no cabe.
- Mac con 24 GB: IQ3_XXS e IQ4_XS viables.
- Mac con 32 GB: IQ3_XXS rapido, IQ4_XS recomendado, Q5_K_M muy justo.
- Mac con 36 GB o mas: las tres cuantizaciones funcionan, Q5_K_M con la mejor calidad.
- GPU dedicadas: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090; el autor orienta el modelo a Apple Silicon y llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama (imagen oficial `batiai/nemotron3-nano-omni-text`). No se mencionan vLLM ni TGI, que no soportan esta arquitectura en el momento de la publicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron 3 Nano Omni 30B (text-only, este) | 31.580 M | 3B | no disponible | NVIDIA Open Model | Razonamiento, Mamba+Attention, tool calling, 4 idiomas |
| Nemotron 3 Nano 30B-A3B | 30B | 3B | no disponible | NVIDIA Open Model | Mismo backbone, tuning agentico general, sin razonamiento reforzado |
| Nemotron 3 Nano Omni 30B (multimodal original) | 31.580 M + encoders | 3B | no disponible | NVIDIA Open Model | Incluye vision (ViT) y audio (Parakeet); no convertible a GGUF en llama.cpp |

No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Esta publicacion elimina los encoders de vision y audio: no procesa imagenes ni audio, solo texto.
- Idiomas limitados a ingles, coreano, japones y chino; el castellano no esta entre los idiomas declarados, por lo que el rendimiento en espanol no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de razonamiento; las cadenas paso a paso no garantizan correccion factual.
- No se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La licencia NVIDIA Open Model permite uso comercial, pero conviene revisar sus terminos completos (enlace en la seccion de enlaces) antes de desplegar en produccion.
- El modelo no soporta todavia la arquitectura Omni completa en llama.cpp; el soporte multimodal esta pendiente upstream.
- La cuantizacion IQ3_XXS en equipos de 16 GB provoca swap intenso y latencia elevada; no es adecuada para uso interactivo.
- El repo ocupa 123,9 GB por incluir multiples cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batiai/Nemotron-3-Nano-Omni-30B-Text-Only-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Licencia NVIDIA Open Model: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16/blob/main/LICENSE
- Ollama: https://ollama.com/batiai/nemotron3-nano-omni-text
- BatiAI: https://bati.ai
- BatiFlow: https://flow.bati.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
