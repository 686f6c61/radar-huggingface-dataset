# ggufvault/MiniCPM5-1B-i1-GGUF

## Resumen

MiniCPM5-1B-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo base openbmb/MiniCPM5-1B, publicada por el usuario ggufvault. El modelo original lo desarrolla OpenBMB y es un transformer de tipo LlamaForCausalLM con 1.080.632.832 parametros (1,08B) y una ventana de contexto maxima de 131.072 tokens. Esta edicion i1-GGUF emplea cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e iMatrix, con proteccion de tensores de salida y embeddings en Q8_0.

El proposito de esta publicacion es facilitar el despliegue local y en dispositivos de borde (edge AI) del modelo base, ofreciendo alternativas mas compactas que las cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M), que se distribuyen en un repositorio separado. El modelo esta orientado a generacion de texto conversacional, soporte de tool calling y contextos largos, con soporte para ingles y chino.

La relevancia actual radica en que un modelo de 1,08B con contexto de 128K y capacidad de tool calling puede ejecutarse en hardware de consumo y en entornos embebidos, lo que lo hace atractivo para aplicaciones on-device donde la latencia y la privacidad son criticas. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-1B emplea una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 1,08B parametros. La model card del repositorio cuantizado no detalla la composicion exacta de capas, dimensiones de atencion ni si se emplean innovaciones como atencion lineal o decodificacion especulativa; estos datos no estan disponibles en la informacion proporcionada.

Los datasets citados en los metadatos del modelo base son openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math y openbmb/UltraData-SFT-2605, lo que sugiere un entrenamiento en fases con datos web filtrados, datos matematicos y datos de supervision fina (SFT). La model card menciona un pipeline de RL en dos etapas (segun la imagen rl_two_stage_overview.png del repositorio OpenBMB), pero no se proporcionan detalles sobre el algoritmo, el numero de tokens de entrenamiento ni la composicion exacta de cada fase. La cuantizacion i1-GGUF se calibro con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo), lo que influye en la preservacion de capacidades en esos dominios tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (compatible con Qwen y "thinking-ready").
- Soporte de tool calling / function calling mediante etiquetas XML `<function>` y `<tool_call>` en la plantilla Jinja2 embebida en el GGUF.
- Capacidad de razonamiento multi-paso y agentes, segun las etiquetas del repositorio (tool-calling, conversational, long-context).
- Manejo de contextos largos de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades matematicas y de codigo, inferidas de los datasets de entrenamiento (UltraData-Math, python_code_instructions) y del corpus de calibracion.
- Soporte multilingue limitado a ingles y chino.
- Modo "thinking" mencionado en la plantilla (ChatML Qwen / Thinking-Ready), aunque no se detalla su funcionamiento en la informacion disponible.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada en dispositivos locales: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener el historial completo de una sesion larga sin truncamiento, ejecutandose en hardware de consumo gracias a su tamano de 1,08B.
- Asistentes de codigo en IDE con tool calling: la plantilla ChatML con soporte de `<tool_call>` permite integrar el modelo en flujos donde el asistente invoca funciones (ejecutar tests, consultar documentacion) y devuelve resultados estructurados, con latencia baja en GPU consumer.
- Procesamiento de documentos largos on-device: con 131.072 tokens de contexto, el modelo puede resumir o responder preguntas sobre contratos, informes o articulos extensos sin necesidad de infraestructura en la nube, lo que resulta util en entornos con requisitos de privacidad.
- Agentes autonomos de bajo coste: el soporte de multi-step reasoning y tool calling permite construir agentes que planifican y ejecutan tareas encadenadas (busqueda, calculo, escritura) en entornos con recursos limitados.
- Chatbot embebido en aplicaciones de escritorio o moviles: al distribuirse en GGUF y ser compatible con llama.cpp, Ollama, LM Studio y Jan, puede integrarse en aplicaciones locales sin dependencia de API externas.
- Generacion de codigo asistida en pipelines de CI/CD: el modelo puede generar fragmentos de codigo o sugerencias en entornos de integracion continua donde se requiera un modelo ligero y con licencia permisiva (Apache 2.0) para uso comercial.
- Traduccion y asistencia bilingue ingles-chino: aunque limitado a dos idiomas, cubre escenarios de soporte y documentacion en esos idiomas con un modelo compacto.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card del repositorio cuantizado incluye imagenes de leaderboards y de comparativa de capacidades del modelo base (public_leaderboard_radar_en.png, public_leaderboard_en.png), pero no se proporcionan valores numericos en texto. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas en la informacion disponible. Como referencia orientativa basada en el tamano de parametros (1,08B), las cuantizaciones IQ4_NL e IQ4_XS ocupan aproximadamente entre 0,6 y 0,8 GB de pesos, y IQ3_M algo menos; a ello hay que sumar la cache KV, que crece con la longitud de contexto (hasta 128K tokens).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, es plausible su ejecucion en GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, pero no se aportan datos concretos de rendimiento.
- Cabe en GPU consumer: si, por el tamano de 1,08B y las cuantizaciones IQ de 3-4 bits; no se especifican modelos concretos ni cifras de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun las etiquetas y la model card). Tambien es compatible con transformers (library_name: transformers) para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no se puede elaborar una comparativa cuantitativa fiable. Como referencia estructural, el modelo compite en la categoria de modelos de ~1B parametros con contexto largo y soporte de tool calling, pero no se aportan cifras de alternativas como Qwen, Llama o Gemma en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-1B-i1-GGUF | 1,08B | 131.072 | apache-2.0 | GGUF (llama.cpp, Ollama, LM Studio) |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse con datos web (Ultra-FineWeb) y datos SFT, es probable que herede sesgos de esas fuentes, pero no se detallan.
- Riesgo de alucinacion: no se cuantifica; como modelo de 1,08B, la capacidad de razonamiento y verificacion es limitada en comparacion con modelos mayores, lo que puede aumentar el riesgo de respuestas incorrectas en tareas complejas.
- Limitaciones de contexto o idioma: el soporte multilingue se limita a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas. El contexto maximo es de 131.072 tokens, pero no se especifica si el rendimiento se degrada en longitudes cercanas al limite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: la cuantizacion IQ de 3-4 bits puede degradar capacidades frente al modelo base en tareas sensibles (matematicas, codigo, tool calling); se recomienda validar en el dominio de uso. La plantilla ChatML incluye etiquetas think y tool calling, pero no se documenta el comportamiento exacto del modo thinking. El repositorio tiene 1057 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- La model card del repositorio cuantizado no detalla el proceso de calibracion por tensor ni los parametros exactos de iMatrix, por lo que la reproducibilidad de la cuantizacion no esta completamente documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM (imagenes de leaderboard y pipeline RL): https://github.com/OpenBMB/MiniCPM
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
