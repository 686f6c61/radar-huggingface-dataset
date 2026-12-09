# Jongbin-kr/exaone-luna-medium-fullft-sft-r20-e15-lr5e-6-seed42-20261021

## Resumen

exaone-luna-medium-fullft-sft-r20-e15-lr5e-6-seed42-20261021 es un ajuste fino completo (full fine-tuning) del modelo LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct, publicado por el usuario Jongbin-kr en Hugging Face. El modelo parte de la arquitectura EXAONE 3.5 de LG AI Research, un transformer decoder-only de 7.818.448.896 parametros, y ha sido entrenado mediante SFT (supervised fine-tuning) sobre un subconjunto del dataset DanielJeongsooLee/VeriReason-Luna-Medium-16K.

El nombre del repositorio codifica la configuracion experimental: ratio de entrenamiento del 20% del dataset, 15 epochs, learning rate de 5e-06 y semilla 42. El checkpoint publicado corresponde al paso 4830 y se selecciono por perdida de validacion (best loss = 0,4084 en el checkpoint-644). Es, por tanto, un artefacto de investigacion orientado a experimentos de razonamiento verificado (tag verireason), no un modelo de proposito general listo para produccion.

La relevancia de esta ficha es acotada: se trata de un fine-tune de nicho con 22 descargas y sin model card extendida, sin datos de benchmarks ni licencia declarada en el Hub. Resulta util como referencia para quienes replican pipelines de SFT sobre EXAONE 3.5 o investigan el efecto del ajuste completo sobre datasets de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EXAONE 3.5-7.8B-Instruct) |
| Parametros totales | 7.818.448.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base EXAONE 3.5-7.8B-Instruct soporta 32K, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se han subido variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, sin confirmacion en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 234,6 GB, incluye multiples checkpoints) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del EXAONE 3.5-7.8B-Instruct original: un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, disenado por LG AI Research para contextos largos. El ajuste realizado es un full fine-tuning, es decir, se actualizan todos los parametros del modelo base y no solo adaptadores tipo LoRA.

El entrenamiento se ejecuto en una sola etapa (stage=sft) sobre el dataset VeriReason-Luna-Medium-16K, usando un 20% de las muestras, 15 epochs y learning rate 5e-06 con semilla 42. Se guardaron checkpoints cada 0,2 epochs (cada uno con su propio commit en el Hub), y el modelo final publicado es el que obtuvo menor perdida de validacion (checkpoint-644, loss 0,4084305167198181). El estado del optimizador se conservo localmente y no se subio al Hub, por lo que el repo contiene unicamente pesos, tokenizador y metadatos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base EXAONE 3.5-7.8B-Instruct, potencialmente reforzadas en tareas de razonamiento verificado por el dataset VeriReason.
- Razonamiento multi-paso: el tag verireason sugiere entrenamiento orientado a cadenas de razonamiento con verificacion, aunque no se detalla el formato exacto.
- Codigo y matematicas: capacidades presumibles del modelo base, no verificadas para este fine-tune.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: no disponible; el modelo base EXAONE 3.5 soporta coreano e ingles principalmente, pero no se confirma para este ajuste.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en razonamiento verificado: el modelo sirve como punto de comparacion en experimentos que evaluan como el SFT sobre datasets de razonamiento (VeriReason) afecta a la precision en tareas de logica y matematicas.
- Replicacion de pipelines de full fine-tuning: dado que la model card documenta hiperparametros, semilla, checkpoints y perdida de validacion, es util para reproducir el proceso sobre EXAONE 3.5 o modelos similares.
- Generacion de explicaciones paso a paso en dominios tecnicos: puede emplearse para producir cadenas de razonamiento en tareas de analisis, siempre que se valide la correccion de las conclusiones.
- Baseline en evaluaciones internas: util como referencia frente a otros fine-tunes del mismo modelo base en pruebas de calidad de razonamiento.
- Estudio del efecto del learning rate y epochs: la nomenclatura del repo permite comparar configuraciones (lr5e-6, e15, r20) frente a otros experimentos del mismo autor.
- Prototipado de asistentes de dominio acotado: con la debida validacion, puede probarse en tareas de respuesta a preguntas tecnicas donde el contexto no supere la ventana efectiva del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de validacion del mejor checkpoint (0,4084305167198181 en el paso 644), que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,6 GB solo para pesos (7,818 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomiendan 20-24 GB.
- Cuantizacion a 8 bits: unos 8 GB de pesos; a 4 bits: unos 4 GB, aunque no se han publicado pesos cuantizados oficiales y habria que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090 (24 GB) similar.
- GPU de consumo: cabe en RTX 4090/3090 en FP16 con contexto limitado; en GPUs de 12-16 GB seria necesario cuantizar.
- Opciones de despliegue: vLLM o TGI para safetensors en FP16; llama.cpp u Ollama requeririan conversion previa a GGUF, no disponible en el repo.
- Latencia y throughput: no disponible.
- Nota: el repo ocupa 234,6 GB por incluir multiples checkpoints; para inferencia solo es necesario descargar los pesos del modelo final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (exaone-luna-medium-fullft-sft) | 7,82B | no disponible | no disponible | Hugging Face, 22 descargas | Fine-tune de investigacion sobre EXAONE 3.5 |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7,8B | 32K (segun model card del base) | EXAONE AI Model License (no comercial en algunos casos) | Hugging Face, ampliamente usado | Modelo base oficial, con model card completa y benchmarks |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | Hugging Face, muy extendido | Alternativa open source con licencia permisiva |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, muy extendido | Referencia habitual en tareas de razonamiento e instrucciones |

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del fine-tune; ademas, el modelo base EXAONE 3.5 tiene su propia licencia con restricciones, por lo que el uso comercial no esta garantizado.
- Sin model card extendida: no hay informacion sobre sesgos, datos de entrenamiento completos, evaluaciones ni limitaciones declaradas por el autor.
- Riesgo de alucinacion: como cualquier LLM de 7-8B, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento multi-paso.
- Sobreajuste potencial: 15 epochs sobre un 20% de un dataset de 16K puede provocar sobreajuste; la perdida de validacion seleccionada no garantiza generalizacion.
- Contexto e idiomas no confirmados: no se documenta la ventana efectiva tras el fine-tuning ni los idiomas soportados.
- Artefacto de investigacion: con 22 descargas y sin pipeline declarado, no hay evidencia de uso en produccion ni validacion externa.
- Repo de gran tamano: 234,6 GB por los multiples checkpoints; conviene descargar solo los archivos necesarios.
- Fecha de creacion futura en los metadatos (2026-10-23): conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jongbin-kr/exaone-luna-medium-fullft-sft-r20-e15-lr5e-6-seed42-20261021
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/DanielJeongsooLee/VeriReason-Luna-Medium-16K
- Repositorio EXAONE de LG AI Research: https://github.com/LG-AI-EXAONE/EXAONE-3.5
