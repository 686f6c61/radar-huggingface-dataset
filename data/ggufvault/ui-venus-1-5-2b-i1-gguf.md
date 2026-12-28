# ggufvault/UI-Venus-1.5-2B-i1-GGUF

## Resumen

UI-Venus-1.5-2B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo inclusionAI/UI-Venus-1.5-2B, publicada por ggufvault el 21 de diciembre de 2026. El modelo base es un modelo multimodal de tipo imagen-texto a texto orientado a tareas de interfaz grafica (GUI) y agentes, construido sobre la arquitectura `Qwen3VLForConditionalGeneration` (`qwen3_vl`) de Qwen. Con aproximadamente 2.030 millones de parametros segun los metadatos del Hub (2,44B segun la model card, discrepancia que conviene verificar), ocupa un segmento ligero que permite ejecucion local en GPU de consumo.

El problema que resuelve esta distribucion concreta es el despliegue en local: la model card indica que los ficheros GGUF se han generado con llama.cpp y estan preparados para Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La cuantizacion emplea el perfil `i1-GGUF` (iMatrix) con cuantizaciones no lineales compactas `IQ4_NL`, `IQ4_XS` e `IQ3_M`, con proteccion de tensores de salida y embeddings en `Q8_0`. Es relevante en el momento actual porque reduce el coste de memoria de un modelo de vision-lenguaje a rangos utilizables en hardware domestico, manteniendo la licencia Apache 2.0 del modelo base.

La informacion disponible no incluye detalles sobre datos de entrenamiento del modelo base, longitud de contexto ni resultados de benchmarks numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (`qwen3_vl`), vision-lenguaje |
| Parametros totales | 2.031.739.904 segun metadatos del Hub; 2,44B segun la model card (discrepancia no resuelta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil iMatrix `i1-GGUF`, con `Q8_0` en tensores de salida y embeddings); los Q_K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en el repositorio ggufvault/UI-Venus-1.5-2B-GGUF |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria declarada `transformers` |
| Modelo base | inclusionAI/UI-Venus-1.5-2B |
| Plantilla de chat | ChatML (Jinja2 embebida en `tokenizer.chat_template`, valida con `--jinja`) |
| Tokens de parada / EOS | `<\|im_end\|>`, `<\|im_start\|>` |
| Parametros de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.0 |
| Tamano del repositorio | 4,3 GB |
| Descargas y likes | 3.259 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3-VL, una arquitectura transformer multimodal que acepta entrada de imagen (y, segun la plantilla de chat, tambien video) y texto, y genera texto. La plantilla Jinja2 embebida en el GGUF define marcas especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y un modo de identificacion de imagenes (`add_vision_id`), lo que confirma el soporte de entradas visuales multiples. Ademas incluye una rama especifica para function calling con etiquetas XML `<tools>` y `<tool_call>`.

Acerca del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones como decodificacion especulativa) no hay informacion en la model card ni en los metadatos proporcionados. Lo que si documenta es el procedimiento de cuantizacion: el corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool, codigo y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil se describe como `sota_protect` con proteccion en `Q8_0` de los tensores de salida y embedding.

## Capacidades

- Generacion de texto conversacional multimodales: acepta descripciones y capturas de pantalla combinadas con texto.
- Comprension de imagenes y video segun la plantilla de chat embebida (marcas `image_pad` y `video_pad`).
- Orientacion a interfaces graficas y agentes (tags `gui`, `agent`, nombre del modelo UI-Venus): se espera capacidad para interpretar pantallas y asistir en tareas de UI.
- Tool calling / function calling estructurado en XML (`<tools>`, `<tool_call>` con JSON `name` y `arguments`), incluido en la plantilla Jinja2 del GGUF.
- Conversaciones multi-turno con plantilla ChatML.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede recibir capturas de pantalla de la aplicacion y el estado esperado de la UI, y devolver la siguiente accion o el elemento a pulsar, integrándose en un agente de pruebas de regresion que funciona en local sin coste de API.
- Asistente de accesibilidad para escritorio: con una ventana capturada como imagen, el modelo puede explicar el contenido del formulario o identificar campos y botones y responder por voz o texto, aprovechando su tamano reducido para ejecucion en portatil.
- Agente RPA con llamadas a herramientas: la plantilla incluye soporte de `<tool_call>` en JSON, por lo que un orquestador puede exponer funciones como clic, escribir o consultar base de datos y dejar que el modelo decida los argumentos a partir de la pantalla visible.
- Soporte tecnico con capturas de pantalla: un asistente de atencion al cliente puede recibir la captura del error que envia un usuario y generar instrucciones paso a paso; la licencia Apache 2.0 permite ofrecerlo en un producto comercial.
- Clasificacion y enrutado de tickets con imagen: el modelo puede etiquetar capturas entrantes (tipo de error, aplicacion afectada, severidad) en pipelines de triaje automatizados, con latencias bajas al ejecutarse en GPU de consumo.
- Prototipado rapido con Ollama o LM Studio: la disponibilidad de paquetes GGUF `IQ4_NL`/`IQ4_XS`/`IQ3_M` permite a un desarrollador probar un asistente visual local en cuestión de minutos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

La model card y los metadatos consultados no publican resultados numericos (MMLU, HumanEval, GSM8K ni los conjuntos propios de evaluacion de UI-Venus). Segun la informacion disponible:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~2 mil millones de parametros, el peso de una cuantizacion `IQ4_NL`/`IQ4_XS` deberia situarse en el orden de 1,2-1,5 GB y `IQ3_M` en el orden de 1,0-1,3 GB; el repositorio completo ocupa 4,3 GB porque incluye varias cuantizaciones. A esto se suma la memoria del proyector de vision y las KV cache, no cuantificadas en los datos disponibles.
- Cabe con holgura en GPU de consumo: cualquier GPU con 4-6 GB o mas de VRAM (RTX 3050/3060, RTX 4060, RTX 4090) deberia ser suficiente para inferencia en una sola tanda; el limite real vendra de la longitud de contexto (no disponible) y del numero de imagenes/video por peticion.
- GPU de centro de datos (A100, H100, L40S): completamente compatible, con margen para batching de alto paralelismo o contexto muy largo.
- Opciones de despliegue: llama.cpp (el GGUF esta generado con el), Ollama, LM Studio, Jan y Open WebUI, segun la model card. Las etiquetas del Hub incluyen tambien `transformers` y `endpoints_compatible`. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles. La model card unicamente proporciona los parametros de muestreo por defecto (`temperature=0.7`, `top_p=0.8`, `top_k=20`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Distribucion GGUF |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-i1-GGUF (esta ficha) | 2,03B (metadatos) / 2,44B (model card) | No disponible | Imagen + texto (y video en plantilla) | Apache 2.0 | IQ4_NL, IQ4_XS, IQ3_M |
| UI-Venus-1.5-2B (ggufvault, Q_K estandar) | Los mismos del base | No disponible | Las mismas | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| inclusionAI/UI-Venus-1.5-2B (original) | 2,44B segun model card | No disponible | Las mismas | Apache 2.0 | No disponible (pesos originales safetensors/transformers) |

No hay datos de benchmarks ni de rendimiento comparativo publicados en la informacion disponible, por lo que la comparativa se limita a parametros, distribucion y licencia.

## Limitaciones y advertencias

- Ausencia total de datos de benchmarks: no se puede verificar la calidad del modelo base ni el impacto de la cuantizacion `IQ3_M` frente a `IQ4_XS` o a las cuantizaciones Q_K estandar.
- Discrepancia de parametros: los metadatos del Hub indican 2.031.739.904 parametros y la model card 2,44B; es preciso comprobar cual corresponde al checkpoint real.
- Idiomas no declarados: no hay confirmacion de que el modelo funcione de forma fiable fuera del ingles en tareas de UI, por lo que no se recomienda para produccion en castellano sin evaluacion previa.
- Contexto desconocido: sin datos de longitud de contexto ni de comportamiento con imagenes multiples o video, el dimensionado de memoria KV cache y el numero de capturas por peticion deben calibrarse empíricamente.
- Riesgo de alucinacion en coordenadas y acciones de UI: los modelos de agentes GUI suelen generar coordenadas o selectores erroneos; en produccion conviene validar acciones antes de ejecutarlas sobre el sistema.
- Cuantizaciones IQ3_M agresivas: el modelo es pequeno y el paso a 3 bits puede degradar el razonamiento visual y la precision en llamadas a herramientas; para uso en produccion se recomienda preferir IQ4_XS o las variantes Q_K estandar del repositorio hermano.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar las condiciones del modelo base inclusionAI/UI-Venus-1.5-2B y de los datos de calibracion; conviene revisar la ficha del modelo original por si hubiera terminos adicionales.
- Esta es una cuantizacion de terceros (ggufvault), no oficial de inclusionAI: no hay garantia de mantenimiento ni de paridad exacta con la plantilla y configuracion de generacion originales.
- No hay confirmacion de soporte en servidores de alto rendimiento como vLLM o TGI; la model card solo valida llama.cpp, Ollama y derivados.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Modelo base original: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Repositorio hermano con cuantizaciones Q_K estandar: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault mencionados en la model card: https://huggingface.co/datasets/ggufvault/brand-assets
