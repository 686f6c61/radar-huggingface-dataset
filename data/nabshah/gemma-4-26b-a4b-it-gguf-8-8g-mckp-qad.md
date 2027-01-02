# nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD

## Resumen

Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD es una cuantizacion GGUF en precision mixta del modelo Google Gemma 4 (variante instruct, 26.000 millones de parametros totales, 4.000 millones activos en arquitectura MoE de 128 expertos y 30 capas). La ha publicado el usuario nabshah, no Google, y su objeto es comprimir el modelo a unos 3,00 bits por peso (8,81 GiB / 9,46 GB) para que pueda ejecutarse en portatiles Apple Silicon de 16 GB de RAM y GPUs de 12 GB con margen para la caché KV.

El problema que resuelve es el de inferencia local con presupuesto de memoria: un modelo MoE de 26B en BF16 ocupa unos 50,5 GB, inviable en un portatil; esta build lo reduce a menos de una quinta parte mediante cuantizacion guiada por sensibilidad y destilacion posterior a la cuantizacion, sacrificando el tower de vision (es un GGUF solo texto) y manteniendo un rendimiento declarado de 23/30 en AIME 2026 (76,67 % pass@1) frente al 88,3 % del modelo base en BF16.

Es relevante porque demuestra que los modelos MoE grandes pueden ejecutarse en hardware de consumo con cuantizaciones agresivas (tipos IQ2_XXS e IQ4_NL con imatrix) y porque el autor publica metricas de fidelidad de cuantizacion (KLD en cuatro dominios) y una prueba verificada de velocidad en un M1 Pro de 16 GB (26,86 tok/s en decodificacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (30 capas, 128 expertos), derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | 4 B (A4B) |
| Longitud de contexto | Configurable; el ejemplo de servidor usa 32.768 tokens, el CLI 16.384 y la prueba de humo 2.048 |
| Tipos de cuantizacion | Precision mixta a ~3,00 bpw con capas IQ2_XXS e IQ4_NL, imatrix y destilacion post-cuantizacion (MCKP-QAD) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp), tamano de repo 9,5 GB; 8,81 GiB (9,46 GB) de peso en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 30 capas y 128 expertos con 4.000 millones de parametros activos por token, lo que permite una velocidad cercana a la de un modelo de 4B a pesar de alojar 26B de pesos. Esta build conserva la arquitectura y os descarta el submodelo de vision, por lo que solo admite entrada de texto. La cuantizacion se ha realizado con seleccion de precision mixta guiada por sensibilidad (las capas mas delicadas se mantienen en precisiones mayores, tipo IQ4_NL, y el resto se comprime con IQ2_XXS) y calibracion mediante imatrix.

La innovacion tecnica del autor es la destilacion posterior a la cuantizacion: tras cuantizar, se aplica una fase de recuperacion (post-quantization distillation recovery) que, segun sus datos de KLD held-out en WikiText-2 con top-64, reduce la divergencia de 2,65150 a 1,39050, un 47,6 % menos. El autor anuncia un informe tecnico completo no publicado; no hay informacion sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo "thinking" (la model card indica usar `--jinja` para aplicar la plantilla de chat y pensamiento de Gemma 4; las etiquetas de pensamiento no se reproducen aqui).
- Matematicas de competicion de alto nivel: 76,67 % pass@1 en MathArena AIME 2026 (23/30).
- Generacion de codigo y respuesta a prompts de tipo MBPP, con fidelidad de cuantizacion medida.
- Emision de JSON para tool calling / function calling (dominio "Tool JSON" evaluado con KLD 0,92105).
- Conversaciones multi-turno y agentes (etiqueta conversational, chat template de Gemma 4).
- Capacidades multilingues limitadas al ingles segun los metadatos: el espacio de vocabulario (262K) es amplio, pero solo se declara espanol/ingles/otros no disponibles y el idioma declarado es `en`.
- Capacidad de razonamiento en cadena larga (hasta 65.000 tokens de salida en la evaluacion AIME; el contexto de trabajo practico es de 16.384 a 32.768 tokens en hardware de 16 GB).
- Sin soporte de vision en esta build (tower multimodal omitido).

## Casos de uso

- Razonamiento matematico offline en portatil: problemas de competicion como los de AIME 2026 resueltos en un M1 Pro de 16 GB a 26,86 tok/s, sin conexion y sin GPU dedicada, con la cadena de razonamiento completa.
- Asistente conversacional local con memoria limitada: se pueden usar contextos de 16K a 32K en 16 GB gracias al coste bajo por token de un MoE activo de 4B, suficiente para pegar documentacion extensa en el prompt.
- Servidor compatible con OpenAI en red local: `llama-server --jinja -c 32768 --port 8080` expone el modelo como API para herramientas tipo cliente de OpenAI, util en pruebas integradas y entornos con datos sensibles.
- Evaluacion comparativa de cuantizaciones: la ficha incluye KLD por dominio y trazas JSON de AIME 2026, lo que permite a un equipo reproducir la perdida de calidad frente a BF16 (88,3 % AIME 2026) con los mismos scripts.
- Generacion de JSON para pipelines de tools: el dominio de Tool JSON presenta KLD 0,92105 y 76,54 % de acuerdo top-1, razonable para prototipos de function calling en entornos donde no se quiere pagar API.
- Prueba de humo de infraestructura ML: el autor documenta tiempo de carga (14,17 s) y throughput, lo que sirve para validar portatiles nuevos o configuraciones de llama.cpp antes de cargar un modelo mayor.
- Prototipado de agentes multi-paso con presupuesto de memoria: el modelo puede encadenar llamadas a herramientas y reflexion en modo thinking dentro de 32K de contexto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index de la model card.

| Benchmark | Modelo / build | Tamano | AIME 2026 | Acuerdo top-1 |
|---|---|---:|---:|---:|
| MathArena AIME 2026 | google/gemma-4-26B-A4B-it (BF16 ref) | 50,5 GB | 88,3 % | no disponible |
| MathArena AIME 2026 | Este GGUF (MCKP-QAD) | 9,46 GB | 76,67 % (23/30; arranco 23/23) | no disponible |
| MathArena AIME 2026 | bartowski IQ2_XXS | 9,66 GB | no publicado | no disponible |
| MathArena AIME 2026 | unsloth UD-IQ2_XXS | 9,92 GB | no publicado | no disponible |

Fidelidad de cuantizacion (KLD exacta sobre vocabulario completo de 262K, contexto 512, cuatro dominios):

| Dominio | KLD exacta | Acuerdo top-1 |
|---|---:|---:|
| Math CoT | 0,69154 | 78,89 % |
| Codigo (MBPP) | 0,88921 | 74,41 % |
| Tool JSON | 0,92105 | 76,54 % |
| Prosa (WT2) | 1,78414 | 49,41 % |
| Media 4 dominios | 1,07148 | 69,81 % |

Recuperacion por destilacion post-cuantizacion (KLD top-64 en WT2 held-out): de 2,65150 antes a 1,39050 despues (-47,6 %).

Prueba de humo en 16 GB Apple Silicon (MacBook Pro M1 Pro, `llama-completion -ngl 99 -c 2048 --temp 0`): carga 14,17 s, prefill 12,75 tok/s, decodificacion 26,86 tok/s; comprobacion aritmetica `27*26+15 = 717` exacta, sin swap y ~7 GiB de margen.

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 8,81 GiB de pesos; en un Mac de 16 GB el autor reporta ~7 GiB de margen libre con contexto 2.048. Con contextos de 16K-32K se debe recalcular la cache KV y vigilar el consumo.
- GPUs recomendadas: el autor apunta a GPUs de 12 GB (p. ej. RTX 3060 12 GB, RTX 4070 12 GB) y a portatiles Apple Silicon de 16 GB (M1 Pro validado). No se publican pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas con contextos moderados; en Apple Silicon de 16 GB es el objetivo de diseno.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), integrable en Ollama y TGI si aceptan GGUF (la card solo documenta llama.cpp).
- Latencia y throughput medidos: en M1 Pro 16 GB, 26,86 tok/s de decodificacion y 12,75 tok/s de prefill con contexto 2.048; no hay datos para GPUs dedicadas.
- Almacenamiento: repo de 9,5 GB; un solo archivo GGUF de 9,46 GB (8,81 GiB).

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Formato / tamano | AIME 2026 | Licencia |
|---|---|---:|---:|---|
| Este GGUF (nabshah, MCKP-QAD) | 25,2B / 4B | GGUF, 9,46 GB | 76,67 % | Gemma |
| google/gemma-4-26B-A4B-it (BF16) | 25,2B / 4B | safetensors, 50,5 GB | 88,3 % | Gemma |
| bartowski IQ2_XXS | 25,2B / 4B | GGUF, 9,66 GB | no publicado | Gemma |
| unsloth UD-IQ2_XXS | 25,2B / 4B | GGUF, 9,92 GB | no publicado | Gemma |

Las tres cuantizaciones compiten en el mismo rango de tamano; la de nabshah es ~200 MB mas pequena que la de bartowski y ~460 MB mas pequena que la de unsloth, con la particularidad de usar precision mixta y destilacion post-cuantizacion y de omitir el tower de vision. No hay modelos comparables no derivados de Gemma 4 documentados en la informacion disponible.

## Limitaciones y advertencias

- Perdida notable de calidad en prosa: KLD 1,78414 y acuerdo top-1 de 49,41 % en WikiText-2, muy por debajo de los dominios de matematicas, codigo y JSON. Para generacion de texto libre la degradacion es significativa.
- AIME 2026 cae 11,6 puntos frente a BF16 (76,67 % frente a 88,3 %); el autor atribuye 23/23 aciertos iniciales y 3 truncamientos por contexto largo, pero los datos no estan verificados (`verified: false`).
- Sin capacidad de vision: el tower multimodal se ha eliminado para caber en 16 GB.
- Idiomas: solo ingles declarado. Aunque el vocabulario es amplio (262K), no hay evaluacion multilingue publicada.
- Licencia Gemma: antes de uso comercial conviene revisar la politica de uso prohibido y los terminos de la licencia de Google, que es la que se hereda del modelo base.
- Es una cuantizacion de terceros no oficial de Google; el informe tecnico de MCKP-QAD esta anunciado pero no disponible, lo que impide auditar el metodo.
- Riesgo de alucinacion esperable en un modelo de ~3 bpw en tareas fuera de los dominios calibrados (matematicas, codigo, JSON).
- Requiere `--jinja` para aplicar correctamente la plantilla de chat y pensamiento de Gemma 4; sin el, las respuestas pueden degradarse.
- El repositorio tiene 1 like y 1.262 descargas; el soporte y la mantenibilidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Traza JSON de AIME 2026: benchmarks/aime2026_gemma4_26b_8.8g_mckp_qad_gguf.json (en el repositorio del modelo)
- Traza JSON de KLD: benchmarks/kld_gemma4_26b_8.8g_mckp_qad_gguf.json (en el repositorio del modelo)
- Grafica Pareto: assets/gemma4_26b_pareto.svg (en el repositorio del modelo)
- Dataset de evaluacion: https://huggingface.co/datasets/MathArena/aime_2026
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
