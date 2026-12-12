# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym

## Resumen

Esta ficha describe una version cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri en Hugging Face. No se trata de un modelo nuevo, sino de un artefacto de cuantizacion de pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.16.1 sobre el checkpoint SFT de la familia Tulu 3 de AI2. El objetivo es reducir el peso en memoria y acelerar la inferencia en hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.

El modelo base, Llama-3.1-Tulu-3-8B-SFT, es un fine-tuning supervisado del Llama 3.1 8B de Meta realizado por el Allen Institute for AI (AI2) como parte del proyecto Tulu 3. Esta pensado para tareas conversacionales e instructivas, con un enfasis en el ajuste fino sobre datos de alta calidad y un formato de chat propio. La version cuantizada conserva la licencia Llama 3.1 y esta etiquetada como conversacional en ingles.

La relevancia de esta ficha es practica: permite desplegar un modelo de 8B parametros en entornos sin GPU dedicada, a costa de una perdida de precision controlada (INT8 con grupo de 128 y cuantizacion asimetrica). Es un ejemplo tipico de artefacto de cuantizacion orientado a produccion en infraestructura Intel, no un modelo de proposito general nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), causal LM |
| Parametros totales | 2.863.992.832 (segun safetensors del repo cuantizado; el base 8B nominal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.1 soporta 128k, pero no se confirma aqui) |
| Tipos de cuantizacion | INT8, group size 128, asimetrica (sym=false), WoQ SignRound (AutoRound) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |
| Metodo de cuantizacion | Intel AutoRound v0.16.1, calibracion en CPU, 128 muestras, 200 iteraciones, seqlen 512, batch 4 |
| dtype de carga | torch.bfloat16 |
| Hardware objetivo | Intel CPU, Intel iGPU (Arc) via intel-extension-for-pytorch, Intel NPU (AI Boost, Core Ultra) via OpenVINO |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo Llama 3.1 con atencion causal estandar. El checkpoint SFT de Tulu 3 se entrena mediante fine-tuning supervisado sobre el modelo Llama 3.1 8B de Meta, con un formato de chat propio. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO en esta variante SFT; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion tecnica de este artefacto es la cuantizacion WoQ con el algoritmo SignRound de Intel AutoRound. Se aplica una cuantizacion INT8 asimetrica con grupo de 128 sobre los pesos, manteniendo la calibracion en CPU con 128 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch 4. La model card reporta telemetria de perdida de reconstruccion por bloque (32 bloques) con un factor de mejora medio de 1,37x y maximo de 1,56x en el bloque 31; los valores de perdida inicial y final se registran como 0.00000 en el resumen, lo que sugiere un redondeo en la telemetria y no debe interpretarse como ausencia de error. El proceso completo de cuantizacion duro 24.130 segundos (unas 402 minutos).

## Capacidades

- Generacion de texto conversacional e instructivo en ingles, usando la plantilla de chat integrada del modelo.
- Razonamiento de un solo turno y multi-turno dentro del contexto soportado por el modelo base.
- Generacion de codigo y matematicas basicas, heredadas del fine-tuning SFT de Tulu 3.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repo.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto.
- Inferencia optimizada en hardware Intel (CPU, iGPU Arc, NPU AI Boost) mediante intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno usando su plantilla de chat y desplegarse en servidores Intel sin GPU dedicada, reduciendo coste de infraestructura.
- Asistentes internos en portatiles con Core Ultra: gracias a la cuantizacion INT8 y al soporte de NPU AI Boost via OpenVINO, se puede ejecutar un asistente local de 8B en equipos de sobremesa o portatiles Intel.
- Generacion de codigo asistida en entornos de desarrollo: el modelo hereda capacidades de codigo del SFT de Tulu 3 y puede integrarse en plugins de IDE que corran sobre CPU Intel.
- Prototipado rapido de chatbots: al ser un artefacto transformers con safetensors, se puede cargar con AutoModelForCausalLM y probar sin infraestructura GPU.
- Investigacion sobre cuantizacion: sirve como referencia reproducible del pipeline auto-round-pipeline con parametros documentados (INT8, gs128, asimetrico, 128 muestras, 200 iteraciones).
- Despliegue en edge computing: la combinacion de INT8 y soporte OpenVINO permite ejecutar el modelo en dispositivos Intel con recursos limitados para tareas de resumen o clasificacion conversacional.
- Evaluacion comparativa de tecnicas de cuantizacion: util para medir la degradacion de calidad frente al checkpoint bf16 original en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, no metricas de calidad downstream (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: al ser INT8 con 2.863.992.832 parametros reportados, el peso ronda los 2,9 GB en teoria; sin embargo, el tamano del repo es de 11,4 GB, lo que sugiere que incluye pesos adicionales o metadatos. Conviene verificar el uso real de memoria en carga.
- GPU recomendadas: el artefacto esta optimizado para Intel CPU, iGPU Arc y NPU AI Boost; no se documenta soporte prioritario para A100, H100 o RTX 4090, aunque al ser transformers podria cargarse en GPU con las limitaciones del formato auto_round.
- Cabe en consumer GPU: no confirmado; el formato auto_round esta pensado para inferencia en Intel, no para CUDA.
- Opciones de despliegue: transformers con intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference segun los tags del repo. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. La duracion de cuantizacion fue de 24.130 s en CPU, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym | 2.863.992.832 (reportados) | no disponible | INT8 gs128 asimetrica (AutoRound) | llama3.1 | Hugging Face, 51 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT (base) | 8B | no disponible en esta ficha | bf16 | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct (Meta) | 8B | 128k | bf16, GGUF, AWQ, GPTQ | llama3.1 | Hugging Face, amplia adopcion |
| Otras cuantizaciones INT8/INT4 de Llama 3.1 8B | 8B | 128k | GPTQ, AWQ, GGUF | llama3.1 | Hugging Face |

La comparativa directa con alternativas de cuantizacion es limitada porque este artefacto esta orientado especificamente a hardware Intel via AutoRound, mientras que GPTQ, AWQ y GGUF estan mas extendidos en GPU y CPU generica. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo en ingles: no se recomienda su uso en castellano u otros idiomas sin evaluacion previa.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B; la cuantizacion INT8 puede incrementar ligeramente la degradacion en tareas sensibles.
- La telemetria de perdida reportada muestra valores 0.00000 en el resumen, lo que impide evaluar la calidad real de la cuantizacion a partir de esos datos; se recomienda validar contra el checkpoint bf16.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de Meta para Llama 3.1, incluida la politica de uso aceptable y los requisitos de atribucion.
- El formato auto_round no es universal: el soporte en vLLM, llama.cpp u Ollama no esta confirmado y puede requerir conversion.
- El tamano del repo (11,4 GB) es superior al esperado para un modelo INT8 de 8B, lo que puede indicar pesos redundantes o metadatos; verificar antes de desplegar en entornos con almacenamiento limitado.
- No se confirma soporte de tool calling ni de agentes multi-paso en esta variante.
- El pipeline de replicacion referencia un repositorio en git.epicdynamic.com, no en GitHub; la disponibilidad y mantenimiento de ese repositorio no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
