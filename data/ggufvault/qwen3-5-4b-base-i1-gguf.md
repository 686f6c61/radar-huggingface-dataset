# ggufvault/Qwen3.5-4B-Base-i1-GGUF

## Resumen

Qwen3.5-4B-Base-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault el 20 de diciembre de 2026 y actualizada el 24 de diciembre del mismo ano. Se trata de un modelo de generacion de texto de unos 4,66 mil millones de parametros segun la model card (4.326.350.848 parametros en los metadatos del Hub) y aproximadamente 4,3 B segun el conteo de pesos del repositorio, con arquitectura `Qwen3_5ForConditionalGeneration` y licencia Apache 2.0.

Su relevancia no radica en una innovacion arquitectonica propia, sino en el empaquetado: el autor aplica cuantizacion no lineal de tipo `IQ*` (concretamente `IQ4_XS`) sobre el modelo base, con proteccion de tensores de salida y de embeddings en `Q8_0` y un perfil de cuantizacion denominado `kaggle_27b_q8` construido a partir del corpus de calibracion `bartowski_v6`. El resultado son ficheros de 2,8 GB en el repositorio, listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo de 4 B en equipos de consumo.

La model card indica que el modelo base incorpora capacidades multimodales (la plantilla Jinja2 incluida gestiona imagenes y video mediante tokens `vision_start`, `image_pad` y `video_pad`) y que la plantilla de chat es ChatML "thinking-ready", con soporte documentado de tool calling mediante bloques `<tool_call>`. No se especifica la longitud de contexto ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; capacidades multimodales por plantilla) |
| Parametros totales | 4,66 B segun model card; 4.326.350.848 segun metadatos del Hub (aproximadamente 4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS en este repositorio; Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio ggufvault/Qwen3.5-4B-Base-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI) |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Tamano del repositorio | 2,8 GB |
| Descargas | 1.355 |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B-Base, una arquitectura transformer de la familia Qwen 3.5 identificada en los ficheros como `Qwen3_5ForConditionalGeneration`, lo que sugiere un modelo con cabecera de generacion condicional que puede aceptar entradas multimodales: la plantilla Jinja2 embebida en el GGUF define macros `render_content` y contadores `image_count` y `video_count`, y emite tokens `vision_start`, `image_pad`, `vision_end`, `video_pad`, etc. La plantilla prohibe imagenes y video en mensajes de sistema. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, atencion, tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras) del modelo base.

La parte especifica de este repositorio es el proceso de cuantizacion. Se aplica una cuantizacion de 4 bits no lineal de tipo IQ4_XS sobre el modelo de origen usando llama.cpp, con proteccion de los tensores de salida y de embeddings a `Q8_0`. El corpus de calibracion es el "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El autor describe este corpus como una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico encadenado y fragmentos de codigo, con el perfil `kaggle_27b_q8` y la referencia `bartowski_v6`.

## Capacidades

- Generacion de texto en formato conversacional mediante ChatML.
- Capacidades multimodales declaradas en la plantilla y en las etiquetas (`image-text-to-text`): la plantilla provee las secuencias de tokens para imagen y video, aunque la informacion disponible no detalla el encoder visual ni las capacidades efectivas tras la cuantizacion.
- Tool calling y function calling con el formato documentado `<tool_call>` y, en la variante Jinja, `<function=...>` con `<parameter=...>`; tambien se documenta la variante JSON `{"name": "...", "arguments": {...}}`.
- Plantilla de chat etiquetada como "thinking-ready", orientada a modos de razonamiento con etiquetas think.
- Razonamiento matematico encadenado (chain-of-thought), al menos representado en el corpus de calibracion (`openai/gsm8k`).
- Generacion de codigo y asistencia a programacion (corpus `python_code_instructions_18k_alpaca`).
- Compatibilidad con endpoints y con los principales motores locales de inferencia.
- Idiomas: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse completamente en un equipo de sobremesa mediante Ollama o LM Studio con los GGUF IQ4_XS de este repositorio, manteniendo la conversacion dentro de la ventana de contexto que el modelo base admita, sin enviar datos a terceros.
- Integracion de function calling en aplicaciones de escritorio: la plantilla y el formato de tool call documentados permiten que el modelo emita llamadas estructuradas a funciones definidas en `<tools>` y consuma sus resultados en turnos posteriores.
- Generacion asistida de codigo en entornos sin GPU de gama alta: con 2,8 GB de ficheros en IQ4_XS y soporte de llama.cpp, puede usarse en autocompletado o generacion de fragmentos Python, glos para alinearse con el dominio del corpus de calibracion.
- Tutoria o resolucion guiada de problemas matematicos: el formato thinking-ready y la calibracion con ejemplos de GSM8K permiten generar soluciones paso a paso en entornos educativos o de prototipado.
- Componente de agentes de un solo modelo pequeno: el modelo puede actuar como planificador o ejecutor en cadenas multi-paso siempre que las herramientas se definan explicitamente via JSON en el prompt de sistema.
- Generacion de texto y resumenes en entornos de recursos limitados: para tareas de redaccion, clasificacion o extraccion en lotes sobre CPU o GPU de consumo, con un coste de memoria inferior a 4 GB en la cuantizacion de 4 bits.
- Backend de servicio local en Open WebUI o Jan: permite ofrecer un asistente conversacional privado a pequenos equipos sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita el corpus de calibracion y el perfil de cuantizacion, pero no aporta metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos o cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 2,5 a 3 GB para los pesos, mas la memoria destinada a la cache KV y al runtime (dependiente de la longitud de contexto, no disponible).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB), asi como en Apple Silicon con memoria unificada; puede ejecutarse tambien solo en CPU.
- GPU de datacenter recomendadas para mayor throughput: A100, H100 o L40S, aunque para 4 B la ventaja frente a una RTX 4090 es principalmente de concurrencia.
- Motores de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. No se menciona vLLM ni TGI para este repositorio GGUF concreto; la variante sin cuantizar o safetensors permitiria vLLM y TGI, pero esa informacion no esta incluida.
- Latencia y throughput: no disponibles. El autor solo indica compatibilidad con los runtimes y el hecho de que la cuantizacion es IQ4_XS con protectores Q8_0.
- Almacenamiento: el repositorio ocupa 2,8 GB en el Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-Base-i1-GGUF (este) | 4,66 B (card) / 4.326.350.848 (Hub) | no disponible | GGUF IQ4_XS con calibracion iMatrix y protectores Q8_0 | Apache 2.0 | Hugging Face, 1.355 descargas |
| ggufvault/Qwen3.5-4B-Base-GGUF | 4,66 B (mismo base) | no disponible | GGUF con K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Hugging Face, segun referencia de la model card |
| Qwen/Qwen3.5-4B-Base | 4,66 B (card) | no disponible | Pesos originales (presumiblemente safetensors, no confirmado) | Apache 2.0 | Hugging Face |

La comparativa se limita al propio ecosistema del modelo base porque no se han proporcionado datos de otros modelos de 4 B (Llama, Gemma, Phi u otros) en la informacion disponible. No hay resultados de benchmarks que permitan comparar calidad entre la cuantizacion IQ4_XS y los K-quants estaticos.

## Limitaciones y advertencias

- No se han facilitado datos de sesgos conocidos, evaluaciones de seguridad ni filtros de contenido; el que la cuantizacion exista no garantiza alineamiento del modelo base.
- Riesgo de alucinacion: no se aportan metricas de fidelidad ni evaluaciones tipo facts, por lo que el riesgo no puede cuantificarse.
- La longitud de contexto no esta documentada; usarlo en tareas de contexto largo puede provocar truncamientos o degradacion.
- Los idiomas soportados no estan documentados; no hay garantia de calidad en castellano ni en otras lenguas distintas del ingles.
- La cuantizacion a 4 bits (IQ4_XS) introduce perdidas de precision, especialmente en matematicas y codigo, aunque se protegen embeddings y tensores de salida a Q8_0.
- Licencia Apache 2.0: permite uso comercial sin regalias, condicionado a mantener avisos de licencia y atribucion; no hay restricciones documentadas adicionales.
- Las capacidades multimodales derivadas de la plantilla Jinja2 no estan verificadas tras la cuantizacion; el repositorio esta etiquetado como `text-generation` y no incluye informacion sobre proyecciones visuales.
- El uso del formato de tool calling de Qwen con el runtime concreto depende de que el cliente aplique correctamente la plantilla ChatML y `--jinja` en llama.cpp.
- No se publican guias de seguridad ni evaluaciones de sesgos por parte del autor del modelo base en la informacion disponible.

## Enlaces

- Repositorio este GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Repositorio de K-quants estaticos del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets citados en la calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
