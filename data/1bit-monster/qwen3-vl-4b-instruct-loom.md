# 1bit-MONSTER/qwen3-vl-4b-instruct-loom

## Resumen

`qwen3-vl-4b-instruct-loom` es un paquete de despliegue para el runtime Loom de AMD que empaqueta el checkpoint GGUF `Qwen3VL-4B-Instruct-Q8_0.gguf` del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. El paquete lo publica el usuario 1bit-MONSTER y su objetivo no es entrenar un modelo nuevo, sino ofrecer una distribucion lista para ejecutar sobre GPU integrada AMD Radeon 8060S (plataforma Ryzen AI Max+ 395, conocida como Strix Halo) mediante el servidor `loom-serve` con API compatible con OpenAI.

El modelo base es un vision-language de 4.000 millones de parametros con arquitectura transformer y contexto largo, capaz de procesar imagenes y texto de forma conjunta. La aportacion del paquete es la seleccion empirica de la cuantizacion: el autor mide la divergencia KL frente al checkpoint F16 de referencia y elige el quant mas pequeno que supera el 95 % de coincidencia top-1, que resulta ser Q8_0 (98,38 % ± 0,20 %). Q4_K_M se descarta por quedarse en 91,20 %.

Es relevante ahora porque documenta una alternativa de inferencia local sobre hardware AMD con GPU unificada sin necesidad de GPU discreta NVIDIA, con mediciones comparativas frente a llama.cpp ROCm y una metodologia reproducible de evaluacion de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), no disponible el detalle de capas |
| Parametros totales | 4 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (medido en prefill hasta 32k en la comparativa de rendimiento) |
| Tipos de cuantizacion | Q8_0 (paquete principal), Q4_K_M y Q3_K_M medidos como referencia; F16 como referencia sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en un paquete `.loom` con `model.json`) |

## Arquitectura y entrenamiento

El paquete no modifica el checkpoint: distribuye el GGUF Q8_0 de `Qwen/Qwen3-VL-4B-Instruct-GGUF` tal cual, junto con programas `.loom` y una tarjeta `model.json` generados mediante el flujo `loom-skills` sobre un Ryzen AI Max+ 395. La arquitectura subyacente corresponde a la familia Qwen3-VL en su variante Instruct de 4 B, un transformer multimodal de procesamiento de imagen y texto; los detalles concretos de capas, atencion y datos de entrenamiento no se documentan en la informacion disponible.

La parte tecnica destacable del paquete es la metodologia de seleccion de cuantizacion. El autor toma como referencia `Qwen3VL-4B-Instruct-F16.gguf` (sha256 `4a6fb1ed...`, perplejidad 12,7328 ± 0,61283) y mide con `llama-perplexity --kl-divergence` de un fork de llama.cpp, en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. Los resultados: Q8_0 obtiene KLD medio 0,0018 y 98,38 % ± 0,20 % de coincidencia top-1; Q4_K_M, KLD 0,0546 y 91,20 % ± 0,44 %; Q3_K_M generado localmente, KLD 0,1609 y 83,09 % ± 0,59 %. El paquete adopta Q8_0 por ser la cuantizacion mas pequena que supera el umbral del 95 %.

## Capacidades

- Generacion de texto y procesamiento conjunto de imagen y texto (`image-text-to-text`), segun el pipeline declarado.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-VL-4B-Instruct; el paquete no aporta modificaciones al modelo.
- Soporte de conversaciones multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto larga: la comparativa mide prefill hasta 32.000 tokens, con rendimiento decreciente pero sostenido.
- Servicio concurrente: medido con 4 flujos paralelos agregando 276,7 tokens/s.
- Modo Instruct: respuestas directas sin etiquetas think, al tratarse de la variante Instruct.
- Soporte de tool calling, function calling, agentes y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos enviadas por el usuario y responder en conversaciones multi-turno, con la ventaja de 32.000 tokens de contexto para mantener el historial completo.
- Analisis de documentos escaneados en local: conversion de facturas, albaranes o formularios en imagen a texto estructurado, ejecutandose enteramente en un equipo Strix Halo sin enviar datos a la nube.
- Asistente de escritorio con privacidad: integracion del servidor `loom-serve` en un equipo personal AMD con GPU integrada para resumir capturas de pantalla, explicar errores visibles o transcribir cuadros de datos.
- Procesamiento por lotes de imagenes con servidor propio: el prefill de 3.060 tokens/s en documentos de 1k permite ingerir lotes moderados de imagenes y texto con baja latencia percibida.
- Servicio multi-cliente en entornos de desarrollo: los 4 flujos concurrentes a 276,7 tokens/s agregados permiten atender a varios desarrolladores internos compartiendo un mismo nodo AMD.
- Validacion de pipelines de cuantizacion: util como caso de referencia reproducible para equipos que necesiten repetir la medicion KLD y misma top-1 sobre wikitext-2-raw con un fork de llama.cpp.
- Chat con imagenes mediante cliente OpenAI-compatible: cualquier aplicacion que hable con la API `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` y enviar contenido imagen+texto sin cambios de codigo.

## Benchmarks y rendimiento

Tabla de cuantizaciones medida por el autor (fork de llama.cpp `345dbad3c`, CPU, 16 ventanas × 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| F16 (referencia) | 8,05 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete actual) | 4,28 GB | 0,0018 | 98,38 ± 0,20 % |
| Q4_K_M (paquete anterior) | 2,50 GB | 0,0546 | 91,20 ± 0,44 % |
| Q3_K_M (cuantizado localmente) | 2,07 GB | 0,1609 | 83,09 ± 0,59 % |

Rendimiento Loom frente a llama.cpp ROCm, medido sobre el paquete Q4_K_M anterior (no re-medido en Q8_0) en Ryzen AI Max+ 395 con Radeon 8060S:

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,2 | 78,5 | +7 % | 91,5 | 86 % |
| Decode tok/s, contexto 2k | 50,0 | 67,0 | +34 % | 81,8 | 82 % |
| Decode tok/s, contexto 32k | 28,4 | 29,5 | +4 % | 31,6 | 93 % |
| Prefill tok/s, documento 1k | 1686,6 | 3060,0 | +81 % | 5792,5 | 53 % |
| Prefill tok/s, documento 2k | 1373,1 | 3030,4 | +121 % | 5575,0 | 54 % |
| Prefill tok/s, documento 8k | 1202,4 | 2159,2 | +80 % | 4550,2 | 47 % |
| Prefill tok/s, documento 16k | 823,4 | 1702,3 | +107 % | 3654,5 | 47 % |
| Prefill tok/s, documento 32k | 614,8 | 1084,3 | +76 % | 2622,2 | 41 % |
| 4 flujos, decode agregado tok/s | 203,5 | 276,7 | +36 % | 347,2 | 80 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,28 GB para los pesos Q8_0; el paquete esta disenado para memoria unificada de GPU AMD (pool fijo con `--pool_backing=fixed`), por lo que el presupuesto total dependera de la configuracion del preset.
- GPU probada: AMD Radeon 8060S Graphics (iGPU de Ryzen AI Max+ 395, plataforma Strix Halo). No hay mediciones en GPU NVIDIA.
- GPU consumer: el modelo cabe en cualquier GPU con 8 GB o mas de VRAM si se usa GGUF Q8_0 (4,28 GB) o Q4_K_M (2,50 GB), aunque el rendimiento no esta medido fuera de AMD.
- Opciones de despliegue: `loom-serve` (paquete principal, API OpenAI-compatible en `127.0.0.1:8080`), llama.cpp ROCm como comparativa del autor, y cualquier runtime compatible con GGUF (Ollama, llama.cpp Vulkan) sobre el fichero del modelo base.
- Instalacion: `pipx install "hrx-loom[hf]==0.3.0"`, despues `loom-fetch huggingface:1bit-MONSTER/qwen3-vl-4b-instruct-loom:chat --materialize=copy --output=Qwen3-VL-4B-Instruct` y `loom-serve --model=Qwen3-VL-4B-Instruct '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- En hosts con memlock de 8 MiB hay que arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` (IREE recurre a su proactor POSIX) o subir `ulimit -l`.
- Latencia y throughput: decode de 78,5 tok/s en prompt corto y hasta 29,5 tok/s con 32k tokens de contexto; prefill de 3.060 tok/s en documentos de 1k, medido con `completion_spin_ns=4294967295`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3-vl-4b-instruct-loom` (este paquete) | 4 B | 32k medidos | Apache 2.0 | Loom (AMD Strix Halo, API OpenAI) | Q8_0, 98,38 % misma top-1 vs F16 |
| `Qwen/Qwen3-VL-4B-Instruct-GGUF` (base) | 4 B | no disponible | Apache 2.0 | GGUF generico | Referencia oficial; el paquete solo anade empaquetado Loom y las mediciones |
| Qwen3-VL-4B-Instruct en F16 | 4 B | no disponible | Apache 2.0 | llama.cpp y similares | 8,05 GB, referencia de calidad |
| Qwen3-VL-4B-Instruct Q4_K_M (paquete anterior) | 4 B | no disponible | Apache 2.0 | Loom / llama.cpp | 2,50 GB, 91,20 % misma top-1, descartado por el 95 % de barra |

No se han documentado comparativas frente a otros modelos de la misma categoria (por ejemplo, otros VLM de 4 B) en la informacion disponible.

## Limitaciones y advertencias

- **Sesgos y alucinaciones**: no hay evaluacion de sesgos ni de tasa de alucinacion en la informacion disponible; los riesgos son los propios del modelo Qwen3-VL-4B-Instruct.
- **Cobertura de idiomas**: el campo de idiomas esta marcado como no disponible; no hay garantia documentada de soporte de castellano en la informacion proporcionada.
- **Cuantizacion**: Q8_0 degrada ligeramente el modelo (KLD 0,0018, 98,38 % misma top-1); las alternativas mas pequenas (Q4_K_M, Q3_K_M) fallan la barra del 95 % fijada por el autor, por lo que no se recomiendan si se busca calidad maxima.
- **Rendimiento no re-medido**: la tabla Loom vs llama.cpp se obtuvo con el paquete Q4_K_M anterior, no con este Q8_0; los numeros pueden variar.
- **Entorno de medida ruidoso**: el autor indica carga media 4,23 al inicio y 6,77 al final sobre 32 nucleos, por lo que sus cifras son un suelo, no un maximo.
- **Restricciones de despliegue**: el paquete esta orientado a AMD Strix Halo con `loom-serve`; fuera de esa plataforma requiere llama.cpp u otro runtime compatible con GGUF. En hosts con memlock pequeno es necesario el ajuste de `ulimit -l` o el lanzamiento via `systemd-run`.
- **Sin decodificacion especulativa**: no hay cabezal MTP en el GGUF, por lo que esa via de aceleracion no esta disponible.
- **Soporte aislado**: 213 descargas y 0 likes; no es un paquete revisado por la comunidad ni por el equipo Qwen.
- **Licencia**: Apache 2.0, permite uso comercial, pero conviene verificar los terminos del modelo base y de las dependencias de Loom (`hrx-loom`, `loom-skills`).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-4b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo `loom-skills`: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
