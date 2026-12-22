# ggufvault/Mistral-7B-v0.1-i1-GGUF

## Resumen

`ggufvault/Mistral-7B-v0.1-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `mistralai/Mistral-7B-v0.1`, publicado por el usuario ggufvault. No es un modelo nuevo: es una redistribución empaquetada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, generada con la herramienta de cuantización de llama.cpp y calibrada con un corpus híbrido propio (chat, tool calling, código y razonamiento matemático).

El modelo subyacente es un transformer decoder-only de Mistral AI con 7.241.732.096 parámetros (7,24 B), ventana de contexto de 32.768 tokens, licencia Apache 2.0 y entrenamiento orientado al inglés. La aportación de este repositorio son tres cuantizaciones no lineales con protección de tensores de salida y embeddings en `Q8_0`: `IQ4_NL` (4,25 GB), `IQ4_XS` (4,05 GB) e `IQ3_M` (3,40 GB), pensadas para reducir la huella de memoria manteniendo la fidelidad respecto al modelo original.

Es relevante porque permite ejecutar un modelo de 7 B con contexto de 32 K en hardware de consumo, con requisitos de VRAM de entre 4,1 y 5,2 GB según la cuantización, y con integración directa en los runtimes locales más habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); proteccion de tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/PyTorch |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | mistralai/Mistral-7B-v0.1 |
| Relacion con el base | quantized |
| Tamano del repositorio | 11,7 GB |
| Descargas | 981 |
| Likes | 0 |
| Libreria declarada | transformers |
| Pipeline | text-generation |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Parametros de calibracion | --chunks 40, --chunk 512 (~20.480 tokens) |
| Tokens de parada | `[/INST]`, `</s>` |
| Formato de prompt | `[SYSTEM_PROMPT]{system_prompt}[/SYSTEM_PROMPT][INST]{prompt}[/INST]` (formato Mistral) |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral-7B-v0.1, es un transformer decoder-only denso de 7,24 B de parámetros con atención de ventana deslizante y ventana máxima de contexto de 32.768 tokens. Es la versión base (pretrained) de Mistral AI, sin ajuste por instrucciones ni por preferencias humanas (no hay RLHF ni DPO declarados en la información disponible), por lo que su comportamiento es de modelo de continuación de texto más que de asistente conversacional afinado.

El repositorio no entrena ningún modelo: cuantiza los pesos originales con llama.cpp aplicando cuantización no lineal de tipo `IQ*` y manteniendo en `Q8_0` los tensores de salida y de embeddings. La calibración (perfil `sota_protect`, corpus de referencia `bartowski_v6`) emplea una mezcla estratificada de cuatro dominios: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat multi-turno), `openai/gsm8k` (razonamiento matemático) e `iamtarun/python_code_instructions_18k_alpaca` (código). Se procesaron 40 fragmentos de 512 tokens, aproximadamente 20.480 tokens de calibración, para estimar la importancia de cada tensor antes de la cuantización.

## Capacidades

- Generación de texto autoregresiva en inglés, con ventana de contexto de hasta 32.768 tokens.
- Continuación de texto y completado de prompts en formato Mistral (`[SYSTEM_PROMPT]` / `[INST]`).
- El modelo base está preentrenado sin ajuste de instrucciones: el seguimiento de instrucciones y el formato conversacional dependen del prompt y de la plantilla, no de un fine-tuning específico.
- Soporte de razonamiento matemático y generación de código en la medida en que el modelo base los haya adquirido durante el preentrenamiento; el corpus de calibración incluye GSM8K y código Python, pero la model card no documenta capacidades verificadas de tool calling ni de agentes.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI, con soporte de offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa auto`).

## Casos de uso

- Inferencia local en portátil o estación de trabajo sin GPU dedicada: la cuantización IQ3_M (3,40 GB, ~4,1 GB de RAM/VRAM) permite ejecutar el modelo en CPU con llama.cpp u Ollama en equipos con 8 GB de RAM, a costa de mayor pérdida de calidad.
- Prototipado de aplicaciones de generación de texto en inglés: el formato de prompt Mistral y la compatibilidad con el servidor OpenAI de llama.cpp (`llama-server --port 8080`) permiten sustituir una API en la nube por un endpoint local durante el desarrollo.
- Procesamiento de documentos largos en inglés: los 32.768 tokens de contexto permiten resumir o extraer información de artículos, informes o transcripciones de varias decenas de páginas en una sola pasada, siempre que la VRAM disponible soporte la ventana completa (la KV cache crece con el contexto).
- Evaluación comparativa de métodos de cuantización: el repositorio publica tres niveles (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) del mismo modelo base, lo que permite medir en un mismo pipeline la degradación de perplejidad y calidad entre 4,50, 4,25 y 3,66 bits por peso.
- Generación de código asistida offline: el modelo base ha visto código en su preentrenamiento y el corpus de calibración incluye instrucciones de Python; es utilizable para autocompletado y borradores de scripts en entornos sin conexión, sin garantías de corrección.
- Integración en asistentes de escritorio con LM Studio, Jan u Open WebUI: la búsqueda del repositorio por nombre dentro de estas aplicaciones y la descarga del GGUF recomendado (`IQ4_XS`, 4,05 GB) permiten disponer de un chatbot local en inglés con configuración mínima.
- Base para fine-tuning posterior: al ser un modelo pretrained con licencia Apache 2.0, puede servir como punto de partida para ajuste con LoRA/QLoRA en tareas específicas en inglés, aunque para ello conviene partir de los pesos originales en safetensors y no del GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibración, pero no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad para las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización, según la model card:
  - IQ4_NL (4,25 GB de fichero): ~5,2 GB.
  - IQ4_XS (4,05 GB de fichero): ~5,0 GB.
  - IQ3_M (3,40 GB de fichero): ~4,1 GB.
- Estas cifras cubren los pesos; la KV cache para 32.768 tokens añade memoria adicional no cuantificada en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe con holgura en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores) usando IQ4_XS o IQ3_M; con IQ4_NL el margen en 8 GB es ajustado si se usa contexto largo.
- Cabe en GPU de consumo: sí, con las cuantizaciones IQ4_XS e IQ3_M en tarjetas de 8 GB; en tarjetas de 6 GB solo IQ3_M con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/Mistral-7B-v0.1-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp y Open WebUI. vLLM y TGI no se mencionan en la model card; vLLM requiere pesos en safetensors o AWQ/GPTQ, no GGUF.
- Ajustes recomendados: `-ngl 99` para offload completo a GPU y `-fa auto` para Flash Attention; `-c 16384` o `-c 32768` para fijar el contexto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-v0.1-i1-GGUF (este) | 7,24 B | 32.768 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | Cuantizaciones iMatrix con proteccion Q8_0 de salida/embeddings |
| ggufvault/Mistral-7B-v0.1-GGUF | 7,24 B | 32.768 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Mismo base, k-quants estaticos estandar, publicados aparte |
| mistralai/Mistral-7B-v0.1 | 7,24 B | 32.768 | safetensors / PyTorch | Apache 2.0 | Modelo base original, sin cuantizar; requiere ~14 GB en fp16 |
| mistralai/Mistral-7B-Instruct-v0.1 | 7,24 B | 32.768 | safetensors (y GGUF de terceros) | Apache 2.0 | Variante ajustada para instrucciones; mejor seguimiento de prompts conversacionales |

Los datos de rendimiento comparado (perplejidad, MMLU, HumanEval) no están disponibles en la información proporcionada para ninguna de las variantes.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un modelo de instrucciones: puede no obedecer instrucciones complejas ni mantener un rol de asistente sin un ajuste adicional o una plantilla cuidadosa.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Riesgo de alucinación: inherente a un modelo de 7 B sin ajuste por preferencias humanas (sin RLHF/DPO declarado); no debe usarse como fuente de verdad sin verificación.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al proceder de datos web en inglés, es esperable sesgo cultural y de género no medido.
- La cuantización IQ3_M (~3,66 bpw) introduce pérdida de calidad frente a IQ4_XS e IQ4_NL; la model card la recomienda solo cuando la memoria es muy limitada.
- La calibración se hizo con ~20.480 tokens de un corpus mixto; el comportamiento fuera de esos dominios (chat, tool calling, matemáticas, código Python) puede degradarse más que en ellos.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar que los términos se mantienen en la redistribución cuantizada; la model card declara `apache-2.0` para este repositorio.
- El repositorio tiene 981 descargas y 0 likes en el momento de la consulta: es una redistribución de terceros, no la fuente oficial de Mistral AI, por lo que la integridad de los pesos conviene contrastarla con el modelo base.
- Los ficheros GGUF pueden estar divididos en shards (`00001-of-0000N.gguf`); es necesario descargar todos y pasar solo el primer shard al runtime.
- El contexto de 32.768 tokens consume memoria adicional por la KV cache no reflejada en las cifras de VRAM de la tabla de cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de k-quants estandar del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Fichero IQ4_XS (recomendado): https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
