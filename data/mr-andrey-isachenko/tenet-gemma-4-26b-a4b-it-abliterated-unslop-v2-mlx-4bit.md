# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, derivado a su vez de google/gemma-4-26B-A4B-it. Lo publica mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y esta orientado a ejecucion nativa en macOS mediante la libreria MLX (mlx, mlx-lm y mlx-vlm). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.805.936.206 parametros totales, de los cuales 4B estan activos por token segun la nomenclatura A4B del identificador, y conserva la torre de vision del original, por lo que la pipeline declarada es image-text-to-text.

El fine-tune aplica dos transformaciones sobre el modelo de Google: un proceso de de-refusal (etiquetado como "abliterated") que elimina los mecanismos de rechazo aprendidos, y un "unslop" que busca reducir la verbosidad y los patrones de respuesta genericos. La cuantizacion no es uniforme: emplea la receta Strata-MLX, que mantiene en BF16 o 8 bits los enrutadores MoE (ffn_gate_inp y shared_expert) y solo comprime la capacidad "fria" del checkpoint, con el objetivo de preservar la logica de enrutamiento entre expertos.

Es relevante para quienes trabajan en Mac con memoria unificada: el repositorio ocupa 17,2 GB y permite ejecutar un MoE de 26B con vision en equipos Apple Silicon de gama alta, algo inviable con los pesos originales en BF16. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (image-text-to-text), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun nomenclatura A4B del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con receta mixta Strata-MLX (enrutadores MoE ffn_gate_inp y shared_expert en BF16/8 bits); existe escalera GGUF oficial en repo aparte |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (repo de 17,2 GB); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos en el que solo una fraccion de los parametros se activa por token (4B de 25,8B totales), lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Conserva la capacidad multimodal de imagen a texto del modelo base. Sobre el se aplico el fine-tune Tenet Lancet, descrito por el autor como una intervencion quirurgica de de-refusal y de-slop, entrenada con los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a generacion SQL con RLVR.

La innovacion tecnica principal de esta publicacion es la receta de cuantizacion Strata-MLX: en lugar de un pase uniforme de mlx_lm.convert a 4 bits, mantiene los pesos de enrutamiento de expertos (ffn_gate_inp) y del shared_expert en BF16 u 8 bits, de modo que los logits de seleccion de experto no se degraden, y comprime solo las capas menos sensibles. El autor indica que la conversion retiene las puntuaciones del checkpoint padre FP8 dentro del ruido de medida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Vision: entrada de imagen y texto para descripcion, analisis de graficos y documentos visuales.
- Generacion de SQL en escenarios de incidentes, segun el dataset Tenet-Incident-SQL-RLVR.
- Seguimiento estricto de instrucciones con formato (IFEval), incluido JSON.
- Modo de razonamiento configurable: el autor menciona un preset "terse-think" con etiquetas think en el ecosistema tenet-lab.
- Multilinguee en ingles, chino y ruso.
- Sin mecanismos de rechazo tras el proceso de abliteration.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de graficos y capturas en local: el modelo acepta imagen y texto, por lo que puede describir dashboards o extraer datos de figuras sin enviar imagenes a la nube, aprovechando la ejecucion nativa en Apple Silicon.
- Asistencia conversacional sin filtros editoriales: util para investigacion sobre comportamiento de modelos y para generar respuestas directas en entornos controlados donde el de-refusal del base resulta un obstaculo.
- Generacion de consultas SQL en herramientas de operaciones: el fine-tune incluye un dataset especifico de incidentes SQL, adecuado para asistentes internos que traducen lenguaje natural a consultas sobre esquemas conocidos.
- Prototipado en portatiles Mac: con 17,2 GB de pesos en 4 bits, permite iterar sobre prompts y evaluaciones en un MacBook con memoria unificada de 32 GB o mas, sin GPU dedicada.
- Evaluacion de robustez y alineacion: al ser una variante abliterated, sirve como contraste frente al modelo original para estudiar que capacidades de rechazo se pierden y como afecta al rendimiento en tareas neutras.
- Procesamiento de documentos multilingues en ingles, chino y ruso: extraccion y resumen de contenido textual y visual en esos tres idiomas.
- Generacion de JSON e instrucciones con formato estricto: con un 0,88 de precision estricta a nivel de prompt en IFEval, encaja en pipelines que exigen salida estructurada.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint padre FP8 con Tenet OpenEvals sobre vLLM; el autor afirma que la conversion 4-bit los mantiene dentro del ruido de medida). No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,879852 |
| IFEval | Instruction-level strict accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible extract | 0,463988 |
| GPQA Diamond | Accuracy (zero-shot) | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

## Requisitos de hardware

- VRAM o memoria unificada: unos 17,2 GB solo para pesos; con overhead de contexto y vision, prever 20-24 GB como minimo.
- Plataforma: exclusivamente Apple Silicon mediante MLX; no funciona en CUDA de forma nativa con estos pesos.
- Equipos recomendados: Mac con 32 GB o mas de memoria unificada (M1 Pro/Max en adelante, M2/M3/M4 Pro, Max y Ultra). En 16 GB no cabe con margen.
- Para CUDA, Linux o Windows existe la escalera GGUF del mismo autor, ejecutable con llama.cpp u Ollama.
- Despliegue: mlx-vlm (vision y texto), mlx-lm (solo texto), LM Studio buscando el identificador del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit | 25,8B totales / 4B activos | no disponible | MLX safetensors 4 bits | Apache 2.0 | Fine-tune abliterated con vision, solo Apple Silicon |
| google/gemma-4-26B-A4B-it (base) | 25,8B totales / 4B activos | no disponible | safetensors | Apache 2.0 | Sin de-refusal ni de-slop; referencia de comportamiento |
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,8B totales / 4B activos | no disponible | GGUF | Apache 2.0 | Misma receta, para llama.cpp y Ollama en CUDA, Linux y Windows |
| Tenet-26B-A4B-Gemma4-Unslop-v2 (padre FP8) | 25,8B totales / 4B activos | no disponible | FP8 | Apache 2.0 | Checkpoint de referencia sobre el que se midieron los benchmarks |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos aprendidos: el modelo puede producir contenido que el base filtraria, lo que exige politicas de uso y moderacion externas en produccion.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se midieron sobre el checkpoint padre FP8, no sobre esta conversion 4-bit.
- El rendimiento en GSM8K es bajo (0,43 estricto) y MMLU-Pro queda en 0,25, muy por debajo de lo esperable en un modelo de este tamano; conviene tratarlo como un fine-tune especializado y no como un modelo generalista de referencia.
- Solo tres idiomas declarados (en, zh, ru); el castellano no figura entre ellos y su calidad no esta documentada.
- La longitud de contexto no se especifica en la informacion disponible.
- Dependencia de MLX: no hay soporte nativo CUDA con estos pesos; en otras plataformas hay que recurrir al repositorio GGUF.
- La cuantizacion mixta preserva los enrutadores, pero el resto de capas en 4 bits puede degradar tareas sensibles a precision; validar con evaluaciones propias antes de desplegar.
- Proyecto mantenido por una sola persona: riesgo de falta de soporte a largo plazo y de cambios en la receta.
- Licencia Apache 2.0 permite uso comercial, pero el autor del fine-tune no ofrece garantias sobre el comportamiento del modelo abliterated.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Version GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
