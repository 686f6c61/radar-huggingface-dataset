# changh95/lawam-base-p150

## Resumen

lawam-base-p150 es un paquete de megakernels persistentes y modulares para ejecutar el modelo LaWAM (world-action model para robótica) sobre hardware Tenstorrent Blackhole, concretamente en los aceleradores p150 y en el QuietBox 2 p300c. Lo publica el usuario changh95 y se apoya en los pesos de jialei02/lawam-pretrain-lerobot, que se descargan desde Hugging Face Hub en tiempo de ejecución y no se incluyen en el repositorio (tamaño del repo: 0.0 GB).

El paquete no es un modelo de pesos al uso, sino una implementación de inferencia compilada en trazas de Metal y programas ttnn.generic_op que cubre toda la cadena de un world-action model: visión (Qwen3-VL-2B ViT con DeepStack mergers), prefijo del LLM (primeras 16 capas de Qwen3-VL-2B), extractor DINOv3 ViT-B/16, decodificador latente LAMDecoderV2 con 12 capas AdaLN y un bucle DiT de 16 capas AlternateVLDiT con pasos Euler en tiempo de ejecución.

Su relevancia radica en que demuestra inferencia cerrada de extremo a extremo de un policy robótico multimodal sobre un único chip Blackhole con latencias de decenas de milisegundos (mediana de 34,76 ms en la demo LIBERO-Spatial, con una tasa de éxito de 19/20). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de megakernels persistentes (ttnn.generic_op sobre trazas de Metal) que ejecuta un world-action model compuesto por Qwen3-VL-2B (ViT de 24 capas + 16 capas de LM), DINOv3 ViT-B/16 (11 capas activas), LAMDecoderV2 de 12 capas AdaLN y AlternateVLDiT de 16 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el prefijo VLM usa S_b tokens variables; buckets de prompt de 224, 256, 288 y 320) |
| Tipos de cuantizacion | mm_fidelity HiFi4 (precisión de matriz en el kernel); no se detallan otros formatos de cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos del modelo base jialei02/lawam-pretrain-lerobot descargados en tiempo de ejecución desde HF Hub; el repo contiene kernels/trazas compiladas, no pesos |
| Hardware objetivo | Tenstorrent Blackhole p150 / QuietBox 2 p300c |
| Grid de workers | 11x10 escalable (o 12x10 con eth) |
| Cámaras de entrada | 2 (agentview, wrist), 2 x 256 parches |
| Horizonte de acción | 8 tokens de acción válidos |
| Pasos de difusión (num_steps) | 1..16 en runtime, por defecto 10 |
| Embodiment IDs | 0..31 (32 en arena DRAM), por defecto 25 |
| Digest del kernel | 780385b36c013974 |

## Arquitectura y entrenamiento

LaWAM es un world-action model (WAM) que combina percepción visual multimodal con predicción de acciones y de fotogramas latentes futuros. El paquete lawam-base-p150 descompone la inferencia en seis megakernels persistentes ejecutados secuencialmente sobre el chip Blackhole: VisionMK (Qwen3-VL-2B ViT de 24 capas con DeepStack mergers en los bloques 5, 11, 17 y 23, 8,87 ms, PCC 0,999985), PrefixMK (primeras 16 capas del LM de Qwen3-VL-2B más RMSNorm final, 6,45 ms, PCC 0,999984), DINOv3MK (DINOv3 ViT-B/16 con 11 capas activas n=-2, fold de LayerScale y softmax fp32 exacto en dos pasadas, 1,99 ms, PCC 0,999731), LAMDecoderMK (VLMToLAMQFormer más LAMDecoderV2 de 12 capas AdaLN más last_ln, 3,16 ms, PCC 0,999553), DiTPrepMK (enc_vlm 2048 a 768 con LN y todas las K/V de 8 capas de cross-attention, 0,26 ms) y DiTLoopMK (16 capas AlternateVLDiT con N pasos Euler en runtime sobre 8x8=64 cores, con K/V de cross-attention 100% residentes en L1; 1,57 / 5,88 / 14,35 ms para N=1/4/10, PCC extremo a extremo 0,999999).

No se dispone de detalles sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO. El modelo base jialei02/lawam-pretrain-lerobot se entrenó presumiblemente sobre datos de robótica tipo LeRobot, y la demo usa un fine-tuning SFT sobre LIBERO-Spatial (jialei02/lawam-libero-sft-lerobot). La innovación técnica destacable es el uso de megakernels persistentes compilados en trazas de Metal con programas ttnn.generic_op reutilizables, lo que permite latencias deterministas y de decenas de milisegundos sin recompilar entre peticiones.

## Capacidades

- Predicción de acciones robóticas en bucle cerrado a partir de dos cámaras RGB (agentview y wrist) y un prompt de tarea en texto.
- Predicción de fotogramas latentes futuros (world model) mediante el decodificador LAM y el bucle DiT con pasos Euler configurables (1 a 16).
- Percepción visual multimodal con Qwen3-VL-2B (ViT de 24 capas con DeepStack) y DINOv3 ViT-B/16 como extractor de características.
- Soporte de múltiples embodiment IDs (0 a 31) sin recompilar, lo que permite cambiar de configuración de robot en tiempo de ejecución.
- Ejecución determinista con semilla configurable para el ruido del bucle de difusión.
- Servidor HTTP con endpoints /health, /info y /predict (contrato documentado en SERVING.md).
- Presets de latencia precompilados para buckets de prompt de 224, 256, 288 y 320 tokens.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de código ni matemáticas; el pipeline es específicamente de robótica.

## Casos de uso

- Control de robots manipuladores en simulación: la demo LIBERO-Spatial ejecuta políticas en MuJoCo con el entorno libero_spatial y logra 19/20 episodios exitosos; el modelo es adecuado porque ofrece latencia mediana de 34,76 ms por paso, compatible con control en bucle cerrado.
- Despliegue en hardware de bajo consumo: al ejecutarse íntegramente en un único chip Tenstorrent Blackhole p150, es adecuado para robots o estaciones embebidas donde no cabe una GPU de datacenter.
- Evaluación de políticas robóticas en bucle cerrado: los endpoints /predict y /info permiten integrar el modelo en pipelines de evaluación automatizada sin recompilar entre configuraciones.
- Investigación en world-action models: la separación en megakernels (VisionMK, PrefixMK, DINOv3MK, LAMDecoderMK, DiTPrepMK, DiTLoopMK) permite instrumentar y medir cada etapa con métricas PCC documentadas.
- Fine-tuning y adaptación a nuevas tareas: al cargar pesos desde jialei02/lawam-pretrain-lerobot en runtime, se puede sustituir por checkpoints SFT (como lawam-libero-sft-lerobot) sin cambiar el paquete de kernels.
- Sistemas multi-robot con un solo modelo: los 32 embodiment IDs residentes en DRAM permiten atender configuraciones de robot distintas cambiando solo un campo de la petición.
- Prototipado de control con horizonte de acción corto: los 8 tokens de acción válidos y los buckets de prompt de 224 a 320 cubren tareas de manipulación de corta duración.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de éxito LIBERO-Spatial (demo) | 19/20 (95,0%), IC Wilson 95% [76,4%, 99,1%] |
| Latencia mediana de política (demo) | 34,76 ms (p10 34,60 ms, p90 34,92 ms, 287 llamadas en bucle cerrado) |
| Latencia VisionMK | 8,87 ms, PCC 0,999985 |
| Latencia PrefixMK | 6,45 ms, PCC 0,999984 |
| Latencia DINOv3MK | 1,99 ms, PCC 0,999731 |
| Latencia LAMDecoderMK | 3,16 ms, PCC 0,999553 |
| Latencia DiTPrepMK | 0,26 ms, PCC 0,999992-1,000000 |
| Latencia DiTLoopMK (N=1/4/10) | 1,57 / 5,88 / 14,35 ms, PCC extremo a extremo 0,999999 |

Presets de latencia (1 chip Blackhole, grid 11x10):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| bucket=224, N=1 | 21,89 ms | 21,72 ms | 22,14 ms |
| bucket=224, N=4 | 26,13 ms | 25,91 ms | 26,29 ms |
| bucket=224, N=10 | 34,58 ms | 34,41 ms | 34,84 ms |
| bucket=256, N=1 | 22,00 ms | 21,85 ms | 22,27 ms |
| bucket=256, N=4 | 26,32 ms | 26,15 ms | 26,53 ms |
| bucket=256, N=10 | 34,79 ms | 34,63 ms | 34,95 ms |
| bucket=288, N=1 | 22,42 ms | 22,32 ms | 22,57 ms |
| bucket=288, N=4 | 26,60 ms | 26,41 ms | 26,75 ms |
| bucket=288, N=10 | 35,26 ms | 35,07 ms | 35,42 ms |
| bucket=320, N=1 | 22,80 ms | 22,59 ms | 23,10 ms |
| bucket=320, N=4 | 26,92 ms | 26,80 ms | 27,06 ms |
| bucket=320, N=10 | 35,61 ms | 35,40 ms | 35,75 ms |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole p150 o QuietBox 2 p300c. No se documenta ejecución en GPU (A100, H100, RTX 4090) ni en CPU.
- VRAM estimada: no disponible; el despliegue es sobre memoria del chip Blackhole, no sobre VRAM de GPU.
- Grid de workers: 11x10 escalable (tensix) o 12x10 (eth), configurable en compilación.
- Opciones de despliegue: servidor FastAPI incluido en el repositorio changh95/tt-lerobot (`python code/server/app.py --weights jialei02/lawam-libero-sft-lerobot --port 20000`), con endpoints /health, /info y /predict. Requiere el entorno tt-metal/ttnn del host Blackhole (`source scripts/tt_env.sh 1chip 0`).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 21,89 a 35,61 ms según bucket y número de pasos Euler; la demo en bucle cerrado reporta 34,76 ms de mediana por llamada de política. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lawam-base-p150 (este) | Paquete de megakernels para world-action model | Tenstorrent Blackhole p150 / p300c | 2 cámaras x 256 parches, buckets de prompt 224-320 | 19/20 en LIBERO-Spatial; 34,76 ms mediana de política | MIT | HF: changh95/lawam-base-p150; código en changh95/tt-lerobot |
| jialei02/lawam-pretrain-lerobot | Pesos del modelo base LaWAM | no disponible | no disponible | no disponible | no disponible | HF: jialei02/lawam-pretrain-lerobot |
| jialei02/lawam-libero-sft-lerobot | Pesos SFT para LIBERO-Spatial | no disponible | no disponible | no disponible | no disponible | HF: jialei02/lawam-libero-sft-lerobot |

No se dispone de datos de otros world-action models o políticas robóticas comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: el tamaño es 0.0 GB y los pesos se descargan en tiempo de ejecución desde jialei02/lawam-pretrain-lerobot. Sin acceso a HF Hub el paquete no es funcional.
- Dependencia estricta de hardware Tenstorrent Blackhole (p150 o p300c) y del stack tt-metal/ttnn; no hay soporte documentado para GPU ni CPU.
- Los parámetros compilados (grid de workers, número de cámaras, buckets de prompt, capas de LLM, DINO, LAM y DiT, horizonte de acción, mm_fidelity) están fijados en la traza y requieren recompilación si se cambian.
- El horizonte de acción está limitado a 8 tokens válidos y el bucle DiT a 1-16 pasos Euler; no se documenta comportamiento fuera de ese rango.
- La evaluación publicada se limita a LIBERO-Spatial en simulación MuJoCo con 20 episodios; no hay evidencia de generalización a robots físicos ni a otras tareas.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación del componente de lenguaje; el uso previsto es robótico y no de generación de texto abierto.
- La licencia MIT permite uso comercial, pero el modelo base jialei02/lawam-pretrain-lerobot tiene licencia no disponible en esta información, por lo que conviene verificar sus términos antes de un despliegue comercial.
- El digest del kernel (780385b36c013974) identifica una build concreta; cambios en el stack tt-metal pueden invalidar las trazas compiladas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/changh95/lawam-base-p150
- Modelo base (pesos): https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Pesos SFT para la demo LIBERO-Spatial: https://huggingface.co/jialei02/lawam-libero-sft-lerobot
- Paper: https://arxiv.org/abs/2606.15768
- Repositorio de código (port tt-lerobot): https://github.com/changh95/tt-lerobot
- Vídeo de la demo: https://huggingface.co/changh95/lawam-base-p150/resolve/main/demo/lawam_libero_spatial.mp4
- Póster de la demo: https://huggingface.co/changh95/lawam-base-p150/resolve/main/demo/lawam_libero_spatial_poster.png
- Manifiesto de métricas de la demo: demo/manifest.json (en el repo de HF)
- Documentación de la demo: demo/README.md (en el repo de HF)
- Contrato HTTP de /predict: SERVING.md (en el repo de HF)
- Detalles de presets de rendimiento: PERF_PRESETS.md (en el repo de HF)
