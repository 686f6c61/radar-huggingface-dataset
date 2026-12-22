# ggufvault/VGR-Searcher-9B-SFT-i1-GGUF

## Resumen

VGR-Searcher-9B-SFT-i1-GGUF es una cuantizacion en formato GGUF del modelo meituan-longcat/VGR-Searcher-9B-SFT, publicada por el usuario ggufvault. El modelo original pertenece a la familia Qwen3.5 (linaje Qwen/Qwen3.5-9B) y se distribuye con arquitectura Qwen3_5ForConditionalGeneration, con 9,41B parametros segun la model card y 8.953.803.264 parametros de pesos completos segun los metadatos del Hub. Esta variante emplea cuantizacion no lineal IQ4_XS generada con llama.cpp e imatrix, con proteccion de tensores de salida y embeddings en Q8_0.

El modelo esta orientado a generacion de texto conversacional con soporte de tool calling y plantilla ChatML de Qwen, lista para modo thinking. Su relevancia practica radica en que permite desplegar un modelo de ~9B en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, manteniendo el formato de chat y las capacidades de llamada a herramientas del modelo base.

La ficha se centra en la variante cuantizada publicada; los datos de entrenamiento y benchmarks del modelo original no se detallan en la informacion disponible mas alla de las referencias al modelo base y al linaje Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, linaje Qwen3.5) |
| Parametros totales | 9,41B (model card); 8.953.803.264 pesos completos (metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta variante i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo ggufvault/VGR-Searcher-9B-SFT-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 6,1 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente al linaje Qwen3.5 y compatible con entrada image-text-to-text segun las etiquetas del repositorio. La model card describe la plantilla de chat como ChatML de Qwen con soporte de modo thinking y con marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y video (`<|video_pad|>`) en la plantilla Jinja2 embebida en el GGUF. No se proporcionan detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO.

La cuantizacion se realizo con llama.cpp usando imatrix y un perfil de calibracion denominado `kaggle_27b_q8` con corpus de referencia `bartowski_v6`. El corpus de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multi-turno, function/tool calling, razonamiento matematico y codigo. Los tensores de salida y de embedding se mantienen en Q8_0.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen y modo thinking habilitado.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidad multimodal declarada en las etiquetas (image-text-to-text) y en la plantilla Jinja2 con marcadores de imagen y video; no se detalla el alcance efectivo en la variante GGUF.
- Razonamiento de tipo chain-of-thought, segun la referencia a modo thinking y al corpus de calibracion con CoT.
- Generacion de codigo, segun la inclusion de instrucciones de codigo Python en el corpus de calibracion.
- Razonamiento matematico, segun la inclusion de gsm8k en el corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML y modo thinking en equipos de consumo mediante Ollama o LM Studio, sin depender de API externa.
- Agente con llamadas a herramientas: gracias al soporte de bloques `<tool_call>` con argumentos JSON, puede integrarse en flujos de agentes que consulten APIs, bases de datos o servicios internos.
- Generacion de codigo asistida en local: el modelo base se calibro con instrucciones de codigo Python y el formato ChatML permite usarlo en editores o pipelines de revision de codigo sin conexion.
- Resolucion de problemas matematicos paso a paso: el modo thinking y la calibracion con gsm8k lo hacen adecuado para tareas de razonamiento aritmetico con traza intermedia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen del equipo, lo que encaja en escenarios con restricciones de confidencialidad.
- Prototipado de aplicaciones multimodales: la plantilla incluye marcadores de imagen y video, por lo que puede servir para experimentar con entradas visuales si el runtime lo soporta.
- Evaluacion comparativa de cuantizaciones: al existir variantes IQ4_XS y K-quants del mismo modelo, permite medir el compromiso entre tamano, calidad y velocidad en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una figura de resultados del modelo base Qwen/Qwen3.5-9B como referencia previa a la cuantizacion, pero no se aportan cifras numericas en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 6,1 GB en IQ4_XS; en la practica se requiere algo mas de memoria para el contexto y los buffers de llama.cpp.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPUs de consumo con 8-12 GB de VRAM en cuantizacion IQ4_XS.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en IQ4_XS; las variantes Q8_0 y Q6_K requieren mas memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VGR-Searcher-9B-SFT-i1-GGUF | 9,41B | no disponible | apache-2.0 | GGUF (IQ4_XS) | Cuantizacion imatrix de VGR-Searcher-9B-SFT |
| VGR-Searcher-9B-SFT-GGUF | 9,41B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante K-quants del mismo modelo |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Modelo de linaje declarado como origen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original; la calidad en tareas sensibles debe validarse antes de produccion.
- No se han publicado benchmarks especificos de esta variante cuantizada, por lo que el impacto real de la cuantizacion no esta cuantificado.
- Los idiomas soportados no se detallan; el comportamiento multilingue no esta verificado.
- La longitud de contexto no se especifica en la informacion disponible.
- El modelo base es VGR-Searcher-9B-SFT, pero no se documentan sesgos conocidos ni tasas de alucinacion.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base meituan-longcat/VGR-Searcher-9B-SFT y del linaje Qwen3.5.
- El soporte multimodal (imagen y video) aparece en la plantilla, pero no se confirma su disponibilidad efectiva en los runtimes GGUF habituales.
- La model card no detalla el proceso de entrenamiento ni si hubo alineacion con RLHF o DPO.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Variante K-quants: https://huggingface.co/ggufvault/VGR-Searcher-9B-SFT-GGUF
- Linaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Resultado de busqueda web sin relacion directa: https://www.researchgate.net/search/publications
