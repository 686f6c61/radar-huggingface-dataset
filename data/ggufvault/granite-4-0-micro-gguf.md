# ggufvault/granite-4.0-micro-GGUF

## Resumen

`ggufvault/granite-4.0-micro-GGUF` es una recopilación de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-4.0-micro` de IBM, publicada por el usuario `ggufvault`. El modelo original emplea la arquitectura `GraniteMoeHybridForCausalLM`, con 3.402.836.480 parámetros totales y una ventana de contexto máxima de 131.072 tokens, y está orientado a generación de texto conversacional con soporte de tool calling y uso de documentos.

El paquete ofrece conversiones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con `llama.cpp`, pensadas para despliegue local en runtimes como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados.

Su relevancia actual radica en que permite ejecutar un modelo híbrido MoE de 3,4B parámetros con contexto de 128K en hardware de consumo, manteniendo el formato de chat y las herramientas del modelo original mediante la plantilla Jinja2 embebida en cada archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (híbrida MoE) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base está en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `GraniteMoeHybridForCausalLM`, una variante híbrida de mezcla de expertos propia de la familia Granite 4.0 de IBM. Los metadatos del Hub confirman 3.402.836.480 parámetros totales, aunque no se especifica el número de parámetros activos por token ni la proporción de capas densas frente a capas MoE en la información disponible. La ventana de contexto alcanza 131.072 tokens.

La model card de esta conversión no documenta los datos de entrenamiento del modelo original (número de tokens, composición del corpus, uso de RLHF o DPO). Sí detalla el corpus de calibración empleado para la cuantización: `bartowski_v6` en su variante "GGUFVault v6 Hybrid", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en chat multi-turno, tool calling, razonamiento matemático y código tras la cuantización.

La plantilla de chat se copia literalmente del tokenizador del modelo base (6.418 caracteres) y se embebe en cada archivo GGUF, lista para `--jinja`. El token EOS es `<|end_of_text|>`. La plantilla incluye prefijos específicos para herramientas (`<tools>...</tools>`, `<tool_call>...</tool_call>`) y documentos (`<documents>...</documents>`), lo que indica soporte nativo de function calling y respuesta anclada a documentos.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Tool calling / function calling mediante etiquetas XML `<tools>` y `<tool_call>` con argumentos en JSON.
- Uso de documentos externos con instrucciones para responder alineado con los hechos proporcionados en `<documents>`.
- Razonamiento matemático y de cadena de pensamiento, reforzado por el corpus de calibración (GSM8K).
- Generación de código, con calibración específica sobre instrucciones Python.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones extensas.
- Multilingüismo: no disponible en la información proporcionada.
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con 128K tokens de contexto, ejecutándose en Ollama o LM Studio sobre un portátil con GPU de consumo gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Agente con herramientas en local: la plantilla embebida define el contrato `<tool_call>` con argumentos JSON, por lo que puede integrarse en flujos de agentes que invoquen APIs, bases de datos o funciones locales sin depender de la nube.
- Preguntas y respuestas sobre documentos (RAG): el bloque `<documents>` de la plantilla permite pasar fragmentos recuperados y forzar respuestas ancladas a esos hechos, útil en asistentes internos sobre manuales o normativa.
- Generación de código en entornos sin conexión: con cuantización Q6_K o Q8_0 y calibración sobre instrucciones Python, es adecuado para autocompletado y explicación de código en IDE locales o pipelines de CI/CD con modelos autoalojados.
- Tutoría matemática y resolución paso a paso: el corpus de calibración incluye GSM8K, lo que favorece respuestas razonadas en problemas aritméticos y de varios pasos.
- Prototipado de chatbots embebidos: al caber en GPUs de 8-12 GB en Q4_K_M, puede desplegarse en dispositivos edge o estaciones de trabajo para demos y validación de producto antes de escalar a modelos mayores.
- Clasificación y extracción estructurada en pipelines: el soporte de salida JSON vía tool calling permite usarlo como extractor de entidades o generador de estructuras en procesos ETL locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe el corpus de calibración empleado durante la cuantización, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (3,40B parámetros): aproximadamente 4,2 GB en Q4_K_M, 5,0 GB en Q5_K_M, 5,8 GB en Q6_K y 7,2 GB en Q8_0, sumando overhead de contexto KV cache (crece con la ventana usada; a 128K puede añadir varios GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para las cuantizaciones altas; A100/H100 solo si se necesita contexto completo de 128K con alto throughput.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB en Q4_K_M con contexto moderado; 12 GB permiten Q6_K o Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y plantilla Jinja (`--jinja`).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Tamaño del repositorio: 11,2 GB, correspondiente al conjunto de todas las cuantizaciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.0-micro-GGUF (este) | 3,40B | 128K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización estática K-Quant con calibración híbrida chat/tool/código/CoT |
| ibm-granite/granite-4.0-micro | 3,40B | 128K | Apache 2.0 | safetensors (transformers) | Modelo base original; requiere GPU o cuantización propia para local |
| ggufvault/granite-4.0-micro-i1-GGUF | 3,40B | 128K | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo base con cuantizaciones iMatrix de menor tamaño |
| Alternativas de ~3-4B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos del mismo.
- Riesgo de alucinación: presente como en cualquier LLM; la plantilla de documentos mitiga parcialmente el problema en tareas RAG, pero no lo elimina.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el reconocimiento a IBM como autor del modelo base.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión frente al modelo en safetensors; para tareas sensibles a exactitud (matemáticas, código crítico) se recomienda Q6_K o Q8_0.
- El contexto de 128K exige mucha memoria KV cache; en GPUs de consumo conviene limitar la ventana efectiva o usar cuantización de KV cache.
- La plantilla depende de `--jinja` en el runtime; runtimes que no la soporten pueden degradar el formato de tool calling y de documentos.
- El repositorio es una conversión de terceros (`ggufvault`), no oficial de IBM; la reproducibilidad de la calibración depende de la documentación del autor de la conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Repositorio i1-GGUF (cuantizaciones iMatrix): https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
