# agreen49/Inkling-2-Mini-oQ4h-mtp

## Resumen

Inkling-2-Mini-oQ4h-mtp es una cuantizacion de 4 bits del modelo multimodal Inkling-2-Mini de thinkingmachines, generada por el usuario agreen49 mediante la herramienta oMLX. El checkpoint emplea el formato propietario oQh (oQ4h, version 2), que combina imatrix de calibracion mejorada con rotacion de Hadamard y expertos con codificacion trellis. El resultado ocupa 16,09 GB en tensores indexados repartidos en cuatro shards de safetensors (~16,8 GB en disco).

El modelo base es un MoE multimodal de tipo image-text-to-text con arquitectura hibrida de razonamiento (etiquetas think) y un cabezal auxiliar de prediccion multi-token (MTP) incluido como sidecar opcional. La relevancia principal de este checkpoint es que reduce el peso del modelo original (un checkpoint NVFP4 nativo del proveedor de ~20,2 GB) a un formato de 4 bits optimizado para Apple Silicon via oMLX, con decodificacion especulativa Lightning MTP.

La advertencia critica es que este checkpoint solo carga en oMLX: no es compatible con mlx-lm, mlx-vlm, transformers, vLLM, llama.cpp ni Ollama. Para despliegues fuera de oMLX debe buscarse una build GGUF o MLX 4-bit estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con atencion y parametros de loop en BF16; arquitectura nativa `inkling2_loop` |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h (oQh v2): expertos MoE en NVFP4 (grupo 16), atencion/embeddings/LM head en 8-bit affine (grupo 64), normas/convoluciones/loop params en BF16, expertos de ultima capa con trellis `t4`/`t5` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (4 shards indexados) + sidecar `mtp.safetensors` (~0,6 GB) no referenciado por el indice |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE multimodal con arquitectura hibrida de razonamiento: las completaciones incluyen `reasoning_content` (tokens de pensamiento) ademas de `content`. La arquitectura nativa se denomina `inkling2_loop` y no requiere `trust_remote_code` ni `auto_map` en oMLX. El checkpoint cuantizado mantiene los expertos enrutados del MoE (w13/w2) en las 24 capas, cuantizados en NVFP4 con tamano de grupo 16, lo que representa aproximadamente el 81,5% de los bytes del modelo (~13,6 GB). La atencion (q/k/v/o), el token embedding y el LM head usan 8-bit affine con grupo 64, mientras que las normas, convoluciones y parametros de loop permanecen en BF16 sin cuantizar. Las capas de expertos 22 y 23 reciben ademas codificacion trellis (`t4`/`t5`).

El proceso de cuantizacion se realizo con oMLX 0.8.6rc2 sobre un Mac Studio M3 Ultra (256 GB) en aproximadamente 53 minutos, partiendo del checkpoint NVFP4 nativo del proveedor (~20,2 GB). La calibracion empleo imatrix mejorada (oQe) con el dataset `oqe_code_multilingual`, 256 muestras a secuencia 512, recoleccion adaptativa y cache de imatrix nueva sin reutilizacion. Se incluye un sidecar `mtp.safetensors` (~0,6 GB) con el cabezal de prediccion multi-token que habilita la decodificacion especulativa Lightning MTP de oMLX cuando se registra como variante `-mtp`.

## Capacidades

- Generacion de texto y razonamiento hibrido con tokens de pensamiento (etiquetas think) separados en `reasoning_content`.
- Procesamiento multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Arquitectura MoE con 24 capas de expertos enrutados.
- Decodificacion especulativa mediante el cabezal MTP opcional (Lightning MTP en oMLX).
- Servido mediante API compatible con OpenAI a traves de oMLX.
- Capacidades multilingues: no disponible en la informacion proporcionada (la calibracion uso un dataset multilingue, pero no se detallan los idiomas soportados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para cargarse en oMLX sobre Macs con chip de la serie M; con 16,8 GB en disco y una carga en frio de ~6,2 s, encaja en equipos con 32 GB o mas de memoria unificada para prototipado y uso personal.
- Razonamiento asistido con presupuesto de tokens: al ser un modelo hibrido de razonamiento, es adecuado para tareas que requieren cadenas de pensamiento; debe ajustarse `max_tokens` para reservar espacio a los tokens de pensamiento en `reasoning_content`.
- Decodificacion especulativa de baja latencia: registrando el sidecar `mtp.safetensors` como variante `-mtp`, se habilita Lightning MTP en oMLX para acelerar la generacion en entornos interactivos.
- Analisis de imagenes y texto combinados: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion o preguntas sobre imagenes en aplicaciones locales.
- Evaluacion de cuantizaciones de 4 bits: util para investigadores que quieran comparar el impacto de oQ4h (NVFP4 + Hadamard + trellis) frente al checkpoint NVFP4 original o a builds GGUF/MLX estandar.
- Integracion con clientes OpenAI-compatibles: al servirse mediante la API de oMLX, puede conectarse a clientes y frameworks que hablen el protocolo OpenAI en un entorno local controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en un Mac Studio M3 Ultra:

| Metrica | Valor |
|---|---|
| Throughput de generacion | ~48,6 tok/s |
| Tiempo hasta el primer token | ~0,55 s |
| Carga en frio | ~6,2 s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 16,8 GB en disco (16,09 GB de tensores indexados); se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen a la KV cache y al sidecar MTP.
- GPU recomendadas: exclusivamente Apple Silicon (medido en Mac Studio M3 Ultra de 256 GB); no hay soporte para GPUs NVIDIA o AMD en este formato.
- Cabe en consumer GPU: no en el sentido habitual; el formato oQh solo carga en oMLX sobre Apple Silicon. No es compatible con CUDA.
- Opciones de despliegue: unicamente oMLX (registrando el directorio en `~/.omlx/models/Inkling-2-Mini-oQ4h/` y recargando la lista de modelos). No carga en mlx-lm, mlx-vlm, transformers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: ~48,6 tok/s de generacion, ~0,55 s hasta el primer token y ~6,2 s de carga en frio en M3 Ultra (con MTP opcional habilitado como variante `-mtp`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ4h-mtp (este checkpoint) | no disponible | no disponible | ~48,6 tok/s en M3 Ultra | Apache-2.0 | solo oMLX |
| thinkingmachines/Inkling-2-Mini (checkpoint NVFP4 nativo, ~20,2 GB) | no disponible | no disponible | no disponible | Apache-2.0 | runtime del proveedor |
| Builds GGUF o MLX 4-bit estandar de Inkling-2-Mini | no disponible | no disponible | no disponible | Apache-2.0 | llama.cpp, Ollama, mlx-lm |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la informacion proporcionada; la comparativa se limita a formato, tamano y compatibilidad de runtime.

## Limitaciones y advertencias

- Formato propietario: el contenedor oQh v2 solo carga en oMLX; cualquier intento de usarlo en mlx-lm, mlx-vlm, transformers, vLLM, llama.cpp u Ollama fallara.
- Sin datos de calidad: no hay benchmarks publicados que permitan estimar la perdida de precision frente al checkpoint NVFP4 original.
- Razonamiento hibrido: las completaciones incluyen tokens de pensamiento en `reasoning_content`; si no se reserva presupuesto en `max_tokens`, la respuesta final puede truncarse.
- Sidecar MTP opcional: `mtp.safetensors` no esta referenciado por `model.safetensors.index.json`; debe omitirse si no se usa decodificacion especulativa.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue mas alla del dataset de calibracion.
- Sesgos y alucinaciones: no hay informacion disponible sobre sesgos conocidos ni tasas de alucinacion del modelo base o del checkpoint cuantizado.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la dependencia exclusiva de oMLX puede condicionar el despliegue en produccion.
- Recuento de parametros no verificado: no debe inferirse el tamano del modelo ni la VRAM a partir del recuento del repo.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/agreen49/Inkling-2-Mini-oQ4h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de oMLX: https://github.com/jundot/omlx
