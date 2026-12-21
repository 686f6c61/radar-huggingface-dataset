# Dsg2/LS4-55M-A6M-Instruct-Continued

## Resumen

LS4-55M-A6M-Instruct-Continued es un modelo de lenguaje de tipo MoE disperso (sparse MoE) con tan solo 55,19 millones de parametros totales y 6,28 millones activos, desarrollado por el usuario Dsg2. Se trata de la variante "Instruct-Continued" de la familia LS4, obtenida tras un ajuste fino adicional de instrucciones sobre aproximadamente 8.000 millones de tokens de datos de alta calidad, con una longitud de contexto extendida a 2048 tokens. Su arquitectura imita de forma reducida la forma general de un hipotetico "Qwen4 35B", combinando atencion con gate, mezcla de expertos y una tabla de n-gramas.

El modelo esta pensado para experimentacion en el ecosistema cudalm (herramienta propia del autor para benchmark, fine-tuning e inferencia tipo chat) y se distribuye con checkpoints en FP32, estado del optimizador y exportacion en safetensors para transformers con codigo personalizado. Su interes radica en explorar los limites de la eficiencia en modelos extremadamente pequenos: con solo 6M de parametros activos aspira a mantener coherencia en conversaciones multi-turno, lo que lo convierte en un caso de estudio sobre densidad de inteligencia y arquitecturas dispersas.

A pesar de su tamano minimo, el autor reporta resultados en tareas de sentido comun y conocimiento elemental (SciQ, OpenBookQA, PIQA, HellaSwag) que permiten compararlo con modelos densos de 10-300M de parametros. La licencia Apache 2.0 facilita su uso y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE + n-gramas (transformer con atencion y gate lateral) |
| Parametros totales | 55.185.184 (55,19M) |
| Parametros activos | 6.282.592 (6,28M) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (se menciona tabla de n-gramas en Q4; el checkpoint principal es FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (220,8 MB, FP32, custom code) y .bin propio de cudalm (141,1 MB) con estados de optimizador |

Otros datos de arquitectura: dimension oculta 96, 17 capas, 6 cabezas de atencion, 1 cabeza KV, FFN de 424, 16 expertos con top-k routing = 2, vocabulario de 16384 tokens. Parametros del backbone: 35.182.368; atencion gate: 156.672; n-gramas: 19.846.144. Optimizador: Muon 2D para matrices y AdamW para el resto.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo sparse MoE con 16 expertos y enrutamiento top-2, complementada con una tabla de n-gramas (19,8M de parametros, almacenada en Q4) y un mecanismo de atencion con gate lateral. El backbone concentra 35,18M de parametros y la dimension oculta es de solo 96, con 17 capas y 6 cabezas de atencion (una unica cabeza KV, lo que reduce drasticamente el coste de memoria en inferencia). El vocabulario es de 16384 tokens, con digitos individuales.

El entrenamiento se divide en dos fases. La Stage A (warmup y estable) utiliza aproximadamente 20.000 millones de tokens de una mezcla diversa: fineweb-edu (7,2B), Ultra-FineWeb (2,4B), Ultra-FineWeb-L3 en sus variantes qa y multi_style (4B y 2,6B), cosmopedia (0,6B + 0,2B), OpenMathInstruct-2 (1,5B), finemath-4plus (1B), tres datasets educativos de ajibawa-2023 (0,8B en total) y un corpus auto-generado de aritmetica de nivel escolar (0,9B). La Stage B (decay) emplea los splits de entrenamiento de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, OpenBookQA, SciQ, CommonsenseQA y WinoGrande. Sobre esa base se aplica un ajuste fino de instrucciones adicional con aproximadamente 8.000 millones de tokens y contexto de 2048, que da lugar a esta variante "Instruct-Continued". No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con coherencia conversacional multi-turno, segun el autor.
- Razonamiento basico y sentido comun elemental (evaluado en HellaSwag, PIQA, OpenBookQA, CommonsenseQA, SIQA, SWAG).
- Aritmetica de nivel escolar, reforzada mediante el corpus sintetico arithb y OpenMathInstruct-2.
- Conocimiento cientifico y educativo basico (SciQ, datasets de ajibawa-2023 y cosmopedia).
- Formato de chat con etiquetas de usuario y asistente (`<|user|>` / `<|assistant|>`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso explicito.
- No hay capacidades de vision, audio ni modo de pensamiento.
- Multilingue: solo ingles.

## Casos de uso

- Prototipado de chatbots ligeros en entornos con recursos muy limitados: con 6,28M de parametros activos y contexto de 2048 tokens, puede ejecutarse en CPU o GPUs integradas para validar pipelines conversacionales antes de escalar a modelos mayores.
- Investigacion sobre arquitecturas sparse MoE: su configuracion (16 expertos, top-2, 17 capas, dimension 96) permite estudiar el efecto del enrutamiento y la densidad de parametros en modelos de menos de 100M.
- Experimentos de fine-tuning con Muon/AdamW: el repositorio incluye el estado completo del optimizador (Adam, momentum de Muon, estado del optimizador de n-gramas y del gate), lo que facilita reproducir y continuar el entrenamiento en cudalm.
- Evaluacion comparativa de modelos pequenos: los benchmarks publicados (HellaSwag, ARC, PIQA, LAMBADA, ArithMark, SciQ, BLiMP) permiten usarlo como linea base en estudios de escalado y densidad de inteligencia.
- Generacion de texto educativo de nivel escolar: el entrenamiento con cosmopedia, finemath y datasets de ajibawa-2023 lo orienta a explicaciones sencillas y ejercicios basicos, aunque con calidad limitada.
- Demostraciones de inferencia en transformers con `trust_remote_code=True`: la exportacion en safetensors permite cargarlo directamente en pipelines de Hugging Face para pruebas rapidas.
- Banco de pruebas para tecnicas de cuantizacion: al ser un modelo de 55M en FP32 (220,8 MB), es adecuado para medir el impacto de cuantizaciones agresivas en calidad y latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor (precision normalizada excepto LAMBADA):

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Densidad de inteligencia |
|---|---|---|---|---|---|---|---|---|
| LS4-55M-A6M-Instruct-Continued (55,19M A6,28M) | 27,33 | 33,54 | 21,93 | 56,31 | 11,16 | 31,90 | 6,95 | 0,373 |
| LS4-55M-A6M-Base (55,19M A6,28M) | 27,29 | 39,31 | 21,84 | 57,18 | 9,04 | 35,50 | 9,30 | 0,499 |
| LS4-200M-A50M-Base (200M A50M) | 30,38 | 46,93 | 23,89 | 60,66 | 18,55 | 35,40 | 14,08 | 0,141 |
| LS3-300M-A18M-Base (298M A18M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS3-Micro-Dense-Base (9,89M) | 28,53 | 39,27 | 20,31 | 56,58 | 16,15 | 47,50 | 11,99 | 1,212 |

Tareas adicionales de modelo pequeno (precision normalizada; BLiMP sobre 67 paradigmas):

| Modelo | SciQ | OpenBookQA | CSQA | SIQA | SWAG | BLiMP |
|---|---|---|---|---|---|---|
| LS4-55M-A6M-Instruct-Continued | 55,00 | 25,20 | 25,39 | 39,82 | 37,18 | 70,21 |

Nota del autor: SciQ, OpenBookQA y CommonsenseQA tienen sus splits de entrenamiento en la mezcla de la Stage B; SIQA, SWAG y BLiMP no. II se deriva de la formula del Open SLM Leaderboard y la densidad de inteligencia se calcula como II / sqrt(parametros activos (M) * parametros totales (M)).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (el safetensors pesa 220,8 MB y el checkpoint .bin 141,1 MB); con cuantizacion a 8 o 4 bits cabe holgadamente en menos de 100 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU y en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en Raspberry Pi o telefonos moviles.
- Opciones de despliegue: transformers con `trust_remote_code=True` (exportacion safetensors); cudalm (herramienta propia del autor para benchmark, fine-tuning e inferencia tipo chat); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Con 6,28M de parametros activos y contexto de 2048, se espera una latencia muy baja en cualquier hardware, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LS4-55M-A6M-Instruct-Continued | 55,19M | 6,28M | 2048 | Apache-2.0 | Hugging Face (custom code) |
| LS4-55M-A6M-Base | 55,19M | 6,28M | no disponible | Apache-2.0 (misma familia) | Hugging Face |
| LS3-Micro-Dense-Base | 9,89M | 9,89M (denso) | no disponible | no disponible | Hugging Face |
| LS4-200M-A50M-Base | 200M | 50M | no disponible | no disponible | Hugging Face |

En rendimiento, el modelo instruct queda por debajo de su version base en la mayoria de benchmarks (HellaSwag 27,33 frente a 27,29, practicamente igual; ARC-E 33,54 frente a 39,31; ArithMark 31,90 frente a 35,50; II 6,95 frente a 9,30), lo que sugiere que el ajuste fino de instrucciones sacrifica algo de rendimiento en tareas de conocimiento a cambio de coherencia conversacional. Frente a LS3-Micro-Dense-Base (9,89M, densidad de inteligencia 1,212) el modelo tiene menor densidad pero mayor capacidad absoluta en varias tareas. No hay comparativas con modelos externos a la familia LS en la informacion disponible.

## Limitaciones y advertencias

- Tamano extremadamente reducido: con 6,28M de parametros activos, la calidad factual y la profundidad de razonamiento son muy limitadas; los ejemplos de la model card muestran respuestas incoherentes o sin sentido (por ejemplo, ante "Do you like pineapple on pizza?" responde con repeticiones sobre "pizza").
- Riesgo alto de alucinacion: el modelo no tiene capacidad de verificar hechos y su conocimiento del mundo es minimo.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- El ajuste fino de instrucciones degrada varios benchmarks respecto a la version base (ARC-E, ArithMark, LAMBADA, II).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no es adecuado para tareas que requieran esas capacidades.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Aunque la licencia es Apache-2.0, los datasets de entrenamiento tienen licencias variadas (ODC-By-1.0, CC-BY-4.0, Apache-2.0) y no se detalla el cumplimiento de atribucion en el modelo final.
- No apto para produccion en aplicaciones sensibles sin evaluacion adicional; su uso realista es experimental o educativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dsg2/LS4-55M-A6M-Instruct-Continued
- Repositorio cudalm: https://github.com/Dsg2/cudalm-c
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Datasets referenciados: HuggingFaceFW/fineweb-edu, openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, HuggingFaceTB/cosmopedia, nvidia/OpenMathInstruct-2, HuggingFaceTB/finemath, ajibawa-2023/Education-College-Students, ajibawa-2023/Education-High-School-Students, ajibawa-2023/Education-Young-Children (todos en Hugging Face)
- Datasets de evaluacion: allenai/ai2_arc, allenai/openbookqa, allenai/sciq, tau/commonsense_qa, allenai/winogrande, Rowan/hellaswag, ybisk.github.io (PIQA)
