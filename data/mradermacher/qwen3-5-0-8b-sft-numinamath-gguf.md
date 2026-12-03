# mradermacher/Qwen3.5-0.8B-SFT-NuminaMath-GGUF

## Resumen

Qwen3.5-0.8B-SFT-NuminaMath-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-0.8B-SFT-NuminaMath, un ajuste fino supervisado (SFT) del modelo base Qwen3.5-0.8B de Alibaba Qwen, especializado en razonamiento matematico mediante el dataset AI-MO/NuminaMath-CoT. El modelo original fue entrenado por ermiaazarkhalili combinando QLoRA y PEFT sobre la arquitectura Qwen3.5, y esta version GGUF ha sido generada por mradermacher para facilitar su despliegue en entornos con recursos limitados.

El modelo cuenta con 752.393.024 parametros totales (aproximadamente 0,8 mil millones), lo que lo situa en la categoria de modelos ultraligeros. Su proposito principal es resolver problemas matematicos paso a paso mediante cadenas de razonamiento (chain-of-thought), un dominio donde los modelos pequenos suelen tener dificultades y donde el ajuste fino especializado aporta una mejora significativa respecto al modelo base.

La relevancia actual de esta ficha radica en que ofrece una via practica para ejecutar un modelo matematico especializado en hardware de consumo, con cuantizaciones que van desde 0,5 GB (Q2_K) hasta 1,6 GB (f16), lo que permite su despliegue en portatiles, Raspberry Pi o entornos edge sin GPU dedicada. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 752.393.024 (aprox. 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo original sigue la arquitectura transformer decoder-only de la familia Qwen3.5, con 752 millones de parametros. El proceso de entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el modelo base Qwen3.5-0.8B utilizando QLoRA (cuantizacion de 4 bits con adaptadores de bajo rango) y PEFT (Parameter-Efficient Fine-Tuning). El dataset empleado es AI-MO/NuminaMath-CoT, un corpus de problemas matematicos con cadenas de razonamiento explicitas que cubre algebra, geometria, teoria de numeros, calculo y problemas de competicion (estilo AIME, AMC, Olimpiada Matematica).

La innovacion principal de esta version es la cuantizacion GGUF realizada por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf) y cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones arquitectonicas especificas como atencion lineal o decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso mediante cadenas de pensamiento (chain-of-thought), entrenado especificamente con el dataset NuminaMath-CoT.
- Resolucion de problemas de algebra, geometria, teoria de numeros, calculo y problemas de competicion matematica.
- Generacion de explicaciones intermedias y derivaciones detalladas, no solo la respuesta final.
- Capacidad conversacional (tag conversational en Hugging Face), lo que permite interacciones multi-turno.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en APIs compatibles con el estandar de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al razonamiento matematico encadenado; no se documentan capacidades de agente general.
- Capacidades multilingues: solo ingles (language: en).
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- **Tutoria matematica automatizada**: el modelo puede generar explicaciones paso a paso de problemas matematicos, adecuado para plataformas educativas que necesiten retroalimentacion detallada sin depender de APIs externas, gracias a su entrenamiento especifico en NuminaMath-CoT.
- **Generacion de datasets sinteticos de razonamiento matematico**: util para crear corpus de entrenamiento con cadenas de pensamiento verificables, aprovechando su capacidad de producir derivaciones intermedias y su licencia Apache 2.0 que permite uso comercial.
- **Evaluacion de pipelines de razonamiento**: al ser un modelo ultraligero (0,8B), sirve como baseline rapido para comparar tecnicas de prompting, cuantizacion o decodificacion en tareas de matematicas antes de escalar a modelos mayores.
- **Despliegue en entornos edge o sin GPU**: con cuantizaciones de 0,5-0,9 GB, puede ejecutarse en Raspberry Pi, portatiles sin GPU dedicada o contenedores con memoria limitada, permitiendo inferencia offline en aplicaciones de calculo educativo.
- **Preprocesamiento de problemas matematicos en pipelines de datos**: el modelo puede clasificar, normalizar o generar soluciones preliminares de problemas matematicos dentro de un pipeline mayor, reduciendo la carga de modelos mas grandes en etapas posteriores.
- **Asistente de estudio integrado en aplicaciones moviles**: su tamano reducido (Q4_K_M de 0,6 GB) permite embeberlo en apps moviles o de escritorio mediante llama.cpp u Ollama, ofreciendo asistencia matematica sin conexion a internet.
- **Prototipado rapido de aplicaciones de razonamiento**: gracias a su compatibilidad con endpoints y su formato GGUF, permite validar ideas de producto (chatbots de matematicas, correctores de ejercicios) en horas en lugar de dias, antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; anadir aproximadamente 0,2-0,5 GB adicionales para el contexto KV cache segun la longitud de contexto utilizada.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, etc.); tambien funciona en CPU pura.
- **Cabe en GPU de consumo**: si, en practicamente cualquier GPU de consumo de los ultimos 8 anos, e incluso en iGPU (Intel Iris Xe, AMD Radeon integrada) con cuantizaciones Q4 o inferiores.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers con PEFT, vLLM (si soporta la arquitectura Qwen3.5), TGI.
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada; en CPU moderna se espera decenas de tokens por segundo con Q4_K_M, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-SFT-NuminaMath (este) | 0,75B | no disponible | en | Apache 2.0 | GGUF, safetensors | Especializado en matematicas via SFT con NuminaMath-CoT |
| Qwen3.5-0.8B (base) | 0,75B | no disponible | multilingue | Apache 2.0 | safetensors | Modelo base sin ajuste matematico especifico |
| Qwen2.5-Math-1.5B | 1,5B | 4K (tipico) | en, zh | Apache 2.0 | safetensors, GGUF | Especializado en matematicas, mayor tamano |
| Llama-3.2-1B | 1,2B | 128K | multilingue | Llama 3.2 Community | safetensors, GGUF | Proposito general, no especializado en matematicas |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria (sub-2B); no se dispone de datos de rendimiento comparativo en benchmarks para este modelo concreto.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados en la informacion proporcionada; al entrenarse solo en ingles y en un corpus matematico, puede presentar sesgos linguisticos y de dominio.
- **Riesgo de alucinacion**: alto en dominios fuera de las matematicas; incluso en matematicas, un modelo de 0,8B puede producir derivaciones plausibles pero incorrectas, por lo que se recomienda verificacion automatica de resultados.
- **Limitaciones de contexto o idioma**: solo soporta ingles (language: en); no se documenta la longitud de contexto, lo que impide garantizar problemas de varias paginas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda revisar la licencia del modelo base Qwen3.5-0.8B y del dataset NuminaMath-CoT para confirmar compatibilidad.
- **Caveats para produccion**: el modelo es un ajuste fino con QLoRA sobre un modelo de 0,8B, por lo que su capacidad de razonamiento esta acotada; no se han publicado evaluaciones formales (benchmarks) que permitan estimar su calidad real frente a alternativas. Las cuantizaciones Q2_K y Q3_K_S (0,5 GB) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real. No hay cuantizaciones ponderadas/imatrix disponibles segun el autor.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-0.8B-SFT-NuminaMath-GGUF
- Modelo base (safetensors): https://huggingface.co/ermiaazarkhalili/Qwen3.5-0.8B-SFT-NuminaMath
- Modelo Qwen3.5-0.8B original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset AI-MO/NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-0.8B-SFT-NuminaMath-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
