# hlleng/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es un paquete de inferencia listo para ejecutar de MiniMax-H3, un modelo de generación de vídeo texto-a-vídeo (con variantes imagen-a-vídeo y referencia-a-vídeo), adaptado y verificado sobre el acelerador NPU Axera AX8860 con SDK V0.13.1. Lo publica el usuario hlleng en Hugging Face como integración del paquete oficial de AXERA-TECH, e incluye pesos, kernels NPU, binarios aarch64 precompilados, LoRAs y scripts de arranque, de modo que no requiere montaje posterior. El repositorio ocupa 65,0 GB y está etiquetado con los idiomas chino e inglés.

La relevancia del paquete es de despliegue en borde: frente al modo de residencia completa con pesos NVFP4 (39,24 GiB de memoria CMM), la versión en streaming FP8 con `--memory low` reduce el pico a 7,76 GiB en 768p de una etapa con Turbo de 8 pasos, según las mediciones del autor. Además añade kernels de codificador de texto Qwen3-VL-32B en 8 bits MXFP8, soporte de secuencias largas (`kv65536` / `kv81920`) y una modalidad Ref2VA de tres modalidades (imagen, vídeo y audio de referencia).

El modelo se distribuye con licencia "other": el código precompilado es MIT, pero los pesos de MiniMax-H3, Qwen3-VL, LTX-2.5 y los LoRA comunitarios quedan sujetos a sus licencias originales. No hay datos publicados de benchmarks estándar (MMLU, VBench u otros) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 50 capas en FP8 en streaming, con codificador de texto Qwen3-VL-32B, VAE Sol y Audio BigVGAN; variante Hybrid b25-49 para tres tareas en un solo modelo |
| Parámetros totales | no disponible (el repo de 65,0 GB incluye DiT FP8, codificador de texto Qwen3-VL-32B, refinador LTX-2.5, VAE y ViT) |
| Parámetros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | Secuencias largas `kv65536` y `kv81920` (medido hasta 58.115 filas en 768p 8 s) |
| Tipos de cuantización | FP8 (streaming DiT), NVFP4 (pesos de residencia completa y codificador de texto de 4 bits), MXFP8 8-bit (codificador de texto opcional), W8A16 (audio), BF16 (codificador de vídeo) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | other (código MIT; pesos sujetos a licencias originales de MiniMax-H3, Qwen3-VL, LTX-2.5 y LoRA) |
| Formato de pesos | safetensors (DiT, hybrid adaln, refine), binarios y kernels NPU propietarios de AX8860, JSON de configuración |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura de inferencia, no el entrenamiento. El generador de vídeo es un DiT de 50 capas cuyos pesos FP8 se cargan en streaming para operar en modo `--memory low` (6–10 GiB de memoria CMM). La condición de texto se obtiene con un codificador Qwen3-VL-32B (4-bit NVFP4 por defecto, con un kernel opcional de 8 bits MXFP8 en tres módulos NPU4), y la generación se completa con un VAE Sol para vídeo y BigVGAN para audio. El paquete incluye además pesos de refinado LTX-2.5 para las modalidades de dos etapas de 5 s y 15 s.

Sobre esa base, el paquete añade capas de adaptación: pesos `hybrid_adaln` (`hybrid_b{20,25,30}_49_adaln.safetensors` y `ref2va_adaln_all.safetensors`) que permiten servir `txt2video`, `img2video` y `ref2video` desde un único directorio de modelo, kernels adicionales de atención para `kv65536` y `kv81920`, tres codificadores de Ref2VA (imagen, vídeo y audio) y soporte de LoRA dinámico con apilamiento en tiempo real. No hay en la información proporcionada datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo en 768p nativo, en modalidad de una etapa o de dos etapas (5 s y 15 s con refinador LTX-2.5).
- Generación de vídeo a partir de primer fotograma o de primer y último fotograma (`img2video`), con LoRAs específicos FL2VA.
- Ref2VA de tres modalidades: vídeo guiado por imagen de referencia, vídeo de referencia (movimiento y cámara) y audio de referencia.
- LoRA dinámico con carga en tiempo real y apilamiento de múltiples LoRA; el paquete incluye cuatro LoRA verificados (Turbo 8 pasos, Pika FL2VA y Ref2VA de 6 pasos, CharacterSwap).
- Secuencias largas con `kv65536` y `kv81920`, que habilitan ocho presets de plano largo.
- Condicionamiento de audio con codificador W8A16 (`audio_encode_3s/5s`).
- Servidor HTTP con interfaz web integrada y API compatible con OpenAI y ComfyUI (puerto 18501 por defecto).
- Interfaz de línea de comandos (`axdiffusion-cli`) y nodos de ComfyUI (`comfyui-ax-minimax-h3`).
- Soporte lingüístico limitado a chino e inglés.

## Casos de uso

- Generación de clips publicitarios de 3 a 5 s en 768p sobre hardware de borde: con la etapa única y el LoRA Turbo de 8 pasos, el pico de memoria baja a 7,76 GiB, lo que permite prototipado local sin GPU de数据中心.
- Sustitución de personajes y continuidad visual en postproducción: la modalidad Ref2VA combina una imagen de referencia de personaje, un vídeo de movimiento y una pista de audio para generar una toma coherente con los tres condicionamientos.
- Creación de vídeo largo (8 s y más) con seguimiento de cámara complejo: las secuencias `kv81920` y los presets de plano largo permiten mantener coherencia en tomas de 58.115 filas de contexto.
- Automatización de pipelines de contenido con ComfyUI: los nodos de `comfyui-ax-minimax-h3` y la API HTTP del servidor permiten encadenar texto-a-vídeo, imagen-a-vídeo y refinado en un flujo de trabajo existente.
- Servicio de generación de vídeo autoalojado: el servidor `axdiffusion-server` expone una API compatible con OpenAI, lo que facilita integrarlo como backend detrás de clientes y orquestadores habituales.
- Investigación de cuantización en NPU: el paquete permite comparar NVFP4 de 4 bits con MXFP8 de 8 bits en el codificador de texto (coseno 0,999924 frente a la simulación en PyTorch, con RMSE 5,0× menor), útil para estudiar el equilibrio entre calidad y memoria en aceleradores dedicados.
- Evaluación de LoRA y estilos personalizados: el apilamiento en tiempo real de dos LoRA (200 rutas SVD en 131,3 s, 7,28 GiB de memoria de proceso) permite comparar estilos y ajustes sin recomponer el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, VBench, etc.) en la información disponible. El autor sí publica mediciones de ejecución en AX8860:

| Medición | Resultado |
|---|---|
| Pico de memoria CMM, 768p etapa única con Turbo 8 pasos | 7,76 GiB (frente a 39,24 GiB del modo NVFP4 residente, 5,05× menos) |
| Pico de memoria CMM, 5 s 768p en dos etapas | ~8,4 GiB |
| Pico de memoria CMM, Ref2VA de tres modalidades 768p etapa única | 9,66 GiB |
| Apilamiento de dos LoRA, 200 rutas SVD | 131,3 s, 7,28 GiB de memoria de proceso, sin OOM |
| Codificador Qwen3-VL-32B MXFP8 8 bits | Coseno 0,999924 frente a simulación PyTorch, 50 capas; +0,11 GiB de pico CMM |
| Atención `kv81920`, bloque 0 | Coseno 0,999972; secuencia de 58.115 filas en 768p 8 s con 8,66 GiB |
| Codificación de vídeo de referencia | 101 s (BF16 NPU1, `video_encode_t17_tile128`) |
| Codificación de audio de referencia | 0,92 s (W8A16, `audio_encode_3s/5s`) |

## Requisitos de hardware

- Destino exclusivo: acelerador NPU Axera AX8860 con SDK V0.13.1 sobre aarch64; los binarios incluidos (`axdiffusion-cli`, `axdiffusion-server`) son ejecutables nativos para esa plataforma.
- Memoria: entre 6 y 10 GiB de CMM en modo `--memory low`, con picos medidos de 7,76 GiB (T2V etapa única), ~8,4 GiB (dos etapas 5 s) y 9,66 GiB (Ref2VA).
- Almacenamiento: 65,0 GB para el paquete completo; se puede excluir `loras/*` para reducir la descarga. El autor omite el directorio `dit/` NVFP4 de 13,4 GiB por no ser necesario en modo de baja memoria.
- GPU dedicadas (A100, H100, RTX 4090) y GPU de consumo: no disponibles; el paquete está construido para la NPU AX8860.
- Despliegue: servidor HTTP propio (`start_server.sh`, puerto 18501, con UI web y API compatible con OpenAI y ComfyUI), CLI `axdiffusion-cli`, nodos de ComfyUI y librería `axdiffusion.cpp`.
- Latencia y throughput: solo se documentan tiempos puntuales (131,3 s para apilar dos LoRA, 101 s para codificar vídeo de referencia, 0,92 s para audio de referencia); no hay cifras de fps ni de tiempo total por clip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-H3-AX8860 (hlleng) | no disponible | `kv65536` / `kv81920` | other (código MIT) | Paquete integrado de 65,0 GB en HF | Solo NPU Axera AX8860 |
| AXERA-TECH/MiniMax-H3-AX8860 (oficial) | no disponible | no disponible | other | paquete oficial en HF | Base sobre la que se integra este paquete |
| LTX-2.5 (refinador incluido en el paquete) | no disponible | no disponible | sujeto a licencia original | pesos incluidos en `refine/` | Se usa como etapa de refinado de 5 s y 15 s |
| Qwen3-VL-32B (codificador de texto) | 32B | no disponible | sujeto a licencia original | incluido en `text_encoder/` | Cuantizado a NVFP4 4 bits u opcional MXFP8 8 bits |

## Limitaciones y advertencias

- Dependencia total de la NPU Axera AX8860 (SDK V0.13.1) y de binarios aarch64 precompilados; no hay soporte documentado para GPU CUDA ni para CPU genérica.
- Las licencias de los pesos no son permisivas: "other" para el repositorio y licencias originales para MiniMax-H3, Qwen3-VL, LTX-2.5 y los LoRA comunitarios; hay que revisar cada una antes de uso comercial.
- Solo chino e inglés como idiomas soportados; el rendimiento en castellano no está documentado.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión para vídeo; no se aportan métricas de fidelidad ni de coherencia temporal.
- Las cifras de calidad de codificación (coseno 0,9999) son validaciones numéricas de los kernels frente a simulación, no evaluaciones perceptivas del vídeo generado.
- Dimensiones de memoria y tiempos medidos por el autor en una placa AX8860 concreta; pueden variar según versión de SDK y configuración.
- El paquete está optimizado y solo documentado para `--memory low`; las instrucciones del autor insisten en mantener ese flag.
- Tamaño de descarga elevado (65,0 GB) y necesidad de espacio adicional para el proceso de exportación del codificador MXFP8.
- La coincidencia de nombre de librería (`minimax-h3`) en el repositorio no implica soporte en frameworks estándar; el código de inferencia es el específico de `axdiffusion.cpp`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/hlleng/MiniMax-H3-AX8860
- Paquete oficial de base: https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860
- Código de inferencia: https://github.com/hlleng/axdiffusion.cpp
- Exportador del codificador MXFP8: https://github.com/hlleng/axdiffusion.cpp/blob/main/export/export_qwen3vl_mxfp8.py
- Nodos de ComfyUI: https://github.com/hlleng/comfyui-ax-minimax-h3
