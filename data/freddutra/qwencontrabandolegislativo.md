# freddutra/QwenContrabandoLegislativo

## Resumen

`freddutra/QwenContrabandoLegislativo` es un ajuste fino (fine-tune) del modelo base Qwen2.5-3B, publicado por el usuario freddutra en Hugging Face. El nombre sugiere una especializacion en el dominio del "contrabando legislativo" (termino habitual en portugues para designar enmiendas o modificaciones introducidas de forma subrepticia en textos legislativos), aunque la model card no aporta ninguna descripcion funcional explicita.

Se trata de un modelo derivado de Qwen2.5-3B, un transformer denso de 3.000 millones de parametros desarrollado por Alibaba, con una ventana de contexto nativa de 32.768 tokens y soporte para hasta 128.000 tokens en configuraciones extendidas. El fine-tune esta orientado al idioma portugues (`language: pt`) y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es limitada: el repositorio registra 0 descargas y 0 likes, y la model card no incluye documentacion tecnica sobre el proceso de entrenamiento, los datos utilizados ni evaluaciones de rendimiento. Debe considerarse un modelo experimental o de nicho sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B) |
| Parametros totales | 3.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-3B (ampliable a 128.000 en el base; no confirmado en el fine-tune) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos en safetensors y pt; no se publican versiones GGUF) |
| Idiomas soportados | portugues (segun metadato `language: pt`) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (pt) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B: un transformer decoder-only denso con atencion con query/key/value agrupadas (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus multilingue de gran escala (se reportan 18 billones de tokens en la familia Qwen2.5) y sometido a post-entrenamiento con tecnicas de aprendizaje por refuerzo y preferencias humanas.

No se dispone de informacion sobre el proceso de fine-tune aplicado por freddutra: no se especifica el dataset, el numero de tokens de entrenamiento, la tecnica empleada (SFT, LoRA, QLoRA, DPO u otra) ni si hubo etapas de alineacion adicionales. El tamano del repositorio (0,1 GB) es inferior al que corresponderia a pesos completos de un modelo de 3B en fp16 (aproximadamente 6 GB), lo que sugiere que el repositorio podria contener unicamente adaptadores o pesos parciales, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto en portugues, heredada del modelo base.
- Razonamiento y comprension de textos en portugues, sujeto a la calidad del fine-tune (no evaluada).
- Capacidad potencial de procesar textos legales o legislativos largos gracias a la ventana de contexto del modelo base (32.768 tokens).
- Soporte de tool calling y function calling: heredado teoricamente de Qwen2.5, pero no confirmado tras el fine-tune.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en el fine-tune.
- Capacidades multilingues: limitadas al portugues segun los metadatos; el modelo base soporta mas de 29 idiomas, pero el fine-tune podria haber degradado el rendimiento en otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de enmiendas legislativas en portugues: el modelo podria emplearse para detectar o resumir modificaciones introducidas en proyectos de ley, aprovechando su especializacion nominal y la ventana de contexto del modelo base para procesar documentos extensos.
- Revision de contratos y textos normativos: con 32.768 tokens de contexto, puede ingerir documentos legales completos y generar resumenes o extraer clausulas relevantes en portugues.
- Asistencia a redaccion juridica en portugues: generacion de borradores de articulados o comparativas entre versiones de un texto legal.
- Clasificacion de fragmentos legislativos: etiquetado de secciones de un documento como originales o modificadas, si el fine-tune fue entrenado para ello (no confirmado).
- Prototipado de asistentes conversacionales en portugues para ambito legal: el modelo cabe en GPU de consumo y puede desplegarse localmente para pruebas de concepto.
- Extraccion de informacion estructurada de textos legales: conversion de articulos o enmiendas a formatos tabulares o JSON mediante prompting.
- Educacion y divulgacion: explicacion en portugues de conceptos legislativos o del impacto de enmiendas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB (pesos de 3B en fp16 mas overhead de KV cache).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas para fp16: NVIDIA RTX 3090, RTX 4090, A10, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantizacion o fp16; en GPUs de 8 GB requiere cuantizacion a 4 bits.
- Opciones de despliegue: vLLM, llama.cpp (requiere conversion a GGUF, no publicada), Ollama (requiere GGUF), TGI, Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| freddutra/QwenContrabandoLegislativo | 3B | 32.768 (base) | portugues | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B | 3B | 32.768 (128K extendido) | 29+ | Apache 2.0 (Qwen license) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 (128K extendido) | 29+ | Apache 2.0 (Qwen license) | Hugging Face, muy popular |
| Meta-Llama-3.2-3B | 3B | 128.000 | 8 | Llama 3.2 Community License | Hugging Face |

El fine-tune de freddutra no cuenta con evaluaciones publicas que permitan comparar su rendimiento frente al modelo base ni frente a alternativas. Su principal diferencia es la especializacion nominal en portugues y dominio legislativo, a costa de una menor documentacion y validacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-3B, no evaluados en este fine-tune.
- Riesgo de alucinacion: presente, como en cualquier LLM de 3B; sin evaluaciones que cuantifiquen su fiabilidad en dominio legal.
- Limitaciones de contexto o idioma: el fine-tune esta orientado solo al portugues; el rendimiento en otros idiomas puede haberse degradado respecto al base.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-3B tiene su propia licencia (Apache 2.0 con terminos adicionales de Qwen) que podria aplicar en cascada; conviene revisar la compatibilidad.
- Caveats para produccion: 0 descargas y 0 likes; ausencia total de documentacion sobre datos de entrenamiento, tecnica de fine-tune y evaluaciones; el tamano del repo (0,1 GB) sugiere que podria no contener pesos completos, lo que impediria su uso directo sin verificar la integridad de los archivos.
- No se recomienda su uso en produccion sin una evaluacion previa exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/freddutra/QwenContrabandoLegislativo
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
