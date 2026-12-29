# mlboydaisuke/embeddinggemma-300m-coreml

## Resumen

`mlboydaisuke/embeddinggemma-300m-coreml` es una conversion a CoreML de `google/embeddinggemma-300m` , el modelo de embeddings de frases de Google basado en la arquitectura Gemma 3 y orientado a ejecucion en dispositivo («on-device»). El autor de la conversion es mlboydaisuke y la distribuye como un bundle con un encoder bidireccional stateless compilado en fp16, tokenizer y un JSON de contrato de entrada/salida. Su proposito es permitir generacion de embeddings (similitud semantica, busqueda semantica, RAG) directamente en iPhone, iPad y macOS sin salida a red.

La relevancia tecnica esta en la optimizacion para el Apple Neural Engine: segun la model card se alcanza un 99,80 % de residencia en ANE (1950 de 1954 operaciones despachadas, verificado con `MLComputePlan` en macOS 26) mediante reescalado del flujo residual y una normalizacion L2 segura en fp16. Incluye dimensiones Matryoshka (768/512/256/128) para truncar embeddings y reducir coste, y prefijos de tarea para separar consulta y documento en pipelines de recuperacion.

El bundle publicado esta construido con `max_seq_len=128` y un unico fichero `encoder.mlmodelc` de 588 MB en fp16; el repo completo ocupa 1,0 GB. La licencia heredada es la de los terminos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional stateless derivado de Gemma 3 (comportamiento siames; no se detalla si es transformer denso o hibrido en la informacion disponible) |
| Parametros totales | 300M (segun nombre del modelo base `google/embeddinggemma-300m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens en el bundle publicado (`max_seq_len=128`); el pipeline admite reconstruccion con `--max-seq-len 2048` |
| Tipos de cuantizacion | fp16 (pesos y activaciones del encoder; 588 MB) |
| Idiomas soportados | Multilingue |
| Licencia | Gemma terms of use (Google) |
| Formato de pesos | CoreML (`encoder.mlmodelc/` compilado) + `model_config.json` + `hf_model/` (tokenizer) |

Contrato de E/S:

| Entrada/Salida | Forma | Tipo |
|---|---|---|
| `input_ids` | (1, 128) | int32 |
| `attention_mask` | (1, 128) | fp16 (1.0 valido, 0.0 padding) |
| `embedding` | (1, 768) | fp16, norma L2 unitaria |

## Arquitectura y entrenamiento

La conversion parte de `google/embeddinggemma-300m` y produce un encoder sin estado (sin cache KV, sin bucle autoregresivo) que se ejecuta en una sola pasada. El modelo original de Google proporciona las dimensiones Matryoshka (768, 512, 256 y 128) y los prefijos de tarea para consulta y documento; la conversion respeta ambos mecanismos. La model card del autor no detalla los datos de entrenamiento originales, ni si hubo RLHF/DPO u otras etapas de ajuste; esos datos corresponderian al modelo base de Google y no se describen en la informacion disponible.

La contribucion tecnica de esta version es la optimizacion para el Apple Neural Engine: (1) reescalado del flujo residual con reajuste semantico-preservante para encajar en fp16; (2) una normalizacion L2 ajustada a fp16 que divide primero por el maximo absoluto para mantener acotado `sum(x²)`; (3) objetivo de despliegue iOS 26 / macOS 26. El resultado declarado es 1950/1954 operaciones despachadas al ANE (99,80 %). La verificacion de similitud del autor arroja `cosine("cat sat on mat", "feline rested on rug") = 0.7345` y `cosine("cat sat on mat", "quantum mechanics") = 0.4650`.

## Capacidades

- Generacion de embeddings de frases con norma L2 unitaria y salida de 768 dimensiones.
- Dimensiones Matryoshka truncables a 512, 256 y 128 (recortando las dimensiones finales y renormalizando).
- Prefijos de tarea para recuperacion: `retrievalQuery` y `retrievalDocument`, pensados para pipelines RAG.
- Similitud semantica entre textos mediante producto escalar o coseno.
- Soporte multilingue heredado del modelo base.
- Ejecucion local en dispositivo en iOS 18+/iOS 26 y macOS 15+/macOS 26 mediante el paquete Swift `CoreMLLLM`.
- Descarga y carga del bundle desde el propio paquete (`EmbeddingGemma.downloadAndLoad`, `Gemma3BundleDownloader.download`).
- No dispone de generacion de texto, tool calling, vision, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica local en apps iOS/macOS: indexar notas, correos o archivos y calcular similitud coseno contra una consulta sin enviar datos a servidores, aprovechando la ejecucion en ANE.
- RAG en dispositivo con salvaguardas de privacidad: usar el prefijo `retrievalQuery` en la pregunta y `retrievalDocument` al indexar documentos, y recuperar fragmentos antes de enviar solo el contexto minimo a un LLM.
- Deteccion de duplicados y agrupacion tematica de entradas (por ejemplo, tickets de soporte): embeddings de 256 o 128 dimensiones via Matryoshka para reducir memoria y coste de comparacion.
- Deduplicacion en aplicaciones de fotos o galerias de medios: embedding de descripciones y titulos para agrupar contenido similar.
- Clasificacion y enrutado ligero: representar categorias con embeddings y asignar un texto a la etiqueta mas cercana en una app de gestion de tareas o correo.
- Recomendacion de contenido en edicion: similitud entre articulos o productos empleando dimensiones reducidas para almacenar el indice en memoria del dispositivo.
- Filtros anti-abuso locales: similitud contra patrones conocidos en el propio aparato para marcar mensajes similares sin exponer contenido.
- Autocompletado de busquedas internas: representar el historial de consultas y proponer sugerencias similares con latencia baja en ANE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, HumanEval, GSM8K, etc.) en la informacion disponible. Unicamente se documentan dos comprobaciones cualitativas de similitud coseno:

| Comprobacion | Coseno |
|---|---|
| `"cat sat on mat"` vs. `"feline rested on rug"` | 0.7345 (similar) |
| `"cat sat on mat"` vs. `"quantum mechanics"` | 0.4650 (distinto) |

Y una metrica de ocupacion de hardware: 1950/1954 operaciones en Apple Neural Engine (99,80 %) medidas con `MLComputePlan` en macOS 26.

## Requisitos de hardware

- VRAM/almacenamiento: 588 MB para el encoder `.mlmodelc` en fp16; 1,0 GB para el repo completo. En Apple Silicon la memoria es unificada y el coste en ANE no consume VRAM discreta.
- Hardware objetivo: Apple Neural Engine en chips de la serie A y M (iOS 26 / macOS 26 como objetivo de compilacion; el paquete Swift requiere iOS 18+ / macOS 15+).
- No aplica en GPU NVIDIA, AMD ni en CPU x86: el formato CoreML esta pensado para el stack de Apple.
- Despliegue: paquete Swift `CoreMLLLM` desde `https://github.com/john-rocky/CoreML-LLM`; descarga y carga del bundle dentro de la app. La model card no menciona compatibilidad con Ollama, vLLM, llama.cpp, TGI u otros backends.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada. Se espera baja latencia por la residencia en ANE, pero no hay cifras publicadas.
- Limitacion operativa: el bundle actual procesa un maximo de 128 tokens por documento; para entradas mas largas es preciso regenerar con `python conversion/build_embeddinggemma_bundle.py --max-seq-len 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| EmbeddingGemma-300M CoreML (este) | 300M | 128 (bundle) / hasta 2048 regenerando | CoreML (.mlmodelc, fp16) | Gemma terms | Ejecucion en ANE, 99,80 % de residencia |
| `google/embeddinggemma-300m` | 300M | no disponible en la informacion | safetensors (Hugging Face) | Gemma terms | Modelo base oficial; requiere stack ML generico (PyTorch/ONNX) |
| Otros modelos de embedding multilingues multilingues de la misma familia | no disponible | no disponible | no disponible | no disponible | No se detalla en la informacion proporcionada |

## Limitaciones y advertencias

- El bundle publicado esta limitado a `max_seq_len=128`; textos mas largos se truncan y pueden distorsionar embeddings de documentos extensos. Es necesario reconstruir el bundle con `--max-seq-len 2048` o trocear manualmente.
- Es exclusivamente un modelo de embeddings: no genera texto, no responde preguntas ni ejecuta agentes. No debe confundirse con un LLM conversacional.
- Solo funciona en el ecosistema Apple (CoreML/ANE); no hay pesos equivalentes en safetensors, GGUF u ONNX dentro de este repo.
- El modelo base es multilingue, pero la model card no aporta evaluacion de calidad por idioma ni sesgos; se recomienda validar en el idioma y dominio de uso.
- Riesgo de alucinacion no aplica en el mismo sentido que en un generador, pero si el riesgo de resultados espurios en similitud semantica: el ejemplo del autor muestra coseno 0.4650 entre dos frases totalmente distintas, lo que exige umbrales calibrados por dominio en lugar de valores fijos.
- Advertencia de licencia: hereda los terminos de uso de Gemma de Google; el uso comercial y la redistribucion estan sujetos a esos terminos y no a un licencia permisiva tipo MIT/Apache.
- El bundle se compila con objetivo iOS 26 / macOS 26; en versiones anteriores el paquete Swift declara soporte iOS 18+/macOS 15+, pero la residencia en ANE y el rendimiento pueden diferir.
- El autor reconoce 4 de 1954 operaciones fuera del ANE; aunque minoritario, implica que no es un 100 % puro en unicamente ANE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/embeddinggemma-300m-coreml
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Paquete Swift CoreML-LLM: https://github.com/john-rocky/CoreML-LLM
- Codigo de integracion Swift (`Gemma3EmbeddingGemma.swift`): https://github.com/john-rocky/CoreML-LLM/blob/main/Sources/CoreMLLLM/Gemma3EmbeddingGemma.swift
- Coleccion Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Solicitudes de exportacion on-device: https://github.com/john-rocky/on-device-requests
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
