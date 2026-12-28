# ggufvault/Phi-4-mini-instruct-i1-GGUF

## Resumen

Phi-4-mini-instruct-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo microsoft/Phi-4-mini-instruct, publicado por el usuario ggufvault el 21 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una reedicion cuantizada con llama.cpp orientada al despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer de 3.836.021.856 parametros (3,84B) con arquitectura Phi3ForCausalLM y una ventana de contexto de 131.072 tokens, licenciado bajo MIT. Esta orientado a generacion de texto conversacional, codigo y matematicas, con soporte multilingue (arabe, chino, checo, danes, neerlandes, ingles y fines).

Su relevancia actual reside en que ofrece variantes de cuantizacion no lineal IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas con iMatrix sobre un corpus mixto de chat, tool calling, razonamiento matematico y codigo, lo que permite ejecutar un modelo de casi 4B con 128K de contexto en GPUs de consumo con menos de 3,5 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en el repositorio ggufvault/Phi-4-mini-instruct-GGUF |
| Idiomas soportados | multilingual, ar, zh, cs, da, nl, en, fi |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el repositorio base usa safetensors |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Phi3ForCausalLM, un transformer decoder-only de 3,84B parametros con ventana de contexto maxima de 131.072 tokens. Esta es una cuantizacion del checkpoint oficial microsoft/Phi-4-mini-instruct, por lo que el entrenamiento original (datos, fases de alineacion, RLHF/DPO) corresponde a Microsoft y no se detalla en la informacion disponible de esta model card.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion: se usan cuantizaciones no lineales IQ* con proteccion de tensores de salida y embedding a Q8_0, perfil de proteccion `sota_protect` y calibracion iMatrix sobre el corpus GGUFVault v6 Hybrid. Ese corpus combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5 (chat multi-turno), openai/gsm8k (matematicas con cadena de pensamiento) e iamtarun/python_code_instructions_18k_alpaca (codigo Python), lo que busca preservar calidad en tool calling, CoT y generacion de codigo a bajos bits por peso. El chat template es el formato Phi, con etiquetas `system`, `user` y `assistant` delimitadas por `<|...|>` y tokens de parada `<|end|>` y `<|endoftext|>`.

## Capacidades

- Generacion de texto conversacional en formato chat Phi con system prompt.
- Razonamiento y matematicas con cadenas de pensamiento (la calibracion incluye gsm8k).
- Generacion y explicacion de codigo, con enfasis en Python segun el corpus de calibracion.
- Soporte de tool calling / function calling mediante el campo `tools` del template Jinja2, que inyecta bloques `<|tool|>...<|/tool|>`.
- Soporte multilingue declarado para arabe, chino, checo, danes, neerlandes, ingles y fines, ademas de la etiqueta generica `multilingual`.
- Ventana de contexto larga de 131.072 tokens, util para documentos extensos e hilos conversacionales largos.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidor OpenAI de llama.cpp (`--jinja`).

## Casos de uso

- Asistente local de codigo: con 2,17-2,49 GB de peso, el modelo cabe en una GPU de consumo y puede usarse como autocompletado o generador de funciones Python en entornos sin conexion, calibrado especificamente sobre python_code_instructions_18k_alpaca.
- Atencion al cliente automatizada en local: el chat template Phi con soporte de system prompt y 128K de contexto permite gestionar conversaciones multi-turno con historial extenso dentro de una aplicacion on-premise.
- Agentes con function calling: el template Jinja2 reconoce el campo `tools` y emite bloques `<|tool|>`, lo que facilita integrar el modelo en pipelines de agentes que necesitan llamar a APIs externas.
- Analisis de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion o hacer preguntas sobre manuales, contratos o codigo fuente de gran extension sin trocear en exceso.
- Tutoria matematica paso a paso: la calibracion con gsm8k favorece respuestas con cadena de razonamiento, util para explicaciones didacticas de problemas aritmeticos.
- Despliegue embebido en estaciones de trabajo: las variantes IQ3_M (~2,8 GB de RAM/VRAM) permiten ejecutar el modelo en portatiles con GPU integrada o con CPU y RAM limitada mediante Ollama o llama.cpp.
- Prototipado multilingue en mercados europeos: el soporte declarado de neerlandes, danes, checo, ingles y fines lo hace adecuado para pruebas de chat en esas lenguas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica comparaciones cualitativas: IQ4_NL "supera a Q4_K_S con tamano similar", IQ4_XS ofrece el "mejor equilibrio calidad/tamano" del repositorio e IQ3_M "supera a Q3_K_M mediante calibracion por importancia", sin cifras numericas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la tabla del autor: IQ4_NL 2,49 GB de archivo y ~3,1 GB de RAM/VRAM; IQ4_XS 2,39 GB y ~3,0 GB; IQ3_M 2,17 GB y ~2,8 GB.
- Cabe en GPU de consumo: cualquier GPU con 3,5 GB o mas de VRAM efectiva (por ejemplo GTX 1660 6 GB, RTX 3060, RTX 4060, RTX 4070/4090), asi como en Apple Silicon con memoria unificada.
- GPUs de datacenter (A100, H100, L40S) sobran para este tamano; son mas utiles si se sirven muchas instancias concurrentes.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/Phi-4-mini-instruct-i1-GGUF:IQ4_XS -ngl 99 -fa auto --jinja`), Ollama (`ollama run hf.co/ggufvault/Phi-4-mini-instruct-i1-GGUF:IQ4_XS`), LM Studio, Jan y Open WebUI; el repositorio declara `endpoints_compatible`.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo. La recomendacion del autor es IQ4_XS por su equilibrio entre velocidad, precision y memoria.
- Nota de contexto: el comando de ejemplo de `llama-cli` usa `-c 16384`, muy por debajo del maximo de 131.072 tokens, porque el coste de KV cache a 128K puede superar la VRAM disponible en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-i1-GGUF (este) | 3,84B | 131.072 | MIT | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion de tensores; ~3 GB de VRAM |
| microsoft/Phi-4-mini-instruct | 3,84B | 131.072 | MIT | safetensors | Checkpoint original, requiere ~8 GB en bf16 |
| ggufvault/Phi-4-mini-instruct-GGUF | 3,84B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos del mismo autor, sin iMatrix |
| Llama 3.2 3B Instruct | 3,21B aprox. | 128K aprox. | Licencia comunitaria Llama | safetensors, GGUF | Alternativa de tamano similar; datos no disponibles en esta ficha |
| Qwen2.5 3B Instruct | 3,09B aprox. | 32K aprox. | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar; datos no disponibles en esta ficha |

Los datos de Llama 3.2 3B y Qwen2.5 3B se incluyen como referencia de categoria y no provienen de la documentacion proporcionada; verificar antes de usarlos en produccion.

## Limitaciones y advertencias

- Es una cuantizacion: las variantes IQ3_M e IQ4_XS introducen perdida de precision respecto al checkpoint original en bf16; para tareas sensibles conviene validar con IQ4_NL o con los K-quants del repositorio hermano.
- Riesgo de alucinacion inherente a modelos de 3,84B; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La lista de idiomas declarada (ar, zh, cs, da, nl, en, fi) no garantiza calidad uniforme; el corpus de calibracion es mayoritariamente en ingles.
- El autor no detalla sesgos conocidos ni composicion completa del dataset de entrenamiento original de Microsoft.
- Aunque la licencia es MIT, el uso comercial del modelo base queda sujeto a los terminos originales de microsoft/Phi-4-mini-instruct, que no se reproducen aqui.
- El contexto maximo de 131.072 tokens es teorico; en GPUs de consumo el coste de la KV cache obliga a usar ventanas mucho menores (el propio autor sugiere `-c 16384`).
- Requiere `--jinja` en llama.cpp para usar correctamente el chat template Phi con soporte de tools; sin esa bandera el tool calling no funciona.
- El modelo usa `custom_code` (etiqueta del repositorio), por lo que puede necesitar `trust_remote_code` en transformers; no se especifica en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de K-quants estaticos del mismo autor: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos directos: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_XS.gguf (IQ4_XS), https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ4_NL.gguf (IQ4_NL), https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF/resolve/main/Phi-4-mini-instruct.i1-IQ3_M.gguf (IQ3_M)
- Corpus de calibracion citado: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (disponibles en Hugging Face)
