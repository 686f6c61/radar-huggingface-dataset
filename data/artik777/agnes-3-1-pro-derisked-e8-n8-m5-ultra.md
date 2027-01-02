# artik777/Agnes-3.1-Pro-DERISKED-E8-N8-M5-Ultra

## Resumen

Agnes-3.1-Pro-DERISKED-E8-N8-M5-Ultra es un archivo cuantizado en 8 bits de Agnes-3.1-Pro-DERISKED, empaquetado de forma nativa para Apple Silicon (concretamente Mac Studio M5 Ultra con Metal 4.0 NAX) por el usuario artik777. Se trata de un modelo de lenguaje de tipo MoE (Mixture of Experts) con arquitectura híbrida Gated DeltaNet + atención global, 56 capas, 512 expertos por capa con top-10 y un total de 198B parámetros (147B del LM con 8,3B activos más 51,2B en embeddings N-Gram PLE).

El paquete está diseñado para ejecutarse con el motor de inferencia propietario `agnes_metal`, escrito en C++20 / Objective-C++ con Metal 4.0, lo que lo convierte en una propuesta muy específica para hardware Apple de gama alta. Incluye decodificación especulativa mediante el drafter DFlash-2 (Apache-2.0) y una receta de cuantización propia denominada E8-N8 RTN-FP16 sin clipping.

Su relevancia radica en ofrecer un formato pre-empaquetado, verificado con SHA-256 y optimizado para memoria unificada de Apple (135 GiB de RAM cableada), con velocidades de decodificación de hasta 153 tok/s en JSON estructurado sobre un chip M5 Ultra de 80 núcleos gráficos y 256 GiB de memoria. Es, por tanto, un artefacto de nicho orientado a entornos macOS de gama muy alta, no a despliegues estándar en Linux o CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 56 capas, 42 Gated DeltaNet + 14 Global Attention con QSA Sparse Indexer, 512 expertos/capa top-10 |
| Parametros totales | 198B segun model card (147B LM + 51,2B N-Gram PLE); 61.639.028.691 en metadatos del Hub (solo pesos safetensors declarados) |
| Parametros activos | 8,3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 G64 (expertos MoE enrutados), Q8 G32 (embeddings N-Gram PLE), BF16 en disco para denso/atencion/router/LM head (Q8 G64 opcional al cargar) |
| Idiomas soportados | Ingles, ruso, chino, multilingue |
| Licencia | Qwen Community License 1.0 (derivada de Blackfrost-Research/Agnes-3.1-Pro-DERISKED) |
| Formato de pesos | safetensors (139 shards, 204,28 GiB) |

## Arquitectura y entrenamiento

El modelo base es Agnes-3.1-Pro-DERISKED, cuyo upstream es Agnes-AI/Agnes-3.1-Pro. La arquitectura combina dos mecanismos: capas Gated DeltaNet (una variante de attention lineal recurrente, 42 de las 56 capas) y capas de atención global con un indexador disperso QSA (14 capas). El bloque MoE usa 512 expertos por capa con enrutamiento top-10, lo que reduce los parámetros activos a 8,3B de los 147B del LM. Adicionalmente incorpora 51,2B parámetros en embeddings N-Gram PLE (128 shards), un componente poco común que probablemente actúa como memoria léxica o de n-gramas.

El paquete cuantizado aplica una receta "E8-N8 RTN-FP16 sin clipping": cuantización afín Q8 con granularidad de grupo 64 para los expertos MoE y grupo 32 para los embeddings N-Gram, con escalas y sesgos en FP16 de 10 bits. Las capas densas, atención, router, hyper-connections y LM head se guardan en BF16 en disco y pueden cuantizarse a Q8 G64 al cargar. No hay información disponible sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Sí se indica que el modelo admite decodificación especulativa mediante el drafter DFlash-2 (1,12 GiB, licencia Apache-2.0).

## Capacidades

- Generación de texto conversacional y prompt-to-completion (pipeline `text-generation`).
- Modo "no-think" mencionado en el script de ejemplo; la model card no describe explícitamente un modo de razonamiento extendido.
- Generación de código (se muestran ejemplos de Python, como una implementación de LRU cache).
- Generación de JSON estructurado (rendimiento medido en la tabla de benchmarks).
- Multilingüe: inglés, ruso, chino y otras lenguas.
- Servidor local compatible con OpenAI (`/v1/chat/completions` con SSE streaming).
- Decodificación especulativa con DFlash-2 (adaptativa C=1 en prosa).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Inferencia local en Mac Studio M5 Ultra: ejecución de un modelo de ~198B parámetros en memoria unificada de Apple sin GPUs dedicadas, usando el motor `agnes_metal` con Metal 4.0 NAX. Adecuado para desarrolladores que quieren un LLM grande en un único equipo macOS.
- Asistente de programación en local: el modelo genera código (el ejemplo incluido produce una implementación de LRU cache en Python) a velocidades de 131,6 tok/s con decodificación especulativa. Útil para autocompletado o generación de snippets en entornos sin acceso a la nube.
- Generación de JSON estructurado a alta velocidad: 153,3 tok/s en modo DFlash-2 estructurado, lo que lo hace viable para pipelines de extracción de datos o generación de salidas con esquema fijo.
- Servidor compatible con OpenAI en red local: el script `tools/agnes_server.py` expone `/v1/chat/completions`, permitiendo integrar el modelo en aplicaciones existentes que hablan la API de OpenAI sin modificar el cliente.
- Experimentación con arquitecturas híbridas Gated DeltaNet + atención global: el modelo sirve para investigar el comportamiento de attention lineal recurrente frente a atención global en tareas largas, siempre que se tenga el hardware adecuado.
- Conversación multilingüe en inglés, ruso y chino: el modelo declara soporte explícito para estos idiomas, útil para prototipos de asistentes multilingües en entornos Apple.
- Evaluación de cuantización y fidelidad: el paquete incluye métricas KL sobre vocabulario completo (32 prompts held-out, Top-1 32/32) que permiten a investigadores reproducir y comparar técnicas de cuantización afín sin clipping.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Mac Studio M5 Ultra, 256 GiB, FP64, vocabulario 248.320, 32 prompts held-out):

| Metrica | Valor |
|---|---|
| Mean Forward KL | 0,005926 |
| Max KL | 0,044406 |
| Fidelidad (100·exp(-KL)) | 99,4091% |
| Top-1 | 32/32 |
| RAM cableada | 135 GiB |

End-to-end sobre 56 capas + 51,2B N-Gram + LM head de 248K:

| Carga | Throughput | Detalle |
|---|---|---|
| Prefill 2K en caliente (M=2048) | 1.729,5 tok/s (1.734,3 tok/s GPU) | 1.184 ms, G64 W8A8 NAX |
| DFlash-2 JSON estructurado | 153,3 tok/s | 5,9–6,1 tok/step |
| DFlash-2 código Python | 131,6 tok/s | 4,95 tok/step |
| DFlash-2 prosa (C=1 adaptativo) | 79,0 tok/s | Cambio a C=1 en step 6 |
| Decode C=1 sin drafter | 75,5–77,1 tok/s (82–84 GPU) | ~710 GB/s sostenidos |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- RAM: 135 GiB cableados en Mac Studio M5 Ultra con 256 GiB de memoria unificada; el archivo en disco ocupa 204,28 GiB (139 shards).
- GPU: Apple Mac Studio M5 Ultra con 80 núcleos gráficos (Metal 4.0 NAX). No se soporta CUDA, ROCm ni GPUs NVIDIA/AMD.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en Apple Silicon de gama inferior por el requisito de memoria unificada.
- Despliegue: motor `agnes_metal` (C++20/Objective-C++ con Metal 4.0), compilado con `make -j8`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El servidor HTTP local `tools/agnes_server.py` es compatible con la API de OpenAI.
- Drafter opcional DFlash-2: 1,12 GiB adicionales en disco.
- Latencia y throughput: ver tabla de benchmarks (prefill 1.729,5 tok/s, decode 75–153 tok/s según carga).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con modelos de la misma categoría (MoE de ~200B parámetros) ni referencias a alternativas ejecutables en Apple Silicon con Metal 4.0.

## Limitaciones y advertencias

- El paquete solo funciona con el motor `agnes_metal` en Apple Silicon con Metal 4.0 (M5 Ultra). No es portable a CUDA, ROCm ni a frameworks estándar como vLLM o llama.cpp.
- Requiere 135 GiB de memoria unificada y un M5 Ultra de 80 núcleos GPU; no es ejecutable en portátiles ni en Macs con menos de 256 GiB.
- Licencia Qwen Community License 1.0 (derivada): debe revisarse íntegramente antes de uso comercial; la model card remite a `MODEL-LICENSE` y no detalla restricciones adicionales.
- El drafter DFlash-2 tiene licencia Apache-2.0, separada de la del modelo.
- No hay datos sobre sesgos, tasas de alucinación, ventana de contexto ni evaluación en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta evaluar fiabilidad en producción.
- El autor declara que el modelo base fue "derisked" pero no se documentan los cambios respecto al upstream Agnes-AI/Agnes-3.1-Pro.
- La cifra de 198B parámetros de la model card no coincide con los 61.639.028.691 parámetros declarados en los metadatos del Hub; debe tenerse en cuenta al planificar despliegues.
- La decodificación especulativa requiere el drafter DFlash-2 descargado aparte; sin él el rendimiento baja a 75–77 tok/s.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/artik777/Agnes-3.1-Pro-DERISKED-E8-N8-M5-Ultra
- Modelo base (DERISKED): https://huggingface.co/Blackfrost-Research/Agnes-3.1-Pro-DERISKED
- Drafter: https://huggingface.co/Dyluhn/Agnes-3.1-Pro-DFlash2
- Motor de inferencia: https://github.com/artik777/Agnes-3.1-Pro-Mac-Studio-M5-Ultra
- Licencia (Qwen Community License 1.0): https://huggingface.co/artik777/Agnes-3.1-Pro-DERISKED-E8-N8-M5-Ultra/blob/main/MODEL-LICENSE
