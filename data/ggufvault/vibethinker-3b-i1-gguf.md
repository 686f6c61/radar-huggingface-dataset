# ggufvault/VibeThinker-3B-i1-GGUF

## Resumen

VibeThinker-3B-i1-GGUF es una colección de cuantizaciones GGUF del modelo WeiboAI/VibeThinker-3B, un modelo de lenguaje de 3.085.938.688 parámetros (~3,09B) orientado a razonamiento matemático, generación de código e instrucciones, con una ventana de contexto de 131.072 tokens. La cuantización la publica el usuario ggufvault bajo una edición denominada i1-GGUF, que emplea cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y protegidas con tensores de salida y embeddings en Q8_0.

El modelo base pertenece a la familia Qwen2 (arquitectura Qwen2ForCausalLM) y su linaje ascendente es Qwen/Qwen2.5-Coder-3B, lo que explica su especialización en código y matemáticas. La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de 3B en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, manteniendo un contexto muy amplio (128K) y una plantilla de chat ChatML con soporte de herramientas.

La licencia es MIT y el modelo está etiquetado únicamente para inglés (en). El repositorio ocupa 5,3 GB y acumula 2.757 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal decoder-only, familia Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano ggufvault/VibeThinker-3B-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors segun metadatos de transformers |
| Modelo base | WeiboAI/VibeThinker-3B (linaje ascendente: Qwen/Qwen2.5-Coder-3B) |
| Plantilla de chat | ChatML (2.426 caracteres, compatible con --jinja) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 5,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Qwen2 (Qwen2ForCausalLM), con 3.085.938.688 parámetros. El modelo base WeiboAI/VibeThinker-3B deriva de Qwen/Qwen2.5-Coder-3B, lo que implica una base preentrenada orientada a código y matemáticas. La información disponible no detalla la composición del dataset de entrenamiento del modelo base ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; únicamente las etiquetas del repositorio indican especialización en math, code, reasoning, gpqa e instruction-following.

En cuanto al proceso de cuantización, esta edición i1-GGUF se ha generado con llama.cpp aplicando un perfil de protección de tensores (`sota_protect`) con tensores de salida y embeddings en Q8_0. La calibración emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla chat, tool calling, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración son `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración.

## Capacidades

- Generación de texto conversacional con plantilla ChatML.
- Razonamiento matemático y resolución de problemas tipo GSM8K y GPQA (según etiquetas del repositorio).
- Generación y asistencia de código, heredada del linaje Qwen2.5-Coder-3B.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` en la plantilla Jinja2 embebida en el GGUF.
- Capacidad de instrucciones y conversación multi-turno.
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Compatibilidad con flujos de agentes y razonamiento multi-paso gracias al soporte de herramientas y a la cadena de pensamiento incluida en la calibración.
- Capacidad multilingüe limitada: el modelo está etiquetado solo para inglés.
- No se dispone de información sobre modo de pensamiento explícito, visión ni audio.

## Casos de uso

- Asistente de programación local: el modelo puede autocompletar y explicar código en un IDE o terminal integrado con llama.cpp u Ollama, aprovechando su linaje Qwen2.5-Coder-3B y su bajo requisito de VRAM en cuantización IQ4.
- Resolución de problemas matemáticos paso a paso: con 128K de contexto y entrenamiento orientado a razonamiento, es adecuado para tutoría o verificación de ejercicios con cadenas de razonamiento largas.
- Agente con tool calling en local: la plantilla ChatML con `<tool_call>` permite integrarlo en pipelines que invocan funciones (búsqueda, cálculo, APIs) sin depender de la nube.
- Atención al cliente automatizada en inglés: gestiona conversaciones multi-turno con contexto extenso, aunque su cobertura lingüística se limita al inglés.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ3_M e IQ4_XS reducen el peso a unos pocos GB, permitiendo inferencia en CPU con llama.cpp para prototipos y pruebas.
- Integración en LM Studio, Jan u Open WebUI: el formato GGUF y la plantilla Jinja2 embebida facilitan su uso como backend conversacional en interfaces de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB en IQ3_M, 2,5-3,0 GB en IQ4_XS e IQ4_NL (el repositorio completo pesa 5,3 GB e incluye varias cuantizaciones).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 pueden ejecutarlo sin problemas, aunque las GPU de gama alta están sobredimensionadas para un modelo de 3B.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la plantilla ChatML embebida es compatible con `--jinja`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-i1-GGUF (este) | 3,09B | 131.072 | MIT | GGUF en HF (ggufvault) | Cuantizaciones IQ con protección de tensores; base Qwen2.5-Coder-3B |
| Qwen/Qwen2.5-Coder-3B | 3,09B (aprox.) | 32.768 (segun ficha publica del modelo base, no verificable aqui) | Apache 2.0 (segun ficha publica, no verificable aqui) | safetensors y GGUF en HF | Modelo base del linaje; orientado a código |
| WeiboAI/VibeThinker-3B | 3,09B | 131.072 | MIT | safetensors en HF | Modelo base sin cuantizar de esta ficha |

Los datos de contexto y licencia de los modelos comparables no están presentes en la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de 3B; la cuantización IQ3_M puede degradar la precisión en tareas matemáticas y de código frente a cuantizaciones mayores.
- Limitaciones de idioma: el modelo está etiquetado solo para inglés (en); su rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; sin embargo, el modelo base Qwen2.5-Coder-3B tiene su propia licencia que conviene verificar.
- Caveat de cuantización: las cuantizaciones IQ de 3 y 4 bits introducen pérdida de precisión; para producción con requisitos estrictos se recomienda Q5_K_M, Q6_K o Q8_0 del repo hermano.
- Contexto efectivo: aunque la ventana es de 131.072 tokens, el rendimiento en contextos muy largos puede degradarse y no se han publicado evaluaciones al respecto.
- Producción: el repositorio está mantenido por un usuario comunitario (ggufvault), no por el autor original del modelo; conviene validar la reproducibilidad de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Repositorio de cuantizaciones estándar K-Quants: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Linaje ascendente: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
