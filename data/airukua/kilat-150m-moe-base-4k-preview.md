# AiRukua/kilat-150m-moe-base-4k-preview

## Resumen

Kilat 150M MoE Base 4K Preview es un checkpoint de mid-training de un modelo de lenguaje de tipo base desarrollado por AiRukua, construido sobre la arquitectura propietaria Kilat v2.0 Macro-Synergy. Combina tres innovaciones tecnicas: atencion con decaimiento exponencial global, atencion latente multi-cabeza (MLA) y mezcla de expertos al estilo DeepSeekMoE. Con 154,6 millones de parametros totales y unos 66,5 millones activos por token, el modelo parte del checkpoint previo de 100B tokens de FineWeb-Edu y se extiende con 10,49B tokens adicionales de ciencia, matematicas, codigo y corpus en indonesio.

El modelo amplia su ventana de contexto de 2.048 a 4.096 tokens y expande el vocabulario de 50.257 a 58.496 tokens mediante la inyeccion de 8.239 merges BPE especificos de indonesio y codigo, inicializados con embeddings de subpalabra por media. Es un modelo base (no instruido ni alineado), por lo que su proposito es servir como punto de partida para fine-tuning posterior o como objeto de estudio de arquitecturas hibridas sub-cuadraticas de bajo coste computacional.

Su relevancia radica en la exploracion de arquitecturas eficientes en un regimen de parametros muy reducido: la combinacion de MLA con decaimiento global y MoE con expertos compartidos busca reducir el coste del estado KV y aumentar la capacidad efectiva sin disparar los parametros activos. La licencia Apache 2.0 y su tamano lo hacen accesible para experimentacion en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy (transformer hibrido: 6 capas con decaimiento exponencial global + 6 capas con MLA latente; DeepSeekMoE) |
| Parametros totales | ~154,6M |
| Parametros activos | ~66,5M |
| Longitud de contexto | 4.096 tokens (rope_base = 100.000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code en transformers) |

Otros hiperparametros: 12 capas, d_model = 384, 6 cabezas de atencion con d_head = 64, dimension latente MLA = 96 (ratio de compresion 4x), dimension RoPE desacoplada = 32, 8 expertos enrutados con Top-2 mas 1 experto compartido (SwiGLU, enrutamiento bias_free), vocabulario de 58.496 tokens con weight tying entre lm_head y wte.

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 Macro-Synergy intercala dos tipos de capas: seis capas con atencion de decaimiento exponencial global (un mecanismo de attention lineal con decaimiento que reduce el coste respecto a la atencion cuadratica clasica) y seis capas con atencion latente multi-cabeza (MLA), que comprime el estado KV a una dimension latente de 96, logrando un ratio de compresion de 4x. La capa MoE sigue el esquema DeepSeekMoE con 8 expertos enrutados, seleccion Top-2 y un experto compartido adicional, usando SwiGLU y enrutamiento sin sesgo.

El entrenamiento consta de dos etapas. La primera entreno 100B tokens sobre FineWeb-Edu (checkpoint base de 151,5M parametros). La segunda, que produce este checkpoint, anadio 10,49B tokens en 20.000 pasos con un batch de 524.288 tokens por paso, con la siguiente mezcla: 30% FineWeb-Edu (sample-10BT) como replay de ciencia y texto general, 22% FineWeb-2 ind_Latn (indonesio web), 8% Wikipedia en indonesio, 22% FineMath (finemath-4plus) para razonamiento matematico y 18% CodeParrot Clean para Python y codigo fuente. Se uso el scheduler WSDLR con lr = 1.0e-4, 400 pasos de warmup, 8.000 pasos de cooldown, weight decay de 0.05 y BF16. El loss final reportado es 1,9700 con perplejidad 7,17.

La extension del vocabulario se realizo mediante inyeccion real de merges BPE y inicializacion de embeddings de subpalabra por media, no mediante simple padding de tokens. No se reporta RLHF ni DPO: es un modelo base sin alineacion.

## Capacidades

- Generacion de texto autoregresiva en ingles e indonesio.
- Razonamiento matematico basico (el corpus de entrenamiento incluye 22% de FineMath).
- Generacion de codigo Python (18% de CodeParrot en la mezcla de mid-training).
- Comprension de texto cientifico y educativo en ingles (replay de FineWeb-Edu).
- Capacidad multilingue limitada a ingles e indonesio, con vocabulario BPE adaptado a ambos.
- Soporte de contexto de 4.096 tokens para documentos y conversaciones de longitud media.
- No dispone de tool calling ni function calling (modelo base sin instruccion).
- No dispone de modo thinking, vision ni audio.
- No esta disenado para razonamiento multi-paso agente; requiere fine-tuning para ello.

## Casos de uso

- Experimentacion academica con arquitecturas hibridas: sirve para estudiar el comportamiento de MLA y decaimiento global en un modelo pequeno, comparando su eficiencia frente a transformers clasicos de tamano similar.
- Fine-tuning para generacion de codigo Python en dominios acotados: al haber sido entrenado con CodeParrot y tener contexto de 4K, puede adaptarse a autocompletado o generacion de funciones en un IDE o pipeline interno.
- Procesamiento de texto en indonesio: util para tareas de clasificacion, resumen o extraccion sobre corpus indonesios, aprovechando el vocabulario BPE especifico y el 30% de datos en ese idioma.
- Base para modelos de razonamiento matematico de bajo coste: el 22% de FineMath permite fine-tunear sobre problemas aritmeticos o algebraicos para entornos educativos con hardware modesto.
- Generacion de resumenes de articulos cientificos o educativos: el replay de FineWeb-Edu le da familiaridad con registro academico en ingles, adecuado para resumen extractivo o generativo previo fine-tuning.
- Prototipado rapido en local: con 154,6M parametros totales y 66,5M activos, cabe en GPU de consumo y permite iterar sobre prompts, tokenizadores o tecnicas de decodificacion sin coste de nube.
- Investigacion sobre eficiencia de atencion: su naturaleza sub-cuadratica permite medir latencia y memoria del estado KV frente a modelos densos de parametros comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona como trabajo futuro la evaluacion con lm-evaluation-harness sobre MMLU, HellaSwag, PIQA, ARC, WinoGrande, BoolQ, GSM8K y Belebele en indonesio, pero no incluye cifras. El unico dato de rendimiento reportado es el de entrenamiento: loss 1,9700 y perplejidad 7,17 al paso 20.000.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, unos 0,31 GB para los pesos (154,6M parametros x 2 bytes); en FP32, unos 0,62 GB. El estado KV es reducido gracias a MLA (dimension latente 96), por lo que el overhead de contexto es bajo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas pero validas para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con trust_remote_code (requerido por el codigo custom de la arquitectura). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la naturaleza de codigo custom sugiere que la conversion a GGUF requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles. El bajo numero de parametros activos (~66,5M) sugiere throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kilat 150M MoE Base 4K Preview | ~154,6M | ~66,5M | 4.096 | Apache 2.0 | Hibrido MLA + decaimiento global + MoE, bilingue en/id |
| SmolLM2-135M | 135M | 135M (denso) | 8.192 | Apache 2.0 | Denso, solo ingles, ampliamente soportado en llama.cpp |
| Qwen2.5-0.5B | 494M | 494M (denso) | 32.768 | Apache 2.0 | Denso, multilingue amplio, contexto mucho mayor |

La comparativa es orientativa: Kilat es el unico MoE de la tabla y el unico con vocabulario adaptado al indonesio, pero su contexto es menor que el de SmolLM2 y Qwen2.5. No hay datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Es un modelo base sin alineacion (sin RLHF ni DPO): no sigue instrucciones de forma fiable y puede generar contenido inapropiado o incoherente en dialogos.
- Riesgo alto de alucinacion en tareas factuales, especialmente con solo 154,6M parametros totales y 66,5M activos.
- Cobertura linguistica limitada a ingles e indonesio; el rendimiento en castellano u otros idiomas sera deficiente.
- Ventana de contexto de 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Arquitectura con codigo custom (trust_remote_code): requiere auditar el codigo remoto antes de ejecutarlo y puede no ser compatible con herramientas de despliegue estandar.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez; se desconoce el comportamiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantias, el usuario asume la responsabilidad del fine-tuning y la validacion.
- El checkpoint se etiqueta como "preview" y forma parte de una hoja de ruta con etapas posteriores planificadas; puede quedar obsoleto rapidamente.

## Enlaces

- Hugging Face: https://huggingface.co/AiRukua/kilat-150m-moe-base-4k-preview
- Checkpoint previo (Stage 1, 100B FineWeb-Edu): https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset CodeParrot Clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
