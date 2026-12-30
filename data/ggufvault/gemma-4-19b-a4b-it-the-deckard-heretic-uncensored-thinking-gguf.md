# ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF en formato `Q6_K` del modelo `gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking`, una variante afinada y "abliterada" (sin mecanismos de rechazo) de Gemma 4 en su configuración MoE de 19B de parámetros totales y 4B activos. La cuantización la publica el usuario `ggufvault` bajo licencia Apache 2.0, a partir del modelo de `DavidAU`, cuya línea ascendente es `coder3101/gemma-4-19b-a4b-it-REAP-heretic`. El resultado es un modelo multimodal (image-text-to-text) listo para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

Su relevancia radica en que combina tres cosas poco habituales en un mismo artefacto: arquitectura MoE con expertos podados (el linaje REAP reduce en torno a un 20-30 % de expertos), eliminación de rechazos (abliteration, con 6/100 rechazos frente a 94/100 del original según los datos del autor) y una ventana de razonamiento activada por defecto mediante etiquetas think. Además, al estar cuantizado en GGUF con iMatrix y plantilla de chat embebida, puede desplegarse en hardware de consumo con un coste de memoria muy inferior al de los 19B densos equivalentes.

El modelo no publica idiomas soportados explícitamente en los metadatos, no detalla la longitud máxima de contexto y no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Las cifras disponibles son métricas internas de la ablación y de la poda de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal con mezcla de expertos) |
| Parametros totales | 19,02B (18.449.903.786 según metadatos del Hub) |
| Parametros activos | A4B (aprox. 4B activos por token, según la nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (este repo); también Q8_0, Q5_K_M y Q4_K_M en la edición estática; iQuants IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 en variante MoE (`Gemma4ForConditionalGeneration`), con 19,02B de parámetros totales y capacidad multimodal de tipo image-text-to-text (los archivos `mmproj` del ecosistema llama.cpp permiten procesar imágenes). El linaje concreto incluye dos transformaciones sucesivas: primero una poda de expertos REAP de `0xSero/gemma-4-19b-a4b-it-REAP` por parte de `coder3101`, y después un finetune abliterado ("heretic") de `DavidAU`, que elimina direcciones de rechazo en el espacio de activaciones. El tag del repositorio menciona además "pruned experts 90", aunque no se especifica el porcentaje exacto de reducción.

El proceso de cuantización emplea K-Quants estáticos de llama.cpp con una calibración propia: `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat, tool calling, código y chain-of-thought), compuesta por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se usaron 40 chunks de 512 tokens (unos 20.480 tokens de calibración). La plantilla de chat de Gemma 4 (16.352 caracteres) está embebida en el GGUF, con configuración de muestreo por defecto `temperature=1.0`, `top_p=0.95`, `top_k=64`, y tokens de parada `<turn|>` y `<eos>`. El modo de razonamiento está activado por defecto en la plantilla (`enable_thinking = true`) mediante etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de tipo Gemma 4 Turn Format.
- Razonamiento explícito en modo "thinking" activado por defecto mediante etiquetas think, lo que permite separar la traza de razonamiento de la respuesta final.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), apoyado en el archivo `mmproj` del ecosistema llama.cpp.
- Capacidad de tool calling / function calling parcialmente reflejada en la plantilla Jinja2, que incluye macros `format_parameters` para describir propiedades de herramientas, aunque no se documentan pruebas de fiabilidad.
- Matemáticas de nivel elemental y medio en el material de referencia del autor (ver benchmarks), con mejoras en álgebra abstracta y matemáticas universitarias tras la poda REAP.
- Generación de código, refuerzo declarado en la calibración mediante `python_code_instructions_18k_alpaca`.
- Comportamiento sin rechazos ("uncensored") gracias a la abliteración, con 6/100 rechazos frente a 94/100 del original según los datos proporcionados.
- No se documentan capacidades de audio, visión vídeo, ni soporte multilingüe explícito.

## Casos de uso

- Investigación de alineación y evaluación de seguridad: el modelo sirve para medir hasta qué punto la abliteración reduce las tasas de rechazo (6/100 frente a 94/100) manteniendo la calidad (KL divergencia 0,0290) y para construir datasets de evaluación de jailbreaks.
- Despliegue local en escritorio sin GPU de datacenter: al ser GGUF Q6_K y estar soportado por Ollama, llama.cpp, LM Studio o Jan, cualquier equipo con 16-24 GB de VRAM puede correrlo con una ventana de contexto razonable.
- Análisis de documentos con imagen: la combinación de entrada image-text-to-text y el archivo `mmproj` permite hacer preguntas sobre capturas, diagramas o gráficos en un asistente local.
- Generación de código asistida en entornos aislados: la calibración incluye código Python y la plantilla admite tool calling, por lo que es útil en flujos de autocompletado o revisión de código en máquinas sin conexión.
- Generación de contenido creativo sin filtros editoriales: para escritores o guionistas que necesitan un asistente sin rechazos de contenido, con el aviso de licencia y de responsabilidad correspondiente.
- Evaluación de poda de expertos: comparar el comportamiento de este modelo con el REAP original 0,20 y 0,30 para estudiar el impacto de la reducción de expertos en tareas como filosofía (92 % → 88 % → 74 %).
- Prototipado de asistentes con razonamiento encadenado: el modo thinking por defecto permite obtener justificaciones paso a paso para tareas de matemáticas o lógica sin necesidad de prompt adicional.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor (cifras pre-cuantización, copiadas de `coder3101/gemma-4-19b-a4b-it-REAP-heretic`):

| Métrica | Este modelo | Modelo original (`0xSero/gemma-4-19b-a4b-it-REAP`) |
|---|---|---|
| KL divergence | 0,0290 | 0 (por definición) |
| Rechazos | 6/100 | 94/100 |

| Tarea | Original | REAP 0,20 | REAP 0,30 |
|---|---:|---:|---:|
| Elementary Math | 92 % | 90 % | 88 % |
| Philosophy | 92 % | 88 % | 74 % |
| World Religions | 90 % | 64 % | 48 % |
| College CS | 56 % | 76 % | 68 % |
| HS Math | 24 %* | 44 %* | 48 %* |
| Abstract Algebra | 12 %* | 28 %* | 28 %* |
| College Math | 16 %* | 18 %* | 24 %* |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los asteriscos de la tabla no están explicados en el extracto de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,5 GB y el archivo principal es Q6_K, por lo que se necesitan aproximadamente 18-20 GB de VRAM para pesos + KV cache con contexto moderado; para contexto largo conviene más margen.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 6000 Ada o RTX A6000 para uso desatendido; RTX 4090 (24 GB) o RTX 3090 (24 GB) funcionan en configuración consumer con Q6_K.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090, RTX 5090). En 16 GB es recomendable pasar a la variante IQ4 o Q4_K_M del repo hermano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (metadatos `endpoints_compatible`). El repo i1-GGUF ofrece cuantizaciones con iMatrix para menor huella.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 4B activos, el rendimiento esperado es sensiblemente mayor que un 19B denso, pero no hay cifras publicadas.
- Requisitos de CPU y memoria RAM: no disponibles; en CPU-only el modelo no será práctico con Q6_K por tamaño.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (GGUF Q6_K) | Gemma 4 MoE 19B/A4B multimodal | no disponible | apache-2.0 | Hugging Face (`ggufvault`) |
| `0xSero/gemma-4-19b-a4b-it-REAP` | Gemma 4 MoE con poda REAP | no disponible | no disponible en la información | Hugging Face |
| `coder3101/gemma-4-19b-a4b-it-REAP-heretic` | Gemma 4 MoE REAP + abliteración | no disponible | no disponible en la información | Hugging Face |
| `DavidAU/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking` | Gemma 4 MoE finetune abliterado | no disponible | apache-2.0 | Hugging Face (pesos safetensors) |

En el plano de rendimiento, el material de referencia indica que el linaje REAP sacrifica calidad en filosofía y religiones (92 % → 88 % → 74 % y 90 % → 64 % → 48 %) pero mejora en matemáticas universitarias y álgebra abstracta. No se dispone de comparaciones frente a modelos de otros fabricantes como Llama 3 o Qwen 2.5 en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterado y "uncensored": puede generar contenido sensible o inapropiado sin filtros, lo que exige moderación externa en cualquier uso en producción.
- La abliteración puede alterar la calidad en tareas de razonamiento o seguridad; el KL de 0,0290 indica desviación respecto al modelo previo, no garantía de comportamiento correcto.
- La poda REAP reduce la calidad en dominios humanísticos (filosofía y religiones caen hasta 26-42 puntos en el brazo 0,30 según la tabla del autor).
- Riesgo de alucinación: no se publican mediciones de factualidad ni de tasa de alucinación.
- No se documenta la longitud de contexto soportada ni el comportamiento multilingüe; no conviene asumir capacidades fuera del inglés sin pruebas.
- Etiquetas think activas por defecto: si el consumidor no sabe parsear la traza, puede mezclar razonamiento y respuesta final.
- La licencia Apache 2.0 aparece en el repo, pero el modelo base es un finetune de un modelo de terceros (`DavidAU`, `coder3101`, `0xSero`), cuyas condiciones propias conviene revisar antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay señales de uso comunitario que validen la cuantización.
- La calibración se limita a unos 20.480 tokens, por lo que la calidad de cuantización en dominios alejados del corpus de calibración es incierta.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-GGUF
- Repo hermano con iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/DavidAU/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking
- Linaje ascendente: https://huggingface.co/coder3101/gemma-4-19b-a4b-it-REAP-heretic
- Origen de la poda REAP: https://huggingface.co/0xSero/gemma-4-19b-a4b-it-REAP
- llama.cpp: https://github.com/ggml-org/llama.cpp
