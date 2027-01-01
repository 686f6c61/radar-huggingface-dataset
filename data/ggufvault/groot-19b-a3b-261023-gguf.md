# ggufvault/Groot-19B-A3B-261023-GGUF

## Resumen

Groot-19B-A3B-261023-GGUF es la version cuantizada en formato GGUF del modelo multimodal Groot-19B-A3B-261023, desarrollado por GrootTeam y cuantizado por ggufvault. Se trata de un modelo de arquitectura Qwen3_5MoeForConditionalGeneration (familia qwen3_5_moe), con aproximadamente 19,43 mil millones de parametros y un diseno MoE (Mixture of Experts) que, segun la nomenclatura A3B, activa en torno a 3 mil millones de parametros por token. El modelo acepta entradas de texto e imagen (pipeline image-text-to-text) y esta orientado a conversacion, razonamiento, codigo y uso de herramientas.

Su relevancia radica en que ofrece una via de despliegue local y sin dependencia de APIs externas: los pesos estan empaquetados en GGUF (variantes Q8_0, Q6_K, Q5_K_M, Q4_K_M), lo que permite ejecutarlo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Al ser un modelo multimodal con proyector de vision (mmproj), cubre tanto tareas de texto como de analisis de imagen en un unico artefacto.

La licencia Apache 2.0 y el hecho de que el modelo base se publique en el Hub con plantilla ChatML compatible con modo de razonamiento hacen que este GGUF sea especialmente interesante para prototipado, pruebas de concepto en GPU de consumo e integracion en pipelines agenticos con soporte de function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (familia qwen3_5_moe) |
| Parametros totales | 19,43 B (18.985.723.008 en metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3 B activos, cifra no confirmada en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Static K-Quants: Q8_0, Q6_K, Q5_K_M, Q4_K_M; iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla Jinja2 ChatML embebida y soporte mmproj para vision |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5MoeForConditionalGeneration, una variante de transformer con capas MoE (Mixture of Experts) que reduce los parametros activos por token frente al total. El pipeline declarado es image-text-to-text, lo que implica un codificador de vision (proyector mmproj) acoplado al modelo de lenguaje; la plantilla de chat maneja imagenes y videos mediante los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` (y equivalentes para video). La plantilla ChatML es compatible con modo de razonamiento y esta preparada para `--jinja`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplico RLHF o DPO. Lo que si se documenta es el corpus de calibracion usado durante la cuantizacion: GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por la calibracion de bartowski, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar calidad en conversacion multi-turno, function calling, matematicas con cadena de pensamiento y fragmentos de codigo tras la cuantizacion. Los valores por defecto de muestreo del modelo base son temperature=1.0, top_p=0.95 y top_k=20.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento con modo de pensamiento (thinking-ready), segun la plantilla del modelo base.
- Comprension de imagen entrada (image-text-to-text) mediante proyector mmproj.
- Soporte de video en la plantilla (tokens `<|video_pad|>`), aunque no se confirma la capacidad efectiva del modelo base.
- Function calling / tool calling mediante bloques `<tool_call>` con argumentos JSON.
- Uso en pipelines agenticos y razonamiento multi-paso (la calibracion incluye datos de tool calling y CoT, lo que sugiere capacitacion en ese dominio).
- Generacion de codigo (pipeline de calibracion incluye instrucciones de codigo Python).
- Razonamiento matematico (corpus de calibracion incluye GSM8K).
- Capacidades multilingues: no disponibles de forma explicita en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno siguiendo la plantilla ChatML y manteniendo el historial en el prompt; la ventana de contexto real no esta publicada, por lo que conviene validar el limite en produccion.
- Asistente de documentacion con imagenes: al aceptar entradas image-text-to-text, permite responder preguntas sobre capturas, diagramas o graficos en un flujo de soporte tecnico local.
- Generacion de codigo asistida: el soporte de tool calling y la calibracion con instrucciones Python lo hacen adecuado para copilotos de codigo que consultan herramientas o ejecutan funciones externas.
- Agentes de automatizacion con function calling: el formato `<tool_call>` con argumentos JSON permite integrar el modelo en orquestadores agenticos (por ejemplo, flujos que llaman a APIs internas) sin depender de servicios en la nube.
- Razonamiento matematico y analisis paso a paso: gracias al modo de pensamiento y a la calibracion con GSM8K, es util para tareas de calculo, explicacion de problemas y generacion de informes tecnicos.
- Despliegue local en estaciones de trabajo: la disponibilidad en Q4_K_M y Q5_K_M permite ejecutarlo con llama.cpp u Ollama en equipos sin GPU de datacenter, para prototipado y pruebas de concepto.
- Revision de imagenes en flujos internos: la variante mmproj permite clasificar o describir imagenes en procesos batch locales (por ejemplo, inventario de imagenes o extraccion de informacion de capturas).
- Chat en escritorio con LM Studio o Jan: la plantilla ChatML con `--jinja` y los archivos GGUF permiten cargar el modelo directamente en interfaces de escritorio para uso personal o de equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. La model card referencia dos imagenes del modelo base (`assets/scatter_19b.png` y `assets/bars_19b.png`) con figuras de "model size vs. capability" y "benchmarks", pero los valores no aparecen en el texto extraido. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (19,43 B parametros, sin contar proyector de vision): Q8_0 en torno a 20-21 GB; Q6_K en torno a 16-17 GB; Q5_K_M en torno a 13-14 GB; Q4_K_M en torno a 11-12 GB. Sumar el proyector mmproj (unos pocos cientos de MB) y el espacio para KV cache segun la longitud de contexto.
- GPU recomendadas: H100 o A100 80 GB para Q8_0 con contexto largo; A100 40 GB o L40S para Q6_K/Q5_K_M; RTX 4090 (24 GB) para Q8_0 con contexto moderado o Q6_K con holgura.
- Cabe en GPU de consumo: si. Q4_K_M y Q5_K_M caben en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizaciones menores (IQ4_XS/IQ3_M del repositorio i1-GGUF). En tarjetas de 12 GB habria que recurrir a Q4_K_M con contexto reducido o repartir con CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con aproximadamente 3 B activos sugeridos por la nomenclatura deberia ofrecer velocidad de decodificacion sustancialmente mayor que un modelo denso de 19 B del mismo tamanio, pero no hay mediciones publicadas en la informacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de fichas comparables en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. Comparacion estructural con alternativas de la misma categoria (MoE multimodal de ~20 B):

| Modelo | Parametros | Contexto | Licencia | Formato local | Notas |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-GGUF | 19,43 B (MoE) | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Multimodal, tool calling, thinking-ready |
| Alternativas MoE ~20 B | No disponible | No disponible | No disponible | No disponible | Sin datos verificados en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion; al ser un modelo base de terceros sin ficha completa, conviene evaluar sesgos por dominio antes de produccion.
- Riesgo de alucinacion: no cuantificado; los modelos MoE de este tamanio y con modo de pensamiento pueden generar contenido plausible pero incorrecto, especialmente en tareas facticas y con imagenes ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan publicados; no asumir capacidades multilingues sin validacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero el modelo base y las condiciones del autor original deberian revisarse por si hubiera requisitos adicionales (la model card solo indica apache-2.0).
- Cuantizacion: los K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) pueden introducir perdida de calidad frente al modelo en bf16; para tareas sensibles se recomienda Q8_0 y validacion comparativa. Los iQuants (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado y no se ha verificado su calidad.
- Proyector de vision: el repositorio es multimodal, pero no se confirma que todas las cuantizaciones incluyan el mmproj ni su precision; verificar los archivos antes de desplegar vision.
- Modo de razonamiento: la plantilla menciona "thinking-ready", pero no se detalla el comportamiento de las etiquetas think en el modelo cuantizado; probar el formato de salida en cada runtime.
- Runtime: la plantilla Jinja2 requiere `--jinja` en llama.cpp; sin esa opcion, el formateo de tool calls y vision puede fallar.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figuras del modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/scatter_19b.png y https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/bars_19b.png
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
