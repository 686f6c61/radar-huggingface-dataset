# AmaLS367/Phi-4-mini-instruct-AmaFloat

## Resumen

Phi-4-mini-instruct-AmaFloat es una redistribucion del modelo microsoft/Phi-4-mini-instruct (3.800 millones de parametros, arquitectura Phi-3 con atencion de consulta agrupada) en un formato propietario de compresion sin perdida denominado AmaFloat, publicado por el usuario AmaLS367. No se trata de un finetune ni de una cuantizacion: los pesos BF16 son identicos bit a bit a los del modelo original, pero se almacenan con codificacion Huffman canonica sobre el byte alto de cada valor BF16 y se decodifican en registros dentro del kernel GEMV.

El objetivo es reducir la huella de memoria sin degradar la salida. Segun la model card, los pesos pasan de 7316 MiB a 5024 MiB en VRAM y el modelo completo de 8050 MiB a 5938 MiB, con logits identicos y perplejidad WikiText-2 de 6,5479 frente a 6,5616 de `transformers`. El repositorio ocupa 5,2 GB en disco.

Su relevancia es acotada pero clara: demuestra una via de compresion sin perdida aplicable a modelos pequenos que necesitan caber en GPUs de gama media o en instancias de Colab gratuitas. La contrapartida es que exige un runtime propio (Rust + CUDA sm_75 o superior) y no es cargable directamente con `transformers`, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Phi-3 (decoder-only), 32 capas, GQA, RoPE sobre 96 de 128 dimensiones de cabeza, longrope |
| Parametros totales | 3.800 millones (3,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en las mediciones publicadas; el modelo base soporta mas, pero no se especifica en la ficha |
| Tipos de cuantizacion | no disponible; el formato es compresion sin perdida de BF16 (no cuantiza) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, dos shards); el modelo base usa safetensors |
| Vocabulario | 200.000 tokens con embedding atado |
| Tamano en disco | 5,193 GB (67,7 % del BF16 original de 7,672 GB) |
| VRAM (pesos) | 5024 MiB con `--hz`; 7316 MiB en BF16 |
| VRAM (modelo completo) | 5938 MiB con `--hz`; 5874 MiB con `--hz --kvz` |
| Requisito CUDA | sm_75 o superior |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-instruct de Microsoft: un transformer decoder-only de 32 capas con atencion de consulta agrupada (GQA), RoPE aplicado sobre las primeras 96 dimensiones de cada cabeza de 128 y mecanismo longrope con factores de frecuencia por pares y cos/sin escalados por el factor de atencion. El vocabulario tiene 200.000 entradas con embedding atado. No se proporcionan en la informacion disponible datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la ficha del modelo base de Microsoft, no a esta redistribucion.

La innovacion tecnica de esta publicacion es el formato AmaFloat. Cada valor BF16 se divide en dos bytes: el byte alto (signo, exponente y bit superior de mantisa) presenta una distribucion muy sesgada en redes entrenadas, con unos 2,6 bits de entropia, y se codifica con un codigo Huffman canonico de longitud limitada; el byte bajo (cola de mantisa) se almacena en bruto. La decodificacion ocurre en registros dentro del GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 estandar. El runtime incluye `amafloat verify` para comprobar la reconstruccion byte a byte, un kernel CUDA persistente (`amafloat-run --hz`) que mantiene los pesos codificados en VRAM durante todo el paso de decodificacion, y una cache KV comprimida opcional (`--kvz`) que reduce la cache de 512 a 406 MiB con contexto de 4096.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (los idiomas concretos no estan listados en la informacion disponible).
- Razonamiento y resolucion de problemas de nivel medio propios de Phi-4-mini-instruct.
- Generacion de codigo y matematicas, heredadas del modelo base.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta redistribucion).
- Ejecucion de agentes y razonamiento multi-paso, limitado por el contexto de 4096 tokens medido.
- Decodificacion sin perdida: los logits son identicos bit a bit a los del modelo BF16 original, por lo que cualquier capacidad del modelo base se conserva intacta.
- Cache KV comprimida opcional con logits dentro de 0,25 del cache BF16.

## Casos de uso

- Inferencia en GPUs con poca VRAM: el modelo completo ocupa 5938 MiB con `--hz`, lo que permite ejecutarlo en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, T4) donde la version BF16 de 8050 MiB no cabe con margen para la cache KV.
- Experimentacion en Colab gratuito: la model card incluye un notebook para T4 que ejecuta el modelo con 29,1 tok/s, adecuado para prototipos y pruebas de concepto sin coste de infraestructura.
- Servicio de chat de baja latencia en una sola GPU: con 29,1 tok/s en T4 y contexto de 4096 tokens, sirve conversaciones multi-turno para un usuario o un lote pequeno en entornos de desarrollo.
- Validacion de tecnicas de compresion: investigadores que quieran reproducir o auditar la compresion sin perdida pueden usar `amafloat verify` para comprobar que los pesos decodificados coinciden byte a byte con el safetensors original.
- Despliegue en portatiles con RTX 30/40: la model card afirma que en GPUs limitadas por ancho de banda los kernels decodifican entre un 7 % y un 20 % mas rapido que BF16 en otros modelos, aunque no se publican mediciones concretas para este modelo en esas tarjetas.
- Integracion en pipelines de generacion de codigo o resumenes donde se requiera fidelidad exacta respecto al modelo de referencia y no se tolere error de cuantizacion.
- Evaluacion comparativa de perplejidad: sirve como referencia de que la compresion no altera la distribucion de salida (PPL 6,5479 identica a la del modelo BF16).

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Tesla T4 (16 GB, sm_75, Colab gratuito, CUDA 13.0, contexto 4096):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 7,672 GB | 5,193 GB (67,7 %) |
| Pesos GEMV en VRAM | 7316 MiB | 5024 MiB (−31 %) |
| VRAM, modelo completo | 8050 MiB | 5938 MiB |
| Decodificacion (batch 1, 400 tokens, media de 3 rondas) | 33,7 tok/s (33,61–33,70) | 29,1 tok/s (28,91–29,40) |
| Perplejidad WikiText-2 (1023 tokens) | 6,5479 | 6,5479 (logits identicos) |
| Tiempo de carga (2 nucleos CPU) | 24–36 s | 50–62 s |

Con `--hz --kvz`, la cache KV a contexto 4096 baja de 512 a 406 MiB, el modelo completo ocupa 5874 MiB y la decodificacion es de 28,3 tok/s con los mismos tokens greedy (logits dentro de 0,25 del cache BF16).

Frente a `transformers` 5.24.1 en BF16 con atencion eager sobre la misma T4: mismo siguiente token para el prompt por defecto, logits dentro de 0,375 (media 0,045) y perplejidad de 6,5616 frente a 6,5479 sobre los mismos 1023 tokens (NLL −0,11 % en `transformers` 5.27.1).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 5938 MiB con `--hz` (modelo completo, contexto 4096); 5874 MiB con `--hz --kvz`; 8050 MiB en BF16. Los pesos solos ocupan 5024 MiB con `--hz` y 7316 MiB en BF16.
- GPU recomendadas: Tesla T4 (medida oficial), tarjetas sm_75 o superiores. La model card menciona GPUs de portatil RTX 30/40 como escenario favorable por ancho de banda, sin mediciones publicadas.
- No cabe en GPUs de 4 GB ni con `--hz`, segun la propia model card.
- Opciones de despliegue: exclusivamente el runtime AmaFloat (Rust + CUDA, compilado con `cargo build --release`), mas el notebook de Colab. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y `transformers` no puede cargar `.amaf` directamente.
- Latencia y throughput: 29,1 tok/s en T4 con `--hz` (13 % mas lento que BF16 en esa GPU porque el cuello de botella es la decodificacion Huffman, no el ancho de banda); 33,6 tok/s decodificando `.amaf` a BF16 en carga; 28,3 tok/s con `--hz --kvz`.
- Tiempo de carga: 50–62 s con 2 nucleos CPU para `.amaf` con `--hz`, frente a 24–36 s del safetensors BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-AmaFloat | 3,8 B | 4096 medidos | `.amaf`, runtime AmaFloat | MIT | Compresion sin perdida, 5938 MiB VRAM, 29,1 tok/s en T4 |
| microsoft/Phi-4-mini-instruct | 3,8 B | 128k segun ficha del modelo base (no verificado aqui) | safetensors, `transformers`, vLLM, llama.cpp | MIT | Modelo de referencia; 8050 MiB VRAM en BF16, 33,7 tok/s en T4 |
| Phi-3.5-mini-instruct | 3,8 B | 128k | safetensors, `transformers`, llama.cpp | MIT | Mencionado en la documentacion de AmaFloat como modelo comparado, sin datos de rendimiento en esta ficha |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | safetensors, GGUF, vLLM | Apache 2.0 | Alternativa de tamano similar con ecosistema de despliegue mas amplio; sin comparacion directa publicada en la informacion disponible |

La comparativa con modelos de terceros no esta respaldada por mediciones en la informacion proporcionada; los datos de Qwen2.5 y Phi-3.5 se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- El formato `.amaf` no es estandar: solo lo lee el runtime AmaFloat. Cualquier pipeline basado en `transformers`, vLLM, llama.cpp, Ollama o TGI queda excluido sin conversion previa.
- La decodificacion con `--hz` es un 13 % mas lenta que BF16 en T4; el beneficio de velocidad solo se afirma para GPUs limitadas por ancho de banda, sin mediciones publicadas.
- El tiempo de carga se duplica aproximadamente (50–62 s frente a 24–36 s con 2 nucleos CPU).
- No cabe en GPUs de 4 GB ni con `--hz`; el limite practico es 6 GB de VRAM para el modelo completo.
- La cache KV comprimida (`--kvz`) introduce diferencias de logits de hasta 0,25 respecto al cache BF16 por el reordenamiento de claves en la atencion, aunque los tokens greedy coinciden en la prueba publicada.
- El contexto medido es de 4096 tokens; no se documenta en esta ficha el comportamiento a contextos mayores.
- Los idiomas soportados no estan listados; no se puede asumir cobertura multilingue mas alla de la del modelo base.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base de Microsoft tambien es MIT; conviene verificar la cadena de licencias en el repositorio original.
- El repositorio tiene 123 descargas y 0 likes, con ultima actualizacion en diciembre de 2026: es un proyecto de autor unico sin validacion de la comunidad.
- La model card contiene afirmaciones de velocidad para GPUs de portatil RTX 30/40 que no estan respaldadas por mediciones en el propio documento.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Phi-4-mini-instruct-AmaFloat
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks comparativos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#phi-4-mini-and-phi-35-mini
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/main/LICENSE
