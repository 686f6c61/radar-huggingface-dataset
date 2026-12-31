# ggufvault/zet-1-granite-v4-i1-GGUF

## Resumen

`ggufvault/zet-1-granite-v4-i1-GGUF` es un paquete de cuantizaciones GGUF en formato iMatrix (perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`) del modelo base `dryson/zet-1-granite-v4`, una variante fusionada (*merged*) con linaje declarado en `ibm-granite/granite-4.2-3b`. Lo publica la organizacion ggufvault el 21 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026, y esta pensado para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 3.659.737.600 parametros (3,66 B, denso) y una ventana de contexto maxima de 131.072 tokens segun la model card. La arquitectura declarada en los metadatos es `GraniteForCausalLM` y la plantilla de chat es ChatML compatible con `--jinja` y con un modo de razonamiento configurable (`enable_thinking`, `reasoning_effort`, `low_effort`). El repo ocupa 6,6 GB e incluye pesos cuantizados, no originales en precision completa.

Su relevancia practica es que permite ejecutar un modelo de ~3,7 B con contexto de 128K y soporte de tool calling en hardware de consumo, usando cuantizaciones no lineales con proteccion de tensores de salida y embeddings en `Q8_0`. Los tags del repo orientan su uso a revision de codigo, correccion de errores y conversacion, aunque no se aportan datos de evaluacion que respalden esas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal denso) |
| Parametros totales | 3.659.737.600 (3,66 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF iMatrix: IQ4_NL, IQ4_XS, IQ3_M (tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria declarada: transformers; ejecucion en llama.cpp) |
| Modelo base | dryson/zet-1-granite-v4 |
| Linaje declarado | ibm-granite/granite-4.2-3b |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 9.012 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Valores por defecto de muestreo | temperature=1.0, top_p=0.95 |

## Arquitectura y entrenamiento

La model card solo indica la clase de arquitectura (`GraniteForCausalLM`) y que el modelo base es un modelo fusionado (*merged-model*) derivado de `ibm-granite/granite-4.2-3b`. Es un transformer causal denso de 3,66 B de parametros, sin mezcla de expertos, con ventana de contexto de 131.072 tokens. No se documentan la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo RLHF, DPO o alguna fase de ajuste por refuerzo. Tampoco se describen innovaciones tecnicas de atencion o decodificacion especulativa.

Lo que si se detalla es el proceso de cuantizacion. Se emplea iMatrix con el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y cadena de pensamiento). La composicion citada es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil se describe como `sota_protect` con proteccion de tensores de salida y embeddings en `Q8_0`. Los K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repo separado.

La plantilla de chat incrustada en el GGUF implementa ChatML con soporte para variables `enable_thinking` (por defecto verdadera), `low_effort`, `reasoning_effort` y `truncate_history_thinking`, además de un bloque `<tools>` para function calling con llamadas en formato `<tool_call>`. La model card menciona etiquetas think en el sentido de plantilla "thinking-ready", sin detallar el formato exacto de las mismas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento configurable: las variables `enable_thinking` y `reasoning_effort` ("low" u otros) permiten activar o limitar una fase de cadena de pensamiento previa a la respuesta.
- Tool calling y function calling: la plantilla inyecta definiciones de herramientas en un bloque `<tools>` y espera respuestas con `<tool_call>` y argumentos en JSON.
- Capacidades orientadas a codigo segun los tags del repo: revision de codigo y correccion de errores. No hay evaluacion publicada que las cuantifique.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos o historiales de conversacion amplios.
- Multiples variantes de cuantizacion para ajustar el compromiso entre calidad y huella de memoria.
- Compatibilidad de endpoints y despliegue: ejecucion en llama.cpp, Ollama y LM Studio con `--jinja` para aplicar la plantilla de chat.
- Soporte multilingue: no disponible; no se enumeran idiomas.

## Casos de uso

- Asistente conversacional local: con 3,66 B de parametros y cuantizacion IQ4, el modelo cabe en GPU de consumo y puede atender chat multi-turno con hasta 128K tokens de contexto, lo que permite mantener historiales largos sin truncado agresivo.
- Revision de codigo asistida: los tags declaran `code-review` y `bugfix`. Se puede insertar en un flujo de pre-commit o pull request donde el modelo recibe un diff y devuelve comentarios, aprovechando la plantilla con tool calling para consultar el repositorio.
- Agente con herramientas (*tool calling*): la plantilla `<tools>` y `<tool_call>` permite exponer funciones como busqueda en base de datos, ejecucion de comandos o APIs HTTP, y encadenar varias llamadas en un bucle de agente.
- Analisis de documentos largos: la ventana de 131.072 tokens hace viable resumir o responder preguntas sobre informes extensos o transcripciones, siempre que se controle la degradacion de calidad por cuantizacion IQ3/IQ4.
- Inferencia en equipo de sobremesa o portatil: las variantes IQ3_M e IQ4_XS ofrecen una huella mucho menor que el peso de 6,6 GB del repo completo, permitiendo ejecucion offline sin dependencia de servicios en la nube.
- Entornos sin conexion con requisitos de privacidad: al ser Apache 2.0 y ejecutable en llama.cpp/Ollama, el modelo puede desplegarse en instalaciones aisladas con datos que no pueden salir a internet.
- Empaquetado de artefactos GGUF para terceros: el perfil iMatrix con corpus de calibracion documentado sirve como referencia reproducible para quien necesite generar cuantizaciones propias del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el corpus de calibracion (`bartowski_v6` con OpenHermes-2.5, GSM8K y Python Code) como mezcla de dominios para la cuantizacion, pero no aporta metricas de calidad (MMLU, HumanEval, GSM8K ni evaluaciones de perplexity) ni comparaciones frente a otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- Huella en disco: el repo completo ocupa 6,6 GB; cada fichero individual variara segun la cuantizacion (IQ3_M es el menor de los tres perfiles, IQ4_NL el mayor). No se ofrecen tamanos por fichero en la informacion disponible.
- VRAM estimada: no disponible de forma explicita. Como orientacion por tamano del repo, una cuantizacion IQ4 de un modelo de 3,66 B requiere del orden de 2 a 3 GB de memoria para pesos, mas la cache KV, que crece linealmente con el contexto hasta 131.072 tokens.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con >= 4 GB de VRAM deberia poder cargar las variantes IQ3/IQ4 con contexto moderado; con contexto completo de 128K sera necesario reducir cuantizacion de cache KV o usar hardware con >= 8-12 GB.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores en configuraciones IQ3_M/IQ4_XS con contexto reducido. No hay confirmacion del autor.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El soporte de plantilla Jinja requiere `--jinja` en llama.cpp.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo ni tiempos de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| ggufvault/zet-1-granite-v4-i1-GGUF (esta ficha) | 3,66 B | 131.072 | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | no disponible |
| dryson/zet-1-granite-v4 | no disponible | 131.072 (heredado) | Apache 2.0 | no disponible | no disponible |
| ibm-granite/granite-4.2-3b | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | no disponible | no disponible |
| ggufvault/zet-1-granite-v4-GGUF (K-quants estaticos) | 3,66 B | 131.072 | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | no disponible |

La comparativa se limita a variantes del mismo modelo porque no se ha proporcionado informacion sobre modelos alternativos de terceros con los que contrastar parametros, contexto y rendimiento. Los tres repos relacionados comparten arquitectura y licencia; la diferencia es el metodo de cuantizacion (iMatrix no lineal con proteccion de tensores frente a K-quants estaticos).

## Limitaciones y advertencias

- Ausencia total de datos de evaluacion: no hay benchmarks, perplexity ni pruebas de calidad por cuantizacion. El impacto real de pasar de IQ4_NL a IQ3_M es desconocido.
- Modelo fusionado: la ficha declara `merged-model` sin documentar el proceso de fusion ni los modelos fuente, lo que dificulta auditar su comportamiento.
- Idiomas: no se listan idiomas soportados. No debe asumirse un rendimiento multilingue sin evaluacion previa.
- Riesgo de alucinacion: no evaluado en la informacion disponible. La fase de razonamiento configurable puede producir cadenas de pensamiento extensas y, sin mediciones, no hay garantia de fiabilidad sobre ellas.
- Contexto de 131.072 tokens: la calidad efectiva en ventanas muy largas con cuantizaciones IQ3/IQ4 no esta medida y la cache KV consume memoria adicional.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; no obstante, el autor no aclara las condiciones de los datos de calibracion (`OpenHermes-2.5`, `gsm8k`, `python_code_instructions_18k_alpaca`) mas alla de los terminos de cada dataset origen.
- Plantilla de chat personalizada de 9.012 caracteres: requiere `--jinja` en llama.cpp u otro motor que la aplique; si el runtime la ignora, el tool calling y el modo de razonamiento no funcionaran correctamente.
- Repo reciente (creado el 21 de diciembre de 2026): 1.893 descargas y 0 likes en el momento de la consulta; no existe validacion comunitaria significativa.
- Archivos GGUF isiMatrix: no se detalla el tamano exacto por fichero ni si incluye variantes de cache KV cuantizada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/dryson/zet-1-granite-v4
- Linaje declarado: https://huggingface.co/ibm-granite/granite-4.2-3b
- K-quants estaticos del mismo modelo: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca citados en la model card: https://huggingface.co/datasets/ggufvault/brand-assets
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
