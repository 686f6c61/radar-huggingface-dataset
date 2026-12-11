# Dsg2/LS3-300M-A18M-Base

## Resumen

LS3-300M-A18M-Base es un modelo de lenguaje de tipo Mixture of Experts (MoE) ultraesparcido desarrollado por Dsg2, que forma parte de la familia LS. Con aproximadamente 298 millones de parametros totales y solo unos 18 millones activos por token (un 6 % del total), emplea un enrutamiento top-3 sobre 32 expertos. La arquitectura combina un backbone transformer con un modulo de n-gramas cuantizado en Q4, lo que constituye su rasgo mas distintivo frente a modelos densos de tamano similar.

El modelo se presenta como la variante Base, es decir, con el preentrenamiento completado, y se distribuye junto con el checkpoint en FP32 y el estado del optimizador (AdamW, Muon y estados auxiliares del optimizador de n-gramas). Esto lo hace especialmente util para quien quiera continuar el entrenamiento o el ajuste fino, no solo para inferencia. El contexto es de 2048 tokens y el vocabulario es notablemente reducido (4096 tokens).

Su relevancia radica en la relacion entre capacidad y coste computacional: al activar solo 18 millones de parametros por token, el coste de inferencia se aproxima al de un modelo mucho mas pequeno, mientras que sus resultados en benchmarks de sentido comun (HellaSwag 30,31, ARC-E 44,28, PIQA 60,39) superan a otros miembros de la familia LS. La licencia Apache-2.0 facilita su uso comercial y su experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE + n-gramas (transformer con enrutamiento top-3) |
| Parametros totales | 298.217.120 |
| Parametros activos | 18.102.048 |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | N-gramas en Q4; checkpoint en FP32 (no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario (.bin) con estados de optimizador (.opt, .opt.mu, .opt.ng, .opt.t1); no se ofrece safetensors ni GGUF |
| Dimension oculta | 160 |
| Capas | 24 |
| Cabezas de atencion | 5 |
| Cabezas KV | 1 |
| FFN | 440 |
| Expertos | 32 |
| Top-k routing | 3 |
| Vocabulario | 4096 (digitos singulares) |
| Optimizador | Muon 2D, AdamW para el resto |
| Parametros backbone | 164.462.240 |
| Attention gate | 614.400 |
| N-gramas | 133.140.480 (Q4) |
| Tamano del repo | 2,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE esparcido con 24 capas, dimension oculta de 160, 5 cabezas de atencion y una sola cabeza KV (atencion multi-query). El componente MoE consta de 32 expertos con enrutamiento top-3, lo que da lugar a los 18 millones de parametros activos. A esto se suma un modulo de n-gramas de 133 millones de parametros almacenados en Q4, que actua como una memoria estadistica de secuencias y contribuye de forma significativa al total de parametros. El vocabulario de solo 4096 tokens, con digitos tratados de forma singular, reduce el coste de la capa de embedding y de salida.

El entrenamiento se dividio en dos fases. La fase A (estable) duro 365.004 pasos, con 14,951 mil millones de tokens, tasa de aprendizaje constante de 1,05e-3 tras 1000 pasos de warmup, y una duracion de 104 horas a 44,5 tokens por segundo. La fase B (cooldown) sumo 97.405 pasos y 3,990 mil millones de tokens, con decaimiento de la tasa de aprendizaje hasta 2,1e-5, en 25 horas a 44,5k tokens por segundo. En total, unos 18,94 mil millones de tokens. Los datos combinan corpus web educativos (fineweb-edu, Ultra-FineWeb y Ultra-FineWeb-L3), datos sinteticos de cosmopedia, matematicas (OpenMathInstruct-2, finemath), material educativo de distintos niveles y aritmetica generada automaticamente, mas una fase final de decaimiento sobre conjuntos de entrenamiento de benchmarks de sentido comun (HellaSwag, ARC, PIQA, OpenBookQA, SciQ, CommonsenseQA, Winogrande). No se documenta RLHF ni DPO; es un modelo exclusivamente preentrenado.

## Capacidades

- Generacion de texto en ingles a partir de preentrenamiento, sin ajuste por instrucciones.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple (evaluado en HellaSwag, ARC, PIQA).
- Aritmetica de nivel escolar, reforzada con un corpus propio de 0,9 mil millones de tokens.
- Razonamiento matematico de mayor nivel gracias a OpenMathInstruct-2 y finemath.
- Conocimiento educativo y academico procedente de los corpus de ajibawa y cosmopedia.
- Capacidad de continuar el preentrenamiento o el ajuste fino, al incluirse el estado completo del optimizador.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Multilingue: no disponible; la model card declara unicamente ingles.

## Casos de uso

- Investigacion sobre MoE ultraesparcidos: el modelo sirve como banco de pruebas para estudiar el equilibrio entre parametros totales y activos, y el efecto del enrutamiento top-3 sobre 32 expertos en tareas de lenguaje.
- Continuacion de preentrenamiento: al incluir los estados de AdamW, Muon y del optimizador de n-gramas, es posible reanudar el entrenamiento en un dominio concreto (por ejemplo, codigo o textos tecnicos) sin partir de cero.
- Ajuste fino supervisado para tareas acotadas: con 18 millones de parametros activos, el coste de un SFT sobre clasificacion de texto, extraccion de entidades o respuesta a preguntas cerradas es bajo en una sola GPU.
- Educacion y tutoria automatizada: el corpus de entrenamiento incluye material de secundaria, universidad y primaria, lo que lo hace adecuado para generar explicaciones y ejercicios de nivel escolar en ingles.
- Generacion de problemas aritmeticos y su solucion: el corpus arithb y OpenMathInstruct-2 permiten usarlo como generador de ejercicios con solucion para plataformas educativas.
- Experimentos de destilacion y comparacion de arquitecturas: su tamano reducido y su licencia permisiva lo convierten en una referencia para comparar modelos densos pequenos frente a MoE esparcidos.
- Prototipado de bajo coste en entornos con recursos limitados: la inferencia activa solo 18 millones de parametros, por lo que puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision normalizada salvo LAMBADA):

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Densidad de inteligencia |
|---|---|---|---|---|---|---|---|---|
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS-Micro-Base (11,49M) | 27,41 | 34,72 | 21,93 | 54,84 | 11,06 | 35,50 | 7,24 | 0,909 |
| LS3-Micro-Base (9,97M) | 27,31 | 34,76 | 23,29 | 57,34 | 12,87 | 38,90 | 9,64 | 1,290 |
| LS3-Micro-Dense-Base (9,89M) | 28,53 | 39,27 | 20,31 | 56,58 | 16,15 | 47,50 | 11,99 | 1,212 |
| LS3-300M-A18M-Base (298M A18M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |

La metrica II procede de la formula del Open SLM Leaderboard y la densidad de inteligencia se calcula como II dividido por la raiz cuadrada del producto de parametros activos y totales. El autor senala que un decaimiento largo en la fase B elevo la II de 7,46 a 14,53. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP32 ocupa unos 627 MB para los pesos; el estado del optimizador anade aproximadamente 2,3 GB adicionales, necesarios solo si se reanuda el entrenamiento. Para inferencia en FP32 bastan alrededor de 1,5-2 GB de VRAM incluyendo activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para ajuste fino con el optimizador completo se recomienda al menos 16-24 GB (RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU para inferencia a baja velocidad.
- Opciones de despliegue: el autor menciona "tinylm chat" y la herramienta de benchmark integrada en Cudalm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato binario propietario complica su uso con esos runners sin conversion previa.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento se registraron 44,5 tokens por segundo en la fase A (probablemente por dispositivo) y 44,5k tokens por segundo en la fase B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | HellaSwag | ARC-E | PIQA | Licencia |
|---|---|---|---|---|---|---|---|
| LS3-300M-A18M-Base | 298M | 18M | 2048 | 30,31 | 44,28 | 60,39 | Apache-2.0 |
| LS2.5-108M-A17M-Base | 108M (aprox.) | 17M | no disponible | 28,24 | 36,66 | 57,40 | no disponible |
| LS3-Micro-Dense-Base | 9,89M | denso | no disponible | 28,53 | 39,27 | 56,58 | no disponible |
| LS3-Micro-Base | 9,97M | no disponible | no disponible | 27,31 | 34,76 | 57,34 | no disponible |

La comparacion con modelos de otras familias (por ejemplo, SmolLM, Qwen2.5-0.5B o TinyLlama) no esta disponible en la informacion proporcionada, y las diferencias de tokenizador y datos harian la comparacion directa poco fiable sin una evaluacion homogenea.

## Limitaciones y advertencias

- Es un modelo exclusivamente preentrenado (Base): no sigue instrucciones ni mantiene conversaciones de forma fiable sin un ajuste fino previo.
- Ventana de contexto muy corta (2048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Vocabulario de solo 4096 tokens, lo que penaliza la eficiencia en texto con caracteres poco frecuentes y limita la representacion multilingue.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, propio de un modelo de este tamano sin alineamiento.
- Sesgos heredados de los corpus web y educativos utilizados (fineweb-edu, Ultra-FineWeb, cosmopedia), no mitigados mediante RLHF o DPO.
- El formato de pesos es binario propietario, no estandar (safetensors/GGUF), lo que dificulta la integracion con el ecosistema habitual de inferencia.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de seguridad; su uso en produccion requiere validacion propia.
- El estado del optimizador incluido esta pensado para reanudar el entrenamiento; su manejo incorrecto puede corromper el checkpoint.
- No se documentan resultados en benchmarks estandar de razonamiento (MMLU) ni de codigo (HumanEval), por lo que su calidad en esas areas es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dsg2/LS3-300M-A18M-Base
- Open SLM Leaderboard (formula de la metrica II): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset openbmb/Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset ajibawa-2023/Education-College-Students: https://huggingface.co/datasets/ajibawa-2023/Education-College-Students
- Dataset ajibawa-2023/Education-High-School-Students: https://huggingface.co/datasets/ajibawa-2023/Education-High-School-Students
- Dataset ajibawa-2023/Education-Young-Children: https://huggingface.co/datasets/ajibawa-2023/Education-Young-Children
