# Gautam6/St

## Resumen

`Gautam6/St` es un repositorio de cuantizaciones GGUF del modelo multimodal Qwen3-VL-8B-Instruct, publicado por el usuario Gautam6. No se trata de un modelo entrenado desde cero, sino de una redistribucion en formato GGUF (con su proyector de vision `mmproj`) del checkpoint oficial de Qwen, pensada para ejecucion local en CPU, GPU NVIDIA, Apple Silicon e Intel mediante llama.cpp y Ollama. El repositorio incluye ademas un script propio, `adaptive_vision_loader.py`, que selecciona automaticamente el nivel de cuantizacion segun la memoria disponible y ofrece un modo de generacion de guiones de video en hindi.

El modelo base, Qwen3-VL-8B-Instruct, es un vision-language model denso de aproximadamente 8.190 millones de parametros, con arquitectura transformer multimodal (codificador de vision ViT + LLM) y una ventana de contexto nativa de 256K tokens, ampliable hasta 1M. Su relevancia actual radica en que lleva capacidades de agente visual, OCR multilingue, comprension de video de larga duracion y razonamiento multimodal a un tamano que cabe en hardware de consumo razonable (desde unos 5,4 GB en Q4_K_M hasta 16,3 GB en F16).

La licencia del repositorio y del modelo base es Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales. El repositorio acumula 1395 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision ViT + LLM denso), con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | LLM: F16, Q8_0, Q4_K_M; vision encoder (`mmproj`): F16, Q8_0 |
| Idiomas soportados | No disponible en metadatos; la model card menciona OCR en 32 idiomas y generacion de guiones en hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y herramientas GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct: un LLM denso de 8,19B parametros acoplado a un codificador de vision ViT con fusion de caracteristicas multinivel. La model card del repositorio destaca tres innovaciones tecnicas: Interleaved-MRoPE (asignacion de frecuencias posicionales sobre tiempo, anchura y altura para razonamiento de video de largo horizonte), DeepStack (fusion de caracteristicas ViT de varios niveles para alinear imagen y texto con detalle fino) y alineacion texto-timestamp, que sustituye a T-RoPE para localizacion precisa de eventos en video.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el preentrenamiento ampliado mejora el reconocimiento visual (personajes, productos, flora, fauna, etc.) y que el OCR cubre 32 idiomas. El repositorio en si no entrena el modelo: solo redistribuye pesos cuantizados y anade un script de carga adaptativa.

## Capacidades

- Generacion de texto y comprension de imagen (pipeline `image-text-to-text`).
- Comprension de video de larga duracion con indexacion a nivel de segundo.
- Razonamiento multimodal en STEM y matematicas con analisis causal.
- OCR en 32 idiomas, robusto ante baja luz, desenfoque, inclinacion y caracteres raros o antiguos.
- Agente visual: reconoce elementos de GUI de PC y movil, entiende su funcion, invoca herramientas y completa tareas.
- Generacion de codigo visual: Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- Percepcion espacial 2D y 3D (posiciones, puntos de vista, oclusiones).
- Razonamiento multi-paso y soporte de tool calling (heredado de Qwen3-VL-Instruct).
- Modo de guion de video en hindi mediante el script incluido, pensado para emparejarse con `Gautam6/Ts` para locucion.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto y responder en conversaciones multi-turno, aprovechando la ventana de 256K tokens para mantener historial extenso.
- Automatizacion de agentes de escritorio: integrado en un bucle de control que recibe capturas de pantalla, identifica botones y campos, y emite acciones de raton y teclado; la capacidad de agente visual y tool calling lo hace adecuado para tareas RPA.
- Digitalizacion de documentos: extraccion de texto con OCR en 32 idiomas, incluidos documentos historicos o con caracteres poco frecuentes, con reconstruccion de estructura de documentos largos.
- Analisis de video para medios: generacion de guiones o resumenes de videos de horas de duracion con localizacion temporal precisa de eventos, usando la alineacion texto-timestamp.
- Generacion de interfaces a partir de mockups: conversion de imagenes o videos de prototipos en codigo HTML, CSS, JS o Draw.io, util en equipos de diseno y frontend.
- Asistente de razonamiento STEM: resolucion de problemas de matematicas y ciencia con evidencia visual (graficos, diagramas, ecuaciones manuscritas) gracias al razonamiento multimodal.
- Despliegue local en portatil o estacion de trabajo: con la cuantizacion Q4_K_M (5,38 GB) puede ejecutarse en equipos con 6-11 GB de VRAM o RAM mediante llama.cpp u Ollama, sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza imagenes con graficas de rendimiento multimodal y de texto puro del modelo base Qwen3-VL-8B-Instruct, pero los valores numericos no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada segun el cargador adaptativo del repositorio:
  - F16: 16,34 GB (recomendado con 22 GB o mas de VRAM/RAM, 30 GB en el ejemplo).
  - Q8_0: 8,81 GB (recomendado con 12-21 GB).
  - Q4_K_M: 5,38 GB (recomendado con 6-11 GB).
- GPU recomendadas: no disponible de forma explicita; el repositorio menciona soporte para NVIDIA (CUDA), Apple Silicon (Metal) e Intel (SYCL).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q8_0; F16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama y otras herramientas compatibles con GGUF; el pipeline de transformers tambien esta declarado en los metadatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gautam6/St (Qwen3-VL-8B-Instruct GGUF) | 8,19B | 256K (hasta 1M) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-VL-8B-Instruct (original) | 8,19B | 256K (hasta 1M) | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-VL-235B-A22B-Instruct | 235B (22B activos, MoE) | 256K (hasta 1M) | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct | ~4B | 256K | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3-VL porque la informacion proporcionada no incluye datos de modelos de otros fabricantes. El repositorio `Gautam6/St` es funcionalmente equivalente al checkpoint original en precision, pero ofrece cuantizaciones GGUF y un cargador adaptativo que simplifican el despliegue local.

## Limitaciones y advertencias

- El repositorio es una redistribucion no oficial: el autor es Gautam6, no Qwen, por lo que la integridad de las cuantizaciones no esta garantizada por el equipo original.
- La model card indica que se requiere la version mas reciente de llama.cpp (por ejemplo, build b6907 o posterior) para el soporte multimodal correcto.
- No se dispone de informacion sobre sesgos del modelo en los datos proporcionados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo VLM, puede generar descripciones inexactas de imagenes o videos.
- El script `adaptive_vision_loader.py` descarga archivos automaticamente segun la memoria detectada; conviene revisar su comportamiento antes de ejecutarlo en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que no se detallan en la informacion proporcionada.
- Los idiomas soportados no estan listados en los metadatos; la cobertura multilingue debe verificarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gautam6/St
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Chat oficial de Qwen: https://chat.qwenlm.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion del servidor llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Guia de compilacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Release de llama.cpp b6907: https://github.com/ggml-org/llama.cpp/releases/tag/b6907
- Papers referenciados en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
