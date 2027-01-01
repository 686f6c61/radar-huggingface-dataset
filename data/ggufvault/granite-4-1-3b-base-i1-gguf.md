# ggufvault/granite-4.1-3b-base-i1-GGUF

## Resumen

Esta ficha cubre `ggufvault/granite-4.1-3b-base-i1-GGUF`, una coleccion de pesos cuantizados en formato GGUF generada por ggufvault a partir del modelo base `ibm-granite/granite-4.1-3b-base` de IBM. El modelo original tiene 3,40 mil millones de parametros, una ventana de contexto maxima de 131.072 tokens y se distribuye bajo licencia Apache 2.0. La cuantizacion se ha realizado con llama.cpp usando calibracion iMatrix (`i1`) sobre un corpus mixto de chat, tool calling, codigo y razonamiento matematico, y se ofrecen tres variantes compactas no lineales: IQ4_NL, IQ4_XS e IQ3_M.

El objetivo de este repositorio no es entrenar un modelo nuevo, sino ofrecer versiones de baja precision del modelo base de IBM listas para despliegue local en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI. La propuesta resulta relevante para desarrolladores que necesitan ejecutar un modelo de 3,4B con contexto muy largo en equipos con VRAM limitada: la variante IQ4_XS ocupa 1,99 GB en disco y requiere aproximadamente 2,6 GB de RAM o VRAM, lo que la hace viable en tarjetas consumer de gama media y en portatiles.

Al ser una cuantizacion de un modelo `base` (sin fine-tuning instruct ni plantilla de chat verificada en los datos disponibles), su uso principal es la continuacion de texto y la generacion condicionada con prompts propios, no el dialogo con rol asistente sin configuracion adicional. Los archivos incluyen proteccion de tensores de salida y embedding en Q8_0 (`sota_protect`, corpus de referencia `bartowski_v6`) y estan compatibles con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (clase `GraniteForCausalLM`, segun la model card) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); calibracion iMatrix; tensores de salida y embedding en Q8_0 |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, KoboldCpp, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `GraniteForCausalLM`, un transformer causal de 3,40 mil millones de parametros con una ventana de contexto maxima de 131.072 tokens. La model card proporcionada no detalla la composicion del dataset de preentrenamiento, el numero de tokens vistos ni si el modelo base recibio etapas de RLHF, DPO o instruction tuning; tampoco confirma mecanismos como atencion lineal, decodificacion especulativa o GQA, por lo que esos puntos quedan como no disponibles. Dado que el checkpoint original se etiqueta como `base`, no se asume una plantilla de chat oficial ni un modo instruct verificados en la informacion disponible.

La innovacion tecnica de esta ficha procede de la cuantizacion, no del entrenamiento. ggufvault aplica cuantizaciones no lineales `IQ*` sobre el modelo de IBM mediante llama.cpp, con proteccion en Q8_0 de los tensores de salida y embedding (perfil `sota_protect`, corpus de referencia `bartowski_v6`). La calibracion usa el corpus "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este reparto estratificado busca preservar precision en conversacion multi-turno, tool calling, matematicas y codigo a baja bit-width. La model card afirma que IQ4_NL supera a Q4_K_S a tamano similar, que IQ3_M supera a Q3_K_M gracias a la calibracion por importancia, y que IQ4_XS es el equilibrio recomendado calidad/tamano del repositorio. Las variantes K-Quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado, `ggufvault/granite-4.1-3b-base-GGUF`.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompt (uso propio de un modelo `base`).
- Razonamiento matematico y tareas de codigo: la calibracion incluye GSM8K y un dataset de instrucciones de Python, aunque no se han publicado metricas de evaluacion.
- Conversacion multi-turno y contexto largo: la ventana de 131.072 tokens permite incluir documentos extensos, repositorios o historiales largos en un unico prompt.
- Tool calling / function calling: incluido en el corpus de calibracion de los cuantizados, pero no verificado ni documentado como formato nativo en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el modelo base no documenta un modo de razonamiento estructurado.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales: no se documentan vision, audio, thinking mode ni etiquetas think.
- Despliegue local y server: compatible con llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama y LM Studio, con soporte de Flash Attention (`-fa auto`) y offload GPU completo (`-ngl 99`).

## Casos de uso

- Continuacion de codigo en entornos locales: el cuantizado IQ4_XS (1,99 GB) cabe en una RTX 3060 6 GB y puede usarse como autocompletado o asistente de codigo offline dentro de un IDE conectado a `llama-server` en localhost.
- Resumen y analisis de documentos largos: los 131.072 tokens de contexto permiten cargar contratos, informes tecnicos o logs extensos en una unica peticion sin troceado, siempre que se respete el limite de memoria de la ventana activada (`-c`).
- Laboratorio de investigacion sobre cuantizacion: el repositorio ofrece tres niveles `IQ*` con calibracion iMatrix y proteccion Q8_0, lo que permite estudiar experimentalmente el impacto de 4,50, 4,25 y 3,66 bpw en perplejidad y en tareas de razonamiento sobre el mismo modelo base.
- Chat local con enmascarado de privacidad: la licencia Apache 2.0 y el despliegue offline en Ollama o LM Studio lo hacen adecuado para entornos donde los datos no pueden salir a la nube, siempre que se configure un prompt o LoRA instruct porque el checkpoint es `base`.
- Agente de enrutamiento de llamadas a herramientas: el corpus de calibracion incluye ejemplos de tool calling; integrado en un servidor OpenAI-compatible (`llama-server --jinja`), puede servir como extractor de intenciones y generador de argumentos JSON en pipelines internos, con validacion previa en produccion.
- Evaluacion comparativa de hardware consumer: al ser un 3,4B con contexto de 128K, sirve como referencia para medir throughput y consumo de VRAM en tarjetas de 6-8 GB con contexto corto (`-c 16384` o `-c 32768`), y en CPU con RAM aproximada de 2,3-2,7 GB segun variante.
- Fine-tuning economico como punto de partida: el GGUF permite inferencia de validacion antes de invertir en un LoRA sobre el checkpoint de IBM; el modelo base de 3,4B y su licencia Apache 2.0 facilitan este flujo en entornos academicos.
- Despliegue en edge o portatiles sin GPU dedicada: IQ3_M ocupa 1,71 GB y requiere aproximadamente 2,3 GB de RAM, por lo que puede ejecutarse en portatiles modernos con CPU y ollama, aunque la calidad de generacion sera inferior a IQ4_XS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio describe la calibracion y afirma que IQ4_NL supera a Q4_K_S y que IQ3_M supera a Q3_K_M, pero no incluye tablas con perplejidad, MMLU, HumanEval, GSM8K ni ninguna metrica numerica.

## Requisitos de hardware

- VRAM/RAM minima segun la model card: IQ4_NL ~2,7 GB; IQ4_XS ~2,6 GB; IQ3_M ~2,3 GB (incluye overhead de ejecucion).
- Tamano en disco de los pesos: IQ4_NL 2,09 GB; IQ4_XS 1,99 GB; IQ3_M 1,71 GB. El repositorio completo suma 5,8 GB.
- GPU recomendadas: por el tamano, cualquier GPU consumer con 6 GB o mas de VRAM puede cargar el modelo con `-ngl 99`; tarjetas como RTX 2060 6 GB, RTX 3060 6/12 GB, RTX 4060 8 GB, RTX 4090 y GPUs de centro de datos (A10, L4, A100, H100) son sobradas para la carga, aunque la ventana de 131.072 tokens se convierte en el factor limitante de memoria.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de 6 GB o mas; en iGPU y CPU tambien es viable con 2,6-3 GB de RAM disponible.
- Contexto y memoria: la model card muestra ejemplos con `-c 16384` y `-c 32768`; activar los 131.072 tokens completos requiere mucha mas memoria KV-cache, por lo que en GPU consumer conviene limitar el contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server --jinja`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y `llama-swap`, con Flash Attention (`-fa auto`).
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/granite-4.1-3b-base-i1-GGUF | 3,40B | 131.072 | Apache 2.0 | Cuantizado iMatrix `IQ*` (IQ4_NL, IQ4_XS, IQ3_M) con tensores sensibles en Q8_0 |
| ggufvault/granite-4.1-3b-base-GGUF | 3,40B | 131.072 | Apache 2.0 | K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo base, segun la model card |
| ibm-granite/granite-4.1-3b-base | 3,40B | 131.072 | Apache 2.0 | Checkpoint original en precision completa (safetensors), referencia para evaluacion de calidad |

## Limitaciones y advertencias

- Es un modelo `base`, no instruct: sin plantilla de chat ni fine-tuning instruct documentados en los datos, la salida puede no seguir instrucciones conversacionales correctamente.
- Idiomas no declarados: la model card no indica idiomas compatibles; asumir castellano o multilingueidad de calidad es un riesgo no verificado.
- Riesgo de alucinacion y de degradacion en cuantizacion 3-bit: IQ3_M, con ~3,66 bpw, es el nivel mas agresivo y puede perder precision en tareas de codigo o matematicas; la model card no cuantifica la perdida.
- No hay benchmarks publicados: no es posible comparar calidad numerica frente al modelo original ni frente a los K-Quants del repositorio hermano.
- Calibracion sin recrear: la calidad en dominios fuera del corpus de calibracion (chat, tool, codigo, CoT, matematica) puede diferir y no se ha evaluado.
- Memoria con contexto completo: los 131.072 tokens teoricos no son practicables en GPU consumer sin offload o cuantizacion de la KV-cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin copyleft; aun asi, para produccion conviene revisar la model card del base original de IBM por si anade clausulas adicionales.
- Calidad de cuantizacion dependiente de la herramienta: los archivos se han generado con llama.cpp e iMatrix; otros runtimes pueden tener soporte parcial de los tipos `IQ*` o requerir versiones recientes.
- Descargas y likes muy bajos (971 y 1 en la informacion proporcionada): no hay validacion comunitaria extensa de este cuantizado concreto.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Repositorio hermano (K-Quants): https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF
- Autor de cuantizaciones: https://huggingface.co/ggufvault
- Archivo IQ4_NL: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF/resolve/main/granite-4.1-3b-base.i1-IQ4_NL.gguf
- Archivo IQ4_XS: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF/resolve/main/granite-4.1-3b-base.i1-IQ4_XS.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF/resolve/main/granite-4.1-3b-base.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
