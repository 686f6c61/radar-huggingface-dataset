# ggufvault/Mistral-7B-v0.1-GGUF

## Resumen

Mistral-7B-v0.1-GGUF es una colección de pesos cuantizados en formato GGUF del modelo Mistral-7B-v0.1, desarrollado originalmente por Mistral AI y convertido por el usuario ggufvault. Con 7.241.732.096 parámetros (7,24B), arquitectura MistralForCausalLM y una ventana de contexto de 32.768 tokens, este repositorio facilita la ejecución local del modelo en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

El aporte principal del repositorio es la conversión estática K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibrada con un corpus híbrido multi-dominio que combina chat multi-turno, tool calling, razonamiento matemático y código. Esto permite desplegar un modelo base de 7B en GPU de consumo con cuantizaciones desde 4,47 GB hasta 7,70 GB, manteniendo una fidelidad muy alta respecto a los pesos originales en BF16.

Es relevante ahora porque el modelo base de Mistral AI es un pilar del ecosistema open source con licencia Apache 2.0, y disponer de cuantizaciones bien calibradas y documentadas reduce la barrera de entrada para investigadores y desarrolladores que necesitan prototipar pipelines de generación de texto en local sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | mistralai/Mistral-7B-v0.1 |
| Tamaño del repositorio | 23,4 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Calibración | bartowski_v6 (Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca) |
| Parámetros de calibración | --chunks 40, --chunk 512 (~20.480 tokens) |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-v0.1 es un transformer decoder-only de 7,24B parámetros entrenado por Mistral AI. Esta versión GGUF no reentrena el modelo: convierte los pesos originales a cuantizaciones estáticas K-Quant mediante llama.cpp. La arquitectura mantiene la configuración original, incluyendo Grouped-Query Attention y una ventana de contexto máxima de 32.768 tokens.

La calibración emplea el corpus `bartowski_v6`, una mezcla estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat multi-turno), `openai/gsm8k` (razonamiento matemático con cadena de pensamiento) e `iamtarun/python_code_instructions_18k_alpaca` (código). Se procesaron 40 chunks de 512 tokens (~20.480 tokens) mediante `--chunks 40 --chunk 512`. Esta calibración multi-dominio busca preservar la precisión en tool calling, matemáticas y código, no solo en texto general. La model card indica que los cuantizados ponderados con iMatrix (IQ4_NL, IQ4_XS, IQ3_M) están disponibles en un repositorio separado: `ggufvault/Mistral-7B-v0.1-i1-GGUF`.

## Capacidades

- Generación de texto en inglés con razonamiento y coherencia en ventanas largas de hasta 32.768 tokens.
- Generación de código: el modelo base está entrenado sobre corpus de código extensos y la calibración incluye instrucciones de Python.
- Razonamiento matemático: la calibración incorpora GSM8K, orientada a problemas aritméticos de varios pasos.
- Soporte de tool calling / function calling en el sentido del formato de prompt Mistral, con etiquetas `[INST]` y `[/INST]` y tokens de parada `[/INST]` y `</s>`.
- Capacidad conversacional multi-turno en formato Mistral (system prompt opcional mediante `<s>[SYSTEM_PROMPT]...[/SYSTEM_PROMPT][INST]...[/INST]`).
- Compatibilidad con endpoints OpenAI a través de `llama-server` y Ollama.
- Soporte de Flash Attention y offload completo a GPU en llama.cpp.
- Capacidades multimodales, de audio o de thinking mode: no disponibles en esta versión.

## Casos de uso

- Atención al cliente automatizada local: el modelo gestiona conversaciones multi-turno en inglés con ventana de 32.768 tokens, suficiente para hilos largos y contexto de historial de cliente sin salir del entorno local.
- Asistente de código en estaciones de trabajo: con Q4_K_M (4,47 GB) o Q5_K_M (5,21 GB) se puede lanzar `llama-server` en una RTX 4060 Ti o superior y usar el endpoint compatible con OpenAI en extensiones de IDE.
- Generación de documentación técnica: el modelo puede redactar explicaciones y resúmenes en inglés a partir de contexto largo (hasta 32K tokens), útil en pipelines de documentación automática.
- Clasificación y extracción de información en lotes: mediante `llama-cli` en scripts por lotes sobre ficheros de texto; el modelo base sin fine-tuning requiere prompts estructurados, pero el bajo coste de inferencia local hace viable procesar grandes volúmenes.
- Razonamiento matemático asistido: la calibración con GSM8K beneficia prompts de problemas aritméticos y de varios pasos, útil en herramientas educativas o de validación de cálculos.
- Prototipado de agentes con tool calling: el formato Mistral permite experimentar con flujos de agentes simples y endpoints OpenAI-compatible, sin coste de API, para validar diseños antes de pasar a modelos más grandes.
- Evaluación de cuantizaciones: el repositorio sirve como referencia para comparar Q4_K_M frente a Q8_0 en tareas de razonamiento y código dentro de un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` y describe la composición del corpus de calibración, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización (según la propia model card): Q4_K_M ~5,5 GB, Q5_K_M ~6,3 GB, Q6_K ~7,3 GB, Q8_0 ~9,4 GB.
- Tamaño en disco de los ficheros: Q4_K_M 4,47 GB, Q5_K_M 5,21 GB, Q6_K 6,01 GB, Q8_0 7,70 GB.
- GPU de consumo compatibles: cualquier GPU con 8 GB o más de VRAM puede ejecutar Q4_K_M o Q5_K_M con offload completo; con 12 GB o más se recomienda Q6_K; con 16 GB o más, Q8_0. Se mencionan explícitamente comandos con `-ngl 99 -fa auto` para offload total y Flash Attention.
- GPU de datacenter (A100, H100) no son necesarias para 7B: sobran recursos; en esos entornos conviene usar directamente pesos BF16 en transformers o vLLM.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/Mistral-7B-v0.1-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. vLLM y TGI no aparecen en la documentación del repositorio para estos ficheros GGUF.
- Ejemplo de contexto: `llama-server ... -c 32768 --port 8080` para aprovechar la ventana completa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-v0.1-GGUF (este) | 7,24B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, 1.029 descargas, 0 likes |
| mistralai/Mistral-7B-v0.1 (base) | 7,24B | 32.768 | Apache 2.0 | PyTorch/safetensors | Hugging Face, modelo original |
| ggufvault/Mistral-7B-v0.1-i1-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (iMatrix iQuants: IQ4_NL, IQ4_XS, IQ3_M) | Repositorio hermano del mismo autor |

No se dispone en la información proporcionada de datos comparativos de rendimiento numérico entre estas variantes ni con otros modelos de 7B de la misma categoría.

## Limitaciones y advertencias

- Modelo base (pretrained), no ajustado a instrucciones: Mistral-7B-v0.1 no ha pasado por RLHF ni DPO en esta versión; el autor del repositorio muestra un formato de prompt con `[INST]` en la model card, pero el uso óptimo como asistente requiere alineamiento adicional o few-shot.
- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo base entrenado mayoritariamente con texto web, es previsible que herede sesgos, pero el repositorio no documenta análisis al respecto.
- Riesgo de alucinación: presente en cualquier modelo de la familia; la model card no documenta tasas medidas.
- Idioma: soportado solo en inglés según los metadatos; el rendimiento en castellano no está garantizado por el autor.
- Licencia: Apache 2.0, permisiva para uso comercial; no obstante, los cuantizados derivan de pesos originales de Mistral AI y el uso debe respetar también los términos del modelo base.
- Cuantización: Q4_K_M introduce pérdida de precisión respecto a BF16; la model card afirma que Q8_0 es "prácticamente indistinguible de BF16", pero no aporta mediciones formales.
- Calibración orientada a chat, tool calling, matemáticas y código: puede no ser óptima para dominios muy específicos (legal, médico, etc.).
- Estabilidad en producción: el repositorio tiene 0 likes y 1.029 descargas en los datos proporcionados, lo que indica una adopción limitada y poca validación comunitaria.
- Integración con vLLM y TGI: no documentada para estos ficheros GGUF; para inferencia batching de alto rendimiento convendría valorar alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio hermano iMatrix: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF/resolve/main/Mistral-7B-v0.1-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
