# ggufvault/Mistral-7B-v0.1-i1-GGUF

## Resumen

`ggufvault/Mistral-7B-v0.1-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `mistralai/Mistral-7B-v0.1`, publicado por el usuario ggufvault. No es un modelo nuevo: es una reempaquetado en formato GGUF generado con llama.cpp para su despliegue local en entornos como Ollama, LM Studio, Jan o llama-server. El modelo subyacente es un transformer causal de 7.241.732.096 parametros (7,24 B) con ventana de contexto de 32.768 tokens.

La particularidad de este repositorio es el uso de cuantizaciones no lineales del tipo `IQ*` (IQ4_NL, IQ4_XS, IQ3_M) calibradas mediante matrices de importancia (imatrix) sobre un corpus estratificado que combina chat multi-turno, tool calling, codigo y razonamiento matematico. Esto permite obtener tamanos de fichero de entre 3,40 GB y 4,25 GB con una perdida de calidad menor que las cuantizaciones K-quant estaticas equivalentes.

Es relevante porque facilita ejecutar un modelo de 7 B con contexto de 32 K en GPU de consumo (a partir de ~5 GB de VRAM con IQ4_XS) sin depender de infraestructura en la nube, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (`MistralForCausalLM`) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base original esta en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral-7B-v0.1, es un transformer decoder-only con atencion por ventana deslizante y atencion completa en algunas capas, disenado para soportar contextos largos de hasta 32.768 tokens. Es un modelo preentrenado (`pretrained`), no ajustado con instrucciones ni con RLHF/DPO, por lo que no incluye un chat template nativo de tipo instruct; la model card documenta un formato de prompt estilo Mistral con etiquetas `[INST]` y `[/INST]` y tokens de parada `[/INST]` y `</s>`.

Las cuantizaciones de este repositorio se generaron con llama.cpp aplicando cuantizacion no lineal con matrices de importancia (`imatrix`) y proteccion de tensores de salida/embedding en `Q8_0`. La calibracion se realizo sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). El perfil de proteccion de tensores se denomina `sota_protect`.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y matematicas basicas (el corpus de calibracion incluye GSM8K, aunque el modelo base no es un modelo de razonamiento especializado).
- Generacion de codigo (calibrado con instrucciones de codigo Python).
- Soporte de tool calling / function calling a nivel de formato de prompt (la calibracion incluye datos de herramientas, pero el modelo base no fue entrenado especificamente para ello).
- Contexto largo de hasta 32.768 tokens, util para documentos extensos y conversaciones multi-turno.
- Ejecucion local en CPU y GPU mediante llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Asistente local de texto en ingles: el modelo puede generar respuestas coherentes en tareas de redaccion y resumen ejecutandose en un portatil con GPU de 6-8 GB gracias a la cuantizacion IQ4_XS (4,05 GB).
- Procesamiento de documentos largos: con 32.768 tokens de contexto, es adecuado para resumir o extraer informacion de articulos, informes o contratos en ingles sin trocear el texto.
- Generacion de codigo asistida en local: el corpus de calibracion incluye instrucciones de codigo Python, por lo que el modelo puede completar funciones y explicar fragmentos dentro de un IDE con backend llama.cpp.
- Prototipado de pipelines de tool calling: aunque el modelo base no fue entrenado para function calling, el formato de prompt Mistral y la calibracion con datos de herramientas permiten experimentar con agentes sencillos en entornos de desarrollo.
- Chat multi-turno con memoria de contexto: la ventana de 32 K permite mantener conversaciones largas sin perder el hilo, util para soporte tecnico en ingles en entornos sin conexion.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido con licencia Apache 2.0, puede instalarse en maquinas sin acceso a internet para tareas de generacion de texto internas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles (IQ3_M, IQ4_XS, IQ4_NL) para medir el impacto de la cuantizacion en calidad y velocidad en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona que las cuantizaciones IQ4_NL e IQ3_M "superan" a Q4_K_S y Q3_K_M respectivamente en calidad a tamano similar, pero no incluye tablas con valores de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: ~4,1 GB para IQ3_M (3,40 GB de fichero), ~5,0 GB para IQ4_XS (4,05 GB) y ~5,2 GB para IQ4_NL (4,25 GB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para IQ4_XS con offload completo (`-ngl 99`); RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A100 y H100 son adecuadas. En GPU de datacenter el modelo queda muy sobredimensionado en VRAM y el cuello de botella pasa a ser el ancho de banda.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas con cuantizacion IQ4_XS o IQ3_M; con IQ4_NL se recomienda 8 GB para dejar margen al contexto KV.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/Mistral-7B-v0.1-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp y Open WebUI. La model card no menciona vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card sugiere activar Flash Attention (`-fa auto`) y offload completo (`-ngl 99`) para maximizar rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-v0.1-i1-GGUF (este) | 7,24 B | 32.768 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | Cuantizacion con imatrix y proteccion de tensores |
| ggufvault/Mistral-7B-v0.1-GGUF | 7,24 B | 32.768 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | K-quants estaticos del mismo modelo base |
| mistralai/Mistral-7B-v0.1 | 7,24 B | 32.768 | safetensors/PyTorch | Apache 2.0 | Modelo base original, sin cuantizar |
| Mistral-7B-Instruct-v0.1/v0.2 | 7,24 B | 32.768 | safetensors, GGUF | Apache 2.0 | Variantes ajustadas para instrucciones; no comparables en formato de prompt |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es `pretrained`, no instruct: no sigue instrucciones de forma fiable sin un prompt bien construido y puede requerir few-shot.
- Solo soporta ingles (`en`); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 7 B preentrenado sin RLHF.
- La cuantizacion IQ3_M (3,66 bpw) degrada la calidad de forma apreciable frente a IQ4_XS/IQ4_NL; no se recomienda para tareas sensibles a precision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni filtros de seguridad.
- El repositorio es una cuantizacion de terceros (ggufvault), no oficial de Mistral AI; conviene verificar la integridad de los ficheros GGUF antes de desplegarlos.
- La model card no documenta throughput ni latencia, por lo que las estimaciones de produccion deben medirse en el hardware objetivo.
- El contexto de 32 K consume VRAM adicional por la cache KV; en GPU de 6 GB puede ser necesario reducir `-c` o usar cuantizacion de cache KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
