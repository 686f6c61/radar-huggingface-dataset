# mradermacher/Triolet-1.7B-GGUF

## Resumen

Triolet-1.7B es un modelo de lenguaje de 1.728.801.600 parametros desarrollado originalmente por Zual (con una variante previa en LISNlab) y cuantizado a formato GGUF por mradermacher. Se trata de un modelo entrenado con quantization-aware training (QAT) en formato ternario de 1.58 bits, lo que lo posiciona como una opcion orientada a despliegue en dispositivos de borde (edge), navegador y entornos offline. La arquitectura declarada en las etiquetas hace referencia a "lfm3" y "liquid", lo que sugiere una base derivada de la familia Liquid AI LFM, aunque la model card no detalla la arquitectura interna.

El modelo esta especializado en razonamiento, codigo y matematicas, con un conjunto de datos de entrenamiento que combina fuentes como OpenScienceReasoning-2, OpenCodeInstruct, OpenMathInstruct-2, NuminaMath-CoT, Magicoder, TACO y deepmind/code_contests, entre otras. Ademas, incorpora datos en frances (PleIAs/SYNTH, angeluriot/french_instruct, eur-lex-sum) y en ingles, lo que refleja un enfoque bilingue fr/en.

Su relevancia actual radica en la combinacion de un tamano reducido (1,7B parametros) con cuantizacion ternaria nativa (TQ1_0 y TQ2_0), lo que permite ejecutarlo en entornos con recursos muy limitados, incluyendo WebAssembly y WebGPU para inferencia en navegador. La licencia lfm1.0 impone restricciones que deben evaluarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas: lfm3, liquid; probablemente transformer derivado de LFM) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TQ1_0 (0,6 GB), TQ2_0 (0,7 GB); cuantizacion ternaria 1.58-bit nativa via QAT |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (repo de cuantizacion); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas "lfm3" y "liquid", que apuntan a una base de la familia Liquid AI LFM. El modelo ha sido sometido a quantization-aware training (QAT) para producir pesos ternarios de 1.58 bits, lo que implica que la cuantizacion no es un post-procesado sino parte del entrenamiento. Las etiquetas mencionan tambien "distillation" y "hadamard", lo que sugiere tecnicas de destilacion y transformadas de Hadamard en el pipeline de entrenamiento o cuantizacion.

El conjunto de datos de entrenamiento combina mas de 25 datasets orientados a razonamiento cientifico, codigo, matematicas, instrucciones y datos multilingues (fr/en). Destacan OpenScienceReasoning-2, OpenCodeInstruct, OpenMathInstruct-2, NuminaMath-CoT, Magicoder-Evol-Instruct-110K, Magicoder-OSS-Instruct-75K, TACO, deepmind/code_contests, smoltalk y smoltalk2, ademas de datos de post-entrenamiento con RL (Nemotron-RL-instruction_following, Nemotron-RL-ReasoningGym-v1, Luth-2-Post-Training-RL). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta por porcentaje.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con enfasis en tareas de razonamiento cientifico y matematico.
- Generacion de codigo, incluyendo instrucciones de codigo (Magicoder, TACO, code_contests).
- Razonamiento matematico (NuminaMath-CoT, OpenMathInstruct-2, orca-math).
- Seguimiento de instrucciones con constraints multiples (IF_multi_constraints_upto5, tulu-3-sft-personas-instruction-following).
- Capacidades bilingues en frances e ingles.
- Entrenamiento con datos de post-entrenamiento por RL para instrucciones y reasoning gym.
- Orientado a despliegue on-device, edge, in-browser (WASM, WebGPU) y offline.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia en navegador: gracias a la cuantizacion ternaria (0,6-0,7 GB) y a las etiquetas wasm/webassembly/webgpu, el modelo puede ejecutarse en el navegador del cliente sin backend, util para asistentes o demos interactivas con privacidad de datos.
- Asistentes offline en dispositivos de borde: con 1,7B parametros y cuantizacion TQ, cabe en dispositivos con poca memoria y permite asistentes de razonamiento sin conexion.
- Generacion de codigo en entornos con recursos limitados: el entrenamiento con Magicoder, TACO y code_contests lo hace adecuado para autocompletado o explicacion de codigo en IDE ligeros o plugins locales.
- Tutoria matematica: los datos de NuminaMath-CoT y OpenMathInstruct-2 permiten resolver y explicar problemas matematicos paso a paso en un asistente educativo local.
- Procesamiento de documentos juridicos en frances: el dataset eur-lex-sum sugiere capacidad para resumir o razonar sobre textos legales de la UE en frances.
- Prototipado rapido de agentes de razonamiento: el modelo puede servir como base para pipelines de razonamiento multi-paso en entornos de desarrollo con presupuesto de hardware muy bajo.
- Clasificacion y extraccion de informacion en textos bilingues fr/en en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB para TQ1_0 y 0,7 GB para TQ2_0 (tamano de los ficheros GGUF); el uso real depende del contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien CPU y entornos WebGPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 o superior, integradas recientes con WebGPU).
- Opciones de despliegue: llama.cpp (soporte de quants TQ1_0/TQ2_0), Ollama (si soporta los tipos TQ), runtimes WebAssembly/WebGPU para navegador, MLX (etiqueta presente), transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triolet-1.7B (este) | 1,73B | no disponible | TQ1_0, TQ2_0 (ternaria 1.58-bit) | lfm1.0 | GGUF en HF |
| Qwen2.5-1.5B | 1,5B | 32K (tipico) | GGUF, AWQ, etc. | Apache 2.0 | HF, amplia |
| Llama 3.2 1B | 1,2B | 128K | GGUF, etc. | Llama 3.2 | HF, amplia |
| SmolLM2-1.7B | 1,7B | 8K | GGUF, etc. | Apache 2.0 | HF, amplia |

La comparativa detallada de rendimiento no esta disponible en la informacion proporcionada; los datos de contexto y licencia de los modelos alternativos se incluyen como referencia general y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegarlo en produccion.
- Modelo de 1,7B parametros: capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de mayor tamano; riesgo elevado de alucinacion en dominios especializados.
- Solo se declaran idiomas fr y en; el rendimiento en castellano no esta garantizado.
- La cuantizacion ternaria (TQ1_0/TQ2_0) puede degradar la calidad respecto a los pesos originales en safetensors; se recomienda validar en la tarea concreta.
- No se dispone de informacion sobre sesgos, contexto maximo ni evaluaciones de seguridad.
- El repo es una cuantizacion estatica de terceros (mradermacher); la responsabilidad sobre el modelo original recae en Zual.
- No se han publicado benchmarks que permitan comparar su rendimiento real frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Triolet-1.7B-GGUF
- Modelo base: https://huggingface.co/Zual/Triolet-1.7B
- Modelo base alternativo (referencia LISNlab): https://huggingface.co/LISNlab/Triolet-1.7B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Triolet-1.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
