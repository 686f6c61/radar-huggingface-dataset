# Dsg2/LS4-55M-A6M-Base-Instruct

## Resumen

LS4-55M-A6M-Base-Instruct es la variante instruct (SFT sobre el checkpoint base) de LS4-55M-A6M, un modelo de lenguaje de 55,19 millones de parametros totales y 6,28 millones activos desarrollado por Dsg2. Se trata de un transformer disperso de tipo MoE (mixture of experts) con 17 capas, dimension oculta de 96, 16 expertos con enrutamiento top-2 y una tabla de n-gramas integrada en la arquitectura, disenado como una reproduccion a escala reducida de la forma general de Qwen4 35B.

El modelo fue ajustado en instrucciones sobre aproximadamente 2.500 millones de tokens con una longitud de contexto extendida de 2048 tokens, partiendo de un entrenamiento base que combino corpus educativos y matematicos como FineWeb-Edu, Ultra-FineWeb, Cosmopedia, OpenMathInstruct-2 y FineMath. Su relevancia radica en que, con solo 6 millones de parametros activos, el autor reporta conversacion multiturno fluida y coherente, lo que lo convierte en un caso de estudio interesante sobre densidad de inteligencia y eficiencia computacional en modelos pequenos.

La distribucion incluye pesos en FP32 para transformers (safetensors, 220,8 MB) y el checkpoint FP32 completo con estado de optimizador (AdamW y momentum Muon) para uso con la herramienta cudalm del autor. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE + n-gramas (transformer disperso con tabla de n-gramas) |
| Parametros totales | 55.185.184 (55,19M) |
| Parametros activos | 6.282.592 (6,28M) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q4 para la tabla de n-gramas (19.846.144 parametros); pesos FP32 en el export de transformers |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 220,8 MB), .bin propio de cudalm (141,1 MB), estados de optimizador (.opt, .opt.mu, .opt.ng, .opt.t1) |

Detalles adicionales de arquitectura reportados por el autor:

| Componente | Valor |
|---|---|
| Hidden dim | 96 |
| Capas | 17 |
| Cabezas de atencion | 6 |
| Cabezas KV | 1 |
| FFN | 424 |
| Expertos | 16 |
| Top-k routing | 2 |
| Vocabulario | 16384 (single digits) |
| Optimizador | Muon 2D, AdamW para el resto |
| Parametros backbone | 35.182.368 |
| Attention gate | 156.672 |
| N-gramas | 19.846.144 (Q4) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer disperso con mezcla de expertos: 17 capas, dimension oculta de 96, 6 cabezas de atencion con una unica cabeza KV (GQA extremo), FFN de 424 y 16 expertos con enrutamiento top-2. Ademas del backbone (35,18M parametros) incorpora un attention gate de 156.672 parametros y una tabla de n-gramas de 19,85M parametros cuantizada en Q4, lo que explica la diferencia entre parametros totales y activos. El vocabulario es de 16.384 tokens con digitos individuales.

El entrenamiento base se dividio en dos fases. La Stage A (warmup y estable) uso aproximadamente 21.000 millones de tokens de corpus como FineWeb-Edu (7,2B), Ultra-FineWeb (2,4B), Ultra-FineWeb-L3 en sus variantes qa y multi_style (4B y 2,6B), Cosmopedia (0,6B y 0,2B adicionales), OpenMathInstruct-2 (1,5B), FineMath (1B), tres datasets educativos de ajibawa-2023 (0,8B en total) y un corpus aritmetico autogenerado de 0,9B. La Stage B (decay) se realizo sobre los splits de entrenamiento de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, OpenBookQA, SciQ, CommonsenseQA y WinoGrande. El ajuste instruct se hizo sobre aproximadamente 2,5B tokens con contexto extendido a 2048. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con conversacion multiturno, segun el autor con fluidez y coherencia sorprendentes para 6M de parametros activos.
- Razonamiento basico y aritmetica de nivel escolar, reforzado por el corpus arithb autogenerado y OpenMathInstruct-2.
- Conocimiento educativo y de sentido comun, con datos de Cosmopedia, SciQ, OpenBookQA y CommonsenseQA en el entrenamiento.
- Capacidad de ajuste fino adicional: se distribuyen checkpoints FP32 con estado de optimizador (AdamW y Muon) para continuar el entrenamiento o hacer SFT.
- No se reporta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Experimentacion academica con MoE de escala minima: util para estudiar enrutamiento top-2, densidad de inteligencia y el efecto de tablas de n-gramas en modelos por debajo de 100M de parametros, con entrenamiento reproducible mediante cudalm.
- Educacion y tutoria basica en ingles: el modelo se entreno con corpus escolares (ajibawa-2023 Education, Cosmopedia, SciQ) y puede generar explicaciones sencillas de nivel primaria y secundaria en un entorno de pruebas.
- Generacion de texto en dispositivos con recursos muy limitados: con 6,28M de parametros activos y pesos de 141,1 MB en formato cudalm, cabe en CPU o en GPUs de gama baja para prototipos de generacion de texto.
- Base para SFT y ajuste fino propio: los estados de optimizador incluidos permiten continuar el entrenamiento con Muon/AdamW sin reiniciar desde cero, algo poco habitual en modelos de este tamano.
- Evaluacion comparativa de eficiencia: sirve como referencia en benchmarks de modelos pequenos (HellaSwag, ARC, PIQA, BLiMP) para medir densidad de inteligencia frente a modelos densos de tamano similar.
- Investigacion sobre cuantizacion de componentes auxiliares: la tabla de n-gramas en Q4 permite estudiar el impacto de cuantizar partes no-backbone de la arquitectura en la calidad final.

## Benchmarks y rendimiento

Resultados reportados por el autor (accuracy normalizada excepto LAMBADA):

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Intelligence Density |
|---|---|---|---|---|---|---|---|---|
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS3-Micro-Dense-Base (9,89M) | 28,53 | 39,27 | 20,31 | 56,58 | 16,15 | 47,50 | 11,99 | 1,212 |
| LS3-300M-A18M-Base (298M A18M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |
| LS4-200M-A50M-Base (200M A50M) | 30,38 | 46,93 | 23,89 | 60,66 | 18,55 | 35,40 | 14,08 | 0,141 |
| LS4-55M-A6M-Base (55,19M A6,28M) | 27,29 | 39,31 | 21,84 | 57,18 | 9,04 | 35,50 | 9,30 | 0,499 |
| LS4-55M-A6M-Instruct (55,19M A6,28M) | 26,62 | 33,59 | 21,42 | 55,88 | 11,57 | 33,20 | 6,67 | 0,358 |

Tareas adicionales de modelo pequeno (accuracy normalizada; BLiMP sobre sus 67 paradigmas):

| Modelo | SciQ | OpenBookQA | CSQA | SIQA | SWAG | BLiMP |
|---|---|---|---|---|---|---|
| LS4-55M-A6M-Instruct (55,19M A6,28M) | 52,90 | 24,00 | 24,24 | 39,92 | 36,58 | 67,74 |

Notas del autor: SciQ, OpenBookQA y CommonsenseQA tienen sus splits de entrenamiento en la mezcla de Stage B; SIQA, SWAG y BLiMP no. II se deriva de la formula del Open SLM Leaderboard y la densidad de inteligencia se calcula como II / sqrt(Active params (M) * Total params (M)). Los resultados son reproducibles con la herramienta bench integrada en cudalm.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos safetensors FP32 ocupan 220,8 MB, por lo que la inferencia cabe en cualquier GPU con mas de ~1 GB de VRAM libre; en el formato cudalm (.bin de 141,1 MB) el requisito es aun menor.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible; por tamano, el modelo puede ejecutarse en GPUs consumer muy basicas (por ejemplo GTX 1650, RTX 3050) o incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen, dado que los parametros activos son 6,28M y el checkpoint completo pesa unos 141 MB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (export FP32 en safetensors); cudalm (compilacion con `build.py` o `build.py --cpu`) para benchmark, fine-tuning y chat con `cudalm run` y `cudalm lmeval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento (II) |
|---|---|---|---|---|---|
| LS4-55M-A6M-Instruct | 55,19M | 6,28M | 2048 | Apache 2.0 | 6,67 |
| LS4-55M-A6M-Base | 55,19M | 6,28M | no disponible | Apache 2.0 | 9,30 |
| LS3-Micro-Dense-Base | 9,89M | 9,89M | no disponible | no disponible | 11,99 |
| LS2.5-108M-A17M-Base | 108M | 17M | no disponible | no disponible | 9,89 |
| LS3-300M-A18M-Base | 298M | 18M | no disponible | no disponible | 14,53 |

Los modelos comparables disponibles son todos de la misma familia LS del autor (Dsg2); no se dispone de datos de modelos externos de tamano similar en la informacion proporcionada. El instruct rinde por debajo del base en todos los benchmarks reportados, un patron habitual tras el SFT, pero conserva la mayor densidad de inteligencia entre los modelos LS4 de su escala (0,358 frente a 0,141 del LS4-200M-A50M-Base).

## Limitaciones y advertencias

- Riesgo de alucinacion alto: con 6,28M de parametros activos y un vocabulario de 16.384 tokens, el conocimiento factual es muy limitado; no debe usarse para tareas que requieran precision factual sin verificacion.
- Solo ingles: el modelo no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias variadas (ODC-By-1.0, CC-BY-4.0, Apache-2.0) que conviene revisar si se redistribuye el modelo.
- El SFT degrada los benchmarks respecto al base (por ejemplo, ARC-E cae de 39,31 a 33,59 y II de 9,30 a 6,67), por lo que el base puede ser preferible para tareas de evaluacion pura.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo personalizado del autor; auditar antes de usar en produccion.
- El ecosistema de despliegue es reducido: la herramienta principal (cudalm) es propia del autor y no hay soporte documentado en vLLM, llama.cpp u Ollama.
- No se reporta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines automatizados complejos.
- El modelo tiene muy pocas descargas (90) y likes (2) en el Hub, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Dsg2/LS4-55M-A6M-Base-Instruct
- Repositorio cudalm: https://github.com/Dsg2/cudalm-c
- Open SLM Leaderboard (formula de II): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/openbmb/Ultra-FineWeb, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/HuggingFaceTB/finemath
- PIQA (origen de datos): https://github.com/ybisk/ybisk.github.io
