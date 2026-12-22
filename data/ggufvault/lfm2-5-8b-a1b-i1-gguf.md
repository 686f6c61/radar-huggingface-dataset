# ggufvault/LFM2.5-8B-A1B-i1-GGUF

## Resumen

LFM2.5-8B-A1B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario ggufvault. Se trata de una arquitectura MoE (Lfm2MoeForCausalLM) con 8.467.856.832 parametros totales en pesos completos y una ventana de contexto maxima de 128.000 tokens, orientada a despliegue local y en el borde (edge) mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Esta variante concreta emplea cuantizaciones no lineales compactas del tipo IQ (IQ4_NL e IQ4_XS) generadas con iMatrix, con proteccion de tensores de salida y embeddings en Q8_0. El modelo base esta disenado para generacion de texto conversacional y soporta tool calling mediante plantilla ChatML de Qwen, con etiquetas think para modos de razonamiento.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 8,47B parametros con 128K de contexto en hardware de consumo, manteniendo un equilibrio entre calidad y huella de memoria, y con soporte multilingue declarado para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (MoE, familia lfm2_moe) |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Lfm2MoeForCausalLM, una variante de mezcla de expertos (MoE) de la familia LFM2.5 de LiquidAI, disenada para despliegue en el borde. La ventana de contexto alcanza los 128.000 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, el numero de parametros activos por token, la composicion del dataset de entrenamiento, el volumen de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de esta ficha se ha realizado con llama.cpp mediante el metodo iMatrix, utilizando cuantizaciones no lineales IQ4_NL e IQ4_XS y protegiendo los tensores de salida y de embeddings con Q8_0. La plantilla de chat es ChatML (estilo Qwen, "thinking-ready"), con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de tool calling mediante bloques `<tool_call>`. Los parametros por defecto de muestreo en `generation_config.json` son temperature=0,2, top_k=80 y repetition_penalty=1,05.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas.
- Razonamiento con etiquetas think (modo "thinking-ready" segun la plantilla ChatML).
- Tool calling y function calling mediante el formato `<tool_call>` documentado en la model card.
- Soporte de agentes y razonamiento multi-paso a traves del formato de herramientas.
- Contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con flujos de chat mediante plantilla Jinja2 embebida en el GGUF (`--jinja` listo).
- Capacidad multimodal parcial en la plantilla (marcador `<image>`), aunque no se confirma soporte de vision en el modelo.
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128.000 tokens de contexto, lo que permite mantener historial extenso y documentos de referencia en un unico prompt sin truncar.
- Asistentes locales en escritorio: al distribuirse en GGUF con cuantizaciones IQ4, puede ejecutarse en Ollama, LM Studio o Jan en equipos de consumo, ofreciendo un asistente privado sin dependencia de la nube.
- Agentes con tool calling: la plantilla ChatML con formato `<tool_call>` permite integrar el modelo en pipelines de agentes que invocan APIs, bases de datos o funciones locales.
- Generacion de codigo asistida en IDE local: su contexto de 128K y su soporte de function calling lo hacen util para autocompletado y refactorizacion dentro de extensiones que hablan con un endpoint local compatible con OpenAI.
- Analisis de documentos largos en el borde: resumen y extraccion de informacion de contratos, informes o expedientes de decenas de miles de tokens sin salir del dispositivo.
- Soporte multilingue en producto: al cubrir ocho idiomas (incluido espanol), sirve para traduccion, clasificacion y respuestas en aplicaciones con usuarios internacionales.
- Prototipado rapido de chatbots con Open WebUI: la integracion directa con Open WebUI mediante GGUF permite desplegar un chatbot interno en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros IQ4 rondan el rango de 4-5 GB para un modelo de 8,47B parametros en 4 bits, aunque el tamano exacto por fichero no se detalla en la informacion disponible; el repositorio completo ocupa 9,6 GB.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para IQ4; A100/H100 solo si se busca throughput alto o contexto maximo.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas para cuantizaciones IQ4; con cuantizaciones mayores (Q6_K, Q8_0) se recomienda 12-16 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con endpoints por el tag `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-i1-GGUF (este) | 8,47B (MoE) | 128K | other | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix de ggufvault |
| LiquidAI/LFM2.5-8B-A1B | 8,47B (MoE) | 128K | other | safetensors | Modelo base oficial |
| ggufvault/LFM2.5-8B-A1B-GGUF | 8,47B (MoE) | 128K | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con K-Quants estaticos |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican en la informacion disponible los terminos exactos; es necesario revisar la licencia del modelo base (LiquidAI/LFM2.5-8B-A1B) antes de uso comercial.
- La cuantizacion IQ4 introduce perdida de precision respecto al modelo original; puede degradar tareas de razonamiento complejo o generacion de codigo.
- El modelo puede alucinar contenido, especialmente en contextos largos o en idiomas distintos del ingles.
- El soporte multilingue esta declarado para ocho idiomas, pero no se documenta la calidad relativa por idioma.
- No se confirma soporte de vision ni audio pese a la presencia de marcadores en la plantilla.
- Los parametros de muestreo por defecto (temperature=0,2) estan orientados a respuestas deterministas; en tareas creativas habra que ajustarlos.
- La ficha corresponde a una cuantizacion de terceros (ggufvault), no al modelo oficial; conviene validar el comportamiento frente al original antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Linea base upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Variante con K-Quants: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
