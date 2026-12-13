# Dsg2/LS4-55M-A6M-Base-Instruct

## Resumen

LS4-55M-A6M-Base-Instruct es un modelo de lenguaje de tipo mezcla de expertos (MoE) disperso, extremadamente pequeno, desarrollado por Dsg2. Con 55,18 millones de parametros totales y solo 6,28 millones activos por token, se presenta como una demostracion de que una arquitectura MoE bien disenada puede producir conversacion multi-turno fluida con una huella computacional minima. Es la variante Instruct del checkpoint base LS4-55M-A6M-Base, obtenida mediante SFT sobre el modelo base.

La arquitectura combina un backbone transformer de 17 capas con atencion de 6 cabezas y 1 cabeza KV (GQA), 16 expertos con enrutamiento top-2, y una tabla de n-gramas de 19,8 millones de parametros que actua como componente adicional de modelado. La longitud de contexto es de 2048 tokens y el vocabulario de 16.384 tokens. El modelo esta entrenado exclusivamente en ingles sobre un mix de datos educativos, matematicos y de texto web filtrado.

Su relevancia es principalmente de investigacion: explora el limite inferior de escala para modelos conversacionales, con una "densidad de inteligencia" (metrica propia del autor) de 0,358, y demuestra que tecnicas como Muon, n-gram sidecars y MoE de grano fino son viables en modelos por debajo de 100M de parametros. No esta pensado para produccion general sino como banco de pruebas y modelo educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso + tabla de n-gramas (Q4) |
| Parametros totales | 55.185.184 (55,19M) |
| Parametros activos | 6.282.592 (6,28M) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Pesos en FP32 (export safetensors); n-gramas en Q4; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, custom code) y .bin propietario para cudalm |
| Dimension oculta | 96 |
| Capas | 17 |
| Cabezas de atencion | 6 (1 cabeza KV) |
| FFN | 424 |
| Expertos | 16 (top-2) |
| Vocabulario | 16.384 tokens |
| Optimizador | Muon 2D + AdamW |
| Parametros backbone | 35.182.368 |
| Parametros n-gram | 19.846.144 (Q4) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer MoE dispersa con 17 capas, dimension oculta de 96 y FFN de 424. Usa 16 expertos con enrutamiento top-2, de modo que solo 2 expertos se activan por token, lo que explica la diferencia entre parametros totales (55,19M) y activos (6,28M). La atencion emplea 6 cabezas de consulta y 1 cabeza KV (GQA), y se complementa con una compuerta de atencion (156.672 parametros) y una tabla de n-gramas de 19,8M parametros cuantizada a Q4 que actua como sidecar de modelado. El autor describe la forma como "thin, deep sparse MoE" que imita la forma general de Qwen4 35B.

El entrenamiento se divide en dos fases. La Stage A (warmup y estabilizacion) usa aproximadamente 21.000 millones de tokens de un mix que incluye fineweb-edu (7,2B), Ultra-FineWeb (2,4B), Ultra-FineWeb-L3 en sus variantes qa y multi_style (4B + 2,6B + 0,611B), cosmopedia (0,6B + 0,2B), OpenMathInstruct-2 (1,5B), finemath-4plus (1B), tres datasets educativos de ajibawa (0,3B + 0,3B + 0,2B) y 0,9B de aritmetica autogenerada. La Stage B (decay) se realiza sobre los splits de entrenamiento de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, OpenBookQA, SciQ, CommonsenseQA y Winogrande. El SFT Instruct se realiza sobre aproximadamente 2.500 millones de tokens con contexto extendido de 2048. El optimizador combina Muon 2D para matrices y AdamW para el resto, con estados de momentum Muon, tabla de n-gramas y compuerta de atencion guardados por separado.

## Capacidades

- Generacion de texto y conversacion multi-turno fluida en ingles, pese a su tamano reducido.
- Razonamiento aritmetico basico de nivel escolar, reforzado con 0,9B de tokens de aritmetica autogenerada y OpenMathInstruct-2.
- Conocimiento educativo y de cultura general limitada, derivado de los datasets educativos y de QA usados en el entrenamiento.
- Modelado de n-gramas como mecanismo auxiliar de prediccion, lo que mejora la coherencia local.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre escalado de MoE: el modelo sirve como banco de pruebas para estudiar el efecto del numero de expertos, top-k y dimension oculta en modelos por debajo de 100M de parametros, con un coste de entrenamiento e inferencia minimo.
- Experimentos de destilacion y curricula: su mix de entrenamiento por stages (A y B) y sus checkpoints FP32 con estado del optimizador permiten reproducir y modificar curriculos de datos para estudiar el olvido catastrofico y el decay.
- Fine-tuning educativo: con 55M de parametros totales y 6,28M activos, se puede afinar en una unica GPU consumer para tareas de generacion de preguntas y respuestas de nivel escolar, aprovechando los datasets educativos de ajibawa.
- Demos de conversacion en dispositivos de bajos recursos: su huella de 220,8 MB en FP32 permite desplegar un chatbot de ingles en CPU o en GPUs integradas, util para prototipos y entornos embebidos.
- Evaluacion de tecnicas de optimizacion: el uso de Muon, n-gram sidecars y compuertas de atencion lo convierte en un caso de estudio para comparar optimizadores y arquitecturas auxiliares en modelos pequenos.
- Generacion de texto corto y plantillas: puede usarse para tareas de continuacion de texto y generacion de respuestas breves en ingles donde no se requiera alta precision factual, como juguetes educativos o generadores de ejercicios simples.
- Benchmarking de herramientas: el repo incluye integracion con cudalm (`cudalm lmeval`) y con transformers, lo que facilita su uso como baseline en comparativas de modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor (accuracy normalizada salvo LAMBADA):

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Densidad de inteligencia |
|---|---|---|---|---|---|---|---|---|
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS3-Micro-Dense-Base (9,89M) | 28,53 | 39,27 | 20,31 | 56,58 | 16,15 | 47,50 | 11,99 | 1,212 |
| LS3-300M-A18M-Base (298M A18M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |
| LS4-200M-A50M-Base (200M A50M) | 30,38 | 46,93 | 23,89 | 60,66 | 18,55 | 35,40 | 14,08 | 0,141 |
| LS4-55M-A6M-Base (55,19M A6,28M) | 27,29 | 39,31 | 21,84 | 57,18 | 9,04 | 35,50 | 9,30 | 0,499 |
| LS4-55M-A6M-Base-Instruct (55,19M A6,28M) | 26,62 | 33,59 | 21,42 | 55,88 | 11,57 | 33,20 | 6,67 | 0,358 |

Tareas adicionales para modelos pequenos (accuracy normalizada; BLiMP sobre sus 67 paradigmas):

| Modelo | SciQ | OpenBookQA | CSQA | SIQA | SWAG | BLiMP |
|---|---|---|---|---|---|---|
| LS4-55M-A6M-Base-Instruct | 52,90 | 24,00 | 24,24 | 39,92 | 36,58 | 67,74 |

Nota: SciQ, OpenBookQA y CommonsenseQA tienen sus splits de entrenamiento en el mix de Stage B; SIQA, SWAG y BLiMP no. El SFT Instruct degrada ligeramente la mayoria de metricas respecto al base, salvo LAMBADA (11,57 frente a 9,04).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (220,8 MB de pesos); en la practica cabe en cualquier GPU con al menos 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) e incluso CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las GPU consumer con al menos 1-2 GB de VRAM, y en CPU mediante el binario cudalm compilado con `--cpu`.
- Opciones de despliegue: transformers con `trust_remote_code=True`, o la herramienta propietaria cudalm (compilada con `build.py`) para benchmark, fine-tuning y chat. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el uso de custom code.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | II | Densidad |
|---|---|---|---|---|---|---|
| LS4-55M-A6M-Base-Instruct | 55,19M | 6,28M | 2048 | Apache 2.0 | 6,67 | 0,358 |
| LS4-55M-A6M-Base | 55,19M | 6,28M | 2048 | Apache 2.0 | 9,30 | 0,499 |
| LS3-Micro-Dense-Base | 9,89M | 9,89M | no disponible | no disponible | 11,99 | 1,212 |
| LS4-200M-A50M-Base | 200M | 50M | no disponible | no disponible | 14,08 | 0,141 |
| LS3-300M-A18M-Base | 298M | 18M | no disponible | no disponible | 14,53 | 0,198 |

Dentro de la propia familia LS, el modelo Instruct presenta la menor densidad de inteligencia (0,358) y el menor indice II (6,67) de los modelos comparados, por debajo de su version base (9,30). El modelo denso LS3-Micro-Dense-Base, con solo 9,89M de parametros, obtiene una densidad de 1,212, muy superior, aunque con menor indice II absoluto. No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo elevado de alucinacion: con 6,28M de parametros activos y un vocabulario de 16.384 tokens, su conocimiento factual es muy limitado y puede generar afirmaciones incorrectas con fluidez.
- Contexto corto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- El SFT Instruct degrada el rendimiento en la mayoria de benchmarks respecto al modelo base (HellaSwag, ARC-E, ARC-C, PIQA, ArithMark, II), lo que sugiere un posible sobreajuste al formato conversacional.
- Requiere `trust_remote_code=True` y codigo personalizado; no es compatible con los runners estandar de inferencia sin adaptacion.
- El checkpoint FP32 incluye estados del optimizador (Adam, Muon, n-gramas, compuerta de atencion) que suman cientos de MB adicionales; el repo completo ocupa 0,6 GB.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no es adecuada para produccion en tareas que requieran precision factual.
- No dispone de tool calling, agentes, vision ni modo thinking; cualquier caso de uso que los requiera debe descartarse.
- El modelo se publico con 0 descargas y 0 likes en Hugging Face, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dsg2/LS4-55M-A6M-Base-Instruct
- Repositorio cudalm: https://github.com/Dsg2/cudalm-c
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
