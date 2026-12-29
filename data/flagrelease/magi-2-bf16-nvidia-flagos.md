# FlagRelease/Magi-2-BF16-nvidia-FlagOS

## Resumen

MAGI-2 es un modelo fundacional de generación conjunta de audio y vídeo desarrollado por Sand.ai (三呆科技) y publicado el 29 de diciembre de 2026. A partir de una descripción textual (y opcionalmente de una primera imagen, vídeo o audio de referencia), genera clips de vídeo y pistas de audio sincronizadas: 44,1 kHz en estéreo junto con el vídeo, en resoluciones de 540p o 720p y tras 16 pasos de denoising. Es, por tanto, un modelo de difusión de tipo DiT (transformer de difusión) con más de 482.000 millones de parámetros totales, de los que unos 27.000 millones se activan por token, lo que lo sitúa en la categoría de MoE dentro de los modelos generativos de vídeo.

La versión distribuida por FlagRelease (comunidad FlagOS) es una adaptación multi-chip en BF16 que permite ejecutar el modelo sobre hardware de siete fabricantes: T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin. Esta variante FlagOS optimizada para NVIDIA reduce un 21,5 % la mediana (P50) del tiempo de generación de un vídeo de 10 segundos en 720p con audio en dos nodos con 16 GPU H100.

El interés actual radica en dos factores: por un lado, la magnitud del modelo (cerca de 965 GB de pesos en BF16) y su enfoque multimodal nativo audio+16 vídeo; por otro, la disponibilidad de un stack de inferencia empaquetado (imagen Docker `FlagOS-Nvidia` con LightX2V y FlagCX) que reduce la barrera de despliegue en infraestructura de clúster.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con capas MoE; generación de vídeo y audio mediante difusión |
| Parámetros totales | 482.259.460.480 (≈482 mil millones) |
| Parámetros activos | ≈27 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (versión publicada); no disponible información sobre otras cuantizaciones |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, en shards con índice) |

## Arquitectura y entrenamiento

MAGI-2 se apoya en un transformer de difusión (DiT) con mezcla de expertos (MoE) de aproximadamente 482 B de parámetros totales y unos 27 B activos por token. El modelo no es autónomo en solitario: la tubería de inferencia completa integra un codificador de texto Qwen3.5-27B, el VAE de vídeo Wan2.2-TI2V-5B (`Wan2.2_VAE.pth`) y el VAE de audio `ear_vae_44k.pyt` del proyecto earlab/EAR_VAE (44 kHz). El motor de ejecución es LightX2V 0.5.0 con su plugin 0.1.0 y FlagOmni, sobre FlagCX 0.13.0 como capa de comunicación entre nodos por RDMA.

La generación se realiza en 16 pasos de denoising y produce vídeo 540p o 720p con audio estéreo a 44,1 kHz. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; tan solo indica que el checkpoint publicado es el modelo base "no-Dev". La innovation técnica más destacable en la versión FlagOS es la adaptación multi-chip y la optimización del paralelismo distribuido, que permite un 21,5 % de mejora en el P50 de latencia para un clip de 10 s a 720p con audio respecto al stack nativo.

## Capacidades

- Generación conjunta de vídeo y audio sincronizados a partir de texto (T2AV: text-to-audio-video).
- Generación condicionada por imagen (I2AV: image-to-audio-video), permitiendo fijar el primer frame del clip.
- Aceptación de vídeo y audio como entradas de referencia, además de la primera imagen; la model card menciona explícitamente "feed images, videos and audio as reference inputs".
- Resoluciones de salida de 540p y 720p, con audio estéreo a 44,1 kHz.
- Generación en 16 pasos de denoising.
- Reproducción de clips de al menos 10 segundos (ejemplo de benchmark) en configuración distribuida.
- Soporte de prompts en inglés y chino, en línea con los idiomas declarados.
- No se documentan tool calling, function calling, modo agente, capacidades de visión de imagen individual (VLM) ni modo thinking.

## Casos de uso

- **Generación de videos publicitarios a partir de script de texto**: el modelo produce el clip vídeo+audio sincronizado en una sola pasada (T2AV), lo que simplifica la cadena frente a pipelines separados de vídeo y TTS. Adecuado por la resolución 720p y el audio 44,1 kHz estéreo.
- **Creación de contenido corto para redes sociales**: generación de clips de 5-10 s con audio integrado; la salida 540p permite iteración rápida frente a la 720p, más costosa.
- **Animación a partir de una imagen fija (I2AV)**: fijando el primer frame se convierte una foto en un plano animado con sonido, útil para storyboard, previsualización de animación o contenidos con personajes recurrentes.
- **Doblaje y expansión de material de archivo (vídeo de referencia)**: al aceptar vídeo y audio como referencia, el modelo puede usarse para extender o reestilizar planos existentes y añadirles banda sonora.
- **Prototipado de escenas con audio en producción audiovisual**: el pipeline LightX2V/FlagCX y el contenedor FlagOS permiten desplegar en clúster multi-nodo (2 nodos × 8 H100) y ejecutar generación offline por lotes, útil para estudios con infraestructura de GPU existente.
- **Benchmarks y evaluación de stack**: la versión FlagOS está pensada también para validar y comparar el rendimiento del stack FlagOS frente al nativo sobre chips de distintos fabricantes, con la métrica de tiempo de generación y la consistencia en VBench++.
- **Flujos de investigación en generación audio-vídeo**: por su tamaño MoE, sirve como base para estudio de mecanismos de fusión audio-vídeo y ablaciones sobre prompts y pasos de denoising.

## Benchmarks y rendimiento

| Métrica | Magi-2-Nvidia-Origin | Magi-2-Nvidia-FlagOS |
|---|---|---|
| VBench++ (subconjunto de 30 muestras) | 87,77 | 87,84 |

El resto de métricas (MMLU, HumanEval, GSM8K, etc.) no son aplicables a un modelo generativo de vídeo y audio. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** con pesos BF16 de 482 B de parámetros totales, el modelo requiere cientos de GB de VRAM. El repositorio ocupa 965,1 GB en disco. No es viable en una única GPU; el despliegue de referencia usa 16 H100 de 80 GB distribuidos en dos servidores (8 GPU por nodo).
- **GPU recomendadas:** NVIDIA H100 80 GB en configuración multi-nodo (referencia: 2 nodos × 8 GPU, con RDMA entre nodos). La versión FlagOS declara soporte también de chips de T-Head, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin, aunque no se detalla la configuración mínima para cada uno.
- **Consumer GPU:** no cabe en GPU de consumo (RTX 4090, 3090, etc.) en BF16 ni por capacidad de VRAM ni por número de dispositivos necesarios.
- **Opciones de despliegue:** imagen Docker `FlagOS-Nvidia` (Harbor `harbor.baai.ac.cn/flagrelease-public/...`), con LightX2V 0.5.0, FlagCX 0.13.0, FlagOmni y el plugin de LightX2V. Se arranca dos procesos CLI (uno por nodo) en modo generación offline, con `NCCL_IB_HCA`, `GLOO_SOCKET_IFNAME` y `FLAGCX_SOCKET_IFNAME` configurados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Entorno mínimo:** Ubuntu 24.04, Docker ≥ 20.10.5, driver NVIDIA 580.126.20, CUDA 13.0, Python 3.12.3, PyTorch 2.11.0+cu130, al menos 1,5 TB de memoria de host por nodo para offload BF16 (el propio modelo declara "over 1,5 TB available per node").
- **Latencia y throughput:** la model card indica que la versión FlagOS reduce un 21,5 % la mediana (P50) del tiempo de generación de un vídeo de 10 s a 720p con audio en 16 H100; no se proporcionan tiempos absolutos ni throughput en tokens/s por ser un modelo de difusión.

## Comparativa con modelos similares

No se han proporcionado resultados de benchmarks de terceros. Los modelos de generación vídeo con audio comparables en el ecosistema abierto serían familias como Wan (cuyo VAE de vídeo reutiliza aquí MAGI-2) y otros modelos texto-vídeo con audio, pero la información disponible no permite compararlos con datos verificables.

| Aspecto | MAGI-2 | Alternativas de la categoría |
|---|---|---|
| Parámetros totales | ≈482 B (MoE, ≈27 B activos) | no disponible |
| Resolución | 540p / 720p | no disponible |
| Audio | 44,1 kHz estéreo e integrado | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Contexto | no disponible | no disponible |
| Disponibilidad | Hugging Face y contenedor FlagOS | no disponible |

## Limitaciones y advertencias

- **Tamaño extremo:** 482 B de parámetros y 965 GB de pesos BF16 implican un coste de inferencia solo asumible en clúster multi-nodo; no es adecuado para empresas sin infraestructura grande.
- **Idiomas:** solo se declaran chino e inglés; el soporte de otros idiomas (incluido el español) no está verificado y puede ser deficiente.
- **Datos de entrenamiento desconocidos:** la model card no especifica el número de tokens, la composición del dataset ni los procesos de alineación (RLHF/DPO). Esto impide estimar sesgos de origen y límites de dominio.
- **Riesgo de alucinación en vídeo y audio:** como modelo generativo de difusión, puede producir contenido visual o sonoro plausible pero incorrecto, arquetípico o con artefactos; no hay evaluación publicada de seguridad de contenido en la información disponible.
- **Ausencia de verificación de benchmarks:** el único dato publicado es VBench++ sobre 30 muestras (87,77 frente a 87,84); es una muestra pequeña y no cubre evaluaciones de sesgo, toxicidad ni robustez.
- **Soporte multi-chip declarado sin diversidad de configuraciones:** la model card enumera siete fabricantes de chips, pero la configuración verificada y reproducible que documenta es exclusivamente NVIDIA H100 × 16 con RDMA entre dos nodos.
- **Licencia:** Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los componentes auxiliares (Qwen3.5-27B, Wan2.2 VAE) y de la imagen Docker de FlagOS, que pueden tener términos propios.
- **Disponibilidad:** la "versión no-Dev" publicada es el modelo base; no se documentan checkpoints afinados ni posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Magi-2-BF16-nvidia-FlagOS
- Checkpoint base (referenciado en la model card): https://huggingface.co/sand-ai/MAGI-2
- Codificador de texto (referenciado): https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de vídeo (referenciado): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio (referenciado): https://huggingface.co/earlab/EAR_VAE
