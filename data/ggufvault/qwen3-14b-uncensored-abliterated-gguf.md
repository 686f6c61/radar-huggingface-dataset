# ggufvault/Qwen3-14B-uncensored-abliterated-GGUF

## Resumen

`ggufvault/Qwen3-14B-uncensored-abliterated-GGUF` es un repositorio de cuantizaciones GGUF estáticas (K-Quants) generadas con llama.cpp a partir del modelo `yyyy614/Qwen3-14B-uncensored-abliterated`, una variante "abliterated" (con las direcciones de rechazo eliminadas mediante edición de pesos) del Qwen3 de 14B de Alibaba. El repositorio no contiene pesos en safetensors: ofrece únicamente ficheros GGUF listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo subyacente tiene 14.768.307.200 parámetros (14,77B), arquitectura `Qwen3ForCausalLM` (transformer denso, sin mezcla de expertos) y una ventana de contexto máxima declarada de 40.960 tokens. La cuantización cubre los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M, con una variante adicional de cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) publicada en un repositorio hermano.

Su relevancia práctica es doble: por un lado, permite desplegar un modelo de 14B en hardware de consumo con cuantizaciones de 4-6 bits; por otro, la edición "abliterated" reduce los rechazos del modelo original, lo que interesa a quienes necesitan menos filtrado en tareas creativas o de análisis, pero implica riesgos legales y de seguridad que deben evaluarse antes de usarlo en producción. El repositorio acumula 2.764 descargas y 0 likes, con licencia `other` (no se especifica el texto de la licencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso, decoder-only) |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | other (sin texto especificado) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en formato original no se distribuye en este repo |
| Tamano del repositorio | 78,5 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.168 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=0,6, top_p=0,95, top_k=20 |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Metodo de cuantizacion | conversion estatica K-Quant via llama.cpp, `--chunks 40 --chunk 512` (~20.480 tokens de calibracion) |
| Modelo base | yyyy614/Qwen3-14B-uncensored-abliterated |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3 en su variante densa de 14B: un transformer decoder-only con atención por causalidad completa, sin mezcla de expertos ni mecanismos de estado recurrente. El repositorio no entrena ningún modelo: aplica cuantización estática K-Quant sobre los pesos del modelo base `yyyy614/Qwen3-14B-uncensored-abliterated` mediante llama.cpp, con los parámetros `--chunks 40 --chunk 512`, lo que supone aproximadamente 20.480 tokens de calibración.

El corpus de calibración es `bartowski_v6`, descrito como GGUFVault v6 Hybrid, una mezcla estratificada de cuatro dominios: chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. La composición concreta combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca preservar la calidad de cuantización en los cuatro dominios de uso previstos.

No se dispone de información sobre el número de tokens de preentrenamiento, la composición del dataset original de Qwen3, ni sobre si el modelo base pasó por RLHF, DPO o fases de post-entrenamiento. Tampoco se detalla el procedimiento exacto de abliteración aplicado por el autor del modelo base. La plantilla de chat incluye lógica para separar contenido de razonamiento (etiquetas think) y para formatear llamadas a herramientas en XML dentro de bloques `<tool_call>`, lo que indica que el modelo base conserva el modo de razonamiento de Qwen3.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada propios de Qwen.
- Razonamiento con cadena de pensamiento: la plantilla Jinja2 gestiona el campo `reasoning_content` y las etiquetas think, por lo que el modelo puede emitir trazas de razonamiento separadas de la respuesta final.
- Llamada a herramientas y function calling: la plantilla define el formato `<tools>`/`<tool_call>` con argumentos en JSON, e incluye lógica de `multi_step_tool` para encadenar varias llamadas dentro de una misma conversación.
- Razonamiento multi-paso y uso como agente: el soporte de tool calling con respuestas `<tool_response>` permite bucles de agente con observaciones intermedias.
- Generación de código y matemáticas: el corpus de calibración incluye GSM8K y `python_code_instructions_18k_alpaca`, lo que sugiere que la cuantización preserva estos dominios, aunque no hay benchmarks que lo confirmen.
- Capacidades multilingües: no disponibles; la model card no declara idiomas soportados.
- Modo de rechazo reducido: al ser una variante abliterated, el modelo base presenta menos negativas a peticiones que el Qwen3 original; no hay documentación sobre el alcance exacto de esta modificación.
- Visión y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente local de código en estación de trabajo: con Q4_K_M o Q5_K_M el modelo cabe en una GPU de consumo de 16-24 GB y puede integrarse en editores o terminales mediante Ollama o llama.cpp, aprovechando la ventana de 40.960 tokens para incluir varios ficheros de contexto en una misma consulta.
- Atención al cliente automatizada con contexto largo: la ventana de 40K tokens permite arrastrar historiales extensos y documentación de producto; el soporte de tool calling facilita consultar sistemas internos (pedidos, stock) mediante funciones expuestas en el bloque `<tools>`.
- Agentes multi-paso sobre APIs: la plantilla incluye lógica explícita de `multi_step_tool` y formato `<tool_call>`/`<tool_response>`, lo que permite construir bucles de agente que encadenan varias llamadas a herramientas antes de responder.
- Generación de código en pipelines de CI/CD: el modelo puede revisar diffs, generar tests o sugerir parches; su naturaleza local evita enviar código propietario a servicios externos, algo relevante en entornos con requisitos de confidencialidad.
- Análisis de documentos técnicos largos: con 40K tokens de contexto se pueden resumir o extraer datos de informes, contratos o documentación de APIs en una sola pasada, sin troceado agresivo.
- Generación creativa con menos restricciones: la variante abliterated reduce los rechazos del modelo original, lo que resulta útil en escritura de ficción, guiones o análisis de contenido sensible donde el filtrado estándar interfiere; debe usarse con revisión humana por los riesgos asociados.
- Despliegue en entornos sin conexión: los GGUF funcionan en llama.cpp, Ollama y LM Studio sin acceso a red, lo que permite usar el modelo en equipos aislados o en campo.
- Evaluación comparativa de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, el repositorio sirve para medir la degradación de calidad frente al ahorro de memoria en un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad para las distintas cuantizaciones. Tampoco se reportan comparativas frente al modelo base sin cuantizar ni frente a otras variantes abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): Q8_0 en torno a 15-16 GB; Q6_K en torno a 12-13 GB; Q5_K_M en torno a 10-11 GB; Q4_K_M en torno a 8,5-9,5 GB. Son estimaciones a partir de los 14,77B parámetros y los bits por peso de cada formato; el repositorio no publica cifras oficiales.
- Caché KV adicional: con 40.960 tokens de contexto la caché KV crece de forma significativa; para contextos largos conviene presupuestar varios GB extra o reducir la ventana efectiva.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo y serving concurrente; RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto medio; RTX 4080/4070 Ti Super (16 GB) para Q6_K o Q5_K_M; RTX 4060 Ti 16 GB o RTX 3090 para Q4_K_M/Q5_K_M.
- Cabe en GPU de consumo: sí, en Q4_K_M y Q5_K_M con tarjetas de 12-16 GB; Q6_K requiere 16 GB o más; Q8_0 exige 24 GB para dejar margen a la caché KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); también es compatible con servidores que consuman GGUF. No se menciona soporte de vLLM ni TGI para estos ficheros.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | Variante abliterated cuantizada; 2.764 descargas |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | 40.960 (segun model card del repo derivado) | safetensors (formato original) | other | Modelo base sin cuantizar; requiere más VRAM |
| ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77B | 40.960 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | other | Mismo modelo con cuantizaciones ponderadas de menor tamaño |
| Qwen3-14B oficial (Alibaba) | 14,77B | 40.960 | safetensors, GGUF de terceros | Qwen License (no confirmada en esta ficha) | Modelo original con filtrado estándar; no es abliterated |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento que permitan contrastar con alternativas de otros fabricantes. No se dispone de benchmarks que cuantifiquen la diferencia entre la versión abliterated y el Qwen3-14B original.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos. Al derivar de Qwen3, es esperable que herede los sesgos del modelo original, pero no hay evaluación publicada.
- Riesgo de alucinación: no cuantificado en la información disponible. Como cualquier modelo de 14B, puede generar contenido plausible pero incorrecto, especialmente en contextos largos.
- Efecto de la abliteración: eliminar las direcciones de rechazo reduce la capacidad del modelo para negarse a peticiones dañinas. Esto puede facilitar usos legítimos creativos, pero también la generación de contenido ilegal o peligroso; no hay documentación sobre qué tipos de peticiones se ven afectadas.
- Licencia: el campo es `other` sin texto de licencia en la model card. No se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `yyyy614/Qwen3-14B-uncensored-abliterated` y la del Qwen3 original antes de desplegarlo en producción.
- Idiomas: no se declara lista de idiomas soportados; el rendimiento multilingüe no está verificado para este repositorio.
- Contexto: los 40.960 tokens son el máximo declarado; el rendimiento real en contextos cercanos al límite puede degradarse y la caché KV consume memoria adicional.
- Cuantización: las K-Quants estáticas introducen pérdida de precisión frente al modelo en safetensors; no hay mediciones de perplejidad ni benchmarks que cuantifiquen esa pérdida en este repositorio.
- Formato: solo se distribuyen GGUF; no hay safetensors en este repositorio, por lo que no es directamente cargable con `transformers` sin recurrir al modelo base.
- Repositorio con 0 likes y autor `ggufvault`: conviene verificar la integridad de los ficheros y la reproducibilidad de la cuantización antes de confiar en él para producción.
- Sin datos de benchmarks: no se puede afirmar que el modelo mantenga el rendimiento del Qwen3-14B oficial en tareas estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
