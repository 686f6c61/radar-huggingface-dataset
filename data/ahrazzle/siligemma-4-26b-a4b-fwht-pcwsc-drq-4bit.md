# ahrazzle/SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit

## Resumen

SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit es una version cuantizada a 4 y 5 bits del modelo multimodal de mezcla de expertos google/gemma-4-26B-A4B-it, publicada por el usuario ahrazzle. El modelo base tiene 26.000 millones de parametros totales con unos 4.000 millones activos por token (MoE), y en esta version los expertos se almacenan a 4 bits, las proyecciones de atencion y vision a 5 bits, y los routers, proyecciones densas, embeddings y normas permanecen en 16 bits. El objetivo declarado es reducir el checkpoint de 48,07 GiB en BF16 a 14,59 GiB de VRAM residente (15,05 GiB en pico), de modo que el modelo completo quepa en una unica GPU de consumo de 16 GB.

Tecnicamente, la ficha combina tres tecnicas: rotacion ortogonal en linea mediante Fast Walsh-Hadamard Transform (Online-FWHT) aplicada en FP32 sobre las activaciones, blanqueado de pesos preconicionado (PC-WSC con a_rel = 0,15) y refinamiento de cuantizacion con amortiguacion (DRQ con beta = 0,10, alpha = 0,30 y 2 rondas). El modelo se carga con transformers usando trust_remote_code=True e incluye kernels Triton fusionados para decodificacion rapida.

Su relevancia actual es practica: demuestra que un modelo MoE multimodal de 26B puede ejecutarse en hardware de consumo manteniendo una calidad muy cercana al original (perplejidad WikiText-2 de 58,8972 frente a 57,9034 del modelo de 16 bits, con 90,82% de coincidencia top-1). No es un modelo nuevo ni un benchmark de razonamiento, sino una compresion verificada del modelo de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), modelo base gemma-4-26B-A4B-it |
| Parametros totales | 14.159.440.894 (pesos completos segun metadatos del Hub; el modelo base se describe como 26B) |
| Parametros activos | Aproximadamente 4B por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (expertos MoE), 5-bit (atencion y vision), 16-bit BF16/FP32 (routers, MLP densos, embeddings, normas) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 (Gemma 4 License) |
| Formato de pesos | safetensors, empaquetado en bits (uint8 con nibbles 4-bit y octetos 5-bit), escalas fp16, ceros uint8, signos int8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas MoE que contienen 3.840 expertos en total, junto con 90 proyecciones MLP densas paralelas y proyecciones de atencion y vision. La cuantizacion se aplica de forma selectiva segun sensibilidad: los expertos (gate_up_proj y down_proj) se almacenan como FwhtAsymInt4Experts con grupo de 128, las 305 proyecciones lineales de atencion de texto y vision como FwhtAsymInt5Linear con grupo de 128, y los 30 routers MoE, los 90 MLP densos, los embeddings atados (embed_tokens/lm_head) y las normas RMSNorm permanecen sin cuantizar en BF16/FP32. La rotacion Kronecker FWHT se aplica en linea sobre las activaciones en FP32 (dimensiones 2816=[2048,512,256] y 704=[512,128,64] para expertos; 1152, 2816, 4096, 4304 y 8192 para atencion y vision), evitando el suelo de divergencia KL de 0,006018 que introducia plegar la rotacion en pesos BF16 y que invertia el 1,641% de las selecciones de router.

El proceso de calibracion se ejecuto en una sola pasada forward sobre 16 pasajes disjuntos de WikiText-2 validation (min_chars=900). El refinamiento DRQ redujo el error de calibracion un 3,87% en expertos y un 4,18% en atencion y vision. Los kernels Triton fusionados multiplican pesos de 4 y 5 bits contra activaciones sin desempaquetarlos, logrando 2,46 veces la velocidad de PyTorch simple. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y comprension de imagenes de alta resolucion: la model card reporta 12/12 en tareas de OCR de alta resolucion, igual que el modelo de 16 bits.
- Mezcla de expertos con enrutamiento por token: aproximadamente 4B parametros activos por token sobre 26B totales.
- Soporte multilingue (etiqueta multilingual, con ingles como idioma principal declarado).
- Carga mediante transformers con trust_remote_code=True y kernels Triton incluidos para decodificacion.
- No se menciona soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Despliegue multimodal en GPU de consumo: el modelo cabe en una GPU de 16 GB (14,59 GiB residentes, 15,05 GiB en pico), lo que permite ejecutar un VLM MoE de 26B en equipos de sobremesa o estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos con OCR: las tareas de OCR de alta resolucion puntuan 12/12, por lo que es adecuado para extraccion de texto de imagenes y documentos escaneados en local.
- Asistentes conversacionales con imagenes: el pipeline image-text-to-text permite construir chatbots que responden preguntas sobre capturas, fotos o diagramas.
- Prototipado e investigacion en local: al cargarse con transformers estandar, sirve para experimentar con modelos MoE multimodales sin infraestructura cloud.
- Evaluacion de tecnicas de cuantizacion: el checkpoint documenta perplejidad, divergencia KL, acuerdo top-1 y Jaccard de routers, lo que lo convierte en referencia practica para comparar metodos de compresion (FWHT, PC-WSC, DRQ).
- Inferencia de bajo coste en entornos con restricciones de VRAM: la decodificacion con kernels Triton alcanza 8,23 tok/s en H200 frente a 3,34 tok/s del fallback PyTorch, adecuado para cargas interactivas modestas.

## Benchmarks y rendimiento

| Metrica | SiliGemma 4-bit/5-bit | Gemma 4 26B-A4B-it 16-bit |
|---|---|---|
| Perplejidad WikiText-2 | 58,8972 | 57,9034 |
| Divergencia KL | 0,064847 | referencia |
| Coincidencia top-1 de tokens | 90,82% | referencia |
| Reemplazo de router (media Jaccard top-8) | 0,03828 (0,9329) | referencia |
| Prompts exactos | 12/12 | 12/12 |
| OCR de alta resolucion | 12/12 | 12/12 |
| Velocidad de decodificacion (H200) | 8,23 tok/s (Triton) / 3,34 tok/s (PyTorch) | 8,76 tok/s |
| VRAM residente / pico | 14,5902 GiB / 15,0461 GiB | 48,07 GiB (BF16) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,5902 GiB residentes y 15,0461 GiB en pico durante decodificacion autoregresiva de 64 tokens; el checkpoint BF16 original ocupa 48,07 GiB (reduccion de 3,29x).
- GPU recomendadas: una GPU de consumo de 16 GB es el objetivo declarado; en H200 se reportan 8,23 tok/s con kernels Triton.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (la model card no especifica modelos concretos).
- Opciones de despliegue: transformers con trust_remote_code=True y kernels Triton incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,23 tok/s en H200 con Triton (94,0% de los 8,76 tok/s del modelo de 16 bits) y 3,34 tok/s con el fallback PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit | 26B totales / ~4B activos | no disponible | 4-bit expertos, 5-bit atencion/vision, 16-bit routers | Apache 2.0 (Gemma 4 License) | Hugging Face, 35 descargas |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / ~4B activos | no disponible | 16-bit BF16 | Apache 2.0 (Gemma 4 License) | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base sin cuantizar: misma arquitectura y licencia, pero 3,29x mas VRAM y una perplejidad ligeramente inferior (57,9034 frente a 58,8972). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad empeora de 57,9034 a 58,8972 y solo el 90,82% de los tokens top-1 coinciden con el modelo original, por lo que puede haber degradacion en tareas sensibles.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion agrava ligeramente este riesgo al introducir error adicional.
- Restricciones de licencia: aunque la etiqueta del Hub indica apache-2.0, la model card enlaza a la Gemma 4 License, que puede imponer condiciones adicionales de uso; conviene revisar el texto de la licencia antes de uso comercial.
- Dependencia de codigo personalizado: requiere trust_remote_code=True y kernels Triton, lo que limita la portabilidad a entornos sin soporte Triton o con versiones de transformers incompatibles.
- Contexto e idiomas: no se especifica la longitud de contexto; el soporte multilingue se declara pero solo el ingles aparece como idioma principal.
- Adopcion muy baja: 35 descargas y 0 likes en el momento de la consulta, sin verificacion independiente de la comunidad.
- La comparacion de rendimiento se realizo en H200, no en GPU de consumo, por lo que el throughput en 16 GB puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
