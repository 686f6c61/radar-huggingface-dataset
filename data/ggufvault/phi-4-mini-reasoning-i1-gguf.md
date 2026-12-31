# ggufvault/Phi-4-mini-reasoning-i1-GGUF

## Resumen

Phi-4-mini-reasoning-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo microsoft/Phi-4-mini-reasoning, publicado por el usuario ggufvault. El modelo base es un transformer de tipo Phi3ForCausalLM con 3.836.021.856 parámetros (3,84B) y una ventana de contexto de 131.072 tokens, orientado a tareas de razonamiento, matemáticas y generación de código. Este repositorio concreto ofrece versiones cuantizadas con calibración iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) listas para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicación radica en que permite ejecutar un modelo de razonamiento de 3,84B en hardware de consumo con requisitos de memoria reducidos (entre 2,8 GB y 3,1 GB de RAM/VRAM mínima según la cuantización), manteniendo la protección de las capas de salida y embeddings en Q8_0. El modelo base pertenece a la familia Phi-4 de Microsoft y está distribuido bajo licencia MIT, lo que facilita su uso comercial.

El repositorio ocupa 7,0 GB en total y las cuantizaciones se generaron con una metodología de calibración híbrida que combina chat multi-turno, tool calling, razonamiento matemático y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en ggufvault/Phi-4-mini-reasoning-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (también disponible en transformers para el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Phi-3/Phi-4 (`Phi3ForCausalLM`), con 3,84B de parámetros y una ventana de contexto máxima de 131.072 tokens. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO sobre el modelo base; estos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de este repositorio es el proceso de cuantización: se emplean cuantizaciones no lineales compactas `IQ*` con protección de tensores de salida y embeddings en Q8_0, calibradas con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). El objetivo declarado es una mezcla estratificada multidominio que cubre chat multi-turno, function/tool calling, razonamiento matemático encadenado y fragmentos de código. El chat template es el formato Phi, con tokens de parada `<|end|>` y `<|endoftext|>`, y está embebido en el GGUF como `tokenizer.chat_template` (compatible con `--jinja`).

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat Phi.
- Razonamiento matemático y resolución de problemas tipo GSM8K, con soporte de cadena de pensamiento (etiquetas think).
- Generación de código y fragmentos de programación, calibrados con datos de instrucciones de Python.
- Soporte de function calling / tool calling a través del formato `<|tool|>...<|/tool|>` del chat template.
- Capacidad de agentes y razonamiento multi-paso, aprovechando el modo de razonamiento del modelo base.
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües limitadas al inglés según la model card (`language: en`).
- Compatible con endpoints OpenAI mediante llama.cpp (`llama serve`) y con entornos de inferencia local (Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el historial completo de la interacción sin truncar el contexto.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar fragmentos de código, explicar funciones o resolver errores de programación en inglés.
- Asistente matemático local: su calibración con GSM8K y su modo de razonamiento lo hacen adecuado para resolver problemas matemáticos paso a paso en entornos sin conexión a la nube.
- Despliegue en portátiles y equipos de consumo: con cuantizaciones de 2,17 a 2,49 GB, puede ejecutarse en GPUs con 3-4 GB de VRAM o incluso en CPU mediante llama.cpp, ideal para prototipos y demos locales.
- Agentes con tool calling en entornos privados: el formato `<|tool|>` del chat template permite construir agentes que invocan funciones externas sin salir del entorno local, útil en escenarios con requisitos de privacidad.
- Procesamiento de documentos largos: la ventana de 131K tokens permite resumir, extraer información o responder preguntas sobre documentos extensos en inglés en una sola pasada.
- Integración en asistentes de código para IDE: mediante LM Studio o llama.cpp con servidor OpenAI, puede actuar como backend local para autocompletado y explicación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otras cuantizaciones o modelos. Solo se indica cualitativamente que IQ4_NL "supera a Q4_K_S con tamaño similar" y que IQ3_M "supera a Q3_K_M mediante calibración por importancia", sin cifras concretas.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~3,1 GB para IQ4_NL (2,49 GB de archivo), ~3,0 GB para IQ4_XS (2,39 GB) y ~2,8 GB para IQ3_M (2,17 GB).
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660) puede ejecutar las cuantizaciones IQ4_XS o IQ3_M; GPUs de gama alta (A100, H100, RTX 4090) ejecutarían el modelo con holgura y permitirían contextos largos completos.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM usando IQ4_XS o IQ3_M; para contextos muy largos (cercanos a 131K tokens) se requiere más memoria por la caché KV.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama, LM Studio, Jan, Open WebUI y servidor compatible con OpenAI mediante `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota sobre descarga: si el archivo se divide en shards `00001-of-0000N.gguf`, hay que descargar todos y pasar solo el shard `00001` a llama.cpp, Ollama o LM Studio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-i1-GGUF (este repo) | 3,84B | 131.072 | MIT | GGUF cuantizado (IQ4_NL, IQ4_XS, IQ3_M) | Calibración iMatrix híbrida con protección Q8_0 |
| microsoft/Phi-4-mini-reasoning (base) | 3,84B | 131.072 | MIT | Pesos completos en transformers | Modelo original sin cuantizar |
| ggufvault/Phi-4-mini-reasoning-GGUF | 3,84B | 131.072 | MIT | GGUF con K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo autor, cuantizaciones estáticas estándar |
| Otras cuantizaciones GGUF de Phi-4-mini-reasoning | 3,84B | 131.072 | MIT | GGUF de terceros | No se dispone de datos comparativos de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a estos modelos alternativos.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés (`language: en`); su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero al ser un modelo entrenado principalmente con datos en inglés, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: como todo modelo generativo de 3,84B, puede producir información incorrecta o inventada, especialmente en razonamiento matemático complejo o contextos largos; se recomienda validación en producción.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar los términos de la licencia del modelo base (MIT) y de los datasets de calibración utilizados.
- Caveats para producción: las cuantizaciones de 3 y 4 bits introducen pérdida de precisión frente a los pesos completos; IQ3_M es la más agresiva y puede degradar el razonamiento matemático. La ventana de 131K tokens requiere memoria adicional para la caché KV, por lo que en GPUs de 4 GB no será posible aprovecharla completa.
- Compatibilidad: el chat template debe cargarse con `--jinja` en llama.cpp para que el formato Phi y el tool calling funcionen correctamente.
- El repositorio no incluye resultados de benchmarks que permitan verificar la calidad de cada cuantización frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de K-Quants estándar del mismo autor: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS recomendado: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF/resolve/main/Phi-4-mini-reasoning.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF/resolve/main/Phi-4-mini-reasoning.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF/resolve/main/Phi-4-mini-reasoning.i1-IQ3_M.gguf
