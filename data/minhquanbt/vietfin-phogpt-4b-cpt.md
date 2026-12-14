# minhquanbt/VietFin-PhoGPT-4B-CPT

## Resumen

VietFin-PhoGPT-4B-CPT es un modelo de lenguaje causal en vietnamita desarrollado por el usuario minhquanbt, inicializado a partir de `vinai/PhoGPT-4B` de VinAI y sometido a preentrenamiento continuado (continued pretraining, CPT) sobre un corpus congelado de informes financieros anuales vietnamitas. El objetivo de investigacion es estudiar el compromiso entre especializacion en dominio financiero y retencion de capacidades generales del vietnamita a medida que aumenta el presupuesto de tokens de CPT.

El modelo conserva la arquitectura MPT del base (aproximadamente 3,69B de parametros, vocabulario de 20.480 tokens, contexto maximo de 8.192 tokens y mecanismo posicional ALiBi) y el tokenizador original de PhoGPT. El proyecto sigue una trayectoria de entrenamiento unica y continua con hitos a 25M, 100M, 250M, 500M y un epoch completo empaquetado (~640,6M tokens); en el momento de la ultima actualizacion se habian alcanzado 100M tokens de CPT.

Su relevancia radica en que documenta de forma reproducible el proceso de adaptacion de dominio sobre un modelo base vietnamita, con corpus auditado, splits disjuntos por empresa y un plan de evaluacion que mide tanto la especializacion financiera como la degradacion en vietnamita general. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPT causal language model (transformer causal con ALiBi) |
| Parametros totales | ~3,69B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (maximo del base); entrenamiento CPT con secuencia de 2.048 tokens |
| Tipos de cuantizacion | no disponible (entrenado en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other |
| Formato de pesos | no disponible (checkpoints en `model_state.pt` y `resume_latest.pt`; el repo de 237,3 GB sugiere pesos en formato PyTorch, no se confirma safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `vinai/PhoGPT-4B`, un transformer causal de tipo MPT con ~3,69B de parametros, vocabulario de 20.480 tokens, contexto maximo de 8.192 tokens y posicionamiento mediante ALiBi. Durante el CPT se mantiene el tokenizador original de PhoGPT y se entrena en precision BF16 con secuencia de 2.048 tokens, micro-batch de 1, acumulacion de gradientes de 8 (16.384 tokens efectivos por actualizacion), optimizador AdamW con learning rate maximo de 1e-5 y minimo de 1e-6, warmup del 2%, decaimiento coseno, weight decay de 0,1, beta1 0,9, beta2 0,95, epsilon 1e-8 y clipping de gradiente de 1,0. Un epoch completo empaquetado equivale a unas 39.097 actualizaciones del optimizador.

El corpus de CPT proviene del conjunto TiniX OCR Annual Financial Statements de informes financieros anuales vietnamitas, auditado por calidad de OCR, deduplicado de forma exacta, dividido a nivel de empresa/ticker y filtrado contra las empresas presentes en ViFinQA. Las estadisticas del corpus congelado son: train con 1.110 empresas, 12.904 informes y 640.542.917 tokens PhoGPT; validacion con 141 empresas, 1.663 informes y 80.055.381 tokens; test con 140 empresas, 1.633 informes y 80.052.667 tokens. Ademas se excluyen 100 tickers de ViFinQA y 1.990 informes reservados para evaluacion downstream de QA financiero. Los documentos se concatenan de forma determinista en un unico flujo causal con un token EOS entre documentos (640.555.821 tokens de flujo, 312.771 secuencias completas de 2.048 tokens, cola descartada de 813 tokens, almacenamiento en `uint16`). Los marcadores de pagina OCR del tipo `===== PAGE N =====` se mantienen en la representacion de entrenamiento.

## Capacidades

- Generacion de texto en vietnamita con modelado causal estandar.
- Especializacion en lenguaje financiero vietnamita: vocabulario, estructuras y terminologia de informes financieros anuales.
- Modelado de lenguaje de dominio: reduccion de perplejidad sobre informes financieros de validacion.
- Capacidad base de continuacion de texto y few-shot prompting heredada de PhoGPT-4B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Capacidades multilingues limitadas al vietnamita segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre adaptacion de dominio: el modelo sirve como punto de comparacion en estudios que miden la curva especializacion-retencion a lo largo de los hitos de CPT (0M, 25M, 100M, 250M, 500M, epoch completo), usando los checkpoints intermedios para analizar el olvido catastrofico en vietnamita general.
- Modelado de lenguaje financiero en vietnamita: calculo de perplejidad y NLL sobre informes financieros anuales de validacion para evaluar la calidad del ajuste de dominio antes de construir tareas downstream.
- Base para fine-tuning en QA financiero: al estar entrenado sobre el mismo dominio que ViFinQA (con los tickers de ViFinQA excluidos del CPT), es un punto de partida para ajuste supervisado en preguntas y respuestas sobre estados financieros.
- Extraccion de informacion de informes anuales: el modelo ha visto estructuras de estados financieros, notas y marcadores de pagina OCR, por lo que puede emplearse como base para tareas de resumen o extraccion de campos tras un fine-tuning especifico.
- Clasificacion y etiquetado de documentos financieros: como encoder-decoder causal preentrenado en el dominio, puede adaptarse mediante fine-tuning para clasificar tipos de informe, secciones o empresas.
- Generacion asistida de borradores financieros: en un entorno de investigacion, puede generar continuaciones de texto financiero para validar cualitativamente la adaptacion al dominio antes de pasar a evaluaciones cuantitativas.
- Estudio de tecnicas de CPT: la configuracion documentada (flujo empaquetado, resume checkpoint con estado de AdamW, RNG y huella del flujo) permite reproducir experimentos de preentrenamiento continuado en otros dominios.

## Benchmarks y rendimiento

Evaluacion preliminar de sanity check sobre 8 informes financieros de validacion retenidos, con el mismo evaluador para el base y el checkpoint de 25M:

| Modelo | Mean NLL | Perplexity |
|---|---:|---:|
| PhoGPT-4B Base | 1,369657 | 3,934002 |
| VietFin 25M CPT | 1,124631 | 3,079081 |

Esto supone una reduccion del 21,73% en perplejidad sobre ese subconjunto minimo de validacion tras 25M tokens de CPT. El autor indica explicitamente que es solo una comprobacion de sanidad del entrenamiento y no un resultado final de benchmark. No hay resultados publicados de MMLU, HumanEval, GSM8K ni ViFinQA en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (~3,69B parametros), en BF16 requeriria del orden de 7-8 GB solo de pesos, y en cuantizacion de 8 bits o 4 bits aproximadamente 4 GB o 2-3 GB respectivamente; estos calculos son estimaciones genericas, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta con suficiente VRAM, pero el autor no publica requisitos.
- Cabe en consumer GPU: no confirmado por el autor; probablemente si en tarjetas con 8 GB o mas en cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: el modelo usa la libreria `transformers` y la arquitectura MPT de PhoGPT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| VietFin-PhoGPT-4B-CPT | ~3,69B | 8.192 | Financiero vietnamita (CPT) | other | Hugging Face, 0 descargas, 0 likes |
| vinai/PhoGPT-4B | ~3,69B | 8.192 | General vietnamita | no disponible en esta ficha | Modelo base publico de VinAI |
| Otros modelos vietnamitas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con su modelo base `vinai/PhoGPT-4B`: misma arquitectura y tamano, pero el CPT reduce la perplejidad en el subconjunto financiero de validacion (3,079 frente a 3,934 tras 25M tokens). No se dispone de datos de benchmarks que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Es un proyecto de investigacion en curso: en la ultima actualizacion solo se habian alcanzado 100M tokens de CPT de un epoch completo de ~640,6M, por lo que los checkpoints publicados no representan el estado final.
- El unico resultado cuantitativo es un sanity check sobre 8 informes de validacion; no hay evaluacion completa de validacion, test, retencion de vietnamita general ni ViFinQA.
- Riesgo de olvido catastrofico: el objetivo del proyecto es precisamente medir la degradacion de capacidades generales del vietnamita, que puede ser significativa conforme aumenta el CPT; no hay datos publicados sobre el grado de degradacion.
- Sesgos de dominio: el corpus son informes financieros anuales vietnamitas, con posible sesgo hacia empresas cotizadas y estilos de informe concretos; el modelo puede rendir peor fuera de ese dominio.
- Riesgo de alucinacion: como modelo causal base sin alineamiento documentado (no se menciona RLHF ni DPO), no es adecuado para uso directo en produccion sin fine-tuning y validacion.
- Restricciones de licencia: la licencia es "other" y no se detallan sus terminos en la informacion disponible; es necesario consultar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El corpus mantiene marcadores de pagina OCR (`===== PAGE N =====`) en la representacion de entrenamiento, lo que puede aparecer en las generaciones.
- El repositorio ocupa 237,3 GB, lo que incluye checkpoints de entrenamiento y estado del optimizador; no es un paquete ligero de inferencia.
- El modelo solo soporta vietnamita segun los metadatos; no hay evaluacion multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/minhquanbt/VietFin-PhoGPT-4B-CPT
- Modelo base: https://huggingface.co/vinai/PhoGPT-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
