# fihriaLab/fihrIA-ASR-0.6B

## Resumen

fihrIA-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos especializado en dariya marroqui, desarrollado por fihriaLab. Se trata de un ajuste fino del modelo Qwen/Qwen3-ASR-0.6B orientado a transcribir habla real en arabe marroqui, incluyendo el cambio de codigo natural entre dariya, frances e ingles que caracteriza el uso linguistico cotidiano en Marruecos. El modelo produce la transcripcion directamente en escritura arabe.

La relevancia del modelo radica en su enfoque especifico: la mayoria de sistemas ASR multilingues tratan el dariya como una variante marginal del arabe estandar, con resultados pobres en habla coloquial y code-switching. fihriaLab entrena esta familia con un tokenizer compartido de 89.000 tokens especifico para dariya y evalua bajo un protocolo unificado, lo que permite comparaciones homogeneas entre tamanos. El modelo base Qwen3-ASR aporta la arquitectura de encoder de audio mas proyector multimodal mas modelo de lenguaje.

Con 717.979.648 parametros reales en safetensors, el modelo esta pensado para despliegue ligero: la version BF16 ocupa 1,44 GB de pesos y requiere aproximadamente 4 GB de VRAM para inferencia, mientras que la build GGUF Q4 permite ejecucion en tiempo real (5,98x) sobre CPU de portatil. El modelo se distribuye bajo licencia Apache 2.0 y comparte tokenizer y estructura con la variante de 1,7B, que actua como techo de precision de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (encoder de audio + proyector multimodal + modelo de lenguaje) |
| Parametros totales | 717.979.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); Q4_K_M (build GGUF) |
| Idiomas soportados | ar, ary (dariya marroqui), con code-switching a frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3_asr, que combina un encoder de audio, un proyector multimodal que alinea las representaciones acusticas con el espacio del modelo de lenguaje y un modelo de lenguaje generativo. El repositorio incluye los pesos completos en BF16 de los tres componentes (1,44 GB en total) junto con las configuraciones de modelo, generacion y extractor de caracteristicas de audio. La inferencia se ejecuta mediante la libreria `qwen-asr`, que registra la arquitectura `qwen3_asr` en transformers al importarse y ofrece backends tanto para transformers como para vLLM.

El entrenamiento parte de Qwen/Qwen3-ASR-0.6B como modelo base y se especializa mediante ajuste fino sobre datos de dariya. La familia comparte un tokenizer de 89.000 tokens disenado especificamente para dariya, lo que constituye una de las innovaciones tecnicas del proyecto: un vocabulario adaptado a las estructuras linguisticas locales en lugar de reutilizar un tokenizer de arabe estandar. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realiza bajo un protocolo unificado con cuatro jueces LLM independientes sobre 508 clips, lo que aporta cierta robustez metodologica a las cifras publicadas.

## Capacidades

- Transcripcion de voz a texto en dariya marroqui con salida nativa en escritura arabe.
- Manejo robusto de code-switching: transcribe frases mixtas con palabras en frances e ingles embebidas en habla dariya.
- Procesamiento de audio a 16 kHz mono (el clip de referencia `sample.wav` es de 3,11 s a 16 kHz).
- Generacion de transcripciones formateadas directamente en escritura arabe, optimizadas para estructuras linguisticas locales.
- Inferencia por lotes (batching) mediante el backend vLLM para alto rendimiento en GPU.
- Despliegue en CPU via build GGUF con llama.cpp para ejecucion en tiempo real en portatiles.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en dariya: el modelo convierte audio de conversaciones reales en texto en escritura arabe, gestionando el cambio de codigo a frances e ingles que aparece de forma natural en el habla profesional marroqui.
- Subtitulado automatico de contenido audiovisual marroqui: con 5,98x de velocidad en tiempo real sobre CPU de portatil en cuantizacion Q4, permite generar subtitulos en directo o en postproduccion sin infraestructura GPU dedicada.
- Atencion al cliente por voz en centros de llamadas: la transcripcion precisa de dariya permite alimentar sistemas de analitica de conversaciones o busqueda sobre grabaciones, con un footprint de 721 MB en Q4 que reduce costes de despliegue.
- Aplicaciones de accesibilidad en dispositivos edge: el modelo cabe en portatiles estandar y puede ejecutarse en local para dictado o transcripcion asistida sin enviar audio a la nube, relevante por privacidad.
- Generacion de corpus y datasets de dariya: la salida en escritura arabe normalizada facilita la construccion de datasets de texto para entrenar otros modelos o para investigacion linguistica sobre el arabe marroqui.
- Procesamiento por lotes de archivos de audio a gran escala: con el backend vLLM y 255x de velocidad en tiempo real sobre GPU, el modelo puede transcribir archivos historicos de audio en pipelines de alto throughput.
- Integracion en pipelines de transcripcion medica o legal en Marruecos: el modelo maneja terminologia mixta frances-dariya frecuente en estos dominios, aunque requiere validacion humana por el riesgo de error semantico.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con Mistral Voxtral Mini 4B y MoulSot 1.7B. Las cifras de SER (semantic error rate) son la media de cuatro jueces LLM independientes sobre 508 clips; las de DarijaCS CER corresponden a dos conjuntos de test (Prism / Probe) en BF16.

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio en held-out (menor es mejor) | 7,1% | 6,1% | 8,4% | 11,2% |
| DarijaCS CER Prism / Probe, BF16 (menor es mejor) | 7,98 / 9,80% | 6,24 / 8,71% | 6,68 / 9,69% | 10,27 / 14,93% |
| Throughput en GPU (mayor es mejor) | 255x tiempo real | 243x tiempo real | 34x | 147x |
| CPU de portatil, Q4 (mayor es mejor) | 5,98x | no disponible | no disponible | 3,06x |
| Footprint BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

En cuantizacion Q4 las cifras de CER publicadas son 7,98 / 9,84% para el 0.6B y 6,54 / 9,23% para el 1.7B. Las cifras de Voxtral en DarijaCS son las publicadas por Mistral; el resto son reruns de fihriaLab sobre los mismos clips. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia BF16: aproximadamente 4 GB (1,44 GB de pesos mas cache KV y activaciones); 8 GB es comodo para batching.
- La variante de 1,7B requiere aproximadamente 8 GB en BF16.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible; el backend vLLM permite batching de alto rendimiento en GPUs de datacenter (A100, H100) y el modelo cabe holgadamente en RTX 4090 y GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, con 4 GB de VRAM en BF16 para el 0.6B.
- Despliegue en CPU: usar la build GGUF (`fihriaLab/fihrIA-ASR-0.6B-GGUF`) con llama.cpp; la inferencia BF16 en CPU es impracticable segun la model card.
- Opciones de despliegue: `qwen-asr==0.0.6` con backend transformers o vLLM (`qwen-asr[vllm]==0.0.6`, que fija vllm==0.14.0); llama.cpp para GGUF.
- Latencia y throughput: 255x tiempo real en GPU (BF16) y 5,98x en CPU de portatil con Q4.
- Requisitos de software: Python 3.10-3.12, transformers==4.57.6, driver CUDA compatible; el entorno virtual ocupa aproximadamente 6 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER held-out | Throughput GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fihrIA-ASR-0.6B | 718 M | no disponible | 7,1% | 255x | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| fihrIA-ASR-1.7B | no disponible (1,7B nominal) | no disponible | 6,1% | 243x | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Mistral Voxtral Mini 4B | 4B | no disponible | 8,4% | 34x | no disponible en la informacion | no disponible en la informacion |
| MoulSot 1.7B | 1,7B | no disponible | 11,2% | 147x | no disponible en la informacion | no disponible en la informacion |

El modelo de 0,6B supera en precision semantica a Voxtral Mini 4B pese a tener aproximadamente una sexta parte de parametros, y lo hace con 7,5x mas throughput en GPU. Frente a MoulSot 1.7B, el 0.6B obtiene mejor SER con menor tamano. La comparativa se limita al dominio dariya; no se dispone de datos de benchmarks generales para contextualizar el rendimiento fuera de esta tarea.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en dariya marroqui y arabe; no se documenta soporte para otras lenguas fuera del code-switching a frances e ingles.
- Riesgo de alucinacion y de errores semanticos: el SER medio del 7,1% implica que una parte no trivial de las transcripciones contiene errores de significado, por lo que en dominios criticos se requiere revision humana.
- Las cifras de evaluacion proceden en parte de reruns del propio autor y de jueces LLM, no de evaluacion humana exhaustiva; conviene tratarlas con cautela.
- No se documentan sesgos conocidos, pero al entrenarse sobre habla marroqui puede reflejar variacion dialectal, de genero o de registro del corpus de entrenamiento.
- La longitud de contexto no esta publicada, lo que dificulta planificar la transcripcion de audios largos sin segmentacion previa.
- La inferencia BF16 en CPU no es practica; es necesario usar la build GGUF para despliegues sin GPU.
- El entorno de instalacion es pesado (aproximadamente 6 GB) y las dependencias fijan versiones concretas de PyTorch, transformers y vLLM, lo que puede complicar la integracion en stacks existentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR y las dependencias deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Build GGUF del 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Modelo de 1,7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Build GGUF del 1,7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Repositorio de inferencia qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- PyTorch (instalacion de wheels CUDA): https://pytorch.org/get-started/locally/
