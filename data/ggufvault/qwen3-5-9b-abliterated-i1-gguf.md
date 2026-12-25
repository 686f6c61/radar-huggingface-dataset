# ggufvault/Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Qwen3.5-9B-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo lukey03/Qwen3.5-9B-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Qwen3.5-9B de Alibaba. La cuantizacion la firma ggufvault, con perfil "i1-GGUF" basado en iMatrix y corpus de calibracion mixto (chat, tool calling, codigo y chain-of-thought). Con 8,95 mil millones de parametros y una ventana de contexto de 262.144 tokens, esta pensado para despliegue local en llama.cpp, Ollama, LM Studio y entornos similares.

La relevancia de esta publicacion es doble: por un lado ofrece una version sin censura de un modelo de la familia Qwen3.5, lo que interesa a quienes necesitan menor tasa de rechazos en tareas creativas, de rol o de analisis sensible; por otro lado, los quants IQ4_NL e IQ4_XS con proteccion de tensores de salida y embeddings (Q8_0) y perfil sota_protect buscan mantener calidad con un tamano de repo de 12,3 GB, apto para GPUs de consumo.

La licencia declarada es Apache 2.0 y el idioma declarado en metadatos es ingles, aunque la plantilla de chat incrustada es ChatML de Qwen con soporte para tool calling y etiquetas think heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer decoder-only |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil i1-GGUF con iMatrix y proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | ingles (declarado en metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien compatible con transformers segun tags) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, identificado en metadatos como Qwen3_5ForCausalLM y con el tag qwen3_5_text. Tiene 8,95B de parametros densos, sin mezcla de expertos, y soporta hasta 262.144 tokens de contexto. La plantilla de chat embebida en el GGUF es ChatML con marcadores de herramienta (`<tools>`, `<tool_call>`), soporte de contenido multimodal en la plantilla (imagen y video) y tokens de parada `<|im_end|>` y `<|im_start|>`.

Respecto al entrenamiento, no se dispone de informacion detallada en la ficha proporcionada sobre el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en el Qwen3.5-9B original. Si se detalla el proceso de cuantizacion: corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid, combinacion de chat, tool calling, codigo y CoT) compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). La etiqueta "abliterated" indica que el modelo base lukey03/Qwen3.5-9B-abliterated fue modificado para reducir los circuitos de rechazo, aunque no se documenta el metodo exacto en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de system prompt.
- Tool calling / function calling en formato JSON segun la plantilla embebida.
- Razonamiento multi-turno y preparacion para "thinking mode" (etiquetas think en la plantilla del modelo base).
- Ventana de contexto muy larga (262.144 tokens), util para documentos extensos y conversaciones largas.
- Capacidad de codigo y matematicas derivada del modelo base Qwen3.5-9B (sin datos de benchmarks en la ficha).
- Respuestas sin rechazos sistematicos por la variante abliterated.
- Multilingue limitado a lo heredado del modelo base: idioma declarado en metadatos, ingles; no se confirma soporte amplio de otros idiomas en esta publicacion.
- Compatibilidad con ecosistemas locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local sin filtros restrictivos: util en escritura creativa, generacion de personajes y escritura de ficcion con contenido sensible, donde el modelo abliterated evita rechazos innecesarios.
- Analisis de documentos largos: la ventana de 262.144 tokens permite cargar informes, actas o bases de codigo extensas y hacer preguntas sobre ellas sin trocear el contexto.
- Automatizacion de agentes con tool calling: la plantilla ChatML incluye formato de herramientas, lo que permite integrarlo en flujos con llamadas a APIs y ejecucion de acciones en varios pasos.
- Generacion de codigo en entornos de desarrollo privados: al poder ejecutarse en Ollama o llama.cpp con cuantizacion IQ4, encaja en equipos sin acceso a la nube y con requisitos de privacidad.
- Sistemas de atencion al cliente con conversaciones largas y sin sesgos de rechazo: util en dominios regulados o de contenido adulto donde los modelos censurados rechazan sistematicamente.
- Evaluacion comparativa de cuantizaciones: los quants IQ4_NL e IQ4_XS con iMatrix permiten medir perdida de calidad frente al modelo base en tareas de codigo, matematicas y CoT.
- Investigacion sobre desobediencia y sesgos: la variante abliterated es de interes para estudiar como cambia el comportamiento de un modelo al eliminar mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en IQ4_NL o IQ4_XS, alrededor de 5-6 GB de memoria para los pesos (8,95B a 4 bits) mas overhead de contexto. Con 262.144 tokens de contexto completo la KV cache puede superar con holgura los 20 GB adicionales, por lo que para contextos largos se requiere offload a RAM o GPUs de数据中心.
- Con contexto moderado (8K-32K tokens), 8-10 GB de VRAM permiten ejecutar el modelo en cuantizacion IQ4.
- GPUs de consumo: cabe en RTX 3060 12 GB, RTX 3070, RTX 4070, RTX 4090 y superiores; tambien en Mac con Apple Silicon de 16 GB o mas de memoria unificada.
- GPUs de datacenter: A100 40/80 GB, H100, L40S; sobradas para contexto largo con vLLM o llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con pesos GGUF convertidos o cargando el modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-abliterated-i1-GGUF (este) | 8,95B | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| ggufvault/Qwen3.5-9B-abliterated-GGUF | 8,95B | 262.144 | Apache 2.0 | GGUF estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 262.144 | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-9B (upstream) | 8,95B | 262.144 | Apache 2.0 | Modelo base sin abliteration |

La diferencia frente a las variantes anteriores radica en el perfil de cuantizacion i1-GGUF con iMatrix y proteccion de tensores, orientado a preservar calidad a 4 bits. No hay datos de rendimiento comparativo en la ficha para cuantificar la diferencia.

## Limitaciones y advertencias

- La variante abliterated reduce los filtros de seguridad: puede generar contenido sensible, ofensivo o inapropiado sin rechazo, lo que exige filtros propios en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo hereda las limitaciones del Qwen3.5-9B original.
- Idioma soportado limitado a ingles en metadatos; el multilingue no esta garantizado.
- La cuantizacion IQ4 introduce perdida de precision frente a los pesos originales, especialmente en tareas de codigo y matematica; conviene validar con evaluaciones propias.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura es responsabilidad del integrador.
- El contexto de 262.144 tokens no implica calidad uniforme en toda la ventana; el rendimiento en extremos no esta documentado.
- La plantilla embebida incluye manejo de imagen y video, pero el modelo es de texto (qwen3_5_text); no debe asumirse capacidad multimodal efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante GGUF estandar: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
