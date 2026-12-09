# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine

## Resumen

Inkling-2-Mini `atlas-exl3-9g` es una cuantización de muy baja precisión del modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts (MoE) con bucles de razonamiento de 26,07 mil millones de parámetros. La publica el usuario Atlas3D como parte de su colección de checkpoints comprimidos para el motor de inferencia propio `atlas-ingine`, y emplea una combinación de pesos MoE nativos en EXL3/Escha por debajo de 3 bits, embeddings en Q4_0 y una caché KV global de 4 bits (`--kv-q4`).

El objetivo de esta variante es claro: hacer que un modelo MoE de 26B con capacidad de contexto largo funcione en GPUs de consumo de 12 a 24 GB. Según las mediciones del autor, el checkpoint ocupa 11,38 GB en disco (10,08 GB de texto, 0,64 GB de codificador visual y 0,64 GB de borrador especulativo DSpark MTP) y permite una ventana completa de 262.144 tokens en 11,64 GiB de VRAM en una RTX 3090, o incluso un millón de tokens residentes en 18,62 GiB.

La relevancia actual reside en la combinación de contexto extremo (hasta 1M tokens), capacidades multimodales (pipeline image-text-to-text) y decodificación especulativa, todo ello bajo licencia Apache 2.0. Es, sin embargo, un artefacto muy experimental: requiere una rama concreta del motor `atlas-ingine`, no es compatible con los runners estándar de Hugging Face y su adopción fuera del ecosistema del autor es prácticamente nula (115 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle de razonamiento (3 pasadas), multimodal (texto + visión) |
| Parametros totales | 26.070.000.000 (según model card); 16.958.627.328 según safetensors del repo |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con `--kv-q4`; 262.144 tokens en ventana completa |
| Tipos de cuantizacion | EXL3/Escha sub-3-bit (MoE), Q4_0 (embeddings y KV cache), fp8 denso (`--dense-fp8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards + `mtp.safetensors`); GGUF disponible en otra variante de la colección |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con un núcleo de razonamiento que se ejecuta en bucle tres veces, de modo que los bloques de preludio de una sola pasada y el núcleo de razonamiento de triple pasada no comparten el mismo régimen de precisión. La cuantización de Atlas3D es «loop-tiered»: aplica mayor precisión a ese núcleo iterado y a la cola de salida, y comprime más agresivamente los bloques de preludio. Los pesos MoE se almacenan en EXL3/Escha por debajo de 3 bits, los embeddings y la cabeza de salida en Q4_0, y la caché KV se cuantiza globalmente a 4 bits.

El checkpoint incluye además un codificador visual separado (0,64 GB) y un borrador especulativo DSpark MTP (0,64 GB), ambos opcionales. El autor afirma haber validado 48 de 48 kernels (`kernels_bitlock`) en la rama `feat/kvq4-elastic-9g` del motor `atlas-ingine`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta cuantización no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 1M tokens.
- Razonamiento iterativo gracias al núcleo MoE con triple bucle.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con codificador visual incluido como archivo opcional.
- Decodificación especulativa mediante el borrador DSpark MTP, que según el autor eleva el rendimiento de 112 a 160 tok/s en código sobre RTX 3090.
- Recuperación de información en contexto largo: el autor reporta 9/9 aciertos en pruebas needle-in-a-haystack a 262K, 512K y 1M tokens.
- Soporte de etiquetas think en el modelo base (modo de razonamiento explícito), aunque no se detalla su comportamiento tras la cuantización.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto residente en una sola RTX 3090, el modelo puede ingerir bases de código medianas y responder preguntas cruzadas entre archivos sin recuperación externa.
- Asistente de documentación técnica: la ventana de 262K permite cargar manuales extensos y mantener conversaciones multi-turno con referencias precisas, en 11,64 GiB de VRAM.
- Procesamiento de imágenes con texto asociado: el codificador visual permite describir capturas, diagramas o interfaces y combinarlas con instrucciones textuales largas.
- Auditoría de contratos o informes largos: la prueba needle-in-a-haystack a 1M tokens sugiere utilidad para localizar cláusulas concretas en documentos de cientos de páginas.
- Generación de código en estaciones de trabajo con GPU de consumo: a 112-160 tok/s en una RTX 3090, es viable para autocompletado y refactorización local sin depender de la nube.
- Investigación sobre cuantización extrema: sirve como banco de pruebas para estudiar la degradación de un MoE de 26B comprimido por debajo de 3 bits con KV en 4 bits.
- Despliegue en hardware antiguo: la variante hermana `atlas-10g` del mismo autor reporta funcionamiento en P100 y T4, lo que abre la puerta a inferencia en servidores heredados.

## Benchmarks y rendimiento

| Prueba | Contexto | RTX 3090 (24 GB) | RTX PRO 6000 Blackwell |
|---|---|---|---|
| Prefill | 262K | 1.168,4 tok/s | no disponible |
| Decode | 262K | 64,41 tok/s | no disponible |
| Prefill | 512K | 925,5 tok/s | no disponible |
| Decode | 512K | 45,15 tok/s | no disponible |
| Prefill | 1M | 673,2 tok/s | no disponible |
| Decode | 1M | 29,23 tok/s | no disponible |
| Decode código (sin spec) | 262K | 112 tok/s | 100 tok/s |
| Decode código (con spec) | 262K | 160 tok/s | 394,7 tok/s |
| Decode chat (con spec) | 262K | 113-115 tok/s | 368,5 tok/s |
| Needle-in-a-haystack | 262K / 512K / 1M | 9/9 (100%) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones de rendimiento del motor, no de calidad.

## Requisitos de hardware

- VRAM para 262K tokens: 11,64 GiB en RTX 3090 con `--kv-q4 --dense-fp8` y sin drafting; 13,3-14,5 GB con decodificación especulativa.
- VRAM para 1M tokens: 17,70 GiB en tiempo de ejecución (18,62 GiB con prefiller), quedando 4,67 GiB libres en una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (medido), RTX PRO 6000 Blackwell (medido). Cabe en GPUs de 12-24 GB según la tabla del autor.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 (variante de 12G medida a 236,7/278,3 tok/s) y presumiblemente en RTX 4080/5080 con 16 GB o más.
- Opciones de despliegue: exclusivamente el motor `atlas-ingine`, rama `feat/kvq4-elastic-9g` (commit `61bfecd` o posterior), compilado con CUDA (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"`). No es compatible con vLLM, TGI, llama.cpp ni Ollama en este formato; para esos runners existe la variante GGUF de la colección.
- Throughput: 112-160 tok/s en código y 113-115 tok/s en chat sobre RTX 3090 a 262K; 394,7 tok/s en código sobre RTX PRO 6000 con drafting.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini atlas-exl3-9g (este) | 26,07B MoE (16,96B en safetensors) | 1M | Apache 2.0 | safetensors + atlas-ingine | 115 descargas, 1 like |
| Inkling-2-Mini atlas-12g-ingine | 26,07B MoE | 128K medido | Apache 2.0 | safetensors + atlas-ingine | Variante hermana, mayor precisión MoE |
| Inkling-2-Mini Atlas-Elastic-GGUF | 26,07B MoE | 64K en 12 GB | Apache 2.0 | GGUF + llama.cpp | Variante hermana para runners estándar |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B MoE | no disponible | Apache 2.0 | safetensors | Modelo original |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento real frente a alternativas de otros autores con el mismo tamaño.

## Limitaciones y advertencias

- Es una cuantización por debajo de 3 bits en los expertos: la degradación de calidad frente al modelo base no está cuantificada con benchmarks estándar, solo con pruebas de recuperación needle-in-a-haystack.
- Requiere una rama concreta y reciente del motor `atlas-ingine`; no funciona con herramientas estándar de inferencia, lo que limita la portabilidad y añade riesgo de mantenimiento.
- El autor reporta 26,07B de parámetros, pero el recuento real de safetensors es de 16,96B; la discrepancia no está explicada y conviene tratarla con cautela.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni evaluación de seguridad.
- El pipeline declarado es `image-text-to-text`, pero el codificador visual es un archivo opcional que hay que cargar aparte; sin él, el modelo es solo de texto.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Ecosistema muy reducido (115 descargas, 1 like, creado en noviembre de 2026): no hay validación independiente de las cifras de rendimiento ni de la calidad.
- Las mediciones de velocidad y VRAM provienen del propio autor y de su motor; no se han replicado de forma externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Variante atlas-10g-ingine: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Variante atlas-12g-ingine: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
- Variante GGUF: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
