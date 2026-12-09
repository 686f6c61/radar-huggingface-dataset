# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE es un paquete de runtime cuantizado publicado por el laboratorio independiente local-inference-lab sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No es un modelo nuevo: es una distribucion de pesos comprimidos a 2,350 bits por peso (bpw) mediante una tecnica propia denominada Hybrid TrellisMX, con escalas CSF inline sin perdida (2,389 bpw efectivos) y destilacion con conciencia de cuantizacion (QAD-v5) a rango completo. El paquete esta pensado para servir el modelo completo, con sus 40 capas y 384 expertos por capa, sin poda de expertos, sobre una unica GPU.

La relevancia de esta publicacion es de infraestructura: permite ejecutar un modelo multimodal de gran tamano en una sola GPU SM120 (probada en una RTX PRO 6000 Blackwell de 96 GB y verificada bajo un limite de VRAM de 32 GB en una RTX 5090) mediante offload zero-copy de expertos desde RAM a VRAM a velocidad variable, con un predictor de offload aprendido (v3_full) y una politica de eviccion slru. El formato solo es cargable por Flare, el runtime de inferencia nativo en Rust de NVIDIA (hyperflare-inference); no funciona con Transformers, vLLM, SGLang ni llama.cpp.

El repositorio ocupa 385 GB e incluye unicamente el nucleo de runtime firmado en la revision gb202. La licencia es MIT. Los pesos cuantizados son matematicamente identicos a los de la release hermana TP=2, con una KLD medida de 0,106979 en FP64 sobre B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek-V4.1-Flash-1017), 40 capas, 384 expertos por capa |
| Parametros totales | no disponible (el modelo base no publica cifra explicita en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 2,25M tokens de KV cache en configuracion de 96 GB; 1,11M+ en RTX 5090 de 32 GB; configurable hasta ~32,1M con --pool-vram-memory 44G |
| Tipos de cuantizacion | Hybrid TrellisMX 2,350 bpw (2,389 bpw con escalas CSF inline); formatos E2M1, E4M3, MXFP8, NVFP4, FP8; predictor en INT8 Tensor Core |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | runtime Flare propietario (no safetensors, no GGUF); revision gb202 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 384 expertos por capa, sin poda en esta distribucion. La cuantizacion Hybrid TrellisMX combina varios formatos de baja precision (E2M1, E4M3, MXFP8, NVFP4, FP8) bajo un esquema de tasa variable, con escalas CSF inline sin perdida. El proceso de compresion incluye Quantization-Aware Distillation v5 a rango completo, y los pesos resultantes se fusionaron de TP=2 a TP=1 sin recuantizacion adicional, por lo que la calidad es identica a la release hermana.

La innovacion principal no esta en los pesos sino en el runtime: offload zero-copy de expertos de RAM a VRAM con tasa variable, un predictor de offload aprendido (v3_full) entrenado con 962K tokens exactos a 2,35 bpw y 4K-16K tokens de contexto largo, knapsack ponderado por bytes (hit_rate / expert_bytes), predictor MLP/GRU cuantizado a INT8 con ShadowRecur y defer_join, eviccion slru resistente a barridos, doble horizonte k=4 con ram_far_dma y pesos de supervivencia de tokens admitidos basados en draft_confidence de DSpark. El runtime es Rust nativo, sin Python ni compilacion en tiempo de ejecucion, sobre NVIDIA/hyperflare-inference@main (>= 6de4d16).

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 2,25M tokens de KV cache en 96 GB).
- Vision multimodal de extremo a extremo (pipeline image-text-to-text; verificacion E2E 12/12).
- Tool calling y function calling (verificacion funcional 14/14 sin errores de transferencia).
- Razonamiento multi-paso y agentes con soporte de decodificacion especulativa (DSpark).
- Capacidades multilingues: no disponibles en la informacion.
- Modo de contexto largo con prueba needle superada en 8K, 24K y 48K (24/24).
- Prefill en frio de hasta 7.217 tok/s en 93,5K tokens.

## Casos de uso

- Inferencia de un MoE multimodal grande en una sola GPU: el offload RAM-VRAM permite servir el modelo completo con 384 expertos por capa en una RTX PRO 6000 de 96 GB, sin necesidad de un nodo multi-GPU.
- Despliegue en estaciones de trabajo con 32 GB de VRAM: verificado en RTX 5090 con 1,11M+ tokens de KV cache, adecuado para prototipos y evaluacion local de un modelo de frontera.
- Atencion al cliente multi-turno con contexto largo: la KV cache de 2,25M tokens y el tool calling verificado permiten gestionar conversaciones extensas con llamadas a sistemas externos.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con vision E2E permite procesar capturas, diagramas y texto combinado en un solo flujo.
- Razonamiento agentico con decodificacion especulativa: el soporte de DSpark y multi-step reasoning encaja en pipelines de agentes que encadenan herramientas y verificaciones.
- Procesamiento por lotes con concurrencia moderada: 121,93 tok/s agregados a C=4 y 108,88 tok/s a C=16 en una sola GPU, util para servir varios usuarios sin cluster.
- Evaluacion comparativa de cuantizacion: la KLD documentada (0,106979) y las pruebas funcionales permiten medir el impacto de la compresion a 2,35 bpw frente al modelo original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD FP64 B200 (128 x 8.192) | 0,106979; Top-1 90,34% |
| KLD FP64 B200 (512 x 2.048) | 0,067734; Top-1 91,10% |
| Decode adaptativo C=1 | 119,84 tok/s por usuario (104,52 sostenido, 20,28 ms/step) |
| Decode adaptativo C=4 | 121,93 tok/s agregado (44,25 por usuario) |
| Decode adaptativo C=8 | 113,70 tok/s agregado (18,85 por usuario) |
| Decode adaptativo C=16 | 108,88 tok/s agregado (9,17 por usuario) |
| Decode fijo W8 C=1 | 112,04 tok/s (99,48 sostenido) |
| Contexto largo 9K | 110,28 tok/s medio, pico 128,99 tok/s |
| Prefill en frio 11,7K | 6.290 tok/s |
| Prefill en frio 46,7K | 7.062 tok/s |
| Prefill en frio 93,5K | 7.217 tok/s |
| Verificacion funcional | Tool-calling 14/14, vision 12/12, needle 24/24 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 70.400M recomendados en GPU de 96 GB (RTX PRO 6000 Blackwell); 6.000M en RTX 5090 de 32 GB con --memory-limit 32000M; configurable a 64G (~7,98M KV) o 44G (~32,1M KV).
- RAM: ~340 GiB por defecto; ~170-185 GiB con --embedding-table-storage disk y cache de 16G, manteniendo 148,71 GiB de expertos en RAM (0 B de lecturas SSD del MoE).
- GPU recomendadas: NVIDIA SM120 (RTX PRO 6000 Blackwell 96 GB, RTX 5090 32 GB); B200 para medicion de KLD.
- Cabe en GPU de consumo: si, verificado en RTX 5090 de 32 GB.
- Despliegue: exclusivamente Flare (imagen ghcr.io/local-inference-lab/flare:release, Rust nativo); no compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni SGLang.
- Latencia: 20,28 ms/step a C=1 adaptativo; throughput de 104,52 a 121,93 tok/s segun concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Este paquete (TP=1 offload) | MoE 40 capas, 384 expertos/capa | 2,25M KV en 96 GB | MIT | Flare | 104-122 tok/s, 1 GPU |
| Release hermana TP=2 (mismos pesos) | identico | identico | MIT | Flare | hasta 341,8 tok/s C=1 y 971,6 tok/s C=16 con 2x96 GB |
| Modelo base DeepSeek-V4.1-Flash-1017 | identico | no disponible | no disponible | no disponible | referencia sin cuantizar |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cargable por Flare; el formato no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad.
- Requiere hardware SM120 (Blackwell) y PCIe Gen5 para rendimiento optimo; el offload depende de ancho de banda PCIe.
- Consumo de RAM muy elevado (~340 GiB por defecto), mitigable con almacenamiento en disco de la tabla de embeddings.
- La cuantizacion a 2,35 bpw introduce degradacion medida (KLD 0,106979); no es equivalente al modelo sin cuantizar.
- Idiomas soportados no documentados; riesgo de comportamiento irregular fuera de los idiomas del modelo base.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se documentan evaluaciones de sesgo.
- Paquete de runtime con solo 50 descargas y 2 likes: ecosistema pequeno, menor soporte comunitario.
- La licencia MIT aplica al paquete; conviene verificar la licencia del modelo base antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE
- Release hermana TP=2: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Revision gb202: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime upstream: https://github.com/NVIDIA/hyperflare-inference
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release
