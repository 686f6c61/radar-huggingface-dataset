# 0xBakeer/TandemLLM-Muse-Glimmer-1.5-30B-EXL3-4.00-H6

## Resumen

TandemLLM Muse-Glimmer-1.5-30B EXL3-4.00-H6 es una cuantizacion autocurada independiente (EXL3-SC, 4,00 bits por peso) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario 0xBakeer para su uso con TandemEngine v0.24.0 o superior sobre NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). El modelo base es un modelo de vision-lenguaje con backbone denso de 417 bloques y una torre de vision ViT-G/14 de 50 capas, orientado a tareas conversacionales image-text-to-text.

La relevancia de este paquete reside en que mantiene los embeddings y toda la torre de vision en BF16 exacto dentro del propio repositorio (evitando descargar el modelo base de 60 GB) mientras comprime el backbone denso a pesos trellis EXL3 de enteros puros K3-K6 con cabecera de salida de 6 bits. El resultado es un paquete de 20,14 GB en disco con 13,61 GB de pesos activos de decodificacion, un 8,7 % menos que los 14,91 GB del checkpoint NVFP4 oficial de Meta, con una divergencia KL frente a BF16 de 0,02116 y una tasa de acuerdo Top-1 del 94,82 %.

El modelo esta pensado para despliegue en un unico DGX Spark GB10 con hasta 8 carriles concurrentes de 1.048.576 tokens (1M) mediante pooling paginado de KV, y se empareja con el asistente DFlash-2 de Meta (1,87 GB) para decodificacion especulativa multi-arbol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (417 bloques backbone) con torre de vision ViT-G/14 de 50 capas; 13 capas globales NoPE |
| Parametros totales | 10.070.016.896 (metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), con pooling paginado de KV a 13.312 B/tok en las 13 capas globales NoPE |
| Tipos de cuantizacion | EXL3-SC 4,00 bits por peso (trellis entero K3-K6, codebook `mul1`), cabecera de salida de 6 bits; embeddings y torre de vision en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `tandemengine`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con 417 bloques en el backbone y una torre de vision ViT-G/14 de 50 capas (809 tensores) que se conserva en BF16 exacto. La cuantizacion EXL3-SC aplica pesos trellis de enteros puros entre K3 y K6 con codebook `mul1`, promediando 4,00 bits por peso, y una cabecera de salida de 6 bits. Los embeddings (`embed_tokens`) permanecen tambien en BF16. El paquete incluye 13 capas globales NoPE que habilitan el pooling paginado de KV para contextos de hasta 1M tokens.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO). La innovacion tecnica destacable del paquete es la calibracion autocurada EXL3-SC, que reduce la divergencia KL frente a BF16 un 52,4 % respecto al paquete de 3,25 bits (de 0,04442 a 0,02116), eleva el acuerdo Top-1 con BF16 al 94,82 % y mantiene la perplejidad de WikiText-2 dentro de +0,0695 de BF16 (6,5944 frente a 6,5249). Ademas, el paquete pasa 67 de 67 casos de `self_check` bit-exactos en carga (`rows=64`, `first_diff=None`) y carga en 4,5 s en caliente sobre un DGX Spark GB10. La decodificacion especulativa se realiza con el asistente DFlash-2 de 5 capas (1,87 GB, W4A16) que TandemEngine descarga automaticamente.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprension de imagen y texto (pipeline `image-text-to-text`) mediante torre de vision ViT-G/14 de 50 capas en BF16.
- Razonamiento y matematicas: el perfil reporta 83,7 tok/s en modo greedy matematico a C=1 frente a 54,6 tok/s en modo general.
- Soporte de decodificacion especulativa multi-arbol con el asistente DFlash-2 (arboles `tree16_12_3`, `tree16_8_3_2_d12`, `tree8_6_1`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: el checkpoint NVFP4 oficial del mismo modelo base obtiene 91/100 en `tool-eval-bench 2.8.0` (69 escenarios); para este paquete EXL3 no se reporta esa metrica.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto y pooling paginado de KV, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Analisis de documentos con imagenes: al combinar la torre ViT-G/14 en BF16 con contexto de 1M tokens, puede procesar capturas, diagramas o paginas escaneadas junto a texto extenso en un mismo prompt.
- Generacion de codigo asistida por herramientas: el modelo base soporta tool calling (91/100 en `tool-eval-bench 2.8.0` en el checkpoint NVFP4) y puede integrarse en pipelines de CI/CD como asistente de revision o generacion de parches.
- Despliegue en edge o servidor unico: con 13,61 GB de pesos activos de decodificacion cabe en un DGX Spark GB10 de 128 GB de memoria unificada, sirviendo hasta 8 carriles concurrentes de 1M tokens con 249,6 tok/s greedy a C=8.
- Razonamiento matematico y analisis cuantitativo: el perfil alcanza 83,7 tok/s en modo greedy matematico a C=1, adecuado para tareas de resolucion de problemas con verificacion de pasos.
- Procesamiento por lotes de alto rendimiento: el prefill de 2.093,7 tok/s a 8k y 1.489,6 tok/s a 128k permite ingerir documentos largos en pipelines batch.
- Asistentes multimodales de bajo coste: al no requerir la descarga del modelo base de 60 GB, simplifica el despliegue en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

Calidad frente a BF16 (50 filas de WikiText-2 de 2.048 tokens; PPL de referencia BF16 6,5249; 3 filas de calibracion retenidas con 6.141 tokens puntuados):

| Paquete | Perfil | Disco / pesos de decodificacion | WikiText-2 PPL (delta) | PPL retenida | KL(A,B) media / mediana / p90 | Top-1 vs BF16 |
|---|---|---|---|---|---|---|
| EXL3-SC 4.00 H6 (este) | `muse-glimmer-1.5-30b-exl3-4.00-h6` | 20,14 / 13,61 GB | 6,5944 (+0,0695) | 2,1292 | 0,02116 / 0,00548 / 0,03569 | 94,82 % |
| EXL3-SC 3.25 H5 | `muse-glimmer-1.5-30b-exl3-3.25-h5` | 17,61 / 11,08 GB | 6,7228 (+0,1979) | 2,1333 | 0,04442 / 0,01391 / 0,08117 | 92,23 % |
| NVFP4 oficial | `muse-glimmer-1.5-30b-nvfp4` | 17,43 / 14,91 GB | no medido aqui | no medido aqui | no medido aqui | 91/100 tool-eval-bench |

Velocidad de decodificacion y prefill en DGX Spark GB10 (TandemEngine v0.24.0, arboles DFlash-2 bloqueados: C=1 `tree16_12_3`, C=4 `tree16_8_3_2_d12`, C=8 `tree8_6_1`; muestreo T=1,0, p=0,95, k=64):

| Perfil | Clase 1 (256 tok) Plain / Chain-16 | Clase 256 (98k tok) Plain / Chain-16 | C=1 Greedy / Sampled | C=4 Greedy / Sampled | C=8 Greedy / Sampled | Prefill 8k / 32k / 128k |
|---|---|---|---|---|---|---|
| `muse-glimmer-1.5-30b-exl3-4.00-h6` | 64,18 / 68,83 ms | 72,18 / 81,04 ms | 54,6 (83,7 math) / 52,7 tok/s | 160,1 / 140,4 tok/s | 249,6 / 243,6 tok/s | 2.093,7 / 1.949,4 / 1.489,6 tok/s |
| `muse-glimmer-1.5-30b-exl3-3.25-h5` | 52,25 / 56,94 ms | 59,11 / 69,12 ms | 73,0 (126,7 math) / 62,3 tok/s | 163,7 / 166,2 tok/s | 281,3 / 260,4 tok/s | 2.175,7 / 2.020,7 / 1.527,7 tok/s |
| `muse-glimmer-1.5-30b-nvfp4` | 72,65 / 74,68 ms | 79,67 / 88,84 ms | 52,4 a 54,3 / 49,8 a 55,9 tok/s | 158,5 / 149,6 tok/s | 244,0 / 236,5 tok/s | 3.322,2 / 2.954,3 / 2.101,5 tok/s |

Otros datos: la codificacion de vision de una imagen PNG de 560×392 con la torre de 50 capas en BF16 tarda 253,6 ms. Frente al checkpoint NVFP4 de Meta, EXL3-SC 4.00 H6 reduce la latencia de verificacion objetivo de 74,68 a 68,83 ms a 256 tokens y de 88,84 a 81,04 ms a 98k tokens, con mayor throughput de decodificacion en todos los niveles de concurrencia (249,6 frente a 244,0 tok/s greedy a C=8; 243,6 frente a 236,5 tok/s muestreado).

## Requisitos de hardware

- VRAM/memoria estimada: 20,14 GB en disco y 13,61 GB de pesos activos de decodificacion; el checkpoint esta disenado para los 128 GB de memoria unificada de un DGX Spark GB10 (121,6 GiB utilizables, 237,8 GB/s de DRAM).
- GPU recomendadas: NVIDIA DGX Spark (GB10) es la plataforma objetivo y la unica con benchmarks publicados. No se reportan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; no se han publicado mediciones para GPUs de consumo.
- Opciones de despliegue: TandemEngine v0.24.0 o superior (libreria `tandemengine`), con descarga automatica del asistente DFlash-2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 4,5 s en caliente; 67 de 67 casos de `self_check` bit-exactos; hasta 8 carriles concurrentes de 1M tokens; 249,6 tok/s greedy a C=8; prefill de 2.093,7 tok/s a 8k y 1.489,6 tok/s a 128k; codificacion de imagen de 253,6 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM Muse-Glimmer-1.5-30B EXL3-4.00-H6 (este) | 10.070.016.896 (metadatos); base 30B | 1M tokens | WikiText-2 PPL 6,5944; KL 0,02116; Top-1 94,82 %; 249,6 tok/s greedy C=8 | apache-2.0 | Hugging Face, 37 descargas |
| TandemLLM Muse-Glimmer-1.5-30B EXL3-3.25-H5 | mismo base | 1M tokens | WikiText-2 PPL 6,7228; KL 0,04442; Top-1 92,23 %; 281,3 tok/s greedy C=8 | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B NVFP4 oficial | mismo base | no disponible | 91/100 tool-eval-bench 2.8.0; 244,0 tok/s greedy C=8 | no disponible | Hugging Face (Meta) |
| Muse-Glimmer-1.5-30B BF16 (base) | 30B (nominal) | no disponible | PPL de referencia 6,5249 | no disponible | Hugging Face (Meta) |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad frente a BF16: delta de perplejidad de +0,0695 en WikiText-2, KL media de 0,02116 y un 5,18 % de desacuerdo Top-1 con BF16.
- El paquete esta optimizado y validado exclusivamente para TandemEngine v0.24.0+ sobre NVIDIA DGX Spark GB10; no hay evidencia de funcionamiento en otros motores de inferencia ni en otras GPUs.
- Los datos de tool calling (91/100 en `tool-eval-bench 2.8.0`) corresponden al checkpoint NVFP4 oficial, no a este paquete EXL3; no se ha medido esa metrica para la version cuantizada.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue sin evaluacion adicional.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican los riesgos habituales de un modelo generativo multimodal.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se detalla en la informacion disponible.
- El contexto de 1M tokens depende del pooling paginado de KV de TandemEngine; en otros entornos el contexto efectivo puede ser menor.
- El repositorio tiene un volumen de descargas muy bajo (37) y cero likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Muse-Glimmer-1.5-30B-EXL3-4.00-H6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de paquetes EXL3-SC: https://huggingface.co/collections/0xBakeer/muse-glimmer-15-30b-exl3-sc-for-tandemllm-6b267bceebf8f90a44b796b8
- Paquete EXL3-SC 3.25 H5: https://huggingface.co/0xBakeer/TandemLLM-Muse-Glimmer-1.5-30B-EXL3-3.25-H5
- Checkpoint NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio TandemEngine: https://github.com/TandemLLM/TandemEngine
