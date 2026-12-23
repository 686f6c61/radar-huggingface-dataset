# Emansec/Muse-Glimmer-1.5-Nano-IQ3X-SurgMix

## Resumen

Muse Glimmer 1.5 Nano IQ3X-SurgMix es una cuantizacion GGUF de precision mixta del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario Emansec. El modelo base tiene 27.854.794.240 parametros de texto (etiquetado comercialmente como 30B) y conserva las 52 capas completas sin poda. La cuantizacion reduce el peso de 27,58 GiB en Q8_0 a 12,68 GiB, un 54,0% menos, con una deriva de perplejidad en WikiText-2 de solo +3,06% (5,8811 frente a 5,7066) y una precision de 30/30 en el conjunto interno bench30.

El autor emplea una metodologia propia llamada SurgMix, que combina una matriz de importancia (imatrix) calculada sobre las 52 capas con asignacion de precision por bloques: capas frontera e intermedias clave en IQ4_NL, matrices que escriben en el flujo residual en IQ4_XS y el resto en IQ3_XXS. El repositorio incluye ademas un borrador especulativo DFlash-2 en INT4-Q4_K, lo que permite decodificacion especulativa con contexto declarado de 1M tokens sobre una unica GPU de 16-24 GB.

Es relevante ahora porque demuestra que una cuantizacion quirurgica por capas puede superar a la poda uniforme de FFN o de profundidad en la frontera de Pareto tamano/precision, y porque habilita modelos de ~28B parametros con ventanas de contexto muy largas en hardware consumer y de gama profesional de bajo coste (por ejemplo, NVIDIA L4 de 23 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion GQA (ratio 16:1), 52 capas; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (contexto completo declarado, con DFlash-2) |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, IQ4_NL (mezcla de precision por bloques, ~3,4 bpw de media); borrador especulativo DFlash-2 INT4-Q4_K |
| Idiomas soportados | Ingles (en), portugues (pt), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atencion por grupos de consultas (GQA) en proporcion 16:1, lo que hace que las matrices k y v representen solo el 0,64% de los pesos. El desglose de parametros de texto es: bloques FFN (gate, up, down) con 20,73B de parametros (74,4%), atencion con 4,43B (15,9%) y vocabulario (token_embd y output) con 2,69B (9,7%). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion de esta ficha es la cuantizacion SurgMix, que aplica cuatro reglas: (1) imatrix de 52 capas sin fallos, calculada con 40 fragmentos de 512 tokens sobre un corpus mixto de ingles, Python, CUDA, matematicas, JSON y portugues; (2) proteccion de capas frontera (L0, L36 y L51) en IQ4_NL a 4,50 bpw; (3) proteccion de matrices que escriben en el flujo residual (attn_output y ffn_down) en IQ4_XS; y (4) el resto en IQ3_XXS. El resultado se compara en el propio repositorio con una poda uniforme de ancho de FFN (-10,3%) y con poda de capas, que quedan dominadas en la curva de Pareto. El repositorio tambien incluye el borrador DFlash-2 para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: los demos del repositorio muestran salidas de Three.js (dioramas 3D con animaciones y luces) y SVG vectorial generados en una sola pasada.
- Contexto largo: 1M tokens declarados, con pruebas Needle 8K y 128K superadas en una L4.
- Decodificacion especulativa mediante el borrador DFlash-2 incluido en el repositorio.
- Capacidades multilingues limitadas a ingles y portugues (etiqueta multilingual sin detalle adicional).
- Modelo "uncensored" segun la nomenclatura del modelo base, sin filtros de contenido restrictivos declarados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de codigo front-end en una sola pasada: el modelo produce archivos completos de Three.js y SVG (hasta 542 lineas y 25.303 voxeles en los demos) con velocidades de 66-72 tok/s en una L4, adecuado para prototipado rapido de visualizaciones.
- Analisis de documentos largos con contexto de 1M tokens: permite cargar repositorios completos o libros enteros y hacer preguntas Needle sin trocear, gracias a la ventana extendida y a la decodificacion especulativa que mantiene el throughput.
- Despliegue en hardware de gama media: con 12,68 GiB de pesos y 14,33 GiB de VRAM totales con DFlash-2, cabe en GPUs de 16-24 GB (L4, RTX 4090, A10), lo que facilita servir un modelo de ~28B en infraestructura asequible.
- Asistente multilingue ingles-portugues: para atencion al cliente o generacion de contenido en ambos idiomas, aprovechando las etiquetas en y pt y el corpus de calibracion que incluye portugues.
- Generacion de codigo en pipelines de CI/CD: el tamano reducido y la compatibilidad con llama.cpp permiten integraciones ligeras para generacion de tests, documentacion o scripts, aunque el soporte de tool calling no esta confirmado.
- Investigacion sobre cuantizacion: el repositorio documenta 16 configuraciones de compresion, la curva de Pareto y las recetas de lanzamiento, util como referencia reproducible para estudiar precision mixta por capas.
- Chat conversacional sin restricciones de contenido: el modelo base es "uncensored", orientado a casos donde se requiere menor rechazo de peticiones, con las advertencias legales y de seguridad correspondientes.

## Benchmarks y rendimiento

| Metrica | Q8_0 (52L) | GSQ-RCO-IQ4_NL (4-bit) | Nano IQ3X-SurgMix |
|---|---:|---:|---:|
| Tamano GGUF | 27,58 GiB (29,61 GB) | 17,00 GiB (18,26 GB) | 12,68 GiB (13,61 GB, -54,0%) |
| VRAM con DFlash-2 (llama-server) | >27,6 GiB (OOM en 23 GB) | 18,65 GiB (3,8 GiB libres) | 14,33 GiB (8,2 GiB libres en L4) |
| WikiText-2 PPL (20 ch, c=2048) | 5,7066 ± 0,0967 | 5,7380 ± 0,0974 (+0,55%) | 5,8811 ± 0,0991 (+3,06%) |
| bench30 Greedy Accuracy | 30/30 (100,0%) | 30/30 (100,0%) | 30/30 (100,0%) |
| Needle 8K (1M seal2, L4) | n/a | 19,05 tok/s (PASS) | 23,09 tok/s (8K) / 23,42 tok/s (128K, PASS) |
| seppia_nano_best d7 JSON (1M seal2) | n/a | 65,49 tok/s | 76,19-76,96 tok/s (+16,3%-17,5%) |
| seppia_nano_best d15 Peak (1M seal2) | n/a | 73,95 tok/s | 83,80-86,21 tok/s (+13,3%-16,6%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los demos visuales reportan picos de 66,5-72,0 tok/s en una L4 con llama-server y DFlash-2.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,33 GiB con el borrador DFlash-2 en llama-server (8,2 GiB libres en una L4 de 23 GB); sin borrador, el peso puro es de 12,68 GiB.
- GPU recomendadas: NVIDIA L4 (23 GB) es la plataforma de referencia del autor; tambien cabe en RTX 4090 (24 GB), A10 (24 GB) y GPUs de 16 GB con margen ajustado (el autor menciona notas para 16 GB y T4 en ENGINE_AND_KV_GUIDE.md).
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB con holgura; en 16 GB requiere revisar la guia de KV cache del repositorio.
- Opciones de despliegue: llama.cpp / llama-server con flag --dflash para decodificacion especulativa; el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: 23,09-23,42 tok/s en Needle 8K/128K, 76-77 tok/s en JSON d7 y 83,8-86,2 tok/s en pico d15, medidos en una L4 con 1M seal2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Muse Glimmer 1.5 Nano IQ3X-SurgMix | 27,85B | 1M | 12,68 GiB | Apache 2.0 | Cuantizacion IQ3X-SurgMix con DFlash-2 incluido |
| Muse Glimmer 1.5 30B Uncensored (base, Q8_0) | 27,85B | 1M | 27,58 GiB | Apache 2.0 | Modelo base sin cuantizar; no cabe en 23 GB con DFlash-2 |
| GSQ-RCO-IQ4_NL (cuantizacion 4-bit del mismo base) | 27,85B | 1M | 17,00 GiB | Apache 2.0 | Mas preciso (+0,55% PPL) pero 4,3 GiB mas grande y 13-17% mas lento |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, familias Qwen o Llama de ~30B) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- La cuantizacion a ~3,4 bpw introduce una deriva de perplejidad de +3,06% en WikiText-2; en tareas sensibles a precision numerica o matematicas complejas puede degradarse mas que en bench30.
- El modelo base es "uncensored": puede generar contenido sensible sin rechazo, lo que exige moderacion externa en produccion.
- Idiomas soportados limitados a ingles y portugues; el rendimiento en castellano no esta documentado.
- La ventana de 1M tokens depende de la configuracion de KV cache y del borrador DFlash-2; en GPUs de 16 GB puede requerir reducir el contexto efectivo.
- Soporte de tool calling, function calling y agentes multi-paso no confirmado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base "uncensored" puede conllevar obligaciones adicionales de moderacion segun jurisdiccion.
- Los benchmarks reportados (bench30, Needle, seppia_nano_best) son internos del autor y no equivalen a evaluaciones estandar independientes.
- El repositorio tiene 0 likes y 1.762 descargas en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emansec/Muse-Glimmer-1.5-Nano-IQ3X-SurgMix
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- GitHub del autor: https://github.com/emansecio
- LinkedIn del autor: https://www.linkedin.com/in/thiagovelsa
- Guia de motor y KV cache (referenciada en el README): ENGINE_AND_KV_GUIDE.md dentro del repositorio
