# Atlas3D/Qwen3.8-27B-atlas-11g-ingine

## Resumen

Qwen3.8-27B-atlas-11g-ingine es un checkpoint cuantizado de forma elástica del modelo Qwen/Qwen3.8-27B, publicado por Atlas3D. No es un modelo entrenado desde cero, sino una recompresión del checkpoint NVFP4 de NVIDIA (nvidia/Qwen3.8-27B-NVFP4) mediante la técnica propietaria "elastic quantization" del autor, que asigna precisiones distintas a distintas partes de la red para reducir el peso en disco y la VRAM necesaria sin degradar en exceso la calidad.

El resultado ocupa 12,18 GB en disco (11,35 GiB de pesos, 3 shards) y alcanza un pico de 12,00 GiB de VRAM con contexto de 4K, lo que supone un ahorro de 7,42 GiB frente al baseline NVFP4 (19,42 GiB). El objetivo declarado son GPUs de 12-16 GB, un segmento donde el modelo original no cabe. La asignación de precisión combina ATLAS3 (3,5 bits por peso) en todas las capas MLP y en la atención "core", NVFP4 en las dos capas de atención de frontera y en los embeddings y lm_head, sin usar el formato ATLAS2 de 2,5 bits que el autor considera degradante.

El checkpoint es solo texto (excluye tensores visuales y MTP), requiere el motor propietario atlas-ingine (no es compatible con llama.cpp, vLLM ni transformers) y está pensado para emparejarse con las "Platos Keys" del ecosistema Omni by Atlas para tareas de vídeo, música y voz. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), cuantizacion elastica ATLAS3 + NVFP4 |
| Parametros totales | 17.529.593.344 (~17,5 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-ctx 8192` |
| Tipos de cuantizacion | ATLAS3 (3,5 b/w) en MLP y atencion core; NVFP4 en atencion de frontera (2 capas), embed_tokens y lm_head; 8-bit como tag; sin ATLAS2 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 12.182.467.884 bytes), requiere motor atlas-ingine |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de aproximadamente 17,5 mil millones de parametros. Este checkpoint no introduce cambios arquitectonicos: es una recompresion del checkpoint NVFP4 de NVIDIA que redistribuye la precision por capas. La innovacion es la "elastic quantization" de Atlas3D, que decide el formato de cada tensor segun su sensibilidad: las capas MLP completas y la atencion core usan ATLAS3 (3,5 bits por peso), mientras que las dos capas de atencion de frontera, los embeddings de tokens y la cabeza de salida se mantienen en NVFP4 para preservar calidad en los puntos mas sensibles.

No hay informacion sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO, ya que el autor no entrena el modelo, solo lo cuantiza. La verificacion publicada es de tipo teacher-forced contra el checkpoint NVFP4 de referencia: con 139 tokens de prompt y 32 posiciones capturadas, se obtiene KLD media de 0,1415, p99 de 0,8929, maximo de 0,9670, coseno medio de 0,9553 y acuerdo top-1 del 78,1% (25/32). El proceso de cuantizacion se realiza con el script `tools/quantize_elastic_qwen38.py` del repositorio atlas-ingine, y los digests SHA-256 de cada shard estan fijados en el manifiesto compilado del motor.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B.
- Generacion de codigo y matematicas (capacidad del base, no verificada de forma independiente en este checkpoint).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: no disponible (el campo de idiomas no esta relleno en la model card).
- Solo texto: los tensores visuales y MTP se han excluido explicitamente del checkpoint.
- Integracion con el ecosistema Omni by Atlas para conducir modelos de video (MiniMax-H3), musica (YuE2-3B) y voz (Qwen3-TTS) mediante claves separadas.
- Servicio via API HTTP compatible con OpenAI a traves de `ingine-serve`.

## Casos de uso

- Despliegue en GPUs de consumo de 12-16 GB: el checkpoint cabe en una RTX 4090 (24 GB) con margen amplio y en tarjetas de 12 GB como la RTX 3060 de 12 GB o la RTX 4070, donde el baseline NVFP4 de 19,42 GiB no entra. Se usaria con `ingine-serve` y contexto de 4K-8K.
- Servicio de chat self-hosted: el motor expone una API compatible con OpenAI en el puerto configurado, lo que permite sustituir endpoints de proveedores cloud en aplicaciones existentes sin cambiar el codigo cliente.
- Prototipado de asistentes conversacionales: al ser un modelo de 17,5 mil millones de parametros con licencia Apache-2.0, es adecuado para iterar sobre prompts y flujos conversacionales en local antes de escalar a infraestructura mayor.
- Investigacion sobre cuantizacion elastica: el checkpoint y sus manifiestos SHA-256 permiten reproducir las mediciones de KLD y acuerdo top-1 frente al baseline NVFP4, util para estudiar el impacto de esquemas de precision mixta por capa.
- Pipelines de generacion de contenido multimodal: emparejado con las claves de Omni by Atlas, el modelo actua como "cerebro" de texto que orquesta la generacion de video con MiniMax-H3, musica con YuE2-3B o voz con Qwen3-TTS, sin anadir safetensors al directorio del modelo.
- Entornos con requisitos de integridad estricta: cada fichero del repositorio esta cubierto por SHA256SUMS y los digests estan fijados en el codigo del motor (`PinnedVerified`), lo que facilita auditorias de cadena de suministro en despliegues regulados.
- Evaluacion comparativa de packs: la familia incluye los packs atlas-17g, atlas-14g y atlas-11g con distintas asignaciones de precision, lo que permite medir el compromiso entre VRAM y fidelidad (KLD 0,1640 / 0,1323 / 0,1415 respectivamente) en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son de fidelidad frente al checkpoint NVFP4 y de throughput en hardware concreto:

| Metrica | Valor | Hardware |
|---|---|---|
| KLD media (teacher-forced) | 0,1415 | V100-PCIE-32GB (sm_70) |
| KLD p99 | 0,8929 | V100-PCIE-32GB (sm_70) |
| KLD maximo | 0,9670 | V100-PCIE-32GB (sm_70) |
| Coseno medio | 0,9553 | V100-PCIE-32GB (sm_70) |
| Acuerdo top-1 | 0,781 (25/32) | V100-PCIE-32GB (sm_70) |
| Prefill | 8,71 tok/s | V100-PCIE-32GB (sm_70) |
| Decode | 7,92 tok/s | V100-PCIE-32GB (sm_70) |
| Throughput en `ingine-serve` | 7,7 tok/s | V100-PCIE-32GB (sm_70) |
| Tiempo de carga | 4,67 s | V100-PCIE-32GB (sm_70) |

Comparacion dentro de la familia de packs (mediciones del autor):

| Pack | Pesos | VRAM pico @4K | Ahorro vs base | KLD media / p99 / cos / top-1 |
|---|---|---|---|---|
| atlas-17g (v2) | 15,33 GiB | 15,97 GiB | 3,45 GiB | 0,1640 / 1,1045 / 0,9731 / 0,750 |
| atlas-14g | 12,75 GiB | 12,64 GiB | 6,02 GiB | 0,1323 / 1,4008 / 0,9724 / 0,8125 |
| atlas-11g (v3) | 11,35 GiB | 12,00 GiB | 7,42 GiB | 0,1415 / 0,8929 / 0,9553 / 0,781 |

## Requisitos de hardware

- VRAM estimada: 12,00 GiB de pico con contexto de 4K (11,35 GiB de pesos). Con contexto mayor, la KV cache anade memoria adicional no cuantificada en la model card.
- GPUs verificadas por el autor: NVIDIA Tesla V100-PCIE-32GB (sm_70, ruta FP16 legacy), RTX PRO 6000 (sm_120a) para el pack atlas-14g.
- Arquitecturas soportadas en la compilacion: Ampere, Ada, Hopper y Blackwell (sm_86, sm_89, sm_120a), es decir RTX 30/40/50, A100, H100 y PRO 6000.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). En 16 GB hay margen para contextos mayores.
- Despliegue: exclusivamente mediante el motor atlas-ingine (`ingine-serve` para API HTTP compatible con OpenAI, `ingine-bench` para mediciones). No hay soporte de vLLM, llama.cpp, Ollama ni TGI indicado en la model card.
- Compilacion: CMake con Ninja, `-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"` y `-DINGINE_BUILD_APPS=ON`; para V100 existe el preset `legacy-fp16` con CUDA 12.9.
- Latencia y throughput: 7,92 tok/s de decodificacion y 8,71 tok/s de prefill en V100; no hay datos para GPUs mas modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso / VRAM | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-27B-atlas-11g-ingine | ~17,5 B | no disponible (ejemplo 8K) | 12,18 GB / 12,00 GiB pico | Apache-2.0 | atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 | ~17,5 B | no disponible | 18,77 GiB pesos / 19,42 GiB pico | Apache-2.0 | ecosistema NVIDIA |
| Atlas3D/Qwen3.8-27B-atlas-14g-ingine | ~17,5 B | no disponible | 13,69 GB / 12,64 GiB pico | Apache-2.0 | atlas-ingine |
| Atlas3D/Qwen3.8-27B-atlas-17g-ingine | ~17,5 B | no disponible | 16,45 GB / 15,97 GiB pico | Apache-2.0 | atlas-ingine |

Frente al baseline NVFP4, el pack atlas-11g reduce el peso un 35% y la VRAM pico un 38%, a costa de un acuerdo top-1 del 78,1% y un coseno medio de 0,9553. El pack atlas-14g obtiene mejor fidelidad (top-1 0,8125) con 0,64 GiB mas de VRAM pico, por lo que en tarjetas de 16 GB es la opcion preferible. No se dispone de comparacion con modelos de otros autores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor atlas-ingine: los pesos no son cargables con transformers, llama.cpp, vLLM ni Ollama, lo que limita la portabilidad y ata el despliegue al repositorio del autor.
- Perdida de fidelidad medible: acuerdo top-1 del 78,1% y KLD media de 0,1415 frente al NVFP4 de referencia; el modelo puede divergir del base en tareas sensibles a la precision.
- Solo texto: los tensores visuales y MTP estan excluidos, por lo que no hay capacidades de vision ni de prediccion multi-token.
- Idiomas no declarados: la model card no especifica cobertura linguistica, asi que no hay garantia documentada para castellano u otras lenguas distintas del ingles.
- Contexto maximo no documentado: el unico dato es el ejemplo con `--max-ctx 8192`; no se confirma la ventana nativa del modelo base ni el comportamiento mas alla de 8K.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen3.8-27B, sin analisis especifico en la model card.
- Throughput bajo en el hardware medido (7,9 tok/s en V100); no hay cifras para A100, H100 o RTX 4090, por lo que el rendimiento en produccion a gran escala no esta caracterizado.
- Ecosistema joven: 178 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las metricas publicadas.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las condiciones del modelo base y del checkpoint NVFP4 de NVIDIA, tambien Apache-2.0 segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de origen: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
- Pack atlas-17g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Pack atlas-14g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Claves Omni by Atlas: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Coleccion Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Coleccion Qwen3.8-27B de Atlas3D: https://huggingface.co/collections/Atlas3D/alibaba-qwen-qwen38-27b-brains-omni-keys-6b08ed57e702a2206df7dac7
