# ggufvault/Phi-4-mini-instruct-i1-GGUF

## Resumen

Phi-4-mini-instruct-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Phi-4-mini-instruct de Microsoft, elaborado por el usuario ggufvault. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones no lineales del tipo IQ (importance quantization) calibradas mediante un corpus imatrix propio.

El modelo base es Phi-4-mini-instruct, un transformer causal de 3.836.021.856 parámetros (~3,84B) con ventana de contexto máxima de 131.072 tokens, orientado a generación de texto, conversación, código, matemáticas y tool calling. Esta edición i1-GGUF proporciona tres variantes cuantizadas (IQ4_NL, IQ4_XS e IQ3_M) con tamaños de archivo entre 2,17 GB y 2,49 GB, lo que permite ejecutar el modelo en GPUs de consumo y en equipos con poca VRAM.

Es relevante ahora porque permite desplegar un modelo de casi 4B con contexto de 128K en hardware modesto (desde ~2,8 GB de RAM/VRAM), con plantilla de chat Phi lista para tool calling y un perfil de calibración que mezcla chat multi-turno, herramientas, código y razonamiento matemático. El repositorio tiene 3.320 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 3.836.021.856 (~3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | Multilingue: ar, zh, cs, da, nl, en, fi (etiquetados en la model card) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF (cuantizado, para llama.cpp / Ollama / LM Studio) |

| Parametro adicional | Valor |
|---|---|
| Modelo base | microsoft/Phi-4-mini-instruct |
| Cuantizado por | ggufvault |
| Tamano del repo | 7,0 GB |
| Metodo de calibracion | imatrix, perfil `sota_protect`, corpus de referencia `bartowski_v6` |
| Plantilla de chat | Phi (Jinja2 embebida en el GGUF, compatible con `--jinja`) |
| Tokens de parada | `<|end|>`, `<|endoftext|>` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Phi3ForCausalLM, un transformer causal decoder-only con 3,84B de parámetros. La model card del repositorio cuantizado no detalla la composición del dataset de entrenamiento original de Microsoft ni si se aplicó RLHF o DPO; esa información corresponde a la model card de microsoft/Phi-4-mini-instruct, no disponible en los datos proporcionados.

Lo que sí documenta esta ficha es el proceso de cuantización: se emplean cuantizaciones no lineales IQ (importance quantization) con un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus estratificado cubre chat multi-turno, function/tool calling, razonamiento matemático chain-of-thought y fragmentos de código. Además, se aplica protección en Q8_0 a los tensores de salida y de embedding (`sota_protect`), lo que busca preservar precisión en las capas más sensibles a la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Phi.
- Soporte de tool calling / function calling mediante la plantilla Jinja2 embebida (`<|tool|>`, `<|/tool|>`).
- Razonamiento matemático y chain-of-thought (el corpus de calibración incluye GSM8K).
- Generación y asistencia de código (incluye instrucciones de Python en la calibración).
- Capacidades multilingües etiquetadas: árabe, chino, checo, danés, neerlandés, inglés y finés.
- Uso como modelo base cuantizado para agentes y flujos multi-paso, limitado a las capacidades del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking) en la información disponible.

## Casos de uso

- Asistente local en portátil o equipo de consumo: con IQ4_XS (2,39 GB, ~3,0 GB de RAM/VRAM), el modelo se ejecuta en CPU o GPU integrada mediante llama.cpp u Ollama, lo que permite un asistente conversacional privado sin dependencia de la nube.
- Atención al cliente automatizada multi-turno: la ventana de 131.072 tokens permite mantener historiales de conversación extensos y contexto de documentos de soporte sin truncamiento agresivo.
- Agente con tool calling en local: la plantilla Phi embebida soporta bloques de herramientas, lo que facilita integrar el modelo en agentes que llaman a APIs o funciones locales en entornos de escritorio o edge.
- Generación y revisión de código en editores locales: el modelo se integra en LM Studio, Jan u Open WebUI como backend de autocompletado y explicación de código, aprovechando la calibración con instrucciones de Python.
- Tutoría y resolución de problemas matemáticos paso a paso: el perfil de calibración incluye GSM8K, lo que ayuda a mantener coherencia en razonamientos numéricos en formato chain-of-thought.
- Procesamiento de documentos largos en entornos con poca memoria: con IQ3_M (~2,8 GB de requisito) se puede cargar el modelo en equipos muy limitados para tareas de resumen, extracción o clasificación sobre contextos largos, asumiendo la pérdida de calidad de la cuantización de 3 bits.
- Despliegue en contenedores o servicios internos: mediante `llama serve` con `-ngl 99 -fa auto --jinja` se expone un endpoint compatible con OpenAI para integrarlo en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otras cuantizaciones; únicamente indica de forma cualitativa que IQ4_NL "supera a Q4_K_S" e IQ3_M "supera a Q3_K_M" en tamaño comparable, sin cifras que lo respalden en los datos proporcionados.

## Requisitos de hardware

- IQ4_NL: archivo de 2,49 GB, requisito mínimo estimado de ~3,1 GB de RAM/VRAM.
- IQ4_XS (recomendado): archivo de 2,39 GB, requisito mínimo estimado de ~3,0 GB de RAM/VRAM.
- IQ3_M: archivo de 2,17 GB, requisito mínimo estimado de ~2,8 GB de RAM/VRAM.
- Cabe en GPUs de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650 4GB, RTX 3050, RTX 4060, RTX 4090) y también en CPU con al menos 3 GB de RAM libre; con `-ngl 99` se descargan todas las capas a GPU si hay memoria suficiente.
- GPU de centro de datos (A100, H100) no son necesarias para este tamaño; el modelo es adecuado para equipos de escritorio y edge.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama (`ollama run hf.co/ggufvault/...`), LM Studio, Jan, Open WebUI. La card no menciona vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota sobre contexto: aunque el modelo soporta 131.072 tokens, el ejemplo de la card usa `-c 16384`; la memoria necesaria para el KV cache crece con la longitud de contexto y no se cuantifica en los datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Phi-4-mini-instruct-i1-GGUF (este) | 3,84B | 131.072 | MIT | GGUF IQ (imatrix) | Cuantizaciones IQ4_NL / IQ4_XS / IQ3_M; 3.320 descargas |
| ggufvault/Phi-4-mini-instruct-GGUF | 3,84B | 131.072 | MIT | GGUF K-quants | Mismo autor, cuantizaciones estándar Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| microsoft/Phi-4-mini-instruct | 3,84B | 131.072 | MIT | safetensors | Modelo base original en precisión completa |
| Otros modelos de ~4B comparables | no disponible | no disponible | no disponible | no disponible | No hay datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Alucinación: el modelo base Phi-4-mini-instruct es un modelo pequeño (3,84B) y la cuantización IQ3_M reduce aún más la fidelidad; en tareas factuales o de razonamiento complejo puede generar contenido incorrecto con aparente confianza.
- Pérdida por cuantización: IQ3_M (~3,66 bpw) prioriza el tamaño sobre la calidad; para producción se recomienda IQ4_NL o IQ4_XS.
- Idiomas: la card etiqueta ar, zh, cs, da, nl, en y fi, pero no hay evaluación de calidad por idioma; el rendimiento en idiomas distintos del inglés no está verificado en los datos disponibles.
- Licencia: MIT, permisiva y compatible con uso comercial, heredada del modelo base; no obstante, conviene revisar la model card original de microsoft/Phi-4-mini-instruct para condiciones adicionales.
- Contexto largo: aunque la ventana nominal es de 131.072 tokens, no se documenta el rendimiento efectivo en longitudes extremas ni el coste de memoria del KV cache.
- Tool calling: la plantilla Phi soporta herramientas, pero no hay evidencia cuantitativa de fiabilidad en llamadas a funciones en los datos disponibles.
- Repositorio: 0 likes y 3.320 descargas; autor comunitario (ggufvault) sin respaldo directo de Microsoft, por lo que la responsabilidad de validar la cuantización recae en quien la despliega.
- Correspondencia con el modelo base: al ser un derivado cuantizado, cualquier limitación del modelo original microsoft/Phi-4-mini-instruct se traslada a esta versión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Archivo IQ4_XS (recomendado): https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
