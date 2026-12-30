# ggufvault/zeta-2-GGUF

## Resumen

zeta-2-GGUF es la distribucion cuantizada en formato GGUF del modelo zeta-2, publicado por el usuario ggufvault a partir del modelo base zed-industries/zeta-2. El modelo original es un transformer de tipo causal (LlamaForCausalLM) de 8,25 mil millones de parametros que hereda linaje de ByteDance-Seed/Seed-Coder-8B-Base, orientado a generacion de texto y con enfasis en codigo y prediccion de ediciones (next-edit-suggestion).

Esta version GGUF esta pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y ofrece tres cuantizaciones estaticas K-quant (Q6_K, Q5_K_M y Q4_K_M). Con un contexto maximo de 32.768 tokens, 8,25B de parametros y licencia Apache 2.0, se posiciona como una opcion ligera y permisiva para tareas de asistencia de codigo y generacion de texto en hardware de consumo o una sola GPU.

La relevancia actual radica en que permite ejecutar un modelo derivado de un coder de 8B en equipos con entre 6,8 y 8,7 GB de memoria disponible, sin renunciar a un contexto de 32K y manteniendo una licencia sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parametros totales | 8.250.462.208 (8,25B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quant estatico); IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/zeta-2-i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 19,0 GB con todos los ficheros) |

Ficheros disponibles en el repositorio:

| Cuantizacion | Tamanio | RAM/VRAM minima | Notas |
|---|---:|---:|---|
| Q6_K | 7,12 GB | ~8,7 GB | Alta retencion de calidad en razonamiento y codigo |
| Q5_K_M | 6,33 GB | ~7,7 GB | Equilibrio entre calidad y huella de memoria |
| Q4_K_M | 5,59 GB | ~6,8 GB | Opcion recomendada (~4,85 bpw) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal de clase LlamaForCausalLM con 8,25B de parametros y una ventana de contexto de 32.768 tokens. Su linaje se remonta a ByteDance-Seed/Seed-Coder-8B-Base, pero no se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo zed-industries/zeta-2.

La contribucion tecnica de esta ficha es la cuantizacion: ggufvault ha generado los ficheros con llama.cpp mediante conversion K-quant estatica. El corpus de calibracion es el denominado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla busca preservar la precision en chat multi-turno, function/tool calling, razonamiento matematico de cadena de pensamiento y fragmentos de codigo tras la cuantizacion. Existe ademas un repositorio separado con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) para quien necesite cuantizaciones mas agresivas.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 32.768 tokens.
- Generacion de codigo y tareas derivadas de un modelo coder de 8B (HumanEval, MBPP, MultiPL-E, cruxeval-O como referencia del modelo base).
- Prediccion de ediciones y sugerencia de siguiente edicion (tags edit-prediction y next-edit-suggestion), orientada a editores e IDEs.
- Conversacion multi-turno y chat; el corpus de calibracion incluye datos de chat y tool calling.
- Compatibilidad declarada con endpoints (tag endpoints_compatible), lo que facilita integrarlo tras una API compatible con OpenAI mediante llama-server.
- Despliegue en runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declara soporte multimodal (vision ni audio) ni un "thinking mode" explicito en la informacion disponible.

## Casos de uso

- Autocompletado y sugerencia de ediciones en IDE: el modelo se especializa en prediccion de ediciones (next-edit-suggestion), por lo que puede integrarse en editores como motor de sugerencias sobre el bloque de codigo actual con un contexto de 32K.
- Asistente de codigo en local para desarrolladores: con Q4_K_M (5,59 GB) y 6,8 GB de memoria minima, se ejecuta en portatiles o estaciones con una GPU de consumo y funciona sin enviar codigo a servicios externos.
- Servicio interno de generacion de texto via API OpenAI-compatible: llama-server expone un endpoint en el puerto 8080 con contexto configurable a 32.768 tokens, adecuado para prototipos y herramientas internas.
- Generacion de codigo en pipelines de desarrollo: puede usarse para generar fragmentos de codigo y pruebas en scripts de automatizacion, dado su linaje de coder de 8B y su licencia Apache 2.0 sin restricciones comerciales.
- Chat con contexto largo sobre repositorios o documentacion tecnica en ingles: la ventana de 32K permite introducir varios ficheros o fragmentos extensos en una misma solicitud.
- Razonamiento matematico basico en entornos educativos o de analisis: el corpus de calibracion incluye gsm8k, lo que apunta a cierta retencion de habilidades aritmeticas de cadena de pensamiento.
- Evaluacion y experimentacion en investigacion: el repositorio ofrece tres niveles de cuantizacion para medir la degradacion de calidad frente al modelo base en un entorno reproducible con llama.cpp.

## Benchmarks y rendimiento

Las cifras siguientes las aporta la model card como referencia del modelo base ByteDance-Seed/Seed-Coder-8B-Base antes de cuantizar; no son mediciones de la version GGUF:

| Benchmark | DeepSeek-Coder-6.7B-Base | OpenCoder-8B-Base | Qwen2.5-Coder-7B | Seed-Coder-8B-Base |
|---|---:|---:|---:|---:|
| HumanEval | 47,6 | 66,5 | 72,0 | 77,4 |
| MBPP | 70,2 | 79,9 | 79,4 | 82,0 |
| MultiPL-E | 44,7 | 61,0 | 58,8 | 67,6 |
| cruxeval-O | 41,0 | 43,9 | 56,0 | 54,8 |

No se han publicado resultados de benchmarks en la informacion disponible para el modelo zed-industries/zeta-2 ni para las cuantizaciones GGUF de ggufvault.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion: ~6,8 GB para Q4_K_M, ~7,7 GB para Q5_K_M y ~8,7 GB para Q6_K; a esas cifras hay que anadir el espacio de la cache KV para la longitud de contexto deseada (hasta 32K tokens).
- GPU de consumo: cabe en tarjetas de 8 GB usando Q4_K_M o Q5_K_M con contexto moderado, y en tarjetas de 12 GB en adelante con Q6_K y contexto amplio. No se especifican modelos concretos en la informacion disponible.
- GPU de datacenter: A100, H100 y similares no son necesarias para un modelo de 8,25B; el modelo esta pensado para despliegue compacto en una sola GPU.
- Despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama (`ollama run hf.co/ggufvault/zeta-2-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. Los comandos de la model card recomiendan `-ngl 99 -fa auto` para descarga completa en GPU con Flash Attention automatico.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (base) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| zeta-2-GGUF (cuantizado de zed-industries/zeta-2) | 8,25B | 32.768 | 77,4 (referencia Seed-Coder-8B-Base) | apache-2.0 | GGUF en HF, ejecutable en local |
| Qwen2.5-Coder-7B | 7B (aprox.) | no disponible en la informacion | 72,0 | no disponible en la informacion | HF |
| OpenCoder-8B-Base | 8B (aprox.) | no disponible en la informacion | 66,5 | no disponible en la informacion | HF |
| DeepSeek-Coder-6.7B-Base | 6,7B | no disponible en la informacion | 47,6 | no disponible en la informacion | HF |

La comparativa se limita a los datos del modelo base recogidos en la model card; no hay cifras propias del modelo zeta-2 ya ajustado ni de la version GGUF.

## Limitaciones y advertencias

- Las cifras de benchmarks mostradas corresponden al linaje Seed-Coder-8B-Base antes de cuantizar; no hay mediciones del modelo zeta-2 tras su ajuste ni del efecto de la cuantizacion.
- Modelo declarado solo para ingles (en); el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion en generacion de codigo y texto, no cuantificado en la informacion disponible.
- La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision respecto a los pesos originales; la model card recomienda Q6_K cuando la calidad de razonamiento y codigo es critica.
- Licencia Apache 2.0 permisiva para uso comercial, sin clausulas de restriccion adicionales declaradas.
- Repositorio de terceros (ggufvault) sobre un modelo base de zed-industries/zeta-2; conviene verificar que el modelo base mantiene la misma licencia antes de uso en produccion.
- No se declare soporte de tool calling ni de agentes en la model card; solo se infiere del corpus de calibracion que incluye datos de tool calling.
- El repositorio ocupa 19,0 GB en total; su descarga completa exige espacio en disco considerable frente a la descarga de un unico fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zeta-2-GGUF
- Modelo base: https://huggingface.co/zed-industries/zeta-2
- Linaje upstream: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/zeta-2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/zeta-2-GGUF/resolve/main/zeta-2-Q4_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/zeta-2-GGUF/blob/main/zeta-2-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/zeta-2-GGUF/blob/main/zeta-2-Q5_K_M.gguf
