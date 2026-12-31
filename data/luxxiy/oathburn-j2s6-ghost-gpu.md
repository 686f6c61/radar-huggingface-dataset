# luxxiy/oathburn-j2s6-ghost-gpu

## Resumen

luxxiy/oathburn-j2s6-ghost-gpu es un derivado ajustado/quantizado del modelo SmolLM2-135M de HuggingFaceTB, publicado por el usuario luxxiy en el Hub de Hugging Face. Se trata de un modelo de generacion de texto de 134.515.008 parametros (~135M), disenado para inferencia ligera en dispositivo (on-device) y para su uso via la libreria transformers, transformers.js y formatos onnx/safetensors. Su relevancia radica en que hereda las capacidades del SmolLM2-135M base, uno de los modelos compactos de referencia para entornos con recursos muy limitados.

El modelo resuelve el problema de disponer de un generador de texto conversacional de baja huella computacional, apto para ejecutarse en CPU, navegador o GPUs de gama baja. La model card publicada reproduce la documentacion de SmolLM2, indicando que la familia fue entrenada sobre 2 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios, y que la version instruct se construyo con SFT y DPO sobre UltraFeedback.

Al ser un repositorio con 0 descargas y 0 likes creado el 2026-12-31, se trata de un checkpoint recien publicado sin validacion comunitaria. La informacion disponible sobre su ajuste especifico (oathburn-j2s6-ghost-gpu) es escasa: no se documenta que tipo de fine-tuning o cuantizacion se aplico mas alla de la etiqueta `base_model:quantized:HuggingFaceTB/SmolLM2-135M`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de SmolLM2-135M) |
| Parametros totales | 134.515.008 (~135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M se referencia como "8k" en la tabla de evaluacion) |
| Tipos de cuantizacion | no disponible de forma explicita; el tag `base_model:quantized` sugiere cuantizacion del base, y se ofrecen formatos safetensors y onnx |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, onnx (tag transformers.js) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer decoder de SmolLM2-135M, entrenada en precision bfloat16 sobre 64 GPUs H100 y con 2 billones de tokens de preentrenamiento procedentes de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios de HuggingFaceTB. La version instruct de la familia se desarrollo mediante SFT con datasets publicos y propios (smol-smoltalk) y posteriormente DPO con UltraFeedback.

No se documenta en la informacion disponible que ajuste adicional, dataset o tecnica de cuantizacion concreta se aplico para producir el checkpoint oathburn-j2s6-ghost-gpu. El nombre del repositorio y la etiqueta `base_model:quantized` indican que se parte del SmolLM2-135M cuantizado, pero no se detalla el esquema de cuantizacion (por ejemplo, int8, int4 o fp16) ni si hubo fine-tuning posterior. No consta informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, conversacional (tag `conversational`).
- Razonamiento basico e instrucciones sencillas, segun las capacidades documentadas para SmolLM2-135M-Instruct.
- Soporte de function calling: la model card indica que el soporte de function calling se aplica principalmente al modelo de 1.7B, no al de 135M; no disponible para este tamano concreto.
- Capacidades multilingues limitadas al ingles.
- Exportacion a onnx y transformers.js para ejecucion en navegador o entornos JavaScript.
- Compatible con pipelines de text-generation (transformers, transformers.js, text-generation-inference, endpoints_compatible).
- No consta soporte de vision, audio ni modo thinking.

## Casos de uso

- Autocompletado y generacion de texto ligera en navegador: gracias a la exportacion onnx y transformers.js, el modelo puede ejecutarse del lado del cliente para asistencia de escritura o sugerencias sin depender de un servidor.
- Chatbot minimo en dispositivos edge: con solo 135M de parametros, cabe en CPU y en microcontroladores/raspberry con memoria limitada para respuestas conversacionales simples.
- Prototipado rapido de pipelines de generacion: util para validar integraciones con transformers o text-generation-inference antes de escalar a modelos mayores.
- Filtrado o clasificacion de texto en tiempo real: por su baja latencia, puede emplearse para etiquetado rapido o generacion de resumenes muy cortos en flujos de datos.
- Educacion y demostraciones: sirve para mostrar el funcionamiento de un LLM en talleres y entornos sin GPU.
- Pruebas de cuantizacion y benchmarking: al ser un checkpoint cuantizado pequeno, es adecuado para comparar esquemas de cuantizacion y medir el impacto en calidad frente al base SmolLM2-135M.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base SmolLM2-135M y a su version instruct documentados en la model card (no al checkpoint oathburn-j2s6-ghost-gpu de forma especifica). Se presentan a continuacion como referencia del modelo base.

| Metrica | SmolLM2-135M (base) | SmolLM-135M (base) |
|---|---:|---:|
| HellaSwag | 42.1 | 41.2 |
| ARC (Average) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---:|---:|
| IFEval (Average prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 19.8 | 16.8 |
| HellaSwag | 40.9 | 38.9 |
| ARC (Average) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

No se han publicado resultados de benchmarks especificos del checkpoint oathburn-j2s6-ghost-gpu en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~135M parametros, en fp16/bfloat16 requiere del orden de 0,3 GB de pesos mas overhead; en cuantizacion int8/int4 la huella es aun menor. No se dispone del dato exacto de cuantizacion de este checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; el modelo esta pensado para ejecutarse incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU, y tambien en CPU y en navegador via onnx/transformers.js.
- Opciones de despliegue: transformers, transformers.js, text-generation-inference, endpoints compatibles, y exportacion onnx. No se menciona explicitamente vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento de referencia |
|---|---:|---|---|---|---|
| oathburn-j2s6-ghost-gpu (este) | ~135M | no disponible | en | apache-2.0 | no disponible (checkpoint derivado) |
| SmolLM2-135M (base) | 135M | 8k (segun tabla) | en | apache-2.0 | MMLU cloze 31.5, HellaSwag 42.1 |
| SmolLM-135M (predecesor) | 135M | no disponible | en | apache-2.0 | MMLU cloze 30.2, HellaSwag 41.2 |
| SmolLM2-135M-Instruct | 135M | 8k (segun tabla) | en | apache-2.0 | IFEval 29.9, MT-Bench 19.8 |

## Limitaciones y advertencias

- El modelo solo comprende y genera contenido en ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y de contenido no factual, tal como advierte la model card de SmolLM2: el contenido generado puede no ser preciso, logicamente consistente o libre de sesgos del dataset de entrenamiento.
- El checkpoint es recien publicado (0 descargas, 0 likes) y no cuenta con validacion de la comunidad; su calidad tras el ajuste/cuantizacion no esta verificada.
- No se documenta el esquema de cuantizacion aplicado, lo que impide estimar con precision la perdida de calidad frente al base.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribucion y las condiciones del modelo base SmolLM2.
- El soporte de function calling se documenta para el tamano 1.7B de la familia, no para el 135M; no debe asumirse en este checkpoint.
- Limitaciones de contexto no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/luxxiy/oathburn-j2s6-ghost-gpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Herramienta de evaluacion: https://github.com/huggingface/lighteval
