# GreenBitAI/Qwen3.5-4B-layer-mix-bpw-4.5-mlx

## Resumen

Qwen3.5-4B-layer-mix-bpw-4.5-mlx es una cuantización de precisión mixta por capas del modelo Qwen3.5-4B, publicada por GreenBitAI para su librería MLX y su runtime gbx-lm. La propuesta central es reducir el peso del modelo completo a unos 3 GB con una media de 4,5 bits por parámetro, asignando a cada capa la precisión que necesita en lugar de aplicar una cuantización uniforme. Conserva las capacidades del modelo original: entrada de texto e imagen, conversación multi-turno, llamada a herramientas y un modo de razonamiento previo a la respuesta.

El artefacto se distribuye en formato MLX con un jefe de predicción (draft head) en `mtp/` de 68 MB y 4 bits, que habilita decodificación especulativa para acelerar la generación en Apple Silicon. El contexto configurado en los ejemplos de integración es de 262.144 tokens. Está pensado para ejecutarse en Mac con chips Apple Silicon (arm64, macOS 15 o superior, 8 GB de memoria o más) y, mediante gbx-lm v0.8.1 o posterior, en máquinas NVIDIA DGX Spark (GB10) con CUDA 13. La licencia es Apache 2.0, igual que la del modelo original.

Su relevancia ahora radica en que permite ejecutar localmente un modelo multimodal de 4B con contexto muy largo y protocolos de API compatibles con OpenAI, Codex y Claude Code, a velocidades de 144 a 290 tokens por segundo en Mac Studio M2/M3 Ultra, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); la familia Qwen3.5, arquitectura de detalle no disponible en la informacion proporcionada |
| Parametros totales | Nombre comercial de 4B; recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (valor de `model_context_window` en el ejemplo de configuracion de Codex) |
| Tipos de cuantizacion | Precision mixta por capas, media de 4,5 bits por peso (BPW); draft head en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX para la libreria mlx); tamano del repo 10,5 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El modelo base es GreenBitAI/Qwen3.5-4B-layer-mix-bpw-4.5, derivado a su vez de Qwen3.5-4B. La innovacion es la técnica de mezcla por capas (layer-mix): cada capa del transformer recibe una precisión distinta según su sensibilidad, de modo que el conjunto promedia 4,5 bits por peso y el modelo ocupa aproximadamente 3 GB en disco. Los detalles concretos de cómo se eligió la precisión de cada capa, el número de tokens de entrenamiento del modelo original y la composición del dataset no están disponibles en la información proporcionada.

El paquete incluye en `mtp/` el jefe de predicción del propio Qwen3.5-4B en 4 bits (68 MB), que propone los siguientes tokens y permite que el modelo los verifique en una sola pasada; el resultado es siempre del modelo principal. Está activado por defecto desde gbx-lm v0.8.14 y se puede desactivar con la variable de entorno `GBX_QWEN35_MTP=off`. No se indica en la información disponible si el modelo base usó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto y conversación multi-turno.
- Entrada multimodal de imagen y texto: acepta imágenes como partes `image_url` en base64 (`data:` URL) en la API, o mediante la opción `--images` en CLI.
- Llamada a herramientas (tool calling), según la descripción de la model card ("reads text and images and calls tools").
- Modo de razonamiento previo a la respuesta (etiquetas think): el cómputo de razonamiento consume tokens del límite `--max-tokens`, según advierte la documentación.
- Decodificación especulativa mediante el draft head MTP incluido en el repo.
- Compatibilidad con protocolos de API de OpenAI (`/v1/chat/completions`), Codex (`/v1/responses`) y Claude Code (`/v1/messages`).
- Soporte de agentes de programación: la configuración de Codex y Claude Code se documenta de forma explícita.
- Contexto extendido de 262.144 tokens para conversaciones o documentos largos.

## Casos de uso

- Asistente de escritorio local: el modelo es el que incorpora Libra, el asistente de GreenBitAI para escritorio; puede desplegarse en Mac sin Python ni dependencias externas mediante el binario gbx-lm, con una API compatible con OpenAI en el puerto 11688.
- Agente de programación autónomo: se conecta directamente a Codex (`/v1/responses`) y a Claude Code (`/v1/messages`), lo que permite usar herramientas de codificación que esperan una API alojada contra un servidor local; el contexto de 262.144 tokens cubre repositorios medianos.
- Procesamiento de documentos con imágenes: admite imágenes inline y texto en la misma petición, útil para extraer información de capturas, formularios o diagramas acompañados de instrucciones textuales.
- Generación y edición de código en local: el benchmark de la model card mide 290 tokens por segundo en tarea de código sobre M3 Ultra, suficiente para bucles de edición interactivos; la reescritura de un archivo de 1.000 tokens con un cambio se resuelve a 1.100 tokens por segundo en M3 Ultra.
- Atención al cliente en red local: el servidor escucha por defecto en todas las interfaces de red (con `--host 127.0.0.1` para restringirlo), lo que permite servir a varios clientes de una oficina sin salida a internet.
- Análisis multimodal en estación de trabajo DGX Spark: en Linux arm64 con GB10 y CUDA 13 se puede ejecutar el mismo modelo y servir la API a herramientas de desarrollo locales.
- Chat interactivo desde terminal: los subcomandos `gbx_lm chat` y `gbx_lm generate` permiten uso sin servidor, útil para pruebas rápidas y scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye mediciones de velocidad con gbx-lm v0.8.14, mediana de tres preguntas por categoría, decodificación voraz y razonamiento desactivado:

| Hardware | Chat (tok/s) | Código (tok/s) | Prosa (tok/s) |
|---|---|---|---|
| Mac Studio (M3 Ultra) | 238 | 290 | 194 |
| Mac Studio (M2 Ultra) | 144 | 192 | 145 |

Además, la reescritura de un archivo de 1.000 tokens con un cambio alcanza 1.100 tokens por segundo en M3 Ultra.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo ocupa aproximadamente 3 GB en disco en pesos de 4,5 bits de media; el repo completo mide 10,5 GB. La model card exige un mínimo de 8 GB de memoria en Mac.
- GPU recomendadas: Apple Silicon (arm64) en Mac con macOS 15.0 o superior; en Linux, exclusivamente NVIDIA DGX Spark (GB10) con arm64, glibc 2.39 o superior y un driver NVIDIA con soporte de CUDA 13 (no se necesita toolkit de CUDA).
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada; no hay build para Intel.
- Opciones de despliegue: runtime gbx-lm (binario autónomo sin Python, con servidor OpenAI-compatible en el puerto 11688, CLI `generate` y `chat`); la librería declarada es mlx. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 144-290 tokens por segundo según tarea en M2 Ultra y M3 Ultra; 1.100 tokens por segundo en reescritura de archivos de 1.000 tokens en M3 Ultra. El draft head MTP está activo por defecto desde gbx-lm v0.8.14 y se desactiva con `GBX_QWEN35_MTP=off`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GreenBitAI/Qwen3.5-4B-layer-mix-bpw-4.5-mlx | 4B (nominal) | 262.144 tokens | Apache 2.0 | Hugging Face, runtime gbx-lm (Mac y DGX Spark) |
| GreenBitAI/Qwen3.5-4B-layer-mix-bpw-4.5 (base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (original) | 4B (nominal) | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una cuantización del modelo original, hereda los sesgos de Qwen3.5-4B, que tampoco se detallan.
- Riesgo de alucinación: no se aportan evaluaciones de fiabilidad; el modo de razonamiento previo a la respuesta consume tokens del límite `--max-tokens`, por lo que límites bajos (100 por defecto en `generate`, 256 en `chat`) pueden truncar la respuesta final.
- Limitaciones de contexto o idioma: el contexto de 262.144 tokens es el valor de configuración del ejemplo de Codex, no una especificación verificada del modelo; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats de producción: el soporte en Linux está limitado a NVIDIA DGX Spark (GB10) con arm64 y glibc 2.39 o superior; no hay build para Intel ni para otras GPU Linux. El servidor escucha por defecto en todas las interfaces de red (usar `--host 127.0.0.1` para restringirlo). No descarga imágenes desde la web: hay que enviarlas en base64. Se recomienda fijar `HF_HOME` y `HF_TOKEN` para controlar la caché y los límites de descarga del Hub.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.5-4B-layer-mix-bpw-4.5-mlx
- Modelo base: https://huggingface.co/GreenBitAI/Qwen3.5-4B-layer-mix-bpw-4.5
- Repositorio y releases de gbx-lm: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Descarga del binario macOS: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Descarga del binario Linux arm64 (DGX Spark): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
