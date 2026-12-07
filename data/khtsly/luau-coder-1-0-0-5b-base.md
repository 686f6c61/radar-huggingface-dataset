# khtsly/Luau-Coder-1.0-0.5B-Base

## Resumen

Luau-Coder-1.0-0.5B-Base es un modelo de lenguaje causal de 524 millones de parametros desarrollado por el usuario khtsly, especializado en generacion de codigo en Luau, el dialecto de Lua que utiliza la plataforma Roblox. Se trata de un ajuste fino (finetune) del modelo base khtsly/Nalu-1.0-Base, entrenado sobre un corpus que combina datasets generalistas de alta calidad (Ultra-FineWeb-L3, fineweb-edu, dclm-edu, smollm-corpus) con datasets propios centrados en el ecosistema Roblox: documentacion oficial, hilos del DevForum, repositorios de codigo Luau y documentacion de organizaciones.

La arquitectura es hibrida: combina capas de atencion lineal Kimi DeltaNet con capas de Multi-head Latent Attention (MLA), organizadas en un patron de 8 bloques de 4 capas cada uno (3 capas DeltaNet seguidas de 1 capa MLA). Con 32 capas, dimension oculta de 1024 y una ventana de contexto nativa de 65.536 tokens, el modelo esta disenado explicitamente para despliegue on-device, es decir, inferencia en hardware modesto o incluso en dispositivos de consumo.

Su relevancia actual radica en dos factores: por un lado, cubre un nicho poco atendido por los grandes modelos generalistas como es el desarrollo en Luau para Roblox; por otro, demuestra que una arquitectura hibrida de atencion lineal puede ofrecer contextos largos con un coste computacional reducido en un modelo de medio billon de parametros. La licencia Apache-2.0 facilita su uso comercial y su integracion en herramientas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Kimi DeltaNet (atencion lineal) + Multi-head Latent Attention (MLA) |
| Parametros totales | 524.159.872 (0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (nativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido poco habitual en la categoria de 0,5B. La capa oculta tiene 1024 dimensiones y se organiza en 32 capas estructuradas como 8 bloques de 4 capas: dentro de cada bloque, tres capas usan Kimi DeltaNet (atencion lineal con 16 cabezas de dimension 64) seguidas de una capa de Multi-head Latent Attention con 16 cabezas, dimension de cabeza de 64 o 128 y dimension de embedding posicional de 64, ademas de compuerta de salida. Esta combinacion busca el mejor de ambos mundos: la eficiencia de la atencion lineal para contextos largos y la capacidad expresiva de MLA en puntos estrategicos de la red. Incorpora ademas residuales de atencion con granularidad de sub-capa y tamano de bloque 4. La FFN tiene dimension intermedia de 2816 y usa activacion SiTU-GLU. El vocabulario es de 32.768 tokens (con padding) y la salida LM esta atada a los embeddings de entrada.

El entrenamiento parte del modelo base Nalu-1.0-Base y se realiza en fase de pre-entrenamiento (no se documenta una fase posterior de RLHF o DPO). La composicion del dataset combina corpus generalistas de alta calidad (Ultra-FineWeb-L3, UltraData-Math, fineweb-edu, dclm-edu, smollm-corpus, mini-peS2o, books3, wikipedia-monthly) con cinco datasets propios orientados a Roblox y Luau: roblox_docs_corpus_text, luau-stack-hq, devforum-roblox-text, luau-repo-docs-text y luau-org-web-text. No se especifica el numero total de tokens de entrenamiento ni la mezcla exacta de proporciones.

## Capacidades

- Generacion de texto causal en ingles, con especializacion en codigo Luau para Roblox.
- Generacion y completado de codigo Luau: scripts, modulos, sistemas de juego y patrones propios de la API de Roblox.
- Conocimiento de la documentacion de Roblox y de discusiones del DevForum, lo que le permite responder sobre APIs, eventos y buenas practicas de la plataforma.
- Razonamiento basico y matematicas derivadas de los corpus UltraData-Math y mini-peS2o.
- Ventana de contexto larga (65.536 tokens), adecuada para procesar archivos de codigo extensos o documentacion completa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Autocompletado de codigo Luau en editores: el modelo puede integrarse como backend de un plugin de VS Code o de Roblox Studio para sugerir lineas y bloques de codigo mientras el desarrollador escribe, gracias a su especializacion en el dialecto y a su baja latencia potencial en hardware de consumo.
- Asistente de documentacion de Roblox: un chatbot que responda preguntas sobre la API de Roblox, eventos, servicios y patrones de diseno, apoyandose en el corpus de documentacion y DevForum con el que fue entrenado.
- Generacion de scripts de juego: crear plantillas de sistemas comunes en Roblox (inventarios, tiendas, sistemas de misiones, controladores de personaje) a partir de una descripcion en lenguaje natural.
- Revision y explicacion de codigo existente: con 65.536 tokens de contexto, puede recibir un modulo Luau completo y explicar su funcionamiento o detectar errores logicos.
- Despliegue on-device en herramientas de desarrollo: al tratarse de un modelo de 0,5B, puede ejecutarse localmente en portatiles sin GPU dedicada o con GPU integrada, lo que permite asistentes de codigo sin conexion y sin enviar codigo propietario a servidores externos.
- Educacion y aprendizaje de Luau: generar ejemplos comentados y ejercicios progresivos para quienes aprenden a programar en Roblox, con explicaciones adaptadas al nivel del usuario.
- Prototipado rapido de mecanicas de juego: traducir una idea de gameplay a un primer borrador de codigo funcional que el desarrollador refina despues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16/BF16: aproximadamente 1,1 GB solo para pesos (524M parametros x 2 bytes), mas overhead de activaciones y cache KV, que con 65.536 tokens de contexto puede ser significativo.
- En cuantizacion de 8 bits: alrededor de 0,6 GB de pesos. En 4 bits: alrededor de 0,3 GB.
- GPU recomendadas para produccion: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A10, L4). Para servir multiples peticiones concurrentes con contexto largo, se recomienda A100 o H100.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 8 GB con cuantizacion.
- Puede ejecutarse en CPU para uso individual, aunque con throughput reducido.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el uso de `custom_code`), vLLM y TGI si se anade soporte para la arquitectura hibrida (no confirmado), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados). El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Luau-Coder-1.0-0.5B-Base | 0,5B | 65.536 | Apache-2.0 | Codigo Luau / Roblox, arquitectura hibrida | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5B | 32.768 | Apache-2.0 | Codigo generalista multi-lenguaje | Hugging Face |
| SmolLM2-360M | 0,36B | 8.192 | Apache-2.0 | Texto generalista | Hugging Face |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 | DeepSeek License | Codigo generalista | Hugging Face |

La ventaja diferencial de Luau-Coder frente a estos modelos es su especializacion en Luau y Roblox, nicho que ninguno de los alternativas cubre de forma nativa, junto con una ventana de contexto muy superior (65.536 tokens frente a 8.192-32.768 de los modelos de tamano comparable). Como contrapartida, su cobertura de lenguajes generalistas es previsiblemente inferior a la de Qwen2.5-Coder o DeepSeek-Coder.

## Limitaciones y advertencias

- Modelo base pre-entrenado: no ha pasado por fases de instruccion (SFT) ni de alineacion (RLHF/DPO), por lo que no sigue instrucciones de forma fiable y puede generar texto incoherente o repetitivo en formato conversacional.
- Riesgo de alucinacion en APIs de Roblox: aunque fue entrenado con documentacion oficial, puede inventar funciones, propiedades o eventos inexistentes; todo codigo generado debe revisarse antes de usarse en produccion.
- Sesgos: al entrenarse con corpus web generalistas (fineweb-edu, dclm-edu, books3, DevForum), puede heredar sesgos presentes en esos datos; no se documenta ningun proceso de mitigacion.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Contexto largo: aunque la ventana nativa es de 65.536 tokens, no se han publicado evaluaciones de rendimiento en tareas de recuperacion con contextos extensos (needle-in-a-haystack), por lo que la calidad efectiva en el extremo de la ventana es incierta.
- Compatibilidad: requiere `trust_remote_code=True` en transformers por el uso de codigo personalizado; la arquitectura hibrida puede no estar soportada por herramientas de inferencia estandar como vLLM o llama.cpp sin adaptaciones.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (algunos corpus web pueden tener restricciones adicionales).
- Madurez: el modelo tiene muy pocas descargas (50) y un solo like, lo que indica una validacion comunitaria practicamente inexistente; no se recomienda para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khtsly/Luau-Coder-1.0-0.5B-Base
- Modelo base Nalu-1.0-Base: https://huggingface.co/khtsly/Nalu-1.0-Base
- Dataset luau-stack-hq: https://huggingface.co/datasets/khtsly/luau-stack-hq
- Dataset roblox_docs_corpus_text: https://huggingface.co/datasets/khtsly/roblox_docs_corpus_text
- Dataset devforum-roblox-text: https://huggingface.co/datasets/khtsly/devforum-roblox-text
- Dataset luau-repo-docs-text: https://huggingface.co/datasets/khtsly/luau-repo-docs-text
- Dataset luau-org-web-text: https://huggingface.co/datasets/khtsly/luau-org-web-text
