# mzakersh/Darab-2B

## Resumen

Darab 2B es un ajuste fino (finetune) de pesos completos sobre google/gemma-2-2b-it, desarrollado por Neural Intelligence Labs (bajo el identificador mzakersh) como primer miembro de la familia NIL Parsi. El modelo responde preguntas en persa sobre tablas financieras y pasajes de informes economicos que se le suministran en el propio prompt; no esta disenado para recuperar conocimiento factual de sus pesos, sino para razonar sobre evidencia aportada en el contexto. Se entreno mediante una cadena de ajustes sucesivos: primero una etapa de escala sobre FinQA y despues una pasada completa sobre 12.621 conversaciones de Persian TAT-QA.

La relevancia del modelo es doble: por un lado, ataca un nicho poco cubierto como es el QA financiero en persa con razonamiento numerico sobre tablas; por otro, demuestra un flujo de entrenamiento reproducible en Apple Silicon con Unsloth Studio y backend MLX, exportando pesos en safetensors y BF16. Con 2.614.341.888 parametros y una ventana de contexto de entrenamiento de 1.024 tokens, es un modelo pequeno y ligero, pensado para investigacion y evaluacion mas que para produccion financiera directa.

La publicacion es reciente (diciembre de 2026) y acumula 29 descargas, sin likes. La model card es inusualmente transparente: incluye hiperparametros, curvas de perdida y una evaluacion comparativa contra el checkpoint padre de FinQA, con discusion explicita de los errores aritmeticos observados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), adaptado mediante full finetuning |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens en entrenamiento; el contexto nativo de Gemma 2 2B IT es mayor, pero el ajuste se realizo a 1.024 |
| Tipos de cuantizacion | no disponible (el autor publica pesos BF16 con tensores de normalizacion en FP32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | persa (fa) e ingles (en) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (BF16, con normalizacion en FP32); libreria mlx |
| Tamano del repositorio | 5,3 GB |
| Modelo base | google/gemma-2-2b-it |
| Dataset de entrenamiento | mzakersh/Persian-TAT-QA (12.621 conversaciones de entrenamiento) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 2 de 2B parametros, un transformer decoder-only con atencion por ventanas alternas y las innovaciones propias de la familia (normalizacion RMSNorm, activacion GeGLU, atencion con soft-capping). Sobre esa base se aplico un ajuste de pesos completos en BF16, sin LoRA ni adaptadores, ejecutado con Unsloth Studio sobre Apple Silicon usando el backend MLX.

El entrenamiento se realizo en dos etapas encadenadas: una primera pasada de escala sobre FinQA y una segunda sobre el conjunto Persian TAT-QA, con un unico epoch de 12.621 pasos. Los hiperparametros documentados son optimizador SGD, learning rate pico de 1e-4, decaimiento lineal con 100 pasos de warmup, weight decay de 0.001, batch size 1 sin acumulacion, contexto de 1.024 tokens y semilla 3407. La perdida se calculo unicamente sobre las completions del asistente. La validacion se hizo sobre 40 conversaciones de desarrollo separadas, evaluadas cada 250 pasos. La perdida de validacion paso de 0.8002 en el paso 250 a 0.2587 en el paso 12.621, con minimo de 0.2585 en el paso 12.000; el checkpoint publicado es el paso 12.621. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en persa e ingles, con plantilla de chat compatible con Gemma.
- Question answering sobre evidencia financiera aportada en el prompt (tablas y pasajes de informes).
- Razonamiento numerico basico: sumas, restas, promedios y comparaciones entre cifras del contexto.
- Extraccion de spans (respuestas literales del texto o tabla) y calculo aritmetico sobre operandos localizados.
- Respeto de unidades y escalas cuando se le indica explicitamente (millones, miles, etc.).
- Capacidad multilingue limitada al par persa-ingles; el material de evidencia suele estar en ingles y las preguntas en persa.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Extraccion de cifras de tablas financieras: dado un estado de resultados en el prompt, el modelo localiza la magnitud solicitada y la devuelve con su unidad, aprovechando el entrenamiento especifico sobre TAT-QA.
- Calculo de variaciones interanuales: preguntas del tipo "cuanto aumento el ingreso entre 2022 y 2023" se resuelven restando los operandos localizados, tarea en la que el modelo mejora respecto a su padre FinQA.
- Promedios y ratios simples sobre series del contexto: el modelo compone formulas como promedios de dos ejercicios, aunque con riesgo de error aritmetico (se documento un fallo de 50 unidades sobre 120.259).
- Asistencia a analistas persohablantes: resumir o responder preguntas sobre un informe en persa con evidencia en ingles, cubriendo el hueco de herramientas de QA financiero en ese idioma.
- Prototipado de pipelines de QA documental: al ser un modelo de 2B en safetensors, sirve como componente de bajo coste en pruebas de concepto de retrieval-augmented generation (RAG) sobre documentos financieros.
- Investigacion academica sobre QA numerico multilingue: el modelo y su dataset asociado permiten reproducir y comparar estrategias de ajuste (FinQA -> TAT-QA) en un idioma de bajos recursos.
- Evaluacion de flujos MLX en Apple Silicon: el ejemplo de codigo con mlx_lm permite validar despliegues locales en Mac sin GPU dedicada.

## Benchmarks y rendimiento

La model card solo publica una evaluacion sobre 40 prompts de desarrollo, con decodificacion greedy y limite de 128 tokens generados, comparando con el checkpoint padre de FinQA:

| Regla de puntuacion | FinQA padre | Darab 2B |
|---|---:|---:|
| Respuestas estrictas con unidades y escala requeridas | 5/40 | 18/40 |
| Respuestas correctas incluyendo unidades del contexto y parafrasis validas | 15/40 | 23/40 |
| Aciertos en preguntas aritmeticas | 6/20 | 7/20 |

Un revisor basado en modelo contabilizo 11 correcciones y 3 regresiones respecto al padre. La mejora se concentra en preguntas de extraccion de spans; la aritmetica apenas progresa (6/20 a 7/20). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 5,2 GB solo de pesos, mas overhead de activaciones y cache KV; con contexto de 1.024 tokens el consumo total ronda los 6-7 GB.
- En cuantizacion de 8 bits (si se genera) cabria en unos 3 GB; en 4 bits, en torno a 1,5-2 GB. El autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 8 GB o mas para BF16 (RTX 3060 Ti, RTX 4060, RTX 4070). Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y en Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: el autor documenta mlx_lm (MLX) para Apple Silicon. Al ser safetensors con arquitectura Gemma 2 estandar, es compatible con transformers, vLLM y TGI; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. El contexto corto (1.024 tokens) limita el coste por peticion, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darab 2B | 2,61 B | 1.024 (entrenamiento) | QA financiero persa sobre evidencia | Gemma Terms of Use | Hugging Face (29 descargas) |
| google/gemma-2-2b-it | 2,61 B | 8.192 (nativo) | Asistente generalista | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Asistente generalista multilingue | Apache 2.0 | Hugging Face, muy extendido |
| Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Asistente generalista multilingue | Llama 3.2 Community License | Hugging Face, muy extendido |

Frente a los generalistas, Darab 2B sacrifica contexto (1.024 tokens) y cobertura idiomatica a cambio de especializacion en QA financiero persa. Su licencia Gemma es mas restrictiva que Apache 2.0 y su comunidad es practicamente inexistente (0 likes, 29 descargas), lo que limita el soporte y la validacion independiente. No se dispone de comparaciones directas de rendimiento con estos modelos en la tarea especifica.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para responder sobre evidencia incluida en el prompt; no debe usarse para recuerdo factual autonomo.
- Riesgo elevado de error aritmetico: se documento un calculo con operandos y formula correctos pero resultado erroneo (120.209 frente a 120.259).
- Ventana de contexto de solo 1.024 tokens en entrenamiento, insuficiente para informes financieros extensos; requerira troceado o recuperacion previa.
- Evaluacion muy limitada: 40 ejemplos de desarrollo y un unico revisor basado en modelo; no hay validacion en documentos financieros independientes ni transferencia a OfficeQA.
- Idiomas restringidos a persa e ingles; no se garantiza comportamiento en castellano ni en otras lenguas.
- Sesgos no documentados: no se analiza el sesgo de los datos FinQA/TAT-QA ni de la traduccion al persa.
- Licencia Gemma Terms of Use con restricciones de la seccion 3.2 y politica de usos prohibidos; el uso comercial esta sujeto a dichos terminos y a la atribucion correspondiente.
- Los datasets de entrenamiento tienen licencias propias (FinQA y TAT-QA), lo que anade obligaciones de atribucion.
- El autor advierte explicitamente que las respuestas deben validarse de forma independiente antes de informar decisiones financieras.
- El modelo se publica para investigacion y evaluacion; no hay garantias de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/Darab-2B
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset Persian TAT-QA: https://huggingface.co/datasets/mzakersh/Persian-TAT-QA/tree/1db31950efc82f22db5d016bde4d014264214882
- Paper FinQA: https://aclanthology.org/2021.emnlp-main.300/
- Licencia del dataset FinQA: https://finqasite.github.io/about.html
- Paper TAT-QA: https://aclanthology.org/2021.acl-long.254/
- Licencia del modelo (LICENSE.md): https://huggingface.co/mzakersh/Darab-2B/blob/main/LICENSE.md
- Aviso legal (NOTICE): https://huggingface.co/mzakersh/Darab-2B/blob/main/NOTICE
- Politica de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited-use/
