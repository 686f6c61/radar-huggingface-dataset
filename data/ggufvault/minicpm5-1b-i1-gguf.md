# ggufvault/MiniCPM5-1B-i1-GGUF

## Resumen
MiniCPM5-1B-i1-GGUF es una compilación de cuantizaciones GGUF del modelo openbmb/MiniCPM5-1B, un transformer causal de 1.080.632.832 parámetros (1,08B) con una ventana de contexto declarada de 131.072 tokens. Lo publica el repositorio comunitario ggufvault, que aplica su perfil de cuantización no lineal i1 sobre el modelo base de OpenBMB para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base está pensado para generación de texto conversacional en inglés y chino, con soporte de tool calling, plantilla de chat ChatML y uso declarado en entornos on-device y edge. Su relevancia actual reside en que ofrece contexto largo (128K declarados) y llamadas a funciones con una huella de 1,08B de parámetros, lo que permite ejecución local en portátiles, CPU o GPUs de consumo con cuantizaciones IQ4_NL, IQ4_XS o IQ3_M.

El repositorio se publica bajo licencia Apache 2.0, ocupa 2,4 GB y contiene únicamente archivos GGUF derivados del modelo base; no es un entrenamiento nuevo ni incorpora ajustes propios del cuantizador más allá de la calibración de importancias (iMatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edición i1, no lineal, con protección de tensores de salida y embeddings en Q8_0); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en el repositorio hermano ggufvault/MiniCPM5-1B-GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; el modelo base original en Hugging Face usa safetensors) |

## Arquitectura y entrenamiento
El modelo es un transformer causal estándar con la implementación LlamaForCausalLM, de 1,08B de parámetros sin mezcla de expertos. Usa plantilla de chat ChatML ("Qwen / Thinking-Ready", 9.061 caracteres) embebida en el metadato `tokenizer.chat_template` del GGUF, con tokens de parada `<|im_end|>` y `<|im_start|>`. El autor de la conversión declara que la plantilla admite `--jinja` en llama.cpp y define un formato de tool calling basado en XML dentro de etiquetas `<function ... </function>`, con soporte adicional de un bloque `<tools>` en el mensaje de sistema.

Los datos de entrenamiento citados corresponden a los del modelo base y se enumeran en los metadatos del repositorio: openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math y openbmb/UltraData-SFT-2605. La model card del repositorio de cuantización menciona un pipeline de RL en dos etapas (imagen `rl_two_stage_overview.png` del repositorio de OpenBMB), sin detallar número de tokens, composición exacta del dataset, hiperparámetros ni si hubo RLHF, DPO o una fase de RL con verificación. No hay información sobre innovaciones específicas como decodificación especulativa o atención lineal.

Sí está documentado el proceso de cuantización: calibración sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool, código y CoT), compuesto por `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de importancias se etiqueta como `sota_protect` con protección de tensores en Q8_0. Los valores de generación por defecto declarados en `generation_config.json` son `temperature=0.9` y `top_p=0.95`.

## Capacidades
- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento de cadena de pensamiento ("thinking-ready" según la plantilla de chat; la model card no describe con detalle el modo ni sus etiquetas).
- Tool calling / function calling mediante herramientas declaradas en el mensaje de sistema y llamadas en formato XML.
- Soporte de agentes y razonamiento multi-paso: los parámetros de la plantilla Jinja incluyen un namespace `multi_step` para gestionar secuencias de llamadas, aunque la tarjeta está truncada y no detalla su comportamiento completo.
- Razonamiento matemático y generación de código: el modelo base incluye UltraData-Math entre sus datasets y el corpus de calibración incorpora gsm8k y código Python.
- Contexto largo declarado de 131.072 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Adecuado para despliegue on-device y edge por tamaño y cuantización.
- No se declaran capacidades de visión, audio ni atención multimodal en el repositorio.

## Casos de uso
- Asistente local en portátil sin GPU: ejecutando el GGUF IQ4_NL o IQ3_M en llama.cpp u Ollama, el modelo cabe en memoria RAM y ofrece conversación en inglés o chino con la ventana de 128K para mantener historiales largos sin recortes agresivos.
- Agente de llamadas a funciones en entorno edge: la plantilla conversacional con bloque `<tools>` y el formato XML permiten integrarlo como planificador de acciones en dispositivos de bajo consumo, invocando APIs locales o herramientas de automatización del sistema.
- Procesamiento de documentos extensos en chino e inglés: la ventana declarada de 131.072 tokens permite resumir contratos, informes o transcripciones sin dividir el contenido en trozos, útil en pipelines donde el contexto completo es necesario para la coherencia.
- Chat de soporte en aplicaciones de escritorio: la combinación de ChatML con tokens de parada estándar facilita integrarlo en LM Studio o Jan como asistente embebido con historial persistente y una latencia baja por el tamaño del modelo.
- Prototipado de agentes con tool calling en CI: el GGUF con plantilla Jinja y `--jinja` en llama.cpp sirve para validar prompts y definiciones de herramientas antes de migrar el flujo a un modelo mayor, sin incurrir en costes de API.
- Evaluación de razonamiento matemático y código en entornos aislados: al ser Apache 2.0 y ejecutarse totalmente en local, se puede usar como baseline reproducible en pruebas comparativas de cuantizaciones IQ4 vs K-quants sobre tareas tipo gsm8k o generación de scripts Python.

## Benchmarks y rendimiento
El repositorio no publica resultados numéricos de benchmarks propios de la cuantización. La model card incluye imágenes estáticas con la clasificación pública y el radar de capacidades del modelo base (MiniCPM-5 1B Public Leaderboard, public_leaderboard_radar_en.png, rl_two_stage_overview.png), pero no presenta cifras tabuladas en el texto.

| Benchmark | MiniCPM5-1B-i1-GGUF | Modelo base (referencia) |
|---|---|---|
| MMLU | no disponible | no disponible (solo gráfico) |
| HumanEval | no disponible | no disponible (solo gráfico) |
| GSM8K | no disponible | no disponible (solo gráfico) |
| Otros | no disponible | no disponible |

Conviene consultar las imágenes del repositorio para obtener los valores pre-cuantización, si bien la cuantización IQ reduce la precisión respecto a la versión de referencia.

## Requisitos de hardware
- VRAM estimada (incluyendo overhead de contexto en llama.cpp): el GGUF IQ3_M ronda 0,5-0,6 GB de pesos; IQ4_XS e IQ4_NL rondan 0,6-0,7 GB. Con ventana completa de 128K, la caché KV puede consumir varios GB adicionales según el esquema de cuantización de KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A10, L4, H100 o A100 (cualquier GPU con ≥4 GB dedicados funciona para contextos cortos).
- Cabe en GPUs de consumo ampliamente: incluso en iGPU o CPU con 2-4 GB de RAM libre en IQ3_M o IQ4_XS.
- Opciones de despliegue: llama.cpp (CLI, servidor y librerías), Ollama, LM Studio, Jan, Open WebUI y cualquier runtime que consuma GGUF compatible con la plantilla Jinja embebida.
- Latencia y throughput: no disponibles en la información provista; el tamaño del modelo sugiere generación interactiva en CPU moderna y GPU de consumo, pero no se aportan números concretos.

## Comparativa con modelos similares

| Aspecto | MiniCPM5-1B-i1-GGUF | Qwen2.5-1.5B-Instruct (GGUF) | Llama 3.2 1B Instruct (GGUF) |
|---|---|---|---|
| Parámetros | 1,08B | 1,5B | 1,2B |
| Contexto | 131.072 tokens | 32.768 tokens | 131.072 tokens |
| Tool calling | sí (XML con `<tools>`) | sí (formato Qwen) | sí (formato Llama) |
| Idiomas | en, zh | en, zh y otros | en |
| Licencia | Apache 2.0 | Apache 2.0 | Llama Community License |
| Formato GGUF | sí (edición i1 iMatrix + K-quants en repo hermano) | sí | sí |
| Benchmarks públicos | no disponibles en este repo | publicados | publicados |

Nota: las cifras de contexto y parámetros de los modelos comparables son las de sus tarjetas oficiales; este repositorio no incluye comparación directa con ellos.

## Limitaciones y advertencias
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado ni garantizado.
- El repositorio no publica benchmarks propios ni evalúa la degradación por la cuantización IQ3_M o IQ4_XS; en tareas sensibles a precisión numérica conviene validar el IQ4_NL o recurrir al repositorio de K-quants.
- La implementación de tool calling está basada en XML dentro de la plantilla Jinja; no cumple el formato exacto de OpenAI y requiere ajustar el router o el parser en la aplicación.
- La model card del cuantizador está truncada y no describe del todo el flujo `multi_step` de la plantilla; conviene probarlo en el runtime objetivo antes de usarlo en producción.
- Riesgo de alucinación inherente a un modelo de 1,08B, especialmente en contextos largos y en tareas de razonamiento complejo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (aviso de licencia, atribución, inclusión del NOTICE si existe).
- Los datos de entrenamiento no detallan composición ni filtros de seguridad; no hay información sobre sesgos conocidos en la documentación proporcionada.
- Al ser una conversión de terceros (ggufvault), la autoría del modelo es OpenBMB y los errores de cuantización deben reportarse al repositorio de conversión, no al base.

## Enlaces
- Repositorio de cuantización: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio hermano de K-quants: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imágenes de clasificación del modelo base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_en.png y https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_radar_en.png
- Pipeline RL de dos etapas: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/rl_two_stage_overview.png
- Datasets citados: https://huggingface.co/datasets/openbmb/Ultra-FineWeb, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3, https://huggingface.co/datasets/openbmb/UltraData-Math, https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
