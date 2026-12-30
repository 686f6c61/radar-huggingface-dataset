# ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-i1-GGUF

## Resumen
Este repositorio ofrece versiones cuantizadas en GGUF del modelo gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking, un fine-tune "abliterated" y sin censura de una variante MoE de Gemma 4 con aproximadamente 18.449.903.786 parámetros totales, de los cuales solo una fracción (sufijo A4B) se activa por token. El cuantizado lo publica el usuario ggufvault con el método iMatrix, empleando el grado IQ4_XS y un corpus de calibración que mezcla chat, tool calling, código y razonamiento matemático. La ficha se publicó el 30 de diciembre de 2026.

La ficha ocupa un espacio muy concreto: poner a disposición de usuarios de llama.cpp, Ollama, LM Studio o Jan un modelo conversacional de gran tamaño (unos 19B en el modelo base, sin contar los expertos podados por REAP) que quepa en hardware de consumo. La cuantización IQ4_XS con importancia de tensores busca reducir la pérdida de calidad frente a una cuantización uniforme, y el repositorio adjunta el archivo imatrix.dat usado para reproducirla.

Es relevante porque combina tres tendencias actuales: MoE con expertos podados, técnicas de alineación inversa (abliteration) para reducir rechazos, y el formato GGUF como estándar de facto para inferencia local. La licencia declarada es Apache 2.0, sin datos de idiomas documentados ni evaluación sanity check de agradecimientos propios sobre la cuantización final.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (Mixture of Experts, según etiquetas del repo) |
| Parámetros totales | 18.449.903.786 (metadatos del Hub); la model card indica 19.02B |
| Parámetros activos | No disponible explícitamente; el sufijo A4B sugiere ~4B activos, pero no se especifica en la información proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (iMatrix); la model card remite a otra repo con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en safetensors/transformers |
| Otros | Temperatura recomendada 1.0, top_p 0.95, top_k 64; plantilla de chat Gemma 4 Turn Format embebida |

## Arquitectura y entrenamiento
El modelo base es Gemma4ForConditionalGeneration en variante MoE, según las etiquetas del repositorio. La model card indica que proviene de una cadena de fine-tuning: la raíz es 0xSero/gemma-4-19b-a4b-it-REAP, de ahí deriva coder3101/gemma-4-19b-a4b-it-REAP-heretic, y sobre esa base DavidAU creó gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking. La etiqueta "pruned experts 90" sugiere una poda REAP con ratio 0,20 o 0,30 (los benchmarks adjuntos usan esas dos variantes), pero la model card no detalla el número de expertos originales ni los eliminados.

El entrenamiento técnico del que se tiene información es el de la cuantización iMatrix: corpus bartowski_v6 con mezcla Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibración). No se documentan tokens de pretraining, nutrición, RLHF ni DPO del modelo base. La abliteración o "heretic" es una modificación de pesos para reducir la resistencia a peticiones, aunque no se describe el algoritmo exacto.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat Gemma 4 Turn Format (tokens especiales `<turn|>` y `<eos>`).
- Razonamiento paso a paso: el repositorio menciona "Thinking" en el nombre y la plantilla activa `enable_thinking` por defecto, con etiquetas think en la plantilla.
- Tool calling y function calling: la plantilla Jinja embebida define `format_parameters` para esquemas JSON de herramientas; el corpus de calibración incluye datos de tool calling.
- Programación: el repo está etiquetado como "coder" y la calibración incluye python_code_instructions.
- Matemáticas: los benchmarks procedentes del modelo previo a cuantizar evalúan matemáticas elementales, de instituto y universitarias.
- Razonamiento libre de censura ("uncensored", "abliterated"): el modelo base reporta 6/100 rechazos frente a 94/100 del original en la evaluación citada.
- Capacidades multimodales: la arquitectura se denomina Gemma4ForConditionalGeneration, pero no hay información concreta sobre visión, audio o entrada multimodal en la model card.
- Idiomas: no disponibles.

## Casos de uso
- Asistente de código local sin conexión: la cuantización IQ4_XS del repo pesa ~10,5 GB, por lo que puede cargarse en GPU de consumo con al menos 12 GB de VRAM (por ejemplo, RTX 4070 Ti o superior) y usarse con llama.cpp o Ollama para autocompletar y revisar código sin enviar datos a la nube.
- Chat de investigación con respuestas sin filtros: el modelo base reporta 6 rechazos de 100, por lo que es adecuado para experimentos de red teaming y análisis de contenidos sensibles en entornos de laboratorio, con las advertencias legales correspondientes.
- Servicio de atención al cliente interno con tool calling: la plantilla de chat define formato de herramientas y el corpus de calibración incluye ejemplos de function calling, así que se puede montar un servidor de inferencia con llama.cpp server o vLLM y conectar herramientas de consulta a bases de datos internas.
- Generación de documentación técnica y resúmenes: el modelo es conversacional y de razonamiento; su ventana de contexto no está documentada, así que conviene limitar las entradas a unos cuantos miles de tokens hasta medir el comportamiento real.
- Experimentación académica con MoE podado: la cadena REAP-heretic-deckard permite reproducir el efecto de la poda de expertos y la abliteración sobre benchmarks de matemáticas y filosofía (tabla de resultados en el repo previo).
- Prototipado de agentes locales multi-paso: gracias a tool calling y al modo "thinking" de la plantilla, se puede construir un bucle ReAct sencillo en Python sobre llama-cpp-python o Ollama con herramientas locales (ficheros, shell, calculadora).
- Evaluación de cuantizaciones: la repo adjunta imatrix.dat y una segunda repo con cuantizaciones K-Quants estándar, lo que permite comparar IQ4_XS frente a Q4_K_M y Q5_K_M sobre un mismo corpus de calibración.

## Benchmarks y rendimiento
Datos procedentes del modelo base pre-cuantización (copiados por la model card desde coder3101/gemma-4-19b-a4b-it-REAP-heretic):

| Métrica | Este modelo (base) | Original (0xSero/gemma-4-19b-a4b-it-REAP) |
|---|---|---|
| KL divergence | 0,0290 | 0 (por definición) |
| Rechazos | 6/100 | 94/100 |

| Tarea | Original | REAP 0.20 | REAP 0.30 |
|---|---:|---:|---:|
| Matemáticas elementales | 92% | 90% | 88% |
| Filosofía | 92% | 88% | 74% |
| Religiones del mundo | 90% | 64% | 48% |
| Informática universitaria | 56% | 76% | 68% |
| Matemáticas de instituto | 24%* | 44%* | 48%* |
| Álgebra abstracta | 12%* | 28%* | 28%* |
| Matemáticas universitarias | 16%* | 18%* | 24%* |

No hay resultados de benchmarks de la cuantización IQ4_XS frente a la precisión completa en la información disponible. Los asteriscos están en la tabla original, pero la model card no explica su significado en lo proporcionado. No se han publicado resultados de benchmarks propios de este repo cuantizado en la información disponible.

## Requisitos de hardware
- VRAM aproximada: el repositorio completo ocupa 10,5 GB, con lo que el archivo IQ4_XS pesa del orden de 9-10 GB; la inferencia requiere aproximadamente 11-12 GB de VRAM para cargar pesos y KV cache con ventanas de contexto moderadas.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para una carga cómoda; RTX 4070 Ti/4070 Super (12 GB) puede servir con contexto moderado; A100/H100 solo si se quiere batchear o servir múltiples usuarios.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más; en GPUs de 8 GB habría que bajar el contexto o usar offload de capas a CPU (parcial en llama.cpp).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI están explícitamente soportados; la model card cita endpoints_compatible, lo que permite servidores tipo TGI/vLLM si se reconstruye el GGUF a safetensors (no documentado).
- Latencia y throughput: no disponibles (no hay unidades de medida en la información proporcionada).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|
| Este (gemma-4-19B-A4B-it-DECKARD-heretic-i1-GGUF) | ~18,45B / A4B | No disponible | 6/100 rechazos; KL 0,0290 frente al original | Apache 2.0 |
| 0xSero/gemma-4-19b-a4b-it-REAP | Igual (MoE REAP) | No disponible | 94/100 rechazos; referencia base | No disponible en la información |
| coder3101/gemma-4-19b-a4b-it-REAP-heretic | Igual | No disponible | Base de la cadena heretic; benchmarks de la tabla anterior | No disponible en la información |
| DavidAU/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking | Mismo | No disponible | Modelo base safetensors de este GGUF | No disponible |

Las alternativas fuera de la cadena Gemma 4-19B (por ejemplo, otros MoE de ~20B como Qwen MoE o Mixtral de tamaño similar) no se detallan en la información proporcionada, por lo que no se ofrecen cifras comparativas adicionales.

## Limitaciones y advertencias
- Modelo "abliterated" y "uncensored": la eliminación de rechazos viene con una reducción de los mecanismos de seguridad, lo que puede producir contenido inapropiado, dañino o legalmente arriesgado si se usa sin salvaguardas en producción.
- La cuantización IQ4_XS introduce pérdida de calidad frente al modelo en precisión completa; el repo no documenta evaluación comparativa de la cuantización resultante.
- La longitud de contexto es no disponible: no se puede asumir una ventana concreta sin probarla. Las respuestas pueden degradarse con entradas largas.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe, y Gemma 4 en las versiones previas no cubría todas las lenguas con igual calidad.
- Riesgo de alucinación estándar en modelos generativos, agravado por la reducción de filtros: hay que validar matemáticas, citas y datos concretos.
- Licencia Apache 2.0 declarada, pero la cadena de modelos base (0xSero, coder3101, DavidAU) no documenta explícitamente su licencia en la información disponible; conviene verificar antes de uso comercial.
- La etiqueta "pruned experts 90" no aclara si se podó el 90% de los expertos o el ratio de REAP 0,20/0,30; el impacto en capacidad real no está medido en esta repo.
- Los archivos de la repo no documentan tamaño de bufetes de KV cache ni configuración de RoPE/contexto, factores que afectan a la latencia en producción.
- La plantilla Jinja embebida activa `enable_thinking` por defecto; puede duplicar el coste de tokens por respuesta si no se desactiva explícitamente.

## Enlaces
- Hugging Face (repo que reseñamos): https://huggingface.co/ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-i1-GGUF
- Repo de cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-GGUF
- Modelo base (safetensors): https://huggingface.co/DavidAU/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking
- Upstream lineage: https://huggingface.co/coder3101/gemma-4-19b-a4b-it-REAP-heretic
- Origen REAP: https://huggingface.co/0xSero/gemma-4-19b-a4b-it-REAP
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo de calibración: https://huggingface.co/ggufvault/gemma-4-19B-A4B-it-The-DECKARD-Heretic-Uncensored-Thinking-i1-GGUF/resolve/main/imatrix.dat
