# entity2260/AetherLoop-3B-Think

## Resumen

AetherLoop-3B-Think es un modelo de razonamiento de 2,89 mil millones de parametros fisicos desarrollado por el usuario entity2260, presentado como sucesor v2 de cl-pncm-2.8b dentro de la coleccion C-LPNCM Next-Concept Modeling. No es un LLM autorregresivo convencional: agrupa los tokens en parches semanticos de longitud variable, los cuantiza en una jerarquia discreta de conceptos (RVQ-FSQ), planifica en espacio de conceptos y decodifica los tokens de superficie en paralelo mediante un puntero jerarquico Top-64. Combina un transformer puro de cuatro torres con 8 bucles de refinamiento de pesos compartidos, lo que eleva el computo efectivo a unos 3,60 mil millones de parametros.

El modelo esta orientado a razonamiento calibrado y contexto largo: usa RoPE con frecuencia base 500.000 y extension YaRN 8x sobre una ventana deslizante de 4096 tokens, junto con un enrutador epistemico calibrado con Brier score. Su entrenamiento se apoya en conjuntos publicos de matemáticas, codigo, pensamiento sintetico y tareas de contexto largo (LongCite, LongAlign, LongWriter).

Es relevante porque propone una alternativa al paradigma token a token: inferencia mas rapida por decodificacion paralela por conceptos, menor huella de VRAM (5,89 GB en bfloat16 segun el autor) y una formulacion matematica verificable (punto fijo de Banach) para el razonamiento iterativo. Licencia MIT y solo ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLPNCMForNextConceptModeling: transformer puro de 4 torres con bucle de refinamiento de pesos compartidos (looped transformer), sin difusion |
| Parametros totales | 2.887.665.414 (2,89B fisicos); ~3,60B de computo efectivo con 8 bucles de equilibrio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 4096 (W=4096); RoPE 1D con ABF theta=500.000 y YaRN 8x sobre posicion original 4096 |
| Tipos de cuantizacion | bfloat16 (pesos publicados); formato GGUF listado en tags, sin detalle de tipos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 5,38 GB en disco) y GGUF |

## Arquitectura y entrenamiento

El modelo se compone de cuatro modulos. El Modulo 1 (6 capas, d=1536, GQA 24/6) es un codificador por parches con ventana deslizante fragmentada O(T·W), que segmenta tokens segun picos de entropia causal (umbral tau_H = 2,4 bits, parche de 1 a 8 tokens) y cuantiza con un codebook VQ coseno congelado de 16.384 codigos mas 4 niveles FSQ en cascada de 15.360 estados cada uno. Un adaptador isometrico proyecta de 1536 a 3072. El Modulo 2 (20 capas, d=3072, GQA 24/6) es el nucleo causal de prediccion del siguiente concepto, con cabeza de politica, cabeza de longitud de span, cabeza Brier normalizada por longitud y verificador de valor. El Modulo 3 (4 capas con 8 iteraciones de pesos compartidos, 32 efectivas, d=1536) refina el estado mediante inyeccion de ancla y contraccion de Banach, con compuerta de parada tipo ACT. El Modulo 4 (6+2 capas) decodifica en paralelo con proyeccion a vocabulario (30.522 tokens, tokenizador bert-base-uncased) o con un puntero jerarquico Top-64 y compuerta de copia dinamica, mas un pulidor de fronteras con un paso de [MASK].

El entrenamiento usa fineweb-edu, dolmino-mix-1124, OpenThoughts3-1.2M, OpenCodeReasoning, OpenMathReasoning, LongCite-45k, LongAlign-10k y LongWriter-6k. El tag grpo indica ajuste con Group Relative Policy Optimization; no se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo una fase de SFT/DPO separada. La regularizacion de contraccion del bucle se reporta con violacion empirica cercana a 0,0000.

## Capacidades

- Generacion de texto y modelado del siguiente concepto con decodificacion paralela por parches.
- Razonamiento iterativo con cadenas de pensamiento (entrenado con OpenThoughts3 y datasets de matematicas y codigo).
- Matematicas y resolucion de problemas (OpenMathReasoning, OpenCodeReasoning).
- Generacion de codigo.
- Contexto largo con ventana de 4096 y extension YaRN 8x, con datos de citacion y alineacion de contexto largo (LongCite, LongAlign, LongWriter).
- Razonamiento calibrado con enrutamiento epistemico (cabeza Brier y verificador de valor).
- Pointer network con copia desde un banco de claves y valores sin comprimir; pensado para tareas de copia fiel, aunque el autor no documenta soporte de tool calling ni function calling.
- Ingles unicamente; no se menciona soporte multilingue.
- Extraccion de caracteristicas (feature-extraction en los tags), aunque el pipeline declarado es text-generation.

## Casos de uso

- Generacion de codigo asistida: con entrenamiento sobre OpenCodeReasoning, puede producir y razonar sobre fragmentos de codigo en ingles; la decodificacion paralela reduce pasos de generacion frente a modelos token a token.
- Resolucion de problemas matematicos paso a paso: el nucleo de razonamiento y las cabezas de longitud de span permiten segmentar cadenas de razonamiento en bloques y verificar su consistencia con el verificador de valor.
- Edicion y reescritura de documentos largos: los datos LongWriter-6k y la extension YaRN 8x lo hacen adecuado para tareas de escritura de formato largo con coherencia global.
- Citacion y atribucion en documentos largos: entrenado con LongCite-45k y LongAlign-10k, puede localizar y citar fragmentos de un texto fuente, usando el mecanismo de puntero con copia para preservar literalmente los pasajes citados.
- Prototipado de investigacion sobre razonamiento en espacio conceptual: el modelo expone modulos separados (codificador de parches, nucleo, refinador, decodificador) que permiten experimentar con bucle fijo, routing calibrado y segmentacion por entropia.
- Procesamiento por lotes de baja latencia en GPU modestas: con 5,89 GB de VRAM en bfloat16, puede servir tareas de extraccion y generacion en T4, L4 o RTX 4090, aunque el checkpoint pesa mas por incluir estado de entrenamiento.
- Extraccion de caracteristicas semanticas: la cuantizacion RVQ-FSQ y la proyeccion isometrica ofrecen representaciones discretas de conceptos utilizables como embeddings para busqueda o agrupacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,89 GB en bfloat16 segun el autor, verificado en NVIDIA T4, L4 y A100.
- Checkpoint publicado: 5,38 GB en dos shards safetensors; el repositorio completo ocupa 35,4 GB en disco, probablemente por archivos de entrenamiento o verificacion no detallados.
- GPU recomendadas: T4 y L4 (16-24 GB) son suficientes para inferencia en bfloat16; A100/H100 para lotes grandes o evaluacion densa.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en bfloat16, con margen en RTX 3060 Ti, 4090 y similares segun la cifra declarada.
- Despliegue: libreria transformers con codigo personalizado (custom_code) obligatorio; pesos GGUF listados en tags pero sin deriva documentada de llama.cpp, Ollama o TGI; vLLM no soportado de forma estandar al requerir el codigo custom del CLPNCMForNextConceptModeling.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherLoop-3B-Think | 2,89B fisicos (~3,6B efectivos) | 4096 (+ YaRN 8x) | Looped transformer con parches y puntero | MIT | Hugging Face |
| entity2260/cl-pncm-2.8b | ~2,8B (predecesor) | no disponible | CL-PNCM v1 sin contexto largo | no disponible | Hugging Face |
| Qwen3-4B / Llama 3.2 3B | ~3-4B | 32K-128K (segun modelo) | Transformer denso autorregresivo | Apache 2.0 / Llama Community | Hugging Face, Ollama, vLLM, GGUF |
| SmolLM3-3B | 3B | 64K | Transformer denso | Apache 2.0 | Hugging Face, GGUF |

La comparativa con modelos mainstream es cualitativa: no hay benchmarks publicados para AetherLoop-3B-Think, y su ventaja declarada (VRAM y decodificacion paralela) debe verificarse frente a medidores reales de latencia.

## Limitaciones y advertencias

- Solo soporta inglex; cualquier tarea en castellano o multilingue requerira otro modelo.
- La etiqueta "Alcance del recuento de parametros sin verificar" indica que los parametros declarados no estan confirmados por Hugging Face.
- El modelo es una variante experimental con arquitectura no estandar (codigo personalizado, cuantizacion VQ-FSQ y bucles de punto fijo); el ecosistema de herramientas (vLLM, Ollama, TGI) no lo soporta de serie.
- No hay benchmarks publicados; no es fiable asignarle calidad competitiva frente a modelos consolidados.
- La decodificacion por parches puede fragmentar el texto en fronteras poco naturales; el pulidor de un paso [MASK] no garantiza fluidez.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tasas de error en tareas abiertas.
- El enrutamiento calibrado (Brier) y el verificador de valor son mecanismos del autor sin evaluacion externa; no deben interpretarse como garantia de precision.
- El tameno del repo (35,4 GB) es mucho mayor que el checkpoint (5,38 GB); verificar que archivos descargar antes de desplegar.
- Licencia MIT: permite uso comercial y modificacion, pero sin soporte ni garantia del autor.
- Solo 500 descargas y 1 like en el momento de la ficha; el modelo esta recien publicado y sin validacion de la comunidad.
- La model card menciona etiquetas think para razonamiento en algunos entrenamientos; no se detalla si el modelo inyecta dichas etiquetas en tiempo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/entity2260/AetherLoop-3B-Think
- Coleccion C-LPNCM: https://huggingface.co/collections/entity2260/c-lpncm-next-concept-modeling
- Predecesor cl-pncm-2.8b: https://huggingface.co/entity2260/cl-pncm-2.8b
- Articulos citados en tags (identificadores): arxiv 2610.14162, 2309.00071, 1704.04368, 2309.15505, 1603.08983
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset dolmino-mix-1124: https://huggingface.co/datasets/allenai/dolmino-mix-1124
- Dataset OpenThoughts3-1.2M: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset LongCite-45k: https://huggingface.co/datasets/zai-org/LongCite-45k
- Dataset LongAlign-10k: https://huggingface.co/datasets/zai-org/LongAlign-10k
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
