# ggufvault/s2-pro-i1-GGUF

## Resumen

s2-pro-i1-GGUF es la edicion cuantizada en formato GGUF del modelo fishaudio/s2-pro, publicada por ggufvault el 13 de diciembre de 2026 y actualizada el 24 de diciembre del mismo ano. El modelo base pertenece a la familia fish_qwen3_omni de Fish Audio y esta orientado a generacion de texto conversacional con soporte declarado de text-to-speech, aunque la pipeline del Hub figura como text-generation. Con 4.032.298.496 parametros de pesos completos (etiqueta de la model card: 4.56B), es un modelo de rango medio disenado para despliegue local.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp, protegidas con tensores Q8_0 en embeddings y salida y calibradas con un corpus multimension (chat, tool calling, codigo y cadena de razonamiento). Esto permite ejecutar un modelo de 4B en GPUs de consumo y en herramientas como Ollama, LM Studio, Jan u Open WebUI sin necesidad de hardware de datacenter.

El repositorio ocupa 7,0 GB, acumula 2.328 descargas y 1 like en el momento de la consulta, y declara soporte para ocho idiomas: chino, ingles, japones, coreano, espanol, portugues, arabe y ruso. La licencia es "other", lo que exige revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fish_qwen3_omni (transformer, segun la model card) |
| Parametros totales | 4.032.298.496 (metadatos del Hub); 4.56B segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/s2-pro-GGUF |
| Idiomas soportados | zh, en, ja, ko, es, pt, ar, ru |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como fish_qwen3_omni, una variante de la familia Qwen3 orientada a tareas omni (texto y voz, dado el tag text-to-speech). No se detalla en la informacion proporcionada el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como attention lineal o decodificacion especulativa. Tampoco se especifica la composicion del dataset de preentrenamiento del modelo base ni si se aplicaron etapas de RLHF o DPO.

Lo que si documenta esta publicacion es el proceso de cuantizacion. Las cuantizaciones IQ se generaron con llama.cpp mediante un perfil tensor-protegido (sota_protect con corpus de referencia bartowski_v6), aplicando proteccion Q8_0 a los tensores de embedding y de salida para reducir la degradacion en modelos pequenos. La calibracion uso el corpus "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con --chunks 40 y --chunk 512, lo que equivale a unos 20.480 tokens de calibracion. El template de chat es ChatML compatible con Qwen y "thinking-ready", integrado como plantilla Jinja2 en tokenizer.chat_template, con tokens de parada `<|im_end|>` y `<|im_start|>`. La plantilla contempla tool calling en XML con etiquetas tool_call/tool_response y separa el contenido de razonamiento mediante etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Instrucciones y seguimiento de system prompt.
- Tool calling y function calling mediante esquema XML y JSON estructurado, con soporte de multi-step tool use en la plantilla.
- Razonamiento explicito mediante etiquetas think (modo thinking-ready), con campo reasoning_content en el template.
- Capacidad multilingue declarada en ocho idiomas: zh, en, ja, ko, es, pt, ar, ru.
- Capacidades de text-to-speech segun los tags del repositorio, aunque la model card no documenta la interfaz de sintesis.
- Adecuado para generacion de codigo, dado que el corpus de calibracion incluye instrucciones de Python.

## Casos de uso

- Asistente conversacional local en espanol: el modelo soporta espanol de forma nativa y una plantilla ChatML multi-turno; puede desplegarse en Ollama o LM Studio en estaciones de trabajo con GPU de consumo para prototipos de atencion al cliente sin conexion a la nube.
- Agente con herramientas en pipelines internos: la plantilla Jinja2 implementa multi-step tool calling con etiquetas tool_call y tool_response, lo que permite integrar busquedas, consultas a bases de datos o APIs REST en flujos automatizados.
- Generacion de codigo en entornos de desarrollo locales: el corpus de calibracion incluye instrucciones de codigo Python (python_code_instructions_18k_alpaca) y el modelo mantiene una huella de 4B, adecuada para autocompletado y generacion de scripts en IDE con plugin llama.cpp.
- Prototipado de asistentes de voz: los tags text-to-speech y la arquitectura omni sugieren uso en front-ends hablados, aunque el repositorio no documenta el pipeline de audio; seria necesario validar el soporte en el modelo base fishaudio/s2-pro.
- Razonamiento matematico asistido: la plantilla thinking-ready y la calibracion con gsm8k indican soporte para cadenas de razonamiento paso a paso, util en herramientas de tutoria o resolucion de problemas escolares.
- Resumen y analisis de documentos multilingues en produccion de bajo coste: los ocho idiomas declarados permiten procesar contratos o tickets en ar, ru, ja o ko con un unico modelo de 4B desplegado en servidores con GPU economicas.
- Chat de soporte multilingue en Open WebUI: el repositorio es directamente consumible desde Open WebUI, Jan y Ollama, lo que reduce la friccion de despliegue para equipos pequenos que quieran un asistente interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en funcion de la cuantizacion: el repo ocupa 7,0 GB en total, por lo que IQ4_NL e IQ4_XS rondaran los 2,5-3 GB en disco para 4B parametros y IQ3_M aproximadamente 2 GB; con overhead de contexto y KV cache se recomienda reservar entre 4 y 6 GB de VRAM para IQ4 y 3-4 GB para IQ3_M.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4080, RTX 4090; en tarjetas de 8 GB es viable con IQ3_M e IQ4_XS con contexto moderado.
- GPU profesionales recomendadas: A100, H100 o L40S si se necesita contexto largo o alto throughput concurrente.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible; se espera que en una RTX 4090 un modelo IQ4 de 4B alcance decenas de tokens por segundo, pero es una estimacion cualitativa no verificada.
- Ejecucion en CPU: posible con llama.cpp, con throughput bajo, adecuado solo para pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/s2-pro-i1-GGUF (este) | 4,03B / 4,56B | No disponible | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face |
| ggufvault/s2-pro-GGUF | No disponible en la info | No disponible | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| fishaudio/s2-pro (base) | ~4,56B segun tarjeta | No disponible | other | No disponible | Hugging Face |

No se han proporcionado datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria; la comparativa se limita a parametros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Licencia "other": los terminos exactos no se detallan en la model card del quant; es obligatorio revisar la licencia del modelo base fishaudio/s2-pro antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de 4B; las cuantizaciones IQ3_M introducen una perdida adicional de precision apreciable frente a IQ4.
- No se documenta la longitud de contexto del modelo; con contextos largos el KV cache puede agotar la VRAM reservada.
- La capacidad de text-to-speech aparece como tag pero no se documenta la interfaz ni el pipeline; no asumir soporte de audio sin validar el modelo base.
- El espanol aparece en los idiomas declarados, pero no hay evaluaciones publicadas que confirmen la calidad en espanol frente a ingles o chino.
- La discrepancia entre los parametros del Hub (4.032.298.496) y la tarjeta (4.56B) sugiere que el conteo puede incluir o excluir componentes distintos; conviene verificar al cargar los ficheros.
- Los tokenizadores y templates del modelo base vienen en este repo; si el modelo base actualiza su plantilla, la copia embebida podria quedar desactualizada.
- Al ser un repo de terceros (ggufvault) y no oficial de Fish Audio, no hay garantia de soporte ni parches de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/s2-pro-i1-GGUF
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Repo hermano de K-quants estaticos: https://huggingface.co/ggufvault/s2-pro-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
