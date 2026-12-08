# kapitoshkina-ai/MedGemma-2-26B-A4B-IT-WHT128-HLUT4

## Resumen

MedGemma-2-26B-A4B-IT-WHT128-HLUT4 es una cuantizacion de precision reducida del modelo multimodal medico google/medgemma-2-26b-a4b-it, publicado por el usuario kapitoshkina-ai (con coautoria declarada de "bespoke ontology" y asistencia de herramientas de Google DeepMind/Gemini). El objetivo no es reentrenar el modelo, sino comprimirlo para poder ejecutarlo en hardware no convencional: GPUs AMD Instinct MI50 (gfx906), aceleradores Tenstorrent Blackhole P150A y TPUs Trillium v6e, mediante kernels propios en C++17.

La innovacion central es un esquema de cuantizacion llamado WHT128-HLUT4, que combina una transformada de Walsh-Hadamard de bloque de 128 elementos con cuantizacion de 4 bits mediante centroides Lloyd-Max y una estructura planar SoA de 64 bytes. El resultado ocupa 16,83 GiB en 4 shards safetensors sin dividir y reduce el uso de VRAM un 52,35 % respecto a BF16, a la vez que duplica el techo de contexto nativo de 32.768 a 65.536 tokens en la configuracion medida.

Es relevante porque demuestra que un modelo medico multimodal de 26.540 millones de parametros totales (4.000 millones activos, arquitectura MoE) puede servirse en hardware de segunda mano o aceleradores alternativos con una paridad razonable frente al oraculo BF16 (coseno 0,967 en 64 sondas, D_KL medio 0,2527). La licencia, no obstante, es la restrictiva Health AI Developer Foundations de Google, lo que limita mucho su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (gemma4), vision tower de 27 capas y proyeccion embed_vision |
| Parametros totales | 26.544.131.376 (segun index del safetensors); 6.093.526.606 segun metadatos de pesos empaquetados |
| Parametros activos | 4.000 millones (A4B) |
| Longitud de contexto | 32.768 tokens nativo; 65.536 tokens en configuracion MI50 TP=3 medida |
| Tipos de cuantizacion | WHT128-HLUT4 (4,125 bits por peso efectivos, centroides Lloyd-Max 0..15), componentes criticos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | safetensors (4 shards sin dividir, 16,8283 GiB) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-2-26b-a4b-it, un transformer multimodal con mezcla de expertos de 26.540 millones de parametros totales y 4.000 millones activos, con un vision tower gemma4 de 27 capas y un modulo de proyeccion de embeddings visuales. Esta publicacion no entrena el modelo: cuantiza 7.680 matrices lineales y de expertos (183.828.480 bloques de 1x128) y deja intactos en BF16 los embeddings (con lm_head atado), el vision tower completo, la proyeccion visual, las atenciones, los routers, los MLP densos compartidos (2112), los layer_scalar y los pesos de RMSNorm directos.

La tecnica de cuantizacion WHT128-HLUT4 aplica una transformada de Walsh-Hadamard de 128 elementos sobre cada bloque, seguida de cuantizacion escalar de 4 bits con centroides Lloyd-Max monotonos y empaquetado planar SoA de 64 bytes. Se anade zero-padding limpio para los casos en que K no es multiplo de 128 (moe_intermediate 704 a 768, shared_intermediate 2112 a 2176). El proceso se valido con paridad KLD de 64 sondas contra el oraculo BF16 usando transformers.models.gemma4: coseno 0,967038, D_KL medio 0,252651, SQNR de logits 12,41 dB, 52/64 aciertos top-1 y 63/64 top-5, con coincidencia exacta 8/8 en las cabezas de vision. En contexto largo (posicion 2055) la paridad sube a coseno 0,999991, SQNR 47,59 dB y D_KL 3,76e-07. No se documenta el dataset de entrenamiento original ni el proceso de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text, pipeline any-to-any).
- Procesamiento de imagenes medicas mediante el vision tower gemma4 de 27 capas, preservado intacto en BF16.
- Razonamiento de contexto largo: hasta 65.536 tokens en la configuracion MI50 medida, con KV rings deslizantes de 2048 posiciones.
- Capacidades medicas y sanitarias heredadas del modelo base MedGemma-2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia medica multimodal en GPUs AMD de segunda mano: con 3x MI50 32 GB en TP=3 el modelo cabe en 26,73 GiB de VRAM total, lo que permite desplegar un modelo medico de 26.540 millones de parametros en hardware de coste bajo frente a alternativas NVIDIA.
- Analisis de imagenes radiologicas en entornos con TPU: la configuracion Trillium v6e-8 alcanza 126,20 tok/s con 6,9537 GiB por chip en BF16 HBM, adecuada para procesar lotes de imagenes y generar informes descriptivos.
- Investigacion en cuantizacion de bajo rango: el esquema WHT128-HLUT4 con centroides Lloyd-Max y paridad KLD documentada sirve como referencia reproducible para estudiar el impacto de 4 bits en modelos MoE multimodales.
- Despliegue en aceleradores Tenstorrent: la configuracion 2x Blackhole P150A con fijado estatico de L1 SRAM (540.762 B/core) logra 26,67 tok/s de decodificacion y 66,14 tok/s de prefill, util para prototipos de inferencia fuera del ecosistema CUDA.
- Razonamiento sobre historiales clinicos largos: con 65.536 tokens de contexto puede procesar informes, analiticas y notas de multiples episodios en una sola pasada, manteniendo coherencia gracias a los KV rings deslizantes.
- Evaluacion comparativa de motores de inferencia: los repositorios companeros en C++17/C++20 (medgemma-mi50-p150a y medgemma-tpu) permiten medir throughput y latencia en gfx906, Blackhole y TPU con kernels HIP y TT-Metalium propios.
- Docencia y formacion en cuantizacion: el paquete de 16,83 GiB en 4 shards facilita reproducir el pipeline de cuantizacion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Paridad KLD 64 sondas (coseno) | 0,967038 |
| Paridad KLD 64 sondas (D_KL medio) | 0,252651 |
| Paridad KLD 64 sondas (SQNR logits) | 12,41 dB |
| Top-1 coincidencia (64 sondas) | 52/64 |
| Top-5 coincidencia (64 sondas) | 63/64 |
| Vision head-8 top-1 exacto | 8/8 |
| Paridad contexto largo pos=2055 (coseno) | 0,999991 |
| Paridad contexto largo pos=2055 (SQNR) | 47,59 dB |
| Paridad contexto largo pos=2055 (D_KL) | 3,76e-07 |
| SQNR medio en dominio de pesos | 20,5993 dB |
| Throughput MI50 TP=3 (31,5K-37,5K tokens) | 16,07-17,71 tok/s |
| Throughput Blackhole P150A (decode) | 26,67 tok/s |
| Throughput Blackhole P150A (prefill) | 66,14 tok/s |
| Throughput TPU Trillium v6e-8 | 126,20 tok/s |
| Reduccion de VRAM en MI50 TP=3 | -52,35 % (56,10 a 26,73 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,73 GiB totales en 3x MI50 32 GB con TP=3 (frente a 56,10 GiB en BF16).
- GPU recomendadas: 3x AMD Instinct MI50 32 GB (gfx906) como configuracion medida; el modelo base en BF16 requiere aproximadamente 56 GiB.
- Aceleradores alternativos: 2x Tenstorrent Blackhole P150A (TT-Metalium con hifi4) y TPU Trillium v6e-8 con 6,9537 GiB/chip en HBM BF16.
- GPU de consumo: no hay datos de ejecucion en RTX 4090 u otras GPU consumer; el tamano empaquetado de 16,83 GiB sugiere que no cabe en GPUs de 16 GB sin offload.
- Opciones de despliegue: motores propios en C++17/C++20 (bespokeontology/medgemma-mi50-p150a y bespokeontology/medgemma-tpu); compatible con endpoints (tag endpoints_compatible) y con transformers.models.gemma4 para validacion BF16.
- Latencia y throughput: 16,07-17,71 tok/s en MI50 TP=3 con contextos de 31,5K-37,5K tokens; 26,67 tok/s decode y 66,14 tok/s prefill en Blackhole; 126,20 tok/s en TPU v6e-8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware medido |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-IT-WHT128-HLUT4 | 26,54B totales / 4B activos | 32.768 nativo; 65.536 en MI50 | WHT128-HLUT4 (4,125 bpw) | health-ai-developer-foundations | MI50, Blackhole P150A, TPU v6e |
| google/medgemma-2-26b-a4b-it (base BF16) | 26,54B totales / 4B activos | 32.768 | BF16 | health-ai-developer-foundations | no disponible |
| Alternativas cuantizadas de la familia Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de benchmarks estandar para comparar con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Health AI Developer Foundations de Google restringe el uso comercial y exige cumplir los terminos de developers.google.com/health-ai-developer-foundations/terms; revisar LICENSE y NOTICE antes de cualquier despliegue.
- El modelo es una cuantizacion de 4 bits: la paridad coseno de 0,967 y la D_KL media de 0,2527 frente a BF16 indican degradacion no despreciable en el espacio de logits, con solo 52/64 aciertos top-1 en las sondas.
- Los 6.093.526.606 parametros reportados por los metadatos de safetensors corresponden al empaquetado; el index declara 26.544.131.376 parametros desempaquetados. Cualquier herramienta que lea el conteo de pesos directamente puede obtener cifras inconsistentes.
- El modelo esta disenado para ambito sanitario: no debe usarse como sustituto de diagnostico profesional y requiere validacion clinica independiente.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de seguridad clinica especificas para esta cuantizacion.
- La ejecucion esta atada a motores propios en C++17/C++20 y a hardware concreto (gfx906, Blackhole P150A, TPU v6e); no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- El repositorio tiene 45 descargas y 0 likes en el momento de la consulta, con lo que la validacion por parte de la comunidad es practicamente nula.
- El padding aplicado a moe_intermediate (704 a 768) y shared_intermediate (2112 a 2176) modifica la forma de las matrices; herramientas que asuman las dimensiones originales del modelo base fallaran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/MedGemma-2-26B-A4B-IT-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/medgemma-2-26b-a4b-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Motor para MI50 y Blackhole P150A: https://github.com/bespokeontology/medgemma-mi50-p150a
- Motor para TPU: https://github.com/bespokeontology/medgemma-tpu
